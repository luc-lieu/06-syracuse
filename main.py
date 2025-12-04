"""
    Exercice 06-syracuse
"""

#### Fonctions secondaires


# imports
from plotly.graph_objects import Scatter, Figure

### NE PAS MODIFIER ###
def syr_plot(lsyr):
    """Représente la suite de syracuse donnée.
    
    Args:
        lsyr (list): liste de syracuse a représenter
    """

    title = "Syracuse" + " (n = " + str(lsyr[0]) + " )"
    fig = Figure({  'layout':   { 'title': {'text': title},
                                'xaxis': {'title': {'text':"x"}},
                                'yaxis': {'title': {'text':"y"}},
                                }
                }
    )

    x = [ i for i in range(len(lsyr)) ]
    t = Scatter(x=x, y=lsyr, mode="lines+markers", marker_color = "blue")
    fig.add_trace(t)
    fig.show()
    # fig.write_html('fig.html', include_plotlyjs='cdn')
    return None
#######################

def syracuse_l(n):
    """Retourne la suite de Syracuse de source n.

    Args:
        n (int): la source de la suite

    Returns:
        list: la suite de Syracuse de source n
    """

    # Calcul des termes
    l = [ ]
    l.append(n)

    while l[-1] != 1:
        if l[-1]%2 == 0:
            l.append(l[-1]/2)
        else:
            l.append(3*l[-1] + 1)

    return l

def temps_de_vol(l):
    """Retourne le temps de vol d'une suite de Syracuse.

    Args:
        l (list): la suite de Syracuse

    Returns:
        int: le temps de vol
    """

    n = 0
    for i in range(0, len(l) + 1):
        if l[i] == 1:
            n = i
            break
    return n

def temps_de_vol_en_altitude(l):
    """Retourne le temps de vol en altitude d'une suite de Syracuse.

    Args:
        l (list): la suite de Syracuse

    Returns:
        int: le temps de vol en altitude
    """

    n = 0
    for i, term in enumerate(l[1:]):
        if term <= l[0]:
            n = i
            break
    return n


def altitude_maximale(l):
    """Retourne l'altitude maximale d'une suite de Syracuse.

    Args:
        l (list): la suite de Syracuse

    Returns:
        int: l'altitude maximale
    """

    n = 0
    for terme in l:
        n = max(n, terme)
    return n


#### Fonction principale


def main():
    """
        Fonction principale
    """
    # Appels à la fonction secondaire ici
    lsyr = syracuse_l(3)
    syr_plot(lsyr)
    print(temps_de_vol(lsyr))
    print(temps_de_vol_en_altitude(lsyr))
    print(altitude_maximale(lsyr))


if __name__ == "__main__":
    main()
