# TennysonM/coilstellaration-coilnewton-swift

## Resumen

CoilNewton-Swift es un modelo ONNX especializado en el diseno de bobinas para reactores de fusion stellarator, desarrollado por TennysonM y publicado bajo licencia MIT. Formalmente no es una red neuronal en sentido clasico: es un "optimizador dentro del grafo" (in-graph optimizer) desplegado, sin bucles ni operadores Loop/Scan, que combina una pequena red neuronal con clasificadores auxiliares y pasos de minimos cuadrados ejecutados dentro del propio grafo ONNX.

El modelo parte de una red con arquitectura CoilLean-L (una capa de entrada para la frontera del plasma, los requisitos y la forma, seguida de cuatro bloques residuales por bobina) con pesos promediados de CoilLean-L y CoilNewton-Lite, cuantizados en 8 bits en sus ocho matrices grandes. La red propone un conjunto de bobinas, clasificadores pequenos deciden que propuestas requieren verificacion adicional y, solo en esos casos, el grafo aplica pasos de minimos cuadrados (hasta cuatro pasos baratos y hasta seis pasos exactos) para corregir las bobinas.

Es relevante porque supone una mejora de velocidad respecto a su predecesor CoilNewton-Lite: segun el autor, alcanza una precision equivalente en aproximadamente dos tercios del tiempo en la maquina del leaderboard, con un unico fichero ONNX de 7,17 MiB que sirve tanto para las modalidades fixed_shape como variable_shape. Sus cifras declaradas son 4.703.383 valores almacenados segun el conteo del leaderboard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX unrolled: red neuronal tipo CoilLean-L (capa de entrada + 4 bloques residuales por bobina) + clasificadores auxiliares + optimizador de minimos cuadrados en grafo |
| Parametros totales | 4.703.383 valores almacenados (segun el conteo del leaderboard) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; entrada estructurada: frontera del plasma, requisitos y forma) |
| Tipos de cuantizacion | Matrices grandes almacenadas en 8 bits con bloques de 128 valores; tablas del solver en su forma mas compacta, expandidas al cargar el fichero |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (fichero unico de 7,17 MiB) |

Datos adicionales: SHA-256 `01b5fffa7a91bd9524bbc5521fb32adc1e870d008f32b08202414697bf013c9c`; nodos ejecutados por diseno: aproximadamente 80 sin verificacion, aproximadamente 230 con una verificacion, aproximadamente 500 con un paso.

## Arquitectura y entrenamiento

El modelo es un optimizador desplegado dentro de un grafo ONNX sin bucles ni operadores Scan: ejecuta como maximo cuatro pasos baratos y como maximo seis pasos exactos, y despues devuelve el resultado que tenga. La primera etapa es una red en la forma de CoilLean-L: una capa de entrada que recibe la frontera, los requisitos y la forma, y cuatro bloques residuales por bobina. Los pesos de esta red son el promedio de las redes de CoilLean-L y CoilNewton-Lite; las ocho matrices grandes se guardan en 8 bits (bloques de 128 valores) y solo su ultima capa se reajusto despues, sobre 33.000 entradas generadas a partir de fronteras de train, linealizando los cuatro limites alrededor de las bobinas de la propia red cuantizada. Por si sola, esta red cumple los cuatro requisitos en el 73 % de las filas de desarrollo reservadas.

A continuacion, un clasificador pequeno (256 unidades ocultas) lee el ultimo estado oculto de la primera red junto con los cuatro requisitos y estima si las bobinas ya son factibles; se entreno con 500.018 entradas generadas con etiquetas exactas y tiene un limite por forma de bobina. El 51 % de los disenos mas seguros salen del grafo sin verificacion adicional. Los demas pasan por una etapa de "look" (error de campo sumado sobre los objetivos de cada bobina, distancias entre bobinas vecinas y al plasma, curvatura), con precision aproximada del 1 %, y una re-verificacion con formulas exactas cuando un limite esta cerca (3,5 % para distancia entre bobinas, 2 % para distancia al plasma, 10 % para el campo). Despues se aplican hasta cuatro pasos baratos de minimos cuadrados en 21 modos de Fourier por coordenada, resueltos con cinco sistemas lineales pequenos en variables duales; tras los dos primeros pasos, otro clasificador pequeno (10 entradas, entrenado con 184.389 filas generadas y filas de fronteras de train) puede liberar el diseno sin nueva verificacion. La etapa exacta (2-3 % de los disenos restantes) reutiliza la verificacion y el paso de CoilNewton-Lite hasta seis veces. Si algun paso produce numeros inutilizables, se devuelven las bobinas de la propia red.

Datos de entrenamiento: unicamente el split `train` del dataset `proxima-fusion/coilstellaration` (12.314 fronteras de train, mas entradas generadas por interpolacion entre vecinos y requisitos muestreados de nuevo). El solver no tiene partes entrenables. El reparto de salidas declarado es: 51,3 % solo red, 21,1 % una verificacion, 16,8 % un paso, 5,8 % dos pasos, 2,2 % tres pasos y 2,7 % etapa exacta, con 29 disenos no factibles en total.

## Capacidades

- Diseno de conjuntos de bobinas para reactores de fusion tipo stellarator a partir de la frontera del plasma y requisitos dados.
- Satisfaccion de cuatro requisitos de factibilidad por diseno (error de campo, distancia entre bobinas vecinas, distancia al plasma y curvatura).
- Soporte de dos modalidades con un unico fichero ONNX: `fixed_shape` y `variable_shape`.
- Verificacion selectiva: clasificadores internos deciden que propuestas necesitan comprobacion, evitando coste computacional innecesario.
- Refinamiento mediante pasos de minimos cuadrados integrados en el grafo (hasta cuatro pasos baratos y hasta seis exactos).
- Inferencia autocontenida en ONNX Runtime, sin dependencias de Python especificas del modelo mas alla del fichero ONNX.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues: es un modelo de dominio especifico para fisica de plasmas y diseno de bobinas.

## Casos de uso

- Optimizacion de bobinas en pipelines de diseno de stellarators: el modelo recibe la frontera del plasma y los requisitos, y devuelve un conjunto de bobinas factible en milisegundos (1,65-1,83 ms en el portatil del autor, 1,70-1,96 ms en la maquina del leaderboard), lo que permite explorar miles de configuraciones en un barrido de diseno.
- Busqueda masiva de candidatos en investigacion: con 4,4 millones de valores y un fichero de 7,17 MiB, puede ejecutarse en bucle sobre conjuntos grandes de fronteras sin GPU, filtrando rapidamente disenos candidatos antes de pasar a simulaciones de mayor fidelidad.
- Integracion en herramientas de simulacion existentes: al ser un fichero ONNX unico, se puede cargar desde ONNX Runtime en C++, Python o cualquier runtime compatible, y servir resultados dentro de un flujo de diseno ya establecido.
- Seleccion de disenos factibles en produccion de reactores: la etapa exacta integrada (hasta seis pasos) garantiza que los disenos que salen del grafo cumplan los cuatro limites, con una tasa declarada del 99,54 % en fixed_shape y 99,34 % en variable_shape sobre filas reservadas.
- Comparativa de modalidades de diseno: el mismo fichero sirve para `fixed_shape` y `variable_shape`, lo que simplifica la evaluacion de ambos regímenes en un unico pipeline sin reentrenar ni cambiar de modelo.
- Prototipado rapido en portatiles y equipos sin GPU: con tiempos de 1,6-1,9 ms por inferencia en CPU (Intel i5-13420H, onnxruntime 1.31.1), es adecuado para iteracion local y docencia sobre optimizacion de bobinas.
- Generacion de datos sinteticos etiquetados para entrenar modelos mayores: el modelo produce conjuntos de bobinas factibles que pueden servir como datos de entrenamiento o validacion para redes mas grandes de diseno de stellarators.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar de IA (MMLU, HumanEval, GSM8K), pero si resultados propios sobre fronteras de `train` reservadas (no oficiales):

| Conjunto de filas | loose | medium | tight | all | CoilNewton-Lite en las mismas filas |
|---|---|---|---|---|---|
| `fixed_shape` (1.509 filas) | 99,48 % | 99,52 % | 99,61 % | 99,54 % | 99,80 % |
| `variable_shape` (4.395 filas) | 99,67 % | 99,13 % | 99,21 % | 99,34 % | 99,41 % |

Errores totales declarados: 29 disenos incorrectos con CoilNewton-Swift frente a 26 con CoilNewton-Lite, diferencia dentro del margen de error. En `fixed_shape` concretamente, el autor indica que ha sido ligeramente menos preciso que CoilNewton-Lite en los tres conjuntos de filas reservadas (33 frente a 20 incorrectos de 5.547).

Evaluacion con el codigo oficial del benchmark sobre 540 filas aleatorias de todas las fronteras de test (90 por modalidad y estrato): 539 factibles, puntuacion media 0,99996.

Tiempos comparados con CoilNewton-Lite (portatil Intel i5-13420H, onnxruntime 1.31.1, 6 rondas con procesos nuevos): 0,51 ± 0,01 ms con 8 o 4 hilos para `fixed_shape`, 0,52 ± 0,015 ms con 8 hilos y 0,51 ± 0,01 ms con 4 hilos para `variable_shape`, con medias de 1,65 y 1,83 ms respectivamente. En la maquina del leaderboard: precision estricta del 99,13 % a 1,70 ms (`fixed_shape`) y 99,11 % a 1,96 ms (`variable_shape`), frente a 99,28 % a 2,56 ms y 98,90 % a 3,01 ms de CoilNewton-Lite, es decir, 0,66 y 0,65 de su tiempo. En esa maquina, las llamadas mas cortas tardan 0,36 ms frente a 0,30 ms de CoilNewton-Lite.

## Requisitos de hardware

- VRAM estimada: no disponible al ser un modelo de dominio ejecutable en CPU; el fichero ONNX ocupa 7,17 MiB y los valores almacenados son 4,7 millones, por lo que el uso de memoria es minimo incluso con tablas expandidas al cargar.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. No se especifican GPU concretas en la informacion disponible.
- Compatibilidad con consumer GPU: si, cabe en cualquier GPU consumer e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (version 1.31.1 en las pruebas del autor); soporta ejecucion con 4 u 8 hilos en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: 1,65-1,83 ms de media en portatil Intel i5-13420H; 1,70-1,96 ms en la maquina del leaderboard. El numero de nodos ejecutados por diseno varia entre aproximadamente 80 (sin verificacion), 230 (con una verificacion) y 500 (con un paso), lo que explica la variabilidad de latencia.

## Comparativa con modelos similares

| Modelo | Parametros almacenados | Modalidades | Precision anunciada | Tiempo/latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CoilNewton-Swift (este modelo) | 4.703.383 | fixed_shape y variable_shape | 99,54 % / 99,34 % (local); 99,13 % / 99,11 % (leaderboard) | 0,66-0,65x del tiempo de Lite | MIT | Hugging Face |
| CoilNewton-Lite | No disponible | fixed_shape y variable_shape | 99,80 % / 99,41 % (local); 99,28 % / 98,90 % (leaderboard) | Referencia 1x | No disponible en esta ficha | Hugging Face |
| CoilNewton | No disponible | No disponible | Recomendado por el autor cuando todo diseno debe ser factible | No disponible | No disponible en esta ficha | Hugging Face |
| CoilLean-L | No disponible | No disponible | Red base cuyos pesos promedian esta version | No disponible | No disponible en esta ficha | Hugging Face |

Nota: CoilNewton-Lite es el predecesor directo del que CoilNewton-Swift hereda parte de los pesos de red; CoilNewton y CoilLean-L son modelos del mismo autor con los que este comparte arquitectura base, pero los datos concretos de parametros, licencias y rendimiento de esos modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo genera bobinas a partir de fronteras de plasma y requisitos; no es un modelo de lenguaje generico ni admite otras tareas.
- Sesgo respecto a los datos de entrenamiento: entrenado exclusivamente con el split `train` de CoilStellaration y entradas generadas por interpolacion entre vecinos; su comportamiento fuera de la distribucion de esas fronteras no esta documentado.
- Riesgo de disenos no factibles: se declararon 29 disenos incorrectos en las evaluaciones locales; el autor indica que en `fixed_shape` ha sido ligeramente menos preciso que CoilNewton-Lite (33 frente a 20 incorrectos de 5.547).
- Las metricas publicadas son locales y no oficiales, salvo la evaluacion de 540 filas con codigo oficial (539 factibles, puntuacion media 0,99996); conviene reproducir la validacion en el entorno propio antes de usarlo en produccion.
- La ventaja de velocidad se reduce en la maquina del leaderboard (0,65-0,66x) respecto al portatil del autor (0,51-0,52x), y las llamadas mas cortas son mas lentas alli que en CoilNewton-Lite (0,36 ms frente a 0,30 ms).
- La cuantizacion a 8 bits de las ocho matrices grandes puede introducir pequenas perdidas de precision; el autor reajusto la ultima capa para compensarlas, pero no detalla el impacto en todos los regimenes.
- Licencia MIT: permite uso comercial y modificacion con atribucion; aun asi, el dataset de entrenamiento (`proxima-fusion/coilstellaration`) tiene sus propios terminos que deben verificarse por separado.
- No se dispone de informacion sobre idiomas, seguridad, sesgos sociales ni otros aspectos propios de modelos de lenguaje, que no son aplicables a este modelo de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TennysonM/coilstellaration-coilnewton-swift
- Predecesor CoilNewton-Lite: https://huggingface.co/TennysonM/coilstellaration-coilnewton-lite
- Modelo CoilNewton: https://huggingface.co/TennysonM/coilstellaration-coilnewton
- Red base CoilLean-L: https://huggingface.co/TennysonM/coilstellaration-coillean-l
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Leaderboard de CoilStellaration: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
