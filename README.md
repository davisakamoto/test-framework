# Implementando um Framework de Teste

Iremos desenvolver e testar um framework de teste no estilo [xUnit](https://en.wikipedia.org/wiki/XUnit).
Criar um framework de teste é interessante por algumas razões:

- Aprender detalhes sobre o seu design e funcionamento, por exemplo, como testes e fixtures são executados.
- Conhecer na prática (e implementar) conceitos chave, tais como *test case*, *test suite* e *test runner*.
- Exercitar de forma aplicada boas práticas de desenvolvimento e teste de software.

Note que um framework de teste é um software como outro qualquer, portanto, também deve ser testado.
Porém, existe um desafio: devemos testar o código desenvolvido com o próprio framework.

Este framework de teste é adaptado do livro *Test Driven Development: By Example* de Kent Beck.
O framework de teste será desenvolvido na linguagem Python e pode ser visto como uma prova de conceito ([MVP](https://en.wikipedia.org/wiki/Minimum_viable_product)) do framework padrão de Python [unittest](https://docs.python.org/3/library/unittest.html).