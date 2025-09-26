from pyscript import document

def compute_average(event):
    try:
        # Get quiz scores (default to 0 if empty)
        s1 = float(document.getElementById("score1").value or 0)
        s2 = float(document.getElementById("score2").value or 0)

        # Compute average (out of 20)
        avg = (s1 + s2) / 2

        # Display average with sparkles
        document.getElementById("average").innerText = f"{avg:.2f} / 20 ✨"

        # Pass/fail based on dreamy rules
        result_el = document.getElementById("result")
        if avg >= 20:
            result_el.innerText = "Perfect angel~ 💎🌸🌙 20/20!! 🎀✨"
            result_el.className = "pass"
        elif avg >= 10:
            result_el.innerText = "Yaaay you passed~ 🐰💖 Keep shining ✨"
            result_el.className = "pass"
        else:
            result_el.innerText = "Aww noo 💔😿 Below 10... but you can glow next time 🌟🍓"
            result_el.className = "fail"

    except:
        # Cute error for invalid input
        document.getElementById("average").innerText = "⚠️💗"
        document.getElementById("result").innerText = "Hehe oopsies~ numbers only pls 🧸💌"
3