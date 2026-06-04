# 🎓 Previsão de Aprovação de Alunos

Projeto de Machine Learning utilizando **Aprendizado Supervisionado** para prever se um aluno será aprovado ou reprovado com base em suas notas e frequência.

## 📌 Sobre o Projeto

O sistema utiliza um modelo de Machine Learning treinado com dados de alunos para prever o resultado final (Aprovado ou Reprovado).

O usuário informa:

* Nota 1
* Nota 2
* Frequência (%)

E o sistema retorna uma previsão baseada nos padrões aprendidos pelo modelo.

---

## 🧠 Tipo de Machine Learning

**Aprendizado Supervisionado (Supervised Learning)**

O modelo foi treinado com exemplos já classificados:

| Nota 1 | Nota 2 | Frequência | Resultado |
| ------ | ------ | ---------- | --------- |
| 8      | 9      | 95         | Aprovado  |
| 3      | 2      | 50         | Reprovado |
| 7      | 8      | 90         | Aprovado  |

A partir desses exemplos, o algoritmo aprende padrões para prever novos casos.

---

## 🚀 Tecnologias Utilizadas

* Python
* Flask
* Pandas
* Scikit-Learn
* HTML5
* CSS3

---

## 📂 Estrutura do Projeto

```text
projeto_ml/
│
├── app.py
├── train.py
├── alunos.csv
├── modelo.pkl
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

---

## ⚙️ Instalação

Clone o repositório:

```bash
git clone https://github.com/ViniKibaa/previsao-aprovacao-ml.git
cd previsao-aprovacao-ml
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

---

## 🏋️ Treinando o Modelo

Antes de executar o sistema, gere o modelo treinado:

```bash
python train.py
```

Se tudo ocorrer corretamente será exibida a mensagem:

```text
Modelo treinado com sucesso!
```

---

## ▶️ Executando o Projeto

Inicie o servidor Flask:

```bash
python app.py
```

O terminal exibirá algo semelhante a:

```text
Running on http://127.0.0.1:5000
```

Abra o navegador e acesse:

```text
http://127.0.0.1:5000
```

---

## 📊 Funcionamento

1. O usuário informa as notas e frequência.
2. O modelo de Machine Learning processa os dados.
3. O sistema prevê:

   * ✅ Aprovado
   * ❌ Reprovado

---

## 👨‍💻 Autor

Desenvolvido por ViniKiba e Amigos como projeto de Aprendizado Supervisionado utilizando Python e Machine Learning.
