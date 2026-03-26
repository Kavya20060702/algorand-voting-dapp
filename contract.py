from pyteal import *

def approval_program():
    handle_creation = Return(Int(1))

    handle_optin = Return(Int(1))

    handle_closeout = Return(Int(1))

    handle_updateapp = Return(Int(0))

    handle_deleteapp = Return(Int(0))

    # Simple voting logic
    vote_count = App.globalGet(Bytes("votes"))

    handle_noop = Seq(
        App.globalPut(Bytes("votes"), vote_count + Int(1)),
        Return(Int(1))
    )

    program = Cond(
        [Txn.application_id() == Int(0), handle_creation],
        [Txn.on_completion() == OnComplete.OptIn, handle_optin],
        [Txn.on_completion() == OnComplete.CloseOut, handle_closeout],
        [Txn.on_completion() == OnComplete.UpdateApplication, handle_updateapp],
        [Txn.on_completion() == OnComplete.DeleteApplication, handle_deleteapp],
        [Txn.on_completion() == OnComplete.NoOp, handle_noop],
    )

    return program

def clear_program():
    return Return(Int(1))


if __name__ == "__main__":
    with open("approval.teal", "w") as f:
        f.write(compileTeal(approval_program(), mode=Mode.Application))

    with open("clear.teal", "w") as f:
        f.write(compileTeal(clear_program(), mode=Mode.Application))