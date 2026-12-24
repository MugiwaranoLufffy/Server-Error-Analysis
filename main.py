
import matplotlib.pyplot as plt


def get_percent(prompt):
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 100:
                return value / 100
            print("Lotfan adad ra bein 0 ta 100 vared kon.")
        except ValueError:
            print("Voroodi namotabar ast. Faghat adad vared kon.")


def show_percent(label, value):
    print(f"{label}: {value * 100:.2f}%")


def draw_bar_chart(title, labels, values):
    plt.figure(figsize=(9, 5))

    bars = plt.bar(labels, values)

    plt.title(title, fontsize=13)
    plt.ylabel("Ehtemal (Darsad)", fontsize=11)
    plt.xlabel("Noe Ehtemal", fontsize=11)

    plt.ylim(0, 105)
    plt.grid(axis="y", linestyle="--", alpha=0.4)

    for bar, value in zip(bars, values):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1,
            f"{value:.2f}%",
            ha="center",
            fontsize=10
        )

    plt.tight_layout()
    plt.show()


# Safhe jodagane namayesh formol Bayes
def draw_bayes_page(
    p, s, f, alarm, no_alarm,
    error_given_alarm,
    healthy_given_alarm,
    error_given_no_alarm,
    healthy_given_no_alarm
):
    fig, ax = plt.subplots(figsize=(13, 9))

    fig.suptitle(
        "Namayesh Grafiki Qanone Bayes",
        fontsize=17,
        fontweight="bold"
    )

    ax.axis("off")

    # Mohasebe meghdar haye voroodi
    not_p = 1 - p
    not_s = 1 - s
    not_f = 1 - f

    # Etelaat har bakhsh
    sections = [
        {
            "x": 0.03,
            "y": 0.53,
            "title": "1) Kharabi ba Vojood Alarm",
            "formula": (
                r"$P(Error|Alarm)="
                r"\frac{P(Alarm|Error)\times P(Error)}{P(Alarm)}$"
            ),
            "substitution": (
                fr"$=\frac{{{s:.4f}\times {p:.4f}}}"
                fr"{{{alarm:.4f}}}$"
            ),
            "result": (
                f"Natije: {error_given_alarm * 100:.2f}%"
                if alarm != 0 else "Natije: Mohasebe momken nist"
            ),
            "inputs": (
                f"Voroodi ha: P(Error)={p:.4f} | "
                f"P(Alarm|Error)={s:.4f} | P(Alarm)={alarm:.4f}"
            )
        },
        {
            "x": 0.53,
            "y": 0.53,
            "title": "2) Salem ba Vojood Alarm",
            "formula": (
                r"$P(Healthy|Alarm)="
                r"\frac{P(Alarm|Healthy)\times P(Healthy)}{P(Alarm)}$"
            ),
            "substitution": (
                fr"$=\frac{{{f:.4f}\times {not_p:.4f}}}"
                fr"{{{alarm:.4f}}}$"
            ),
            "result": (
                f"Natije: {healthy_given_alarm * 100:.2f}%"
                if alarm != 0 else "Natije: Mohasebe momken nist"
            ),
            "inputs": (
                f"Voroodi ha: P(Healthy)={not_p:.4f} | "
                f"P(Alarm|Healthy)={f:.4f} | P(Alarm)={alarm:.4f}"
            )
        },
        {
            "x": 0.03,
            "y": 0.08,
            "title": "3) Kharabi Bedoon Alarm",
            "formula": (
                r"$P(Error|NoAlarm)="
                r"\frac{P(NoAlarm|Error)\times P(Error)}{P(NoAlarm)}$"
            ),
            "substitution": (
                fr"$=\frac{{{not_s:.4f}\times {p:.4f}}}"
                fr"{{{no_alarm:.4f}}}$"
            ),
            "result": (
                f"Natije: {error_given_no_alarm * 100:.2f}%"
                if no_alarm != 0 else "Natije: Mohasebe momken nist"
            ),
            "inputs": (
                f"Voroodi ha: P(Error)={p:.4f} | "
                f"P(NoAlarm|Error)={not_s:.4f} | P(NoAlarm)={no_alarm:.4f}"
            )
        },
        {
            "x": 0.53,
            "y": 0.08,
            "title": "4) Salem Bedoon Alarm",
            "formula": (
                r"$P(Healthy|NoAlarm)="
                r"\frac{P(NoAlarm|Healthy)\times P(Healthy)}{P(NoAlarm)}$"
            ),
            "substitution": (
                fr"$=\frac{{{not_f:.4f}\times {not_p:.4f}}}"
                fr"{{{no_alarm:.4f}}}$"
            ),
            "result": (
                f"Natije: {healthy_given_no_alarm * 100:.2f}%"
                if no_alarm != 0 else "Natije: Mohasebe momken nist"
            ),
            "inputs": (
                f"Voroodi ha: P(Healthy)={not_p:.4f} | "
                f"P(NoAlarm|Healthy)={not_f:.4f} | P(NoAlarm)={no_alarm:.4f}"
            )
        }
    ]

    for item in sections:
        x = item["x"]
        y = item["y"]

        ax.text(
            x, y + 0.29,
            item["title"],
            transform=ax.transAxes,
            fontsize=12,
            fontweight="bold",
            bbox=dict(
                boxstyle="round,pad=0.5",
                facecolor="lightblue",
                edgecolor="black"
            )
        )

        ax.text(
            x, y + 0.20,
            item["formula"],
            transform=ax.transAxes,
            fontsize=11
        )

        ax.text(
            x, y + 0.12,
            item["substitution"],
            transform=ax.transAxes,
            fontsize=12
        )

        ax.text(
            x, y + 0.055,
            item["result"],
            transform=ax.transAxes,
            fontsize=12,
            fontweight="bold",
            color="darkgreen"
        )

        ax.text(
            x, y - 0.005,
            item["inputs"],
            transform=ax.transAxes,
            fontsize=8.5
        )

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    plt.show()


print("=" * 55)
print("Tahlil Ehtemal Kharabi Server")
print("=" * 55)

# Daryaft voroodi ha
p = get_percent("Ehtemal kharabi server (darsad): ")
s = get_percent("Hassasiyat system (darsad): ")
f = get_percent("Ehtemal alarm eshtebah (darsad): ")

# Ehtemalat avalie
not_p = 1 - p

# Ehtemalat moshtarak
error_alarm = p * s
error_no_alarm = p * (1 - s)
healthy_alarm = not_p * f
healthy_no_alarm = not_p * (1 - f)

# Ehtemalat kolli
alarm = error_alarm + healthy_alarm
no_alarm = error_no_alarm + healthy_no_alarm

# Ehtemalat sharti
error_given_alarm = error_alarm / alarm if alarm != 0 else 0
healthy_given_alarm = healthy_alarm / alarm if alarm != 0 else 0

error_given_no_alarm = (
    error_no_alarm / no_alarm if no_alarm != 0 else 0
)
healthy_given_no_alarm = (
    healthy_no_alarm / no_alarm if no_alarm != 0 else 0
)

# Namayesh natayej
print("\n" + "=" * 55)
print("Natayej Mohasebat")
print("=" * 55)

show_percent("Ehtemal avalie kharabi server", p)
show_percent("Ehtemal avalie salem boodan server", not_p)

print("\n--- Natayej Alarm ---")
show_percent("Ehtemal alarm", alarm)
show_percent("Ehtemal adam alarm", no_alarm)

print("\n--- Ba Vojood Alarm ---")
show_percent("Ehtemal kharabi server", error_given_alarm)
show_percent("Ehtemal salem boodan server", healthy_given_alarm)

print("\n--- Bedoon Alarm ---")
show_percent("Ehtemal kharabi server", error_given_no_alarm)
show_percent("Ehtemal salem boodan server", healthy_given_no_alarm)

# Formole Bayes dar terminal
print("\n" + "=" * 55)
print("Qanone Bayes - Namayesh Formol")
print("=" * 55)

print("\nP(Error|Alarm) = P(Alarm|Error) * P(Error) / P(Alarm)")
print("P(Healthy|Alarm) = P(Alarm|Healthy) * P(Healthy) / P(Alarm)")
print("P(Error|NoAlarm) = P(NoAlarm|Error) * P(Error) / P(NoAlarm)")
print("P(Healthy|NoAlarm) = P(NoAlarm|Healthy) * P(Healthy) / P(NoAlarm)")

# Derakht ehtemalat
print("\n" + "=" * 55)
print("Derakht Ehtemalat")
print("=" * 55)

show_percent("Kharabi va alarm", error_alarm)
show_percent("Kharabi va adam alarm", error_no_alarm)
show_percent("Salem va alarm", healthy_alarm)
show_percent("Salem va adam alarm", healthy_no_alarm)

total = error_alarm + error_no_alarm + healthy_alarm + healthy_no_alarm
show_percent("Majmoe ehtemalat", total)

# Safhe jodagane formol Bayes
draw_bayes_page(
    p, s, f, alarm, no_alarm,
    error_given_alarm,
    healthy_given_alarm,
    error_given_no_alarm,
    healthy_given_no_alarm
)

# Nemoodar 1
draw_bar_chart(
    "Moghayese Kharabi Avalie va Ba Alarm",
    ["Kharabi Avalie", "Kharabi Ba Alarm"],
    [p * 100, error_given_alarm * 100]
)

# Nemoodar 2
draw_bar_chart(
    "Ehtemal Alarm va Adam Alarm",
    ["Alarm", "Bedoon Alarm"],
    [alarm * 100, no_alarm * 100]
)

# Nemoodar 3 - Derakht Ehtemalat
fig, ax = plt.subplots(figsize=(12, 7))

ax.set_title("Derakht Ehtemalat Server", fontsize=14)
ax.axis("off")

positions = {
    "start": (0.08, 0.50),
    "error": (0.38, 0.78),
    "healthy": (0.38, 0.22),
    "error_alarm": (0.78, 0.91),
    "error_no_alarm": (0.78, 0.65),
    "healthy_alarm": (0.78, 0.35),
    "healthy_no_alarm": (0.78, 0.09)
}

nodes = {
    "start": "Server",
    "error": f"Kharabi\n{p*100:.2f}%",
    "healthy": f"Salem\n{not_p*100:.2f}%",
    "error_alarm": f"Alarm\n{error_alarm*100:.2f}%",
    "error_no_alarm": f"Bedoon Alarm\n{error_no_alarm*100:.2f}%",
    "healthy_alarm": f"Alarm\n{healthy_alarm*100:.2f}%",
    "healthy_no_alarm": f"Bedoon Alarm\n{healthy_no_alarm*100:.2f}%"
}

for key, (x, y) in positions.items():
    ax.text(
        x, y, nodes[key],
        ha="center",
        va="center",
        fontsize=10,
        bbox=dict(
            boxstyle="round,pad=0.5",
            facecolor="lightblue",
            edgecolor="black"
        )
    )

connections = [
    ("start", "error"),
    ("start", "healthy"),
    ("error", "error_alarm"),
    ("error", "error_no_alarm"),
    ("healthy", "healthy_alarm"),
    ("healthy", "healthy_no_alarm")
]

for first, second in connections:
    x1, y1 = positions[first]
    x2, y2 = positions[second]

    ax.annotate(
        "",
        xy=(x2 - 0.08, y2),
        xytext=(x1 + 0.08, y1),
        arrowprops=dict(
            arrowstyle="->",
            linewidth=1.5
        )
    )

plt.tight_layout()
plt.show()python -m pip install pyinstaller

# Nemoodar 4
draw_bar_chart(
    "Moghayese Ehtemal Kharabi va Salem",
    [
        "Kharabi Avalie",
        "Salem Avalie",
        "Kharabi Ba Alarm",
        "Salem Ba Alarm"
    ],
    [
        p * 100,
        not_p * 100,
        error_given_alarm * 100,
        healthy_given_alarm * 100
    ]
)

print("\nTamam! Hameye mohasebat va nemoodarha anjam shod.")
