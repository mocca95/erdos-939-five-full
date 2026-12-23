# Erdős 939 — estado de la investigación

23 de diciembre de 2026. Expediente separado de los proyectos 734, 711 y 940.

## Enunciado y estado

El [enunciado de Bloom](https://www.erdosproblems.com/939) y [el foro](https://www.erdosproblems.com/forum/thread/939) preguntan, para cada entero r ≥ 4, si r−2 enteros positivos con mcd conjunto 1 y todos r-potentes pueden tener suma r-potente, y si hay a lo sumo un número finito de tales soluciones. Un entero es r-potente cuando todo primo que lo divide lo hace con exponente ≥ r. También se pregunta si para r = 3 hay infinitas ternas primitivas de esa clase con a+b=c. La [formalización](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/939.lean) exige además sumandos distintos.

El [catálogo de teorth](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) y [Problem a Day](https://erdosproblemaday.com/problem/939) marcan abierto. El [informe de julio](https://erdosproblemaday.com/report/939) precede a los resultados siguientes.

- r = 3. Infinitud por [Nitaj](https://doi.org/10.1112/blms/27.4.317) y [Cohn](https://doi.org/10.1090/S0025-5718-98-00881-3).
- r = 4. [OpenAI, corolario 7.3](https://github.com/openai/math/tree/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026) anuncia la exclusión. [Seguimiento en Lean](https://github.com/google-deepmind/formal-conjectures/issues/10876). No se ha reproducido la formalización aquí.
- r ≥ 6. El desarrollo de (X+Y)^r−(X−Y)^r del foro de Price da infinitas soluciones. Ver también [An y las demás noticias de diciembre](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0939).
- r = 5. Cambie y Kitamura dan ejemplos. [Manji-Jung](https://github.com/joaquimmj/erdos-939/tree/main/paper) informa de solo dos hasta 10^22. Queda la finitud de a+b+c=d con mcd(a,b,c)=1. Los ejemplos no tienen coprimalidad por pares. No se halló una resolución del caso.

## Intentos y próximo paso

Para r=5 la expansión de Price tiene cuatro sumandos en vez de tres. La búsqueda de identidades está muy avanzada en [Manji-Jung](https://github.com/joaquimmj/erdos-939/blob/main/paper/sections/geometry.tex). Los controles finitos, las obstrucciones en grado bajo y los resultados con mcd por pares no resuelven la pregunta.

Línea aritmética. Contrastar el teorema A de [OpenAI, Vojta](https://github.com/openai/math/tree/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026), de diciembre y sin arbitraje, con la [excepción de cuatro términos](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/MinimalFourTermException.lean) y la deducción de no densidad de [Abramovich y Várilly-Alvarado](https://doi.org/10.5802/jtnb.1037). Estos antecedentes no bastan para decidir qué curvas contienen infinitas soluciones.

Siguiente paso. Probar una recíproca aritmética para los perfiles de contacto admisibles, incluyendo raíces conjugadas, contactos simultáneos, torsión y primos malos. Buscar un umbral efectivo y cuantificar el crecimiento en los casos parabólicos. En paralelo examinar si alguna identidad de género bajo permite generar una familia.

## Resultado obtenido

El [trabajo principal](output/pdf/families.pdf) demuestra, bajo el teorema A del preprint de Vojta, que las soluciones salvo un conjunto finito computable están en familias sobre la recta proyectiva o sobre una curva elíptica de rango positivo. El umbral es computable en el sentido de ese preprint. No se ha calculado. El recuento de ternas ordenadas con d ≤ B satisface N(B) ≪_ε B^(2/15+ε) bajo la misma hipótesis. Si es infinito, o bien es subpolinómico y al menos del orden de √log B, o bien tiene una cota inferior por una potencia positiva de B.

La reducción inicial de Vojta a no densidad ya es conocida. [Manji-Jung](https://github.com/joaquimmj/erdos-939/blob/main/paper/sections/geometry.tex) había identificado los perfiles de contacto pertinentes. Aquí se propone además un paso de vuelta desde una solución fuera de las excepciones. En el caso esférico se desciende una cubierta con punto distinguido. En los casos (2,2,2,2) y (3,3,3) se adapta la ecuación de la cubierta cíclica al punto mediante un giro y se descartan los puntos de orden finito mediante reducción en dos primos. Para contar los levantamientos en cuerpos de discriminante pequeño se divide por un entero n fijo y se agrupan las diferencias de Galois antes de dejar crecer n. Véanse las secciones 3 y 4 del trabajo.

## Pruebas independientes del resultado de diciembre

- [Argumento elíptico](output/pdf/elliptic.pdf). Para morfismos con todos los órdenes de contacto positivos al menos cinco y un punto real positivo, se excluyen los grados hasta diez sobre curvas elípticas de rango positivo. El caso de grado diez usa pendientes en una curva de Tate, invariancia de divisores y una resultante para la traza simétrica. En grado ocho hay catorce cálculos de menores. La curva [11.a3](https://www.lmfdb.org/EllipticCurve/Q/11/a/3) es la excepción de rango cero que se utiliza en la forma normal de Tate. La cota análoga para una fuente racional es grado ≥ 15, por Wronskiano y el argumento de las cónicas del trabajo principal.
- [Perfiles euclídeos](output/pdf/profiles.pdf). Hasta grado ocho, para (3,3,3) y (2,2,2,2) solo queda un modelo racional, (X²+XY−Y²)³+(X²−XY−Y²)³+2Y⁶−2X⁶=0. La razón doble irracional citada en el trabajo previo no excluye una forma racional con raíces conjugadas. Sin embargo, para X e Y coprimos ambos cuadráticos son impares y uno de los dos términos pares tiene valoración dos-ádica uno. Es una obstrucción en todos los parámetros.
- Las fórmulas de osculación se contrastaron con [Toft y Moe](https://arxiv.org/abs/2412.16993) y se recalcularon por series exactas. Para la clasificación de las cubiertas esféricas se usó [Pakovich](https://arxiv.org/abs/1904.10952). No se encontró una publicación previa con la combinación de resultados propuesta. Esta búsqueda no garantiza prioridad.

## Experimentos, objeciones y controles

Se ensayó la agrupación de Price mediante (X+Y)⁵+(Y−X)⁵+8Y⁵ = 10Y(X²+Y²)². Obligar a Y a ser 5-potente y al otro factor a aportar exponentes suficientes conduce a un perfil hiperbólico (5,3,3), insuficiente para construir una familia. Una búsqueda únicamente numérica no decide si existe otra parametrización.

Los programas, dependencias y salidas exactas están enumerados en [README.md](README.md). En particular, el recuento de contactos es una sobreestimación por condiciones necesarias. Las 779 combinaciones de grados 2 a 10 no son soluciones enteras. Las dos identidades de Cambie y Kitamura se recalcularon por factorización. La eliminación de la traza de grado diez deja una resultante de grado 222 y un posible parámetro 3. En él se necesita una raíz de un polinomio irreducible de grado tres, imposible en el cuerpo de definición de la media traslación escogida.

Agentes distintos de quienes elaboraron cada prueba efectuaron la revisión adversarial en Codex con GPT-6. El revisor del trabajo principal repitió la enumeración por una recursión independiente y cotejó el enunciado de (V). Señaló que juntar órdenes 1 y 5 no aumenta el coste del Wronskiano. Se corrigió el paso porque en ese caso el cero simple ya coincide con el doble. También se aclaró la factorización del cuártico en dos cuadráticas. El revisor del manuscrito de perfiles distinguió las cuatro marcas de la cuaterna mixta de razón doble irracional y verificó los cálculos de momentos y resultantes. La revisión del trabajo elíptico reprodujo los menores y la resultante por otra implementación y comprobó los dos argumentos locales. No quedan objeciones de estas revisiones pendientes. No se ha auditado la prueba externa de (V) ni hay aún dictamen matemático externo.

## Bloqueo y siguiente paso

La cuestión original de finitud para r = 5 sigue abierta. El resultado efectivo da una lista computable de componentes, sin una cota de grados que se pueda explorar aquí. La existencia de una familia exige además una especialización racional que pase todos los controles locales. No se ha hallado tal especialización ni se han excluido todas las curvas de grado mayor. Este es el límite real de la reducción.

El siguiente paso concreto es atacar en grado once las secciones de una curva elíptica con divisores 5P+6Q y 11R. Fijada la clase del haz, la suma 5P+6Q en la ley de grupo es constante. Parametrizar los pares por P=P₀+6T, Q=Q₀−5T y buscar las dependencias de cuatro secciones mediante menores, incluyendo las coincidencias de puntos. En género cero, el patrón (5,5,5) en las cuatro secciones de grado quince sobrevive al recuento necesario. Requiere una exclusión de otro tipo.

## Publicación y envío

El 23 de diciembre de 2026 se publicó la [versión de los tres manuscritos y los programas sometida a revisión](https://github.com/mocca95/erdos-939-five-full/tree/cab90756a9e764297715d1f08f325c7b104ab4f8). Se comprobó que los tres PDF descargados sin autenticación coinciden byte por byte con los originales. Se ejecutaron los programas y se compararon sus salidas. Las pruebas ocupan 23 páginas en total.

[Erdős Problem a Day](https://erdosproblemaday.com/submit) confirmó la recepción del envío sobre el 939 en la categoría de resultado parcial, firmado por Tony Montero Canete. Se incluyeron el enlace a la versión exacta, los tres PDF, el alcance condicional de la cota global y la declaración de uso de IA. El dictamen está pendiente y se ha solicitado solo por correo. La publicación de los trabajos y del código se realizó en GitHub. No duplicar el envío.
