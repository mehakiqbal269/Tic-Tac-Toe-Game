import streamlit as st
import numpy as np

if "board" not in st.session_state:
    st.session_state.board = np.zeros((3,3), dtype=int)
if "winner" not in st.session_state:
    st.session_state.winner = None
if "draw" not in st.session_state:
    st.session_state.draw = False

zeros_arr = st.session_state.board
x = 2  
PLAYER = 1 

def check_winner(zeros_arr):
    for i in range(3):
        if all(zeros_arr[i,j] == PLAYER for j in range(3)):
            return "You wins!"
        if all(zeros_arr[i,j] == x for j in range(3)):
            return "Computer wins!"
        if all(zeros_arr[j,i] == PLAYER for j in range(3)):
            return "You wins!"
        if all(zeros_arr[j,i] == x for j in range(3)):
            return "Computer wins!"
            
    if all(zeros_arr[i,i] == PLAYER for i in range(3)):
        return "You wins!"
    if all(zeros_arr[i,i] == x for i in range(3)):
        return "Computer wins!"
    if all(zeros_arr[i,2-i] == PLAYER for i in range(3)):
        return "You wins!"
    if all(zeros_arr[i,2-i] == x for i in range(3)):
        return "Computer wins!"
    
    return None
def is_draw(zeros_arr):
    if np.all(zeros_arr != 0) and check_winner(zeros_arr) is None:
        return True
    return False

def AI_move(zeros_arr):
    for i in range(3):
        for j in range(3):
            if zeros_arr[i,j] == 0:
                zeros_arr[i,j] = x
                if check_winner(zeros_arr) == "Computer wins!":
                    return(i,j)
                zeros_arr[i,j] = 0
                
    for i in range(3):
        for j in range(3):
            if zeros_arr[i,j] == 0:
                zeros_arr[i,j] = PLAYER
                if check_winner(zeros_arr)=="You wins!":
                    zeros_arr[i,j]= x
                    return(i,j)
                zeros_arr[i,j]=0
    if zeros_arr[1,1]== 0:
        zeros_arr[1,1] = x
        return(1,1)
        
    for i,j in [(0,0),(0,2),(2,0),(2,2)]:
        if zeros_arr[i,j]==0:
            zeros_arr[i,j] = x
            return(i,j)
    
    for i,j in [(0,1),(1,0),(1,2),(2,1)]:
        if zeros_arr[i,j]==0:
            zeros_arr[i,j] = x
            return(i,j)

st.title("Tic Tac Toe with AI")
if st.button("Reset Game"):
    st.session_state.board = np.zeros((3,3), dtype=int)
    st.session_state.winner = None
    st.session_state.draw = False

for i in range(3):
    cols = st.columns(3)
    for j in range(3):
        if cols[j].button(
            "X" if zeros_arr[i,j]==PLAYER else "O" if zeros_arr[i,j]==x else " ",
            key=f"{i}_{j}"
        ):
            if zeros_arr[i,j]==0 and st.session_state.winner is None:
                zeros_arr[i,j] = PLAYER  
                
                if check_winner(zeros_arr) is None and not is_draw(zeros_arr):
                    AI_move(zeros_arr)
    
                st.session_state.winner = check_winner(zeros_arr)

if st.session_state.winner:
    st.success(st.session_state.winner)
elif is_draw(zeros_arr):
    st.warning("It's a draw!")