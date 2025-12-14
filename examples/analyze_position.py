#!/usr/bin/env python3
"""
CLI example for Stockfish engine integration.

Demonstrates analyzing chess positions with various Elo strengths.
"""

import asyncio
import sys
from pathlib import Path

# Add src to path for direct execution
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from stockfish_integration import StockfishEngine, EngineError


# Known test positions
TEST_POSITIONS = {
    "starting": "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
    "sicilian": "rnbqkbnr/pp1ppppp/8/2p5/4P3/8/PPPP1PPP/RNBQKBNR w KQkq c6 0 2",
    "scholar_mate": "r1bqkb1r/pppp1Qpp/2n2n2/4p3/2B1P3/8/PPPP1PPP/RNB1K1NR b KQkq - 0 4",
    "endgame": "8/5k2/3p4/1p1Pp2p/pP2Pp1P/P4P1K/8/8 b - - 99 50",
    "puzzle": "r1bqkb1r/pppp1ppp/2n2n2/4p2Q/2B1P3/8/PPPP1PPP/RNB1K1NR w KQkq - 4 4",
}


async def analyze_position(engine: StockfishEngine, name: str, fen: str, elo: int):
    """Analyze a single position and print results."""
    print(f"\n{'=' * 70}")
    print(f"Position: {name}")
    print(f"FEN: {fen}")
    print(f"Elo: {elo}")
    print(f"{'-' * 70}")
    
    try:
        result = await engine.analyze(fen, elo=elo, time_limit=1.0)
        print(result)
    except EngineError as e:
        print(f"Error: {e}")


async def main():
    """Main CLI entry point."""
    print("Stockfish Engine Integration - CLI Example")
    print("=" * 70)
    
    # Allow custom engine path from command line
    engine_path = None
    if len(sys.argv) > 1:
        engine_path = sys.argv[1]
        print(f"Using Stockfish binary: {engine_path}")
    else:
        print("Attempting to auto-detect Stockfish binary...")
        print("(You can specify a path as first argument)")
    
    try:
        async with StockfishEngine(engine_path) as engine:
            print(f"✓ Engine initialized: {engine.config.engine_path}")
            
            # Test different Elo levels
            test_elos = [1200, 1800, 2400, 3000]
            
            # Analyze starting position at different strengths
            print("\n" + "=" * 70)
            print("ANALYZING STARTING POSITION AT DIFFERENT ELO LEVELS")
            print("=" * 70)
            
            for elo in test_elos:
                await analyze_position(
                    engine,
                    "Starting Position",
                    TEST_POSITIONS["starting"],
                    elo
                )
            
            # Analyze various positions at medium strength
            print("\n" + "=" * 70)
            print("ANALYZING VARIOUS POSITIONS (Elo: 2000)")
            print("=" * 70)
            
            for name, fen in TEST_POSITIONS.items():
                await analyze_position(engine, name.title(), fen, 2000)
            
            # Test with no Elo (maximum strength)
            print("\n" + "=" * 70)
            print("MAXIMUM STRENGTH ANALYSIS (No Elo limit)")
            print("=" * 70)
            print(f"\nPosition: Scholar's Mate Threat")
            print(f"FEN: {TEST_POSITIONS['puzzle']}")
            print(f"{'-' * 70}")
            
            result = await engine.analyze(TEST_POSITIONS["puzzle"], elo=None, time_limit=2.0)
            print(result)
            
    except EngineError as e:
        print(f"\n✗ Engine error: {e}", file=sys.stderr)
        print("\nPlease ensure Stockfish is installed and configured.", file=sys.stderr)
        print("See README.md for setup instructions.", file=sys.stderr)
        return 1
    
    print("\n" + "=" * 70)
    print("Analysis complete!")
    return 0


if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
