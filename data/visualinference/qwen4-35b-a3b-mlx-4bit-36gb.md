# VisualInference/Qwen4-35B-A3B-MLX-4bit-36GB

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba) que procesa texto, imagen y video y genera texto. Su arquitectura combina atención lineal y atención dispersa, con 35.484 millones de parámetros totales y unos 3.000 millones activos por token, a los que se suma una tabla de embeddings n-gram de 20.500 millones de parámetros que eleva el total del modelo original a 56.800 millones. Se distribuye bajo licencia Apache 2.0.

La ficha que nos ocupa no es el modelo original, sino una cuantización de precisión mixta realizada por VisualInference para el runtime MLX de Apple Silicon, empaquetada en formato mlx-vlm y dimensionada específicamente para Macs con 36 GB de memoria unificada. La innovación principal de este build es que la tabla n-gram de 20.500 millones de parámetros no se carga en memoria: se almacena como un fichero de filas (`ple-q4.rows`) que mlx-vlm mapea en memoria desde el SSD, de modo que solo 22,0 GiB de pesos residen en RAM y los 11,9 GiB restantes se leen del disco unas pocas filas por token.

Es relevante porque demuestra que un MoE multimodal de 35B con una tabla de embeddings enorme puede ejecutarse en un portátil de gama alta con 36 GB, a 48-59 tok/s de decodificación, algo que un build de 3 bits convencional (24,8 GB) no consigue en una máquina de 32 GB. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y atención dispersa (híbrida); incluye torre de visión y tabla de embeddings n-gram (PLE) en la capa 2 |
| Parametros totales | 35.484.178.323 (según safetensors); 56.800 millones contando la tabla n-gram de 20,5B del modelo original |
| Parametros activos | Aproximadamente 3.000 millones por token (3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit, 5-bit, 6-bit y 8-bit según módulo (cuantización afín, redondeo al más cercano, escalas bf16); tabla n-gram a 4-bit con grupos de 32 (5 bits por peso) |
| Idiomas soportados | No disponible en la información proporcionada; la model card muestra pruebas de traducción a español y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más fichero auxiliar `ple-q4.rows` para la tabla n-gram almacenada en SSD |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención híbrida: capas de atención lineal combinadas con capas de atención dispersa, más un indexador de atención. Incorpora proyecciones de residual con compuerta (hyper-connections), un experto compartido y un router con compuerta de experto compartido. La peculiaridad estructural más destacable es la tabla de embeddings n-gram (PLE) de 20.500 millones de parámetros situada en la capa 2: cada token lee 16 filas de esa tabla, de unos 80 bytes cada una.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El modelo original incluye un drafter MTP (multi-token prediction) de 2.000 millones de parámetros para decodificación especulativa, que este build no incluye porque mlx-vlm no lo carga como parte del modelo base.

La cuantización de VisualInference aplica precisión distinta por módulo: expertos enrutados con proyecciones gate/up a 4-bit (grupos de 64, 4,5 bits por peso) y down a 5-bit (5,5 bits por peso) en las capas 2-37; las capas 0, 1, 38 y 39 a 6-bit; proyecciones de atención lineal a 6-bit con entradas de decay y compuerta a 8-bit; proyecciones de atención dispersa e indexador a 8-bit; proyecciones de hyper-connection a 8-bit; experto compartido y router a 8-bit; embedding de tokens a 6-bit y cabeza de salida a 8-bit; torre de visión en bf16 sin cambios. El `config.json` lista los bits de cada módulo.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento activado por defecto (`reasoning_effort="high"`), desactivable con `enable_thinking=False` o reduciendo el esfuerzo de razonamiento.
- Generación de código: la model card verifica la escritura de una función Python para fusionar intervalos solapados, incluyendo el caso de lista vacía.
- Razonamiento aritmético y resolución de problemas verbales: verificado con un problema de cambio monetario (resultado 23, correcto con pensamiento desactivado).
- Comprensión de imagen: entrada de imagen mediante `--image` en la CLI; verificado leyendo el texto "MLX 42" y describiendo formas y colores (círculo rojo a la izquierda, cuadrado azul a la derecha).
- Entrada de video según la descripción del modelo base (texto, imagen y video de entrada, texto de salida).
- Traducción multilingüe: verificado con traducción al español («La biblioteca abre a las nueve de la mañana.») y al chino («图书馆早上九点开门。»).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Modo de pensamiento (thinking) con etiquetas think gestionado por la plantilla de chat.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo genera funciones Python y razona sobre casos límite (lista vacía en la fusión de intervalos) a 48-59 tok/s en un M5 Max de 36 GB, lo que permite iterar en un IDE sin conexión a la nube.
- Análisis de capturas y diagramas: con entrada de imagen y una torre de visión en bf16, puede leer texto en pantalla (verificado con "MLX 42") y describir formas y colores, útil para documentar interfaces o extraer información de mockups.
- Traducción asistida en escritorio: las pruebas de traducción a español y chino indican capacidad multilingüe suficiente para tareas de traducción de frases y documentos cortos en local, sin enviar datos a terceros.
- Razonamiento aritmético y financiero sencillo: resuelve problemas verbales de cambio y sumas con el modo de pensamiento desactivado, adecuado para calculadoras conversacionales o validación de facturas en flujos internos.
- Procesamiento de video para descripción de contenido: el pipeline image-text-to-text del modelo base admite video de entrada, lo que permite generar descripciones o resúmenes de clips en un portátil Apple Silicon.
- Prototipado de asistentes conversacionales privados: al ejecutarse íntegramente en local con MLX, es apto para entornos donde no se permite enviar datos a APIs externas, con la salvedad de que la tabla n-gram se lee del SSD y debe residir en el disco interno.
- Evaluación de cuantizaciones en Apple Silicon: sirve como referencia para comparar builds de 2, 3 y 4 bits del mismo modelo en distintas capacidades de memoria (24, 32 y 36 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la pérdida en held-out frente a bf16 y las puntuaciones de tareas están pendientes ("coming"). Las comprobaciones incluidas son cualitativas y no constituyen benchmarks.

| Comprobacion | Resultado |
|---|---|
| Código: fusión de intervalos | Correcto, maneja la lista vacía |
| Razonamiento: 4 bolígrafos a 3 $ + 3 cuadernos a 5 $, cambio desde 50 $ (23) | 23, correcto (pensamiento desactivado) |
| Traducción a español y chino | Correcta |
| Imagen: leer "MLX 42", nombrar formas y colores | Correcto |

Rendimiento medido en un MacBook Pro (M5 Max, 36 GB), mlx 0.32.5, mlx-vlm 0.8.2 (commit `bb224121`), greedy, prompt corto:

| Build | Mac | En memoria | Tabla n-gram (SSD) | Decodificacion | Memoria pico, prompt corto |
|---|---|---|---|---|---|
| 2bit-24GB | 24 GB | 13,6 GiB | 9,5 GiB | 50-56 tok/s | 13,8 GiB |
| 4bit-36GB (este repo) | 36 GB | 22,0 GiB | 11,9 GiB | 48-59 tok/s | 22,2 GiB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 22,0 GiB de pesos en memoria más 11,9 GiB de tabla n-gram leída del SSD; memoria pico medida de 22,2 GiB con prompt corto.
- Equipo objetivo: Mac con 36 GB de memoria unificada; la guía de 36 GB se deriva de la medición en un M5 Max de 36 GB y no se probó en una máquina de 36 GB según la model card.
- GPU recomendadas: Apple Silicon (M5 Max de 36 GB es la referencia medida); no se mencionan GPUs NVIDIA (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon con 36 GB; el build de 3 bits (24,8 GB) no cabe en un Mac de 32 GB según el autor.
- Opciones de despliegue: mlx-vlm instalado desde el código fuente (rama main, commit `bb224121`), ya que el soporte de Qwen4 y `ple_storage` es más reciente que la versión 0.8.2 de PyPI. CLI `mlx_vlm.generate` o API Python `load`/`generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 48-59 tok/s de decodificación en greedy con prompt corto en M5 Max de 36 GB.
- Almacenamiento: la tabla n-gram debe residir en el SSD interno, donde vive la caché de Hugging Face; macOS puede descartarla de la caché de ficheros bajo presión de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit-36GB (este) | 35,5B (3B activos) + 20,5B n-gram | No disponible | 48-59 tok/s en M5 Max 36 GB; sin benchmarks publicados | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-MLX-3bit-32GB | 35,5B (3B activos) + 20,5B n-gram | No disponible | No disponible | Apache 2.0 | Hugging Face, MLX; no cabe en Mac de 32 GB según el autor |
| Qwen4-35B-A3B-MLX-2bit-24GB | 35,5B (3B activos) + 20,5B n-gram | No disponible | 50-56 tok/s en M5 Max 36 GB | Apache 2.0 | Hugging Face, MLX; objetivo Mac de 24 GB |
| Qwen/Qwen4-35B-A3B (original) | 56,8B (3B activos) | No disponible | No disponible | Apache 2.0 | Hugging Face, pesos completos |

## Limitaciones y advertencias

- La pérdida en held-out frente a bf16 y las puntuaciones de tareas no se han medido todavía; no hay evidencia cuantitativa de la degradación por cuantización.
- La memoria pico se midió en una sola máquina (M5 Max de 36 GB); la recomendación de 36 GB no se validó en un Mac de 36 GB real.
- Los expertos en baja precisión (4 y 5 bits) degradan la calidad; el propio autor recomienda usar un build mayor si hay más memoria disponible.
- La tabla n-gram se lee del SSD y depende de la caché de ficheros de macOS, que puede descartarla bajo presión de memoria, lo que afectaría a la latencia.
- El drafter MTP de 2.000 millones de parámetros no está incluido, por lo que no hay decodificación especulativa acelerada.
- El modo de pensamiento está activado por defecto y consume tokens de `max_tokens`; hay que desactivarlo explícitamente para respuestas directas.
- Requiere instalar mlx-vlm desde el código fuente (rama main), no desde la versión estable de PyPI; riesgo de incompatibilidades con versiones futuras.
- No hay información sobre sesgos conocidos ni sobre el riesgo de alucinación medido en la información proporcionada.
- Idiomas soportados no documentados formalmente; las pruebas de traducción son puntuales y no garantizan cobertura multilingüe amplia.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B.
- Solo funciona en Apple Silicon mediante MLX; no hay soporte documentado para CUDA ni otras plataformas.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/VisualInference/Qwen4-35B-A3B-MLX-4bit-36GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build de 2 bits para 24 GB: https://huggingface.co/VisualInference/Qwen4-35B-A3B-MLX-2bit-24GB
- Build de 3 bits para 32 GB: https://huggingface.co/VisualInference/Qwen4-35B-A3B-MLX-3bit-32GB
- Runtime mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
