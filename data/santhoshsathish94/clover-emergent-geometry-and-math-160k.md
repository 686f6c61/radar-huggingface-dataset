# Santhoshsathish94/Clover-Emergent-Geometry-And-Math-160K

## Resumen

Clover-Emergent-Geometry-And-Math-160K es un repositorio de artefactos de investigación publicado por el usuario Santhoshsathish94 dentro de la familia "Clover Unobstructed Learning". No es un modelo de lenguaje en el sentido habitual: el repositorio contiene ficheros `.npz` con pesos de redes de muy pequeño tamaño (entre 20.000 y 160.000 parámetros) entrenadas con NumPy, más un kernel CUDA (`clover_bit_universe.cu`) para exploración masiva de números primos en GPU. El objetivo declarado es estudiar qué estructuras matemáticas emergen cuando se eliminan las pistas explícitas de dígitos, funciones trigonométricas y etiquetas de primalidad durante el entrenamiento.

El autor afirma que sus redes descubren de forma autónoma geometrías como un hipercubo booleano de 6 dimensiones, armónicos DFT circulares, una espiral de logaritmo discreto de 96 puntos y la factorización de primos menores que 97, además de reproducir el teorema de Fermat y derivadas de cálculo. El componente CUDA reporta el barrido de 68.719.476.736 números en 2,015 segundos sobre cuatro RTX 3090.

La relevancia actual es limitada fuera del ámbito de la investigación exploratoria: el repositorio tiene 0 descargas, 0 likes, un tamaño de 0,0 GB y no incluye pesos en formatos estándar de inferencia (safetensors, GGUF), ni tokenizador, ni pipeline declarado. Debe tratarse como material de preprint o experimento reproducible, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de muy pequeña escala implementadas en NumPy (no se especifica arquitectura transformer ni MoE); componente adicional en CUDA (`sm_86`) |
| Parametros totales | Entre 20.000 y 160.000 parámetros según el fichero `.npz` (49.216, 99K–160K y 20.000) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en los ficheros `.npz`; no se documentan cuantizaciones estándar (GGUF, AWQ, GPTQ) |
| Idiomas soportados | No disponibles (el repositorio no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | `.npz` (NumPy) y código fuente `.cu` (CUDA) |

## Arquitectura y entrenamiento

El repositorio agrupa varios artefactos independientes. Por un lado, `cycle20_emergent_c_geometry_weights.npz` (49.216 parámetros, 96 KB en BF16), entrenado sobre identificadores permutados `perm[0..63]` sin pistas de bits ni funciones `cos/sin`, del que el autor reporta la emergencia de un hipercubo booleano de 6 dimensiones con modos Walsh-Hadamard `{4, 32, 2, 8, 16, 1}` que concentran el 73,99 % de la energía y un 100,00 % de precisión en 13.517 pares no vistos, junto con un 72,08 % de armónicos DFT circulares.

Por otro lado, `cycles23_to_26_math_realm_geometries.npz` y `clover_snapped_17op_math_tables.npz` (99K–160K parámetros, 313 KB en BF16) se entrenan sobre 97 símbolos misteriosos permutados sin dígitos ni etiquetas de primos; el autor describe la formación de círculos DFT(97), una espiral de logaritmo discreto de 96 puntos con generador `g = 5`, la separación de los 48 residuos cuadráticos según el modo de Legendre `(-1)^log_5(x)` y el descubrimiento autónomo de 0, 1, los 24 primos menores que 97, 71 factorizaciones, el teorema de Fermat (55/55) y derivadas de cálculo (52/53, 98,1 %).

Finalmente, `cycle28_unbounded_10m_manifold.npz` (20.000 parámetros, 40 KB en BF16) se entrena con los 39 ritmos `m = 2..40` equiparados hasta 10.000.000 sin etiquetas de primalidad, y según el autor la presión L1 uniforme conserva 12/12 primos exactos `[2..37]`, descarta 27/27 compuestos y aísla los átomos mayores que 5 en `6k ± 1`. No se documentan detalles de optimizador, tasa de aprendizaje, número de épocas ni composición exacta de los datasets.

## Capacidades

- Descubrimiento de estructuras geométricas y algebraicas en representaciones internas (hipercubo booleano 6D, armónicos DFT, espiral de logaritmo discreto).
- Identificación de primos y factorización en el rango `< 97` según los resultados reportados por el autor.
- Verificación del teorema pequeño de Fermat y cálculo de derivadas en un conjunto reducido de ejemplos.
- Exploración masiva de primalidad en GPU mediante el kernel CUDA `clover_bit_universe.cu`, con barrido de hasta 68.719.476.736 números y detección de primos y pares gemelos.
- Verificación de números primos grandes: el autor reporta la comprobación de `2^19937 - 1` (6.002 dígitos) y del primo general `2^8191 + 1911` (8.192 bits, 2.466 dígitos).
- No se documenta soporte de generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en interpretabilidad de redes pequeñas: reproducir los experimentos de "unobstructed learning" para estudiar cómo emergen representaciones geométricas cuando se eliminan pistas explícitas del dataset.
- Estudio de teoría de números asistida por redes: usar los ficheros `.npz` para analizar si una red de 20K–160K parámetros puede separar primos de compuestos en rangos acotados.
- Benchmarking de kernels CUDA de primalidad: emplear `clover_bit_universe.cu` como referencia de rendimiento en barridos de rango `[2, 68.7B]` sobre GPUs `sm_86` (RTX 3090), comparando throughput (34,10 mil millones de números por segundo reportados).
- Docencia y divulgación matemática: ilustrar conceptos como residuos cuadráticos, logaritmo discreto, teorema de Fermat o la distribución `6k ± 1` mediante visualizaciones derivadas de los pesos entrenados.
- Verificación puntual de primos grandes: usar el componente CUDA para comprobar candidatos de miles de bits, como los casos `2^19937 - 1` y `2^8191 + 1911` reportados.
- Reproducibilidad de investigación: servir como base para replicar o refutar los resultados del autor, dado que la licencia MIT permite reutilizar y modificar el código y los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta métricas internas de sus propios experimentos, que se recogen a continuación a título informativo:

| Metrica reportada | Valor |
|---|---|
| Precisión en 13.517 pares no vistos (hipercubo 6D) | 100,00 % |
| Energía en modos Walsh-Hadamard `{4, 32, 2, 8, 16, 1}` | 73,99 % |
| Armónicos DFT circulares | 72,08 % |
| Primos `< 97` identificados | 24/24 (100 %) |
| Factorizaciones de primos `< 97` | 71/71 (100 %) |
| Teorema de Fermat | 55/55 |
| Derivadas de cálculo | 52/53 (98,1 %) |
| Primos conservados en `m = 2..40` | 12/12 |
| Compuestos descartados en `m = 2..40` | 27/27 |
| Barrido CUDA | 68.719.476.736 números en 2,015 s (34,10 mil millones/s) |
| Primos detectados en el barrido | 2.874.398.515 |
| Pares gemelos detectados | 159.082.253 |

Estos datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM para los ficheros `.npz`: despreciable (40 KB a 313 KB en BF16); caben en cualquier CPU o GPU consumer.
- VRAM para el kernel CUDA `clover_bit_universe.cu`: el autor indica 4 GB de memoria empaquetada en bits por GPU, ejecutado sobre 4 x RTX 3090 (`sm_86`).
- GPU recomendadas: RTX 3090 (arquitectura `sm_86`) para el componente CUDA; los `.npz` se ejecutan en CPU con NumPy.
- Compatibilidad consumer: sí, tanto los `.npz` (cualquier equipo con Python y NumPy) como el kernel CUDA (RTX 3090 u otra GPU `sm_86`).
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el despliegue consiste en cargar los `.npz` con NumPy y compilar el `.cu` con NVCC.
- Latencia y throughput: 2,015 s para 68.719.476.736 números en 4 x RTX 3090 (34,10 mil millones de números por segundo reportados por el autor).

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje y no se han identificado alternativas directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no incluye tokenizador, pipeline ni pesos en formatos de inferencia estándar (safetensors, GGUF).
- Los resultados reportados (geometrías emergentes, 100 % en primos `< 97`, teorema de Fermat, derivadas) proceden únicamente de la model card del autor y no han sido verificados de forma independiente.
- El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, lo que sugiere que los ficheros pueden no estar efectivamente subidos o que el contenido es mínimo.
- El alcance matemático es muy acotado: primos `< 97`, ritmos `m = 2..40` hasta 10.000.000 y conjuntos de validación pequeños (decenas o miles de ejemplos).
- No se documentan sesgos, idiomas ni evaluación fuera de los experimentos descritos; no hay evidencia de generalización a tareas distintas de las reportadas.
- La licencia MIT permite uso comercial del código y los pesos, pero no existe garantía de idoneidad para producción ni soporte del autor.
- El kernel CUDA está restringido a arquitectura `sm_86` según la documentación; puede requerir adaptación para otras GPU.
- La fecha de creación y actualización del repositorio (2026-12-14) es posterior a la fecha habitual de consulta, lo que conviene verificar antes de citar el recurso.

## Enlaces

- Hugging Face: https://huggingface.co/Santhoshsathish94/Clover-Emergent-Geometry-And-Math-160K
- Página del proyecto: https://cloverframework.com/unobstructed-learning/
- GitHub: https://github.com/santhoshsathish94/clover-framework/tree/main/research/unobstructed-learning
