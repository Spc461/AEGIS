"""
Async-friendly Stockfish engine integration using python-chess.
"""

import asyncio
from dataclasses import dataclass
from typing import Optional, List
import chess
import chess.engine

from .config import EngineConfig
from .elo_mapping import elo_to_engine_settings


class EngineError(Exception):
    """Base exception for engine-related errors."""
    pass


class EngineNotFoundError(EngineError):
    """Raised when the Stockfish binary cannot be found."""
    pass


class EngineProcessError(EngineError):
    """Raised when the engine process crashes or fails."""
    pass


@dataclass
class AnalysisResult:
    """Result of a Stockfish analysis."""
    
    best_move_uci: str
    best_move_san: str
    evaluation: str
    evaluation_cp: Optional[int]
    is_mate: bool
    mate_in: Optional[int]
    principal_variation: str
    pv_moves: List[str]
    
    def __str__(self) -> str:
        """Human-readable string representation."""
        lines = [
            f"Best Move: {self.best_move_san} ({self.best_move_uci})",
            f"Evaluation: {self.evaluation}",
            f"Principal Variation: {self.principal_variation}",
        ]
        return "\n".join(lines)


class StockfishEngine:
    """
    Async-friendly wrapper for Stockfish engine analysis.
    
    Provides methods to analyze chess positions with configurable strength
    based on Elo ratings.
    """
    
    def __init__(self, engine_path: Optional[str] = None):
        """
        Initialize Stockfish engine wrapper.
        
        Args:
            engine_path: Path to Stockfish binary. If None, attempts to
                        auto-detect from environment or common locations.
                        
        Raises:
            EngineNotFoundError: If Stockfish binary cannot be found or is invalid
        """
        self.config = EngineConfig(engine_path)
        
        if not self.config.validate():
            raise EngineNotFoundError(
                f"Stockfish binary not found. "
                f"Tried path: {self.config.engine_path}. "
                f"Please set STOCKFISH_PATH environment variable or provide engine_path."
            )
        
        self._transport: Optional[chess.engine.Protocol] = None
        self._engine: Optional[chess.engine.SimpleEngine] = None
    
    async def __aenter__(self):
        """Async context manager entry."""
        await self.start()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        await self.close()
    
    async def start(self):
        """
        Start the Stockfish engine process.
        
        Raises:
            EngineProcessError: If engine fails to start
        """
        if self._engine is not None:
            return
        
        try:
            transport, engine = await chess.engine.popen_uci(self.config.engine_path)
            self._transport = transport
            self._engine = engine
        except Exception as e:
            raise EngineProcessError(f"Failed to start Stockfish engine: {e}") from e
    
    async def close(self):
        """Close the engine process gracefully."""
        if self._engine is not None:
            try:
                await self._engine.quit()
            except Exception:
                pass
            finally:
                self._engine = None
                self._transport = None
    
    async def analyze(
        self,
        fen: str,
        elo: Optional[int] = None,
        time_limit: float = 1.0,
    ) -> AnalysisResult:
        """
        Analyze a chess position given in FEN notation.
        
        Args:
            fen: Position in FEN (Forsyth-Edwards Notation)
            elo: Elo rating for engine strength (1200-3000). If None, uses
                 maximum strength.
            time_limit: Time limit for analysis in seconds (default: 1.0)
            
        Returns:
            AnalysisResult containing best move, evaluation, and PV
            
        Raises:
            EngineError: If analysis fails
            ValueError: If FEN is invalid or Elo is out of range
        """
        if self._engine is None:
            await self.start()
        
        try:
            board = chess.Board(fen)
        except ValueError as e:
            raise ValueError(f"Invalid FEN: {fen}") from e
        
        # Configure engine based on Elo if provided
        if elo is not None:
            settings = elo_to_engine_settings(elo)
            await self._engine.configure({"Skill Level": settings["skill_level"]})
            limit = chess.engine.Limit(depth=settings["depth"], time=time_limit)
        else:
            # Use time-based limit for maximum strength
            limit = chess.engine.Limit(time=time_limit)
        
        try:
            info = await self._engine.analyse(board, limit)
        except chess.engine.EngineTerminatedError as e:
            raise EngineProcessError("Engine process terminated unexpectedly") from e
        except Exception as e:
            raise EngineError(f"Analysis failed: {e}") from e
        
        return self._parse_analysis_result(board, info)
    
    def _parse_analysis_result(
        self,
        board: chess.Board,
        info: chess.engine.InfoDict,
    ) -> AnalysisResult:
        """
        Parse engine analysis info into AnalysisResult.
        
        Args:
            board: Chess board position
            info: Analysis info from engine
            
        Returns:
            Parsed AnalysisResult
            
        Raises:
            EngineError: If required information is missing
        """
        # Get best move
        pv = info.get("pv")
        if not pv or len(pv) == 0:
            raise EngineError("No principal variation in analysis result")
        
        best_move = pv[0]
        best_move_uci = best_move.uci()
        best_move_san = board.san(best_move)
        
        # Get evaluation
        score = info.get("score")
        if score is None:
            raise EngineError("No score in analysis result")
        
        # Convert score from engine's perspective to current side's perspective
        if board.turn == chess.BLACK:
            score = -score
        
        evaluation_cp = None
        is_mate = False
        mate_in = None
        
        if score.is_mate():
            is_mate = True
            mate_in = score.mate()
            if mate_in is not None and mate_in > 0:
                evaluation = f"Mate in {mate_in}"
            elif mate_in is not None and mate_in < 0:
                evaluation = f"Mated in {abs(mate_in)}"
            else:
                evaluation = "Mate"
        else:
            cp = score.score()
            evaluation_cp = cp
            if cp is not None:
                eval_pawns = cp / 100.0
                if eval_pawns > 0:
                    evaluation = f"+{eval_pawns:.2f}"
                else:
                    evaluation = f"{eval_pawns:.2f}"
            else:
                evaluation = "0.00"
        
        # Build principal variation
        pv_moves = []
        temp_board = board.copy()
        for move in pv:
            try:
                pv_moves.append(temp_board.san(move))
                temp_board.push(move)
            except Exception:
                break
        
        principal_variation = " ".join(pv_moves)
        
        return AnalysisResult(
            best_move_uci=best_move_uci,
            best_move_san=best_move_san,
            evaluation=evaluation,
            evaluation_cp=evaluation_cp,
            is_mate=is_mate,
            mate_in=mate_in,
            principal_variation=principal_variation,
            pv_moves=pv_moves,
        )
    
    async def analyze_multiple(
        self,
        positions: List[str],
        elo: Optional[int] = None,
        time_limit: float = 1.0,
    ) -> List[AnalysisResult]:
        """
        Analyze multiple positions sequentially.
        
        Args:
            positions: List of FEN strings
            elo: Elo rating for engine strength (1200-3000)
            time_limit: Time limit per position in seconds
            
        Returns:
            List of AnalysisResult objects
        """
        results = []
        for fen in positions:
            result = await self.analyze(fen, elo=elo, time_limit=time_limit)
            results.append(result)
        return results
