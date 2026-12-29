def player(prev_play, state={}):
    beats = {"R": "P", "P": "S", "S": "R"}
    moves = "RPS"
    if not prev_play:
        state.clear()
        state.update({"mine": [], "theirs": [], "predictions": None, "scores": [[], [], [], []], "pairs": {a + b: 0 for a in moves for b in moves}})
    mine = state["mine"]
    theirs = state["theirs"]
    if prev_play:
        theirs.append(prev_play)
        state["scores"] = [s + [pred == prev_play] for s, pred in zip(state["scores"], state["predictions"])]
        if mine:
            state["pairs"][(mine[-2] if len(mine) > 1 else "R") + mine[-1]] += 1
    observed = mine[-1] if mine else "R"
    last_ten = ([""] + mine)[-10:]
    frequent = max(set(last_ten), key=last_ten.count)
    if frequent == "":
        frequent = "S"
    next_mine = max(moves, key=lambda m: state["pairs"][observed + m])
    predictions = [theirs[-5] if len(theirs) >= 5 else "R", beats[frequent], beats[observed], beats[next_mine]]
    scores = [sum(s[-30:]) for s in state["scores"]]
    best = max(range(len(predictions)), key=lambda i: scores[i])
    choice = beats[predictions[best]]
    state["predictions"] = predictions
    mine.append(choice)
    return choice
