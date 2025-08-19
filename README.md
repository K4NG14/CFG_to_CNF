# 🧠 Conversió de Gramàtiques Lliures de Context (CFG) a Forma Normal de Chomsky (CNF)

Aquest projecte implementa un algorisme pas a pas per convertir **Gramàtiques Lliures de Context (CFG)** a la seva **Forma Normal de Chomsky (CNF)**.

---

## 📂 Estructura del projecte

| Fitxer                 | Descripció                                                                                                                 |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `CFG_a_CNF.py`         | 🐍 Script que implementa totes les etapes de conversió a CNF. Inclou exemples de gramàtiques de prova.                     |
| `CFG a CNF.ipynb`      | 📓 Notebook de Jupyter amb una explicació interactiva i pas a pas del procés de conversió. Ideal per entendre l’algorisme. |
| `CFG a CNF apunts.pdf` | 📄 Apunts que expliquen teòricament la conversió de CFG a CNF.                                                             |

---

## ⚙️ Funcionament

L’algorisme segueix aquests passos:

1. ➕ Afegir símbol inicial (`S_0`) si l’original apareix al costat dret d’alguna producció.
2. ❌ Eliminar produccions nul·les (`ε`) excepte si provenen del símbol inicial.
3. 🔁 Eliminar produccions unitàries (`A → B`).
4. 🔤 Generar produccions unitàries per a les produccions híbrides (ex: `A → B a ` es converteix en `A → B T_A` , `T_A → a`).
5. ✂️ Reduir produccions llargues a binàries (ex: `A → B C D` es converteix en `A → X D`, `X → B C`).

---

## ▶️ Execució

📌 Des de l’script Python:

```bash
python CFG_a_CNF.py
```

📌 Des del notebook:  
Obre el fitxer `CFG a CNF.ipynb` a **Jupyter Notebook** o **JupyterLab**.

---

## 📖 Exemple de sortida

```python
cfg = {
    'S': [['A', 'S', 'B']],
    'A': [['a', 'A', 'S'], ['a'], ['_']],
    'B': [['S', 'b', 'S'], ['A'], ['b', 'b']]
}

cnf = CFG_a_CNF(cfg)
pp.pprint(cnf)
```

**Sortida esperada:**

```python
{   'A': [['T_A', 'S'], ['a']],
    'B': [['a'], ['T_A', 'S'], ['T_B', 'T_B'], ['X_ST_B', 'S']],
    'S': [['X_AS', 'B'], ['S', 'B'], ['A', 'S']],
    'S_0': [['X_AS', 'B'], ['S', 'B'], ['A', 'S']],
    'T_A': [['a']],
    'T_B': [['b']],
    'X_AS': [['A', 'S']],
    'X_ST_B': [['S', 'T_B']]}
```

## 🧠 Verificació de CNF

S’inclou la funció `comprobar_CNF()` que comprova si una gramàtica compleix amb les regles de la Forma Normal de Chomsky:

- ✅ Produccions de tipus `A → BC`
- ✅ Produccions de tipus `A → a`
- ✅ Només el símbol inicial pot derivar en `ε`

---

## 🛠️ Requisits

- Python **3.8+**
- Llibreries:
  - `pprint` (inclosa a la llibreria estàndard)

No cal cap instal·lació addicional.

---

## 🎯 Objectiu acadèmic

Aquest projecte té com a objectius:

- 👨‍💻 Implementar l’algorisme de conversió a CNF des de zero.
- 🔍 Entendre les transformacions necessàries per normalitzar gramàtiques.
- 📊 Validar les gramàtiques resultants mitjançant verificació automàtica.
