# TennysonM/coilstellaration-coilnewton

## Resumen

CoilNewton es un artefacto ONNX publicado por el usuario TennysonM en Hugging Face, orientado al diseno de bobinas (coilsets) para reactores de fusion tipo stellarator dentro del benchmark CoilStellaration. No es un modelo de lenguaje ni un modelo generativo de proposito general: es un optimizador embebido en el grafo, que combina una red neuronal transformer de 5,0 M de parametros (una pasada, un token por bobina) con un solucionador de Gauss-Newton con region de confianza implementado mediante operadores ONNX `Loop` e `If`.

La red propone un coilset inicial y el propio grafo verifica cuatro requisitos fisicos (error de campo magnetico, curvatura, distancia bobina-plasma y distancia bobina-bobina); solo cuando alguno no se cumple se ejecutan pasos de mejora y, en aproximadamente el 0,3 % de los casos, reinicios con mallas mas finas y resolucion de sistemas lineales en doble precision. Un unico fichero ONNX de 6,03 MiB sirve tanto para la pista `fixed_shape` como para `variable_shape`.

Su relevancia actual es de nicho pero muy especifica: demuestra que es posible integrar un bucle de optimizacion numerica completo dentro de un grafo ONNX portable, lo que permite evaluar y desplegar un solucionador fisico sin dependencias de Python ni librerias externas, con tiempos del orden de 17-21 ms por fila segun los resultados reportados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de una pasada (un token por bobina) + solucionador Gauss-Newton con region de confianza embebido en el grafo ONNX (`Loop`/`If`) |
| Parametros totales | 5,0 M en la red; 5.038.794 valores almacenados en total (incluye 14.000 constantes del solucionador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es una frontera de plasma, objetivos y numero de bobinas) |
| Tipos de cuantizacion | Pesos de la red redondeados a int8; constantes del solucionador almacenadas como valores fijos |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | ONNX (fichero unico de 6,03 MiB, SHA-256 `a402901093199556bd2614deb2f2171789bbe60fb9791e7caeda3279741d4c19`) |

## Arquitectura y entrenamiento

La red es un transformer de 5,0 M de parametros que mapea la frontera del plasma, el vector de requisitos, el numero de periodos de campo y el numero de bobinas a un conjunto de bobinas, con un token por bobina. Sus pesos provienen de CoilTok-S y estan redondeados a int8. El solucionador no tiene parte entrenada: consta de 14.000 constantes almacenadas (nodos, numeros de modo, pesos) y tablas mayores que se calculan al cargar el fichero. No hay biblioteca de coilsets precalculados.

El entrenamiento de la red se realizo unicamente con fronteras y vectores de requisitos del split `train` del dataset `proxima-fusion/coilstellaration`, con la perdida calculada sobre las bobinas predichas. Se reservaron 702 fronteras de `train` para desarrollo, donde se ajustaron los parametros del solucionador y el orden de los reinicios. El autor declara que no se uso ninguna frontera, coilset, requisito ni puntuacion del split `eval` para entrenamiento, ajuste o seleccion; del split `eval` solo se leyeron identificadores y formas publicas para excluir duplicados cercanos del conjunto de entrenamiento.

El bucle de optimizacion consta de cuatro fases: (1) arranque con la red; (2) comprobacion de los cuatro requisitos (error de campo en 81 x 161 nodos, curvatura en 401 puntos por bobina, distancias bobina-plasma y bobina-bobina por iteracion de Newton sobre los acercamientos mas cercanos, considerando todos los pares de muestras); (3) mejora mediante derivadas de los nodos de campo peores y de los puntos mas curvados o cercanos respecto a desplazamientos normales (13 modos de Fourier por bobina) y a las corrientes, con un pequeno programa convexo para el paso; (4) reinicio en caso de estancamiento, con mallas mas finas, mas incognitas y resolucion en doble precision, incluyendo contornos de corriente superficial regularizada al estilo NESCOIL/REGCOIL calculados dentro del grafo. La version 2 anade la comparacion de todos los pares de muestras para detectar cruces de bobinas largas y la doble precision en los reinicios.

## Capacidades

- Generacion de coilsets iniciales para stellarators a partir de una frontera de plasma y un vector de requisitos.
- Verificacion interna de cuatro requisitos fisicos: error de campo magnetico, curvatura de la bobina, distancia bobina-plasma y distancia bobina-bobina.
- Refinamiento automatico mediante pasos de Gauss-Newton con region de confianza cuando algun requisito no se cumple.
- Reinicio adaptativo con mallas mas finas, mayor numero de incognitas y resolucion en doble precision para casos dificiles.
- Calculo interno de contornos de corriente superficial regularizada (idea de NESCOIL y REGCOIL) como arranque alternativo.
- Ejecucion portable en un unico grafo ONNX, sin dependencias de Python para la inferencia.
- Soporte de las pistas `fixed_shape` y `variable_shape` con el mismo fichero.
- No dispone de tool calling, capacidades de agente, multilingues, vision ni audio.

## Casos de uso

- Diseno exploratorio de bobinas para stellarators: dado un contorno de plasma y unos requisitos de campo, el grafo devuelve un coilset factible en una sola llamada, lo que permite barrer familias de geometrias y periodos de campo en minutos.
- Integracion en pipelines de evaluacion de benchmarks de fusion: al ser un ONNX autocontenido, puede cargarse en un runner en C++, Rust o Java sin entorno Python, reduciendo la superficie de dependencias en la evaluacion.
- Filtrado previo en estudios de optimizacion global: usar la red como generador de arranques factibles (alrededor del 62 % de las filas no necesitan ningun paso) antes de lanzar optimizadores mas costosos basados en elementos finitos.
- Prototipado de herramientas de diseno asistido: un editor grafico podria invocar el ONNX en local para comprobar en tiempo real si una modificacion del contorno mantiene la factibilidad de las bobinas.
- Docencia e investigacion reproducible: el fichero fija pesos y constantes con un SHA-256 verificable, lo que facilita reproducir el comportamiento del solucionador en articulos y cuadernos sin depender de versiones de librerias.
- Validacion de tolerancias numericas: el autor documenta que la comprobacion interna es como maximo 0,34e-3 mas optimista que el evaluador exacto en error de campo, lo que lo hace util como caso de estudio de verificacion de solucionadores embebidos.

## Benchmarks y rendimiento

Resultados locales reportados por el autor sobre fronteras de `train` (no oficiales):

| Test | Filas | Resultado |
|---|---|---|
| Evaluador exacto: 702 fronteras reservadas del entrenamiento (parte de desarrollo) | 8.032 | 8.032 estrictamente factibles, puntuacion exactamente 1,0 |
| Evaluador exacto: 703 fronteras reservadas adicionales (ya no es un test intacto) | 8.064 | 8.064 estrictamente factibles, puntuacion exactamente 1,0 |
| Evaluador exacto: 1.360 fronteras sin ajuste del solucionador | 15.391 | 15.391 estrictamente factibles, puntuacion exactamente 1,0 |
| Evaluador exacto: todas las filas que requieren reinicio, en cuatro variantes de redondeo | 534 x 4 | 2.136 de 2.136 estrictamente factibles, puntuacion exactamente 1,0 |
| Comprobacion propia del solucionador mas distancia y curvatura exactas | 155.785 | todas resueltas, ninguna aceptada por error |
| Codigo de evaluacion del leaderboard: filas aleatorias reservadas | 540 | 540 de 540 factibles |
| Codigo del leaderboard: filas con reinicio, con 1, 2, 4 y 8 hilos | 60 | 118 coilsets distintos, todos estrictamente factibles |

Resultados de la version 1 en el leaderboard: puntuacion 1,0 en la pista fija (2.771 de 2.771 filas, 17,2 ms) y 0,99975 en la pista variable (8.056 de 8.058, 21,3 ms). En fronteras reservadas, el 62 % de las filas no necesita ningun paso, la media es de 0,8-0,9 pasos y una fila de cada 300 requiere reinicio.

## Requisitos de hardware

- VRAM estimada: muy baja; el fichero ONNX ocupa 6,03 MiB y la red tiene 5,0 M de parametros en int8, por lo que la inferencia cabe holgadamente en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con soporte ONNX Runtime es suficiente (desde una RTX 3050 en adelante). El cuello de botella es el bucle de comprobacion y refinamiento, no la memoria.
- Cabe en GPU consumer: si, en practicamente todas; tambien es viable en CPU, con tiempos del orden de decenas de milisegundos por fila segun el autor.
- Opciones de despliegue: ONNX Runtime (CPU o GPU, con ejecucion multi-hilo; el autor probo 1, 2, 4 y 8 hilos), y cualquier runtime compatible con ONNX que soporte los operadores `Loop` e `If`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: 17,2 ms por fila en la pista fija y 21,3 ms en la variable (version 1, medido en el leaderboard). El autor no publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CoilNewton (este) | Red transformer + solucionador Gauss-Newton en ONNX | 5,0 M (red) + 14.000 constantes | No aplica | 1,0 en pista fija y 0,99975 en variable (v1, leaderboard) | MIT | Hugging Face, ONNX unico |
| CoilTok-S | Red transformer de prediccion de bobinas | 5,0 M | No aplica | No disponible en la informacion | No disponible | Hugging Face (referenciado) |
| Entradas previas del leaderboard con Gauss-Newton o Levenberg-Marquardt (a-hernandez, NannaQin123, Carbon787, noemacee, phanerozoic) | Solucionadores numericos | No disponible | No aplica | No disponible en la informacion | No disponible | Leaderboard publico de CoilStellaration |

El autor indica que CoilNewton es una implementacion independiente, sin codigo, pesos ni salidas de esas entradas previas. No se dispone de mas datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- "Factible" significa unicamente que se cumplen los cuatro requisitos del benchmark; no se limita la longitud de la bobina, la torsion ni las fuerzas, y el solucionador aprovecha esa libertad, por lo que algunas bobinas resultan largas.
- La comprobacion parte de 48 muestras por bobina; para bobinas extremadamente largas esa discretizacion es gruesa. El autor menciona un caso entre 33.000 respuestas evaluadas exactamente con esta limitacion.
- La comprobacion interna puede ser hasta 0,34e-3 mas optimista que el evaluador exacto en error de campo; la tolerancia es 1e-3 y los primeros intentos apuntan a un margen positivo.
- Alrededor del 0,3 % de las filas requiere reinicio; sin doble precision en los reinicios, unas pocas filas de cada 100.000 quedaban sin resolver en la version 1.
- Los resultados publicados son locales sobre `train` y no oficiales; parte del conjunto de prueba de desarrollo ya no es intacto porque se corrigieron fallos detectados en el.
- El autor declara conocer resultados publicos del leaderboard de otras entradas durante el desarrollo, lo que introduce un sesgo potencial en el ajuste del orden de reinicios.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, razonamiento general ni multilingues; no debe evaluarse con benchmarks de LLM.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin garantias.

## Enlaces

- Hugging Face: https://huggingface.co/TennysonM/coilstellaration-coilnewton
- CoilTok-S (red base): https://huggingface.co/TennysonM/coilstellaration-coiltok-s
- Dataset utilizado: proxima-fusion/coilstellaration (referenciado en la model card)
- No se han proporcionado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
