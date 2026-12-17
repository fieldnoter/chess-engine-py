import chess
import time

# Initial piece values in centipawns
values = {chess.PAWN: 100, chess.KNIGHT: 320, chess.BISHOP: 330, chess.ROOK: 500, chess.QUEEN: 900, chess.KING: 20000}
mg_p = [0, 0, 0, 0, 0, 0, 0, 0, 98, 134, 61, 95, 68, 126, 34, -11, -6, 7, 26, 31, 65, 56, 25, -20, -14, 13, 6, 21, 23, 12, 17, -23, -27, -2, -5, 12, 17, 6, 10, -25, -26, -4, -4, -10, 3, 3, 33, -12, -35, -1, -20, -23, -15, 24, 38, -22, 0, 0, 0, 0, 0, 0, 0, 0]
eg_p = [0, 0, 0, 0, 0, 0, 0, 0, 178, 173, 158, 134, 147, 132, 165, 187, 94, 100, 85, 67, 56, 53, 82, 84, 32, 24, 13, 5, -2, 4, 17, 17, 13, 9, -3, -7, -7, -8, 3, -1, 4, 7, -6, 1, 0, -5, -1, -8, 13, 8, 8, 10, 13, 0, 2, -7, 0, 0, 0, 0, 0, 0, 0, 0]
mg_n = [-167, -89, -34, -49, 61, -97, -15, -107, -73, -41, 72, 36, 23, 62, 7, -17, -47, 60, 37, 65, 84, 129, 73, 44, -9, 17, 19, 53, 37, 69, 18, 22, -13, 4, 16, 13, 28, 19, 21, -8, -23, -9, 12, 10, 19, 17, 25, -16, -29, -53, -12, -3, -1, 18, -14, -19, -105, -21, -58, -33, -17, -28, -19, -23]
eg_n = [-58, -38, -13, -28, -31, -27, -63, -99, -25, -8, -25, -2, -9, -25, -24, -52, -24, -20, 10, 9, -1, -9, -19, -41, -17, 3, 22, 22, 22, 11, 8, -18, -18, -6, 16, 25, 16, 17, 4, -18, -23, -3, -1, 15, 10, -3, -20, -22, -42, -20, -10, -5, -2, -20, -23, -44, -29, -51, -23, -15, -22, -18, -50, -64]
mg_b = [-29, 4, -82, -37, -25, -42, 7, -8, -26, 16, -18, -13, 30, 59, 18, -47, -16, 37, 43, 40, 35, 50, 37, -2, -4, 5, 19, 50, 37, 37, 7, -2, -6, 13, 13, 26, 34, 12, 10, 4, 0, 15, 15, 15, 14, 27, 18, 10, 4, 15, 16, 0, 7, 21, 33, 1, -33, -3, -14, -21, -13, -12, -39, -21]
eg_b = [-14, -21, -11, -8, -7, -9, -17, -24, -8, -4, 7, -12, -3, -13, -4, -14, -4, 8, 11, 4, 3, 10, 5, -6, -3, 7, 12, 13, 3, 16, 10, -8, -6, -4, 0, 0, 0, 0, -1, -9, -12, -6, 6, 4, 5, 6, 0, -10, -10, -4, -2, 1, 0, 4, 0, -10, -20, -15, -7, -7, -5, -12, -15, -23]
mg_r = [32, 42, 32, 51, 63, 9, 31, 43, 27, 32, 58, 62, 80, 67, 26, 44, -5, 19, 26, 36, 17, 45, 61, 16, -24, -11, 7, 26, 24, 35, -8, -20, -36, -26, -12, -1, 9, -7, 6, -23, -45, -25, -16, -17, 3, 0, -5, -33, -44, -16, -20, -9, -1, 11, -6, -71, -19, -13, 1, 17, 16, 7, -37, -26]
eg_r = [13, 10, 18, 15, 12, 12, 8, 5, 11, 13, 13, 11, -3, 3, 8, 3, 7, 7, 7, 5, 4, -3, -5, -3, 4, 3, 13, 1, 2, 1, -1, 2, 3, 5, 8, 4, -5, -6, -8, -11, -4, 0, -5, -1, -7, -12, -8, -16, -6, -6, 0, 2, -9, -9, -11, -3, -9, 2, 3, -1, -5, -13, 4, -20]
mg_q = [-28, 0, 29, 12, 59, 44, 43, 45, -24, -39, -5, 1, -16, 57, 28, 54, -13, -17, 7, 8, 29, 56, 47, 57, -27, -27, -16, -16, -1, 17, -2, 1, -9, -26, -9, -10, -2, -4, 3, -3, -14, 2, -11, -2, -5, 2, 14, 5, -35, -8, 11, 2, 8, 15, -3, 1, -1, -18, -9, -19, -30, -15, -13, -32]
eg_q = [-9, 22, 22, 27, 27, 19, 10, 20, -17, 20, 32, 41, 58, 25, 30, 0, -20, 6, 9, 49, 47, 35, 19, 9, 3, 22, 24, 45, 57, 40, 57, 36, -18, 28, 19, 47, 31, 34, 39, 23, -16, -27, 15, 6, 9, 17, 10, 5, -22, -23, -30, -16, -16, -23, -36, -32, -33, -28, -22, -43, -5, -32, -20, -41]
mg_k = [-65, 23, 16, -15, -56, -34, 2, 13, 29, -1, -20, -7, -8, -4, -38, -29, -9, 24, 2, -16, -20, 6, 22, -22, -17, -20, -12, -27, -30, -25, -14, -36, -49, -1, -27, -39, -46, -44, -33, -51, -14, -14, -22, -46, -44, -30, -15, -27, 1, 7, -8, -64, -43, -16, 9, 8, -15, 36, 12, -54, 8, -28, 24, 14]
eg_k = [-74, -35, -18, -18, -11, 15, 4, -17, -12, 17, 14, 17, 17, 38, 23, 11, 10, 17, 23, 15, 20, 45, 44, 13, -8, 22, 24, 27, 26, 33, 26, 3, -18, -4, 21, 24, 27, 23, 9, -11, -19, -3, 11, 21, 23, 16, 7, -9, -27, -11, 4, 13, 14, 4, -5, -17, -53, -34, -21, -11, -28, -14, -24, -43]
# Initialized lists containing values of pieces on each of the 64 squares.
pieceTables = {
    chess.PAWN: (mg_p, eg_p),
    chess.KNIGHT: (mg_n, eg_n),
    chess.BISHOP: (mg_b, eg_b),
    chess.ROOK: (mg_r, eg_r),
    chess.QUEEN: (mg_q, eg_q),
    chess.KING: (mg_k, eg_k)
}
table = {}
def evalBoard(board):
    """
    Evaluates the board from whose turn it is.
    If the score is positive, that side is doing better.
    100 = roughly 1 pawn. (Centipawns)
    """
    if board.is_checkmate():
        if(board.turn):
            return -99999
        else:
            return 99999
    if(board.is_stalemate() or board.is_insufficient_material()):
        return 0
    midGameScore = 0
    endGameScore = 0
    phase = 0
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if(piece):
            pieceType = piece.piece_type
            midGameTable, endGameTable = pieceTables[pieceType]
            if(piece.color == chess.WHITE):
                index = square ^ 56
                midGameValue = values[pieceType] + midGameTable[index]
                endGameValue = values[pieceType] + endGameTable[index]
                midGameScore += midGameValue
                endGameScore += endGameValue
            else:
                index = square
                midGameValue = values[pieceType] + midGameTable[index]
                endGameValue = values[pieceType] + endGameTable[index]
                midGameScore -= midGameValue
                endGameScore -= endGameValue
            if(pieceType == chess.KNIGHT):
                phase += 1
            elif(pieceType == chess.BISHOP):
                phase += 1
            elif(pieceType == chess.ROOK):
                phase += 2
            elif(pieceType == chess.QUEEN):
                phase += 4
    # Determines if it's the middle game or end game based on pieces left.
    phase = min(phase, 24)
    midGameWeight = phase
    endGameWeight = 24 - phase
    finalScore = (midGameScore * midGameWeight + endGameScore * endGameWeight) / 24
    if(board.turn == chess.WHITE):
        return finalScore
    else:
        return -finalScore
def order(board, moves, tableMove=None):
    """
    Captures and promotions are prioritized to speed up engine.
    """
    scored = []
    for move in moves:
        score = 0
        if(move == tableMove):
            score = 1000000
        elif(board.is_capture(move)):
            score = 10000
            attacker = board.piece_at(move.from_square).piece_type
            victim = board.piece_at(move.to_square)
            if(victim):
                score += (values[victim.piece_type] * 10 - values[attacker])
        if(move.promotion):
            # Possibly work on making this so underpromotion is possible?
            score += 9000
        scored.append((score, move))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [item[1] for item in scored]
def q_src(board, alpha, beta):
    """
    Runs a quiescence search to evaluate captures
    """
    standPat = evalBoard(board)
    if(standPat >= beta):
        return beta
    if(alpha < standPat):
        alpha = standPat
    captureMoves = []
    for move in board.legal_moves:
        if(board.is_capture(move) or move.promotion):
            captureMoves.append(move)
    moves = order(board, captureMoves)
    for move in moves:
        board.push(move)
        score = -q_src(board, -beta, -alpha)
        board.pop()
        if(score >= beta):
            return beta
        if(score > alpha):
            alpha = score
    return alpha
def pvs(board, depth, alpha, beta, startTime, timeLim, allowNull=True):
    """
    Searches for moves using given depth parameter, returns best score.
    alpha and beta are used to prune branches that are not important.
    """
    if(time.time() - startTime > timeLim):
        raise TimeoutError
    pastAlpha = alpha
    position = board.fen()
    ttMove = None
    if(position in table):
        entry = table[position]
        if(entry["depth"] >= depth):
            if(entry["flag"] == "exact"):
                return entry["score"]
            elif(entry["flag"] == "lower"):
                alpha = max(alpha, entry["score"])
            elif(entry["flag"] == "upper"):
                beta = min(beta, entry["score"])
            if(alpha >= beta):
                return entry["score"]
        ttMove = entry["move"]
    if(depth == 0 or board.is_game_over()):
        return q_src(board, alpha, beta)
    if(allowNull and depth >= 3 and not board.is_check()):
        board.push(chess.Move.null())
        score = -pvs(board, depth -1 -2, -beta, -beta + 1, startTime, timeLim, False)
        board.pop()
        if(score >= beta):
            return beta
    possibleMoves = list(board.legal_moves)
    if(not possibleMoves):
        if(board.is_check()):
            # Indicating checkmate, no legal moves and a check.
            return -99999
        else:
            return 0
    orderMoves = order(board, possibleMoves, ttMove)
    bestMove = None
    bestScore = float("-inf")
    for moveIndex, move in enumerate(orderMoves):
        board.push(move)
        try:
            if(moveIndex == 0):
                score = -pvs(board, depth - 1, -beta, -alpha, startTime, timeLim)
            else:
                if(moveIndex >= 4 and depth >= 3 and not board.is_capture(move) and not move.promotion and not board.is_check()):
                    score = -pvs(board, depth - 2, -alpha - 1, -alpha, startTime, timeLim)
                else:
                    score = alpha + 1
                if(score > alpha):
                    score = -pvs(board, depth - 1, -alpha - 1, -alpha, startTime, timeLim)
                    if(alpha < score < beta):
                        score = -pvs(board, depth - 1, -beta, -alpha, startTime, timeLim)
        except TimeoutError:
            board.pop()
            raise
        board.pop()
        if(score > bestScore):
            bestScore = score
            bestMove = move
        alpha = max(alpha, bestScore)
        if(alpha >= beta):
            break
    flag = "exact"
    if(bestScore <= pastAlpha):
        flag = "upper"
    elif(bestScore >= beta):
        flag = "lower"
    table[position] = {
        "score" : bestScore,
        "depth" : depth,
        "flag" : flag,
        "move" : bestMove
    }
    return bestScore
def search(board, timeLim=3.0):
    """
    Iterative loop to find best move given the depth. (Change timeLim to experiment with how long it thinks.)
    """
    topMove = None
    startTime = time.time()
    try:
        for depth in range(1, 100):
            score = pvs(board, depth, float('-inf'), float('inf'), startTime, timeLim)
            enter = table.get(board.fen())
            if(enter and enter['move']):
                topMove = enter['move']
                print(f"Info: Depth {depth} score {score} best {topMove}")
            if(abs(score) > 90000): 
                # Checks if it's checkmate, since evalBoard returns 99999 if it's checkmate.
                break
    except TimeoutError:
        pass
    return topMove
def play():
    """
    This is the main game loop.
    """
    board = chess.Board()
    while(not board.is_game_over()):
        print("\n"*50) # Adjust for less or more whitespace between boards.
        print(board)
        if(board.turn == chess.WHITE):
            best = search(board, timeLim=2.0)
            if best:
                board.push(best)
            else:
                break
        else:
            while(True):
                try:
                    move = board.parse_san(input("Your move: "))
                    if(move in board.legal_moves):
                        board.push(move)
                        break
                except:
                    pass
    print("Game Over:", board.result())
if __name__ == "__main__":
    play()