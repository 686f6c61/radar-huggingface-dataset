# singhabhishekkk/apprentice-4b-clinc150

## Resumen

Apprentice 4B CLINC150 es un adaptador LoRA para Qwen3.5-4B (en cuantización 4-bit optimizada para MLX) especializado en clasificación de intenciones sobre las 150 clases en alcance del conjunto CLINC150. Lo publica el usuario singhabhishekkk como parte del proyecto Apprentice (runapprentice.com), y se generó el 4 de noviembre de 2026 en un Mac con Apple Silicon. En lugar de limitarse a la generación de texto, el adaptador va acompañado de una cabeza logística (`head_L32.npz`) que lee la intención directamente del estado oculto de la capa 32 en el último token del prompt, sin decodificar.

El problema que resuelve es concreto: clasificar consultas de usuario en 150 intenciones con un modelo generativo de 4.000 millones de parámetros y, a la vez, disponer de una regla de deferencia acotada (selective risk) que decide cuándo derivar la petición. Según la model card, la cabeza logra una precisión del 95,6 % en el split de test público en alcance (4.500 filas) y, con un umbral calibrado para un riesgo objetivo del 5 %, retiene entre el 89 y el 92 % de las peticiones con un 1,2-1,4 % de error realizado.

Es relevante ahora porque combina dos enfoques que suelen ir por separado: fine-tuning ligero sobre un LLM cuantizado de 4 bits ejecutable en local en un Mac de 8 GB (pico de 4,7 GB medido en un M3 Pro) y una capa de clasificación de baja latencia sin generación autonregresiva. El autor aclara explícitamente que no reclama estado del arte: un ensemble de clasificadores DeBERTa-v3-large (DeepOpen) alcanza el 98,0 % en filas en alcance.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Qwen3.5-4B) más cabeza logística sobre el estado oculto de la capa 32 |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.5-4B tiene aproximadamente 4.000 millones (dato no detallado en la información proporcionada) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador está pensado para el modelo base `mlx-community/Qwen3.5-4B-OptiQ-4bit` (4 bits, MLX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapters.safetensors` (32 MB) y `head_L32.npz` (1,6 MB); adaptador MLX; no hay ficheros GGUF para llama.cpp en el repositorio |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer decoder de unos 4.000 millones de parámetros. Sobre él se entrena un adaptador LoRA en formato MLX con 16 capas intervenidas, dos épocas, tamaño de batch 1, tasa de aprendizaje 1e-5 y semilla 42. El adaptador se entrenó sobre 20 ejemplos por intención del conjunto CLINC150 en configuración `plus` (150 intenciones en alcance, sin la clase fuera de alcance) y únicamente sobre su división de fine-tuning (3.000 filas).

La cabeza de clasificación es una regresión logística entrenada sobre 4.500 filas doradas (las 3.000 de fine-tuning más 1.500 que el fine-tuning no vio). La selección de la constante C se hizo por validación cruzada de 5 particiones exclusivamente sobre esas filas. El fichero `head_L32.npz` contiene la matriz `coef` (150 x 2560), el vector `intercept` (150), las medias y escalas de estandarización y las etiquetas en orden; al aplicarla al estado residual final tras la capa 32 en el último token del prompt, estandarizar y aplicar softmax se obtiene la intención. El fichero incluye además `adapter_sha256`, el SHA-256 de los dos ficheros del adaptador.

Como comprobación de estabilidad se repitió la receta con semillas 1 a 5 sobre una RTX 5090 alquilada con PyTorch y PEFT (cinco modelos): la cabeza obtuvo una media de 96,3 % (rango 96,2-96,4) y la respuesta generada un 94,2 % (rango 93,5-94,8); los pesos de esas cinco semillas no están publicados. No se informa del número de tokens de preentrenamiento de Qwen3.5-4B ni de si el adaptador pasó por RLHF o DPO.

## Capacidades

- Clasificación de intenciones en 150 clases en alcance de CLINC150, en inglés, tanto de forma directa (cabeza logística sin generación) como mediante respuesta generada.
- Clasificación sin decodificación: lectura de la intención del estado oculto residual de la capa 32 en el último token del prompt.
- Regla de deferencia (abstención) con umbral calibrado para un riesgo selectivo objetivo del 5 %.
- Generación de texto subyacente del modelo base Qwen3.5-4B, sujeta a cuantización 4-bit MLX.
- Ejecución local en Apple Silicon mediante MLX.
- Entrenamiento y exportación reproducibles a partir del repositorio de benchmark del autor.
- No se entrena ni se reclama detección fuera de alcance (out-of-scope).
- No se informan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Enrutado de solicitudes de usuario en un asistente doméstico con etiqueta de intención en un salto: la cabeza sobre la capa 32 da una intención y una confianza en una pasada de prefill, sin decodificación, y el umbral decide si se atiende o se deriva. Es adecuado porque evita el coste de generar respuesta para cada consulta.
- Derivación controlada en atención al cliente con objetivo de riesgo del 5 %: el modelo atiende las consultas que superan el umbral (según la card, mantiene entre el 89 y el 92 % de las peticiones en tres splits) y delega el resto en un agente humano, con un error realizado registrado del 1,2 al 1,4 %.
- Clasificación local en portátiles Apple Silicon: al necesitar aproximadamente 4,7 GB de pico con el base 4-bit y funcionar sobre M3 Pro o posterior, se puede ejecutar en un Mac de 8 GB sin GPU dedicada, útil para entornos sin conexión.
- Clasificación masiva de registros en lotes: la cabeza consume el estado oculto por fila y clasifica 150 intenciones sin generar tokens, lo que permite procesar volúmenes altos de transcripciones o correos con latencia reducida.
- Etiquetado asistido y generación de datos de entrenamiento: la etiqueta de intención predicha con su confianza y la respuesta generada permiten crear conjuntos etiquetados para entrenar un clasificador más ligero (DeBERTa o similar) o para revisión humana de casos de baja confianza.
- Detección temprana de consultas no reconocidas antes de invocar un pipeline completo: aunque el modelo no tiene clase out-of-scope, la confianza de la cabeza puede usarse como señal de abstención para evitar activar un flujo posterior con una intención errónea.
- Investigación de métodos de transferencia de aprende: los ficheros permiten reproducir la puntuación del 95,6 % sobre el split público y reentrenar la cabeza desde `export_head.py` en el repositorio de benchmark.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test público en alcance (4.500 filas, 150 intenciones, coincidencia exacta):

| Sistema | Precisión (%) | Quién lo ejecutó |
|---|---|---|
| Cabeza sobre este adaptador, sin decodificación | 95,6 | Apprentice |
| Respuesta generada por este adaptador | 93,3 | Apprentice |
| Sustituto clásico de TRACER (split propio; el tratamiento de out-of-scope puede diferir) | 92,4 | arXiv 2604.14531 |
| DeepOpen, tres clasificadores DeBERTa-v3-large y un especialista fusionados, filas en alcance | 98,0 | arXiv 2610.31104 |

Repetición con cinco semillas en RTX 5090 con PyTorch y PEFT, puntuada sobre las mismas 4.500 filas de test:

| Medida, 5 semillas | Media | Mín.-máx. |
|---|---|---|
| Cabeza, sin decodificación | 96,3 | 96,2 a 96,4 |
| Respuesta generada | 94,2 | 93,5 a 94,8 |
| Peticiones retenidas bajo el límite del 5 % | — | 89,9 a 99,9 % |
| Mayor error en peticiones retenidas (15 comprobaciones) | 4,1 % | — |

La auditoría del límite del 5 % se realizó con 1.000 particiones aleatorias de las filas de test por modelo: 5 de 5.000 particiones superaron el 5 % de error (como máximo 3 para un mismo modelo). El autor advierte que la evidencia es débil en este conjunto de datos porque el error total de la cabeza ya está por debajo del 5 %: un umbral sin garantía también rara vez superó ese valor (0 a 4 de 1.000). La auditoría se limita a particiones aleatorias de un mismo grupo de test, no a cambios en la mezcla de peticiones.

## Requisitos de hardware

- Memoria pico medida: 4,7 GB con el base `mlx-community/Qwen3.5-4B-OptiQ-4bit` en un Apple M3 Pro con 36 GB, en una tarea distinta con prompts más largos (19 de noviembre de 2026). Por tanto, cabe en un Mac de 8 GB o más.
- Tamaño a descargar: el base 4-bit MLX ocupa 3,3 GB; los ficheros de este repositorio son 32 MB (`adapters.safetensors`) y 1,6 MB (`head_L32.npz`). El recuadro de compatibilidad de hardware de Hugging Face solo lee el tamaño del adaptador, así que hay que sumar el base.
- Hardware de referencia para ejecución: Apple M3 Pro (GPU) con MLX.
- Entrenamiento: reproducido con PyTorch y PEFT en una RTX 5090 alquilada para las cinco semillas, y en un Mac con Apple Silicon con el entrenador de MLX para el adaptador publicado.
- Opciones de despliegue: MLX en Apple Silicon para el adaptador y la cabeza. No hay ficheros GGUF en el repositorio, por lo que llama.cpp, Ollama o vLLM no tienen artefacto listo para usar.
- Latencia y throughput: no disponibles en la información proporcionada, salvo la indicación de que la cabeza clasifica sin decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apprentice 4B CLINC150 (cabeza) | Base de unos 4.000 M, adaptador LoRA | No disponible | 95,6 % (inicial), 96,3 % media en 5 semillas | Apache-2.0 | Hugging Face (adaptador más base 4-bit MLX) |
| TRACER, sustituto clásico | No disponible | No disponible | 92,4 % (split propio) | No disponible | Paper arXiv 2604.14531 |
| DeepOpen (ensemble de DeBERTa-v3-large) | No disponible | No disponible | 98,0 % | No disponible | Paper arXiv 2610.31104 |

Diferencia relevante frente a los clasificadores de encoder: la cabeza ofrece precisión inferior a DeepOpen (95,6 frente a 98,0 %), pero encima tiene el modelo generativo Qwen3.5-4B y una regla de deferencia acotada con garantía empírica de riesgo selectivo.

## Limitaciones y advertencias

- Solo cubre el dominio de CLINC150 con su configuración `plus` y las 150 intenciones en alcance: no se entrena ni se reivindica detección de consultas fuera de alcance (out-of-scope). Peticiones fuera de ese espacio pueden clasificarse erróneamente en alguna de las 150 clases.
- Idioma: solo inglés.
- La regla de deferencia es una promesa sobre tráfico parecido a las filas de calibración; la auditoría realizada no prueba su comportamiento ante cambios en la mezcla de peticiones.
- La evidencia del límite del 5 % es débil en este conjunto de datos, según reconoce el propio autor, porque el error total ya queda por debajo del 5 %.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto: no disponibles en la información proporcionada.
- Entrenamiento con una única familia de modelos, un solo portátil y dos épocas; los cinco modelos de semilla extra no están publicados, por lo que no se puede reproducir su precisión sin reentrenar.
- Para ejecutar la cabeza es obligatorio usar la capa 32 y el último token del prompt del modelo base cuantizado concreto; aplicar la cabeza sobre otro modelo o cuantización invalida su calibración.
- No hay ficheros GGUF ni soporte declarado para llama.cpp, Ollama o vLLM.
- Licencia Apache-2.0 para el adaptador; el conjunto CLINC150 se publica bajo CC BY 3.0, por lo que hay que respetar su atribución si se redistribuyen derivados.
- Cualquier uso comercial hereda también las condiciones de la licencia del modelo base Qwen3.5-4B (Apache-2.0 según la card).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/singhabhishekkk/apprentice-4b-clinc150
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base cuantizado para MLX: https://huggingface.co/mlx-community/Qwen3.5-4B-OptiQ-4bit
- Conjunto de datos CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
- Repositorio de benchmark y tarea de clasificación de intenciones: https://github.com/singhabhishekkk/apprentice-benchmark/tree/main/tasks/intent-classification
- Proyecto Apprentice: https://runapprentice.com
- GitHub del autor: https://github.com/singhabhishekkk
- LinkedIn del autor: https://www.linkedin.com/in/singhabhishek2308
- Paper citado (TRACER): https://arxiv.org/abs/2604.14531
- Paper citado (DeepOpen): https://arxiv.org/abs/2610.31104
