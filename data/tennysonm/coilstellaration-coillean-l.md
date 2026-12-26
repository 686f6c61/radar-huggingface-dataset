# TennysonM/coilstellaration-coillean-l

## Resumen

CoilLean-L es una red neuronal feed-forward de 4,4 millones de parámetros publicada por TennysonM que resuelve un problema inverso de ingeniería de fusión: dado el contorno de un plasma estelarador y un vector de requisitos (espaciado, holgura, curvatura y error de campo), devuelve un conjunto de bobinas con sus coeficientes de Fourier y su corriente. El modelo se distribuye como un único fichero ONNX de 8,28 MiB y está entrenado exclusivamente con el split `train` del dataset `proxima-fusion/coilstellaration` (12.314 contornos).

Su relevancia radica en el coste de inferencia: al ser un grafo de 49 nodos sin bucles, condiciones ni búsqueda de candidatos, procesa un diseño en torno a 0,10 ms en CPU de nube (AMD EPYC 4565P, 8 hilos) y el autor estima 0,3-0,4 ms en la máquina del leaderboard. Un mismo fichero cubre las pistas `fixed_shape` y `variable_shape`. La arquitectura es deliberadamente plana: codificación del contorno mediante 90 coeficientes de Fourier, una tabla de compuertas por bobina y forma, cuatro bloques residuales compartidos de 512→1024→512 con GELU y una matriz de salida que produce siete armónicos por coordenada más la corriente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red feed-forward con bloques residuales; codificador de 90 coeficientes de Fourier + tabla de compuertas por bobina y forma + 4 bloques residuales (512→1024 GELU→512) + cabeza lineal |
| Parametros totales | 4.447.406 valores entrenados, plegados en 4.333.324 almacenados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de contorno y requisitos) |
| Tipos de cuantizacion | Pesos almacenados en float16; onnxruntime los convierte a float32 al cargar. No se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo de 49 nodos, 8,28 MiB; SHA-256 `73a89f736b62624b9b39fa64935e691d616a3b5b7dffc09c4eeaf79bc13e5d10`) |

## Arquitectura y entrenamiento

El grafo parte de una normalización del contorno: aproximadamente un sexto de los contornos del dataset recorren el ángulo poloidal en sentido inverso, y el modelo detecta el signo mediante la suma de `m·r_mn·z_mn` y lo invierte. A continuación, una matriz proyecta los 90 coeficientes de Fourier (en unidades del radio menor del plasma) junto con cuatro potencias del vector de requisitos (curvatura y error de campo entran como inversos, este último a la potencia 0,15) a un vector de 512 dimensiones con un desplazamiento por forma de bobina. Cada bobina `k` de cada forma (periodos de campo, número de bobinas) multiplica ese vector por su propia fila de compuertas de 512 valores, que absorbe la rotación por el ángulo de la bobina y la posición de su eje. Después, cuatro bloques residuales con pesos compartidos (`512 -> 1024 GELU -> 512`) procesan cada bobina y una matriz final emite sus coeficientes de Fourier (siete armónicos por coordenada) y su corriente. Tras el entrenamiento se ajustaron escala y desplazamiento de los cuatro requisitos sobre la mitad de los contornos de desarrollo; en unidades de desviación estándar: espaciado x0,79 +0,3, holgura x0,94 +0, curvatura x1,0 +0,18 y error de campo x0,97 +0, todos plegados en la primera matriz.

El entrenamiento usa solo el split `train`: 12.314 contornos con sus vectores de requisitos, de los que 702 se reservaron para desarrollo y otros 704 para la comprobación final. La pérdida se calcula sobre las bobinas predichas (no sobre etiquetas): error de campo, distancia bobina-bobina incluyendo pares e imágenes, distancia bobina-plasma y curvatura frente a los requisitos, con un margen pequeño y sobre rejillas desplazadas aleatoriamente. Durante el primer 60 % del entrenamiento se añade un término decreciente de destilación desde dos profesores: las respuestas del optimizador integrado CoilNewton v2 sobre las filas de `train` y las de CoilTok-C sobre 4 millones de contornos mezclados y perturbados en los que este pasa la comprobación. El aumento de datos consiste en mezclas de dos contornos y pequeños pasos a lo largo de su diferencia. Se entrenó con Muon + AdamW, 90.500 pasos de 4 x 1.024 muestras, 7,2 horas en una RTX A5000 compartida, semilla 0. No se usó ninguna frontera, bobina, requisito ni puntuación del split de evaluación.

## Capacidades

- Predicción directa de una línea de diseño completa (coeficientes de Fourier de cada bobina y corriente) a partir de un contorno de plasma y un vector de requisitos, en una única pasada.
- Cobertura conjunta de las pistas `fixed_shape` y `variable_shape` con el mismo fichero, incluyendo geometrías con distinto número de periodos de campo y de bobinas.
- Normalización automática de la orientación poloidal del contorno.
- Condicionamiento explícito en cuatro requisitos numéricos (espaciado, holgura, curvatura, error de campo) que se pueden ajustar por consulta.
- Ejecución portable via ONNX Runtime en CPU, sin bucle de optimización ni simulación de campo en inferencia.
- No dispone de generación de texto, código, visión, tool calling, ni capacidades de agente; no es un modelo de lenguaje.

## Casos de uso

- Exploración rápida de espacio de diseño en estelaradores: evaluar decenas de miles de contornos y vectores de requisitos por segundo en CPU para filtrar regiones prometedoras antes de pasar a un optimizador iterativo.
- Inicialización de optimizadores de bobinas: usar la salida de CoilLean-L como punto de partida en un pipeline tipo CoilNewton, reduciendo el número de iteraciones necesarias y el coste de simulación.
- Filtrado previo en campañas de fusión: descartar combinaciones de requisitos inviables (curvatura, holgura o error de campo) en la fase de preprocesado sin lanzar códigos de equilibrio.
- Servicio de baja latencia en la nube: un endpoint ONNX de 8,28 MiB puede servir diseños sub-milisegundo en contenedores pequeños, algo útil para interfaces interactivas de configuración de bobinas.
- Barrido de sensibilidad de requisitos: variar sistemáticamente los cuatro parámetros de entrada y medir su efecto sobre las bobinas generadas, manteniendo el coste de cada evaluación en décimas de milisegundo.
- Validación en entornos con hardware restringido o sin GPU: al ejecutarse en CPU con 8 hilos, encaja en servidores sin acelerador y en portátiles, lo que facilita prototipado local.
- Generación masiva de conjuntos de datos sintéticos: producir pares (contorno, requisitos) → (bobinas) para entrenar o aumentar otros modelos de la familia, con la advertencia de que no sustituye a una simulación física.

## Benchmarks y rendimiento

Resultados locales del autor sobre 704 contornos reservados del split `train` (8.078 filas), puntuados con las métricas del benchmark sobre los equilibrios almacenados. No son resultados oficiales del leaderboard.

| Pista | loose | medium | tight | all | puntuación media |
|---|---|---|---|---|---|
| fixed_shape (2.641 filas) | 0,949 | 0,591 | 0,575 | 0,716 | 0,917 |
| variable_shape (8.078 filas) | 0,961 | 0,697 | 0,514 | 0,722 | 0,908 |

Desglose de fallos: error de campo en el 25 % de las filas, distancia bobina-bobina en el 5 %, distancia bobina-plasma en el 4 % y curvatura en el 2 %.

Latencia por diseño (8 hilos, cada llamada una fila distinta, media sobre filas reservadas, CPU AMD EPYC 4565P):

| Modelo | Tiempo en CPU de nube | Tiempo en la máquina del leaderboard |
|---|---|---|
| CoilLean | 0,05-0,06 ms | 0,20 ms |
| CoilLean-L | 0,10 ms | 0,3-0,4 ms (estimado por el autor) |
| CoilTok-S | 0,21-0,22 ms | 0,60-0,65 ms |

## Requisitos de hardware

- VRAM estimada: nula si se ejecuta en CPU; en GPU basta con menos de 1 GB, ya que el fichero son 8,28 MiB en float16 que onnxruntime expande a float32 (en torno a 17 MB de pesos).
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime funciona; el autor entrenó en una RTX A5000 compartida y los tiempos de referencia son de CPU (AMD EPYC 4565P), por lo que no se documentan beneficios de GPU concretos.
- Cabe en cualquier GPU de consumo, incluida una RTX 4090, aunque a este tamaño el cuello de botella es el número de nodos del grafo (49) y la lectura de pesos, no la aritmética.
- Opciones de despliegue: ONNX Runtime (proveedor CPU o CUDA) es la ruta directa; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de grafo.
- Latencia y throughput: 0,10 ms por diseño en CPU de 8 hilos medido, 0,3-0,4 ms esperados en la máquina del leaderboard; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Latencia medida (CPU nube / leaderboard) | Licencia | Notas |
|---|---|---|---|---|---|
| CoilLean-L | 4.447.406 entrenados (4.333.324 almacenados) | ONNX, 8,28 MiB, 49 nodos | 0,10 ms / 0,3-0,4 ms (estimado) | MIT | Ambos tracks, con destilación desde CoilNewton v2 y CoilTok-C |
| CoilLean | no disponible | ONNX | 0,05-0,06 ms / 0,20 ms | no disponible | Más rápido que CoilLean-L |
| CoilTok-S | no disponible | no disponible | 0,21-0,22 ms / 0,60-0,65 ms | no disponible | Más lento, mismo benchmark |
| CoilNewton v2 | no disponible (optimizador in-graph) | no disponible | no disponible | no disponible | Profesor durante el entrenamiento; iterativo |
| CoilTok-C | no disponible | no disponible | no disponible | no disponible | Corrector lento; profesor sobre datos aumentados |

Los parámetros y latencias de los modelos citados proceden de la model card de CoilLean-L; para los demás no se dispone de ficha ni de resultados oficiales de leaderboard en la información proporcionada.

## Limitaciones y advertencias

- El 25 % de las filas falla el requisito de error de campo según la validación local del autor; la tasa global de acierto en la categoría `tight` baja al 0,514-0,575, la peor del conjunto.
- Las métricas son locales y no oficiales: proceden de 704 contornos reservados del split `train`, no del split de evaluación del leaderboard.
- Las latencias de 0,3-0,4 ms en la máquina del leaderboard son una estimación del autor, no una medición publicada.
- Es un modelo puramente numérico y específico de dominio: no admite instrucciones en lenguaje natural, no razona ni tiene capacidades conversacionales.
- La salida es una propuesta geométrica; no sustituye en ningún caso a la verificación mediante simulación de equilibrio y campo real.
- El entrenamiento se limitó al split `train` (12.314 contornos) y excluyó explícitamente contornos casi duplicados de evaluación; el rendimiento fuera de la distribución de CoilStellaration no está medido.
- La model card reconoce que se conocían resultados públicos del leaderboard durante el desarrollo y que el tamaño de la red se eligió con esos tiempos a la vista.
- Licencia MIT, que permite uso comercial con atribución; el autor no documenta cláusulas adicionales.
- El repositorio tiene 0 descargas y 0 likes y 0,0 GB reportados en el momento de la consulta: no hay evidencia externa de uso ni de reproducción independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TennysonM/coilstellaration-coillean-l
- CoilNewton (profesor, optimizador in-graph): https://huggingface.co/TennysonM/coilstellaration-coilnewton
- CoilTok-C (profesor, corrector lento): https://huggingface.co/TennysonM/coilstellaration-coiltok-c
- CoilLean (variante más rápida): https://huggingface.co/TennysonM/coilstellaration-coillean
- CoilTok-S: https://huggingface.co/TennysonM/coilstellaration-coiltok-s
- Dataset: proxima-fusion/coilstellaration (referenciado en la model card)
- Dataset público ConStellaration: mencionado en la model card, sin URL disponible
