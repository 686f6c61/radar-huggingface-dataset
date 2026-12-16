# pratikgx/NVIDIA-Nemotron-3.5-Decision-8B-mlx-4bit

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B es un modelo de decisión de 8.490 millones de parámetros (denso) desarrollado por NVIDIA sobre la arquitectura Ministral 3, con una ventana de contexto de 128.000 tokens. A diferencia de un modelo conversacional, está diseñado para recibir un estado (`state`) junto con una pregunta y devolver una decisión en un único pase hacia delante: una opción elegida, una probabilidad binaria sí/no o una puntuación de rúbrica.

La versión aquí documentada es una conversión no oficial a MLX en cuantización de 4 bits (grupo de 64, 4,5 bits por peso en total, 4,78 GB en disco) realizada por el usuario pratikgx para Apple Silicon a partir del checkpoint BF16 original de NVIDIA. No está respaldada ni afiliada a NVIDIA.

Su relevancia radica en que cubre una categoría poco habitual —clasificación y enrutamiento de decisiones con atención completamente bidireccional— y lo hace con un coste de inferencia de un solo pase, lo que la hace adecuada para routing de herramientas, políticas de seguridad y evaluación con rúbricas en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3 (transformer denso) con atención completamente bidireccional y lectura de logits en un token de readout especial |
| Parametros totales | 8,49 B (8.490 millones, denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | 4 bits affine, grupo de 64 (4,5 bits por peso en total); el checkpoint original está en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW 1.1 (modelo base NVIDIA); repositorio derivado bajo la misma licencia |
| Formato de pesos | safetensors en formato MLX (`mlx`), 4,78 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Ministral 3 con 8,49 B de parámetros y 128.000 tokens de contexto. La innovación principal es que sustituye la generación autoregresiva por una lectura de decisión: el modelo procesa el estado y la pregunta con **atención bidireccional completa** (sin máscara causal) y extrae los logits en un token de readout especial para calcular la probabilidad de cada opción candidata. Esto permite resolver una decisión en un único pase hacia delante, con un coste de latencia proporcional a la longitud de la lectura y no al número de tokens generados.

El repositorio incluye los ficheros de referencia de NVIDIA sin modificar (`decision_utils.py`, `decision_attention.py`, `modeling_nemotron_decision.py`, `decision.json`, `decision_template.jinja`), lo que permite reproducir exactamente el comportamiento del modelo original. La conversión MLX se realizó con `mlx-lm 0.32.2` sobre MLX 0.32.4, con el comando `mlx_lm convert --q-bits 4 --q-group-size 64 --dtype bfloat16`, partiendo directamente del checkpoint BF16 original y sin cuantizaciones intermedias de la comunidad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación de decisiones en un solo pase: elección de una opción entre varias, probabilidad binaria sí/no y puntuación de rúbrica.
- Enrutamiento de herramientas (*tool choice*) y selección de políticas.
- Evaluación de seguridad y clasificación de urgencia.
- Razonamiento sobre contextos largos: la model card reporta pruebas de *needle-in-a-log* a ~4K y ~16K tokens.
- Atención bidireccional completa, lo que permite que la decisión dependa de información situada después de la pregunta en la secuencia.
- Capacidad de seguir instrucciones de formato mediante plantilla Jinja (`decision_template.jinja`).
- No es un modelo de chat: no debe usarse con generación autoregresiva causal.

## Casos de uso

- **Enrutamiento de herramientas en agentes**: dado un estado de conversación y una lista de herramientas disponibles, el modelo devuelve directamente qué herramienta invocar. Al resolverse en un pase y con 128K de contexto, es adecuado para agentes con historiales largos.
- **Clasificación de seguridad y moderación**: evaluación binaria sí/no de contenido o de acciones propuestas dentro de un pipeline de moderación, con la ventaja de que la atención bidireccional captura señales de contexto posteriores a la consulta.
- **Evaluación automática con rúbricas**: puntuación de respuestas generadas por otros modelos según criterios definidos en el estado, útil en pipelines de evaluación de calidad.
- **Detección de urgencia en triaje**: clasificación de tickets o mensajes entrantes en niveles de urgencia, con latencia de 0,32 s para lecturas de 512 tokens en Apple M5 Pro.
- **Recuperación sobre documentos largos**: las pruebas de *needle-in-a-log* a 4K y 16K tokens muestran que el modelo puede localizar información relevante en contextos extensos y emitir una decisión sobre ella.
- **Selección de políticas en sistemas de recomendación o control**: elegir entre opciones discretas de política dado un estado estructurado, aprovechando la lectura de logits de opciones candidatas.
- **Filtrado previo en pipelines RAG**: decidir si un documento recuperado es relevante para la consulta antes de pasarlo a un modelo generador, reduciendo coste y latencia aguas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye una verificación de la conversión MLX frente al código PyTorch de NVIDIA y mediciones de velocidad y memoria en un Apple M5 Pro (64 GB, macOS 27.2.1, MLX 0.32.4, mlx-lm 0.32.2, mediana de 3 ejecuciones tras 1 calentamiento):

| Longitud de lectura (tokens) | Latencia por decisión (mediana de 3) | Tokens de prompt/s | Memoria pico MLX (GB) |
|---|---|---|---|
| 512 | 0,32 s | 1.611 | 5,4 |
| 4.105 | 2,93 s | 1.399 | 5,8 |
| 16.417 | 16,61 s | 989 | 6,9 |
| 32.666 | 46,95 s | 696 | 8,9 |

Verificación de la conversión frente a la referencia PyTorch (transformers 5.27.1, torch 2.15.0, MPS, BF16) sobre 36 decisiones fijas (30 de routing corto, elección de herramienta, política, seguridad y urgencia, más 6 de *needle-in-a-log* a ~4K y ~16K tokens):

| Métrica | Resultado |
|---|---|
| Misma respuesta elegida que la referencia PyTorch | 36/36 |
| Mayor diferencia en probabilidad de una opción | 0,1890 |
| Media de los máximos por ítem | 0,0083 |
| Precisión frente a respuestas esperadas manuales (decisiones cortas) | 29/30 |
| Precisión frente a respuestas esperadas manuales (needles) | 6/6 |

La propia model card advierte de que esta verificación es un chequeo de cordura y no una evaluación comparable con los Decision Index publicados por NVIDIA, que se midieron sobre el checkpoint NVFP4 en modo throughput en GPU NVIDIA.

## Requisitos de hardware

- **VRAM/memoria estimada**: 4,78 GB de pesos en disco en 4 bits; memoria pico MLX medida de 5,4 GB a 512 tokens de lectura y 8,9 GB a 32.666 tokens (incluye pesos y activaciones).
- **GPU recomendadas**: el formato es MLX, orientado a Apple Silicon (medido en Apple M5 Pro con 64 GB). No hay datos de despliegue en GPU NVIDIA para esta conversión concreta.
- **¿Cabe en GPU de consumo?**: sí en Apple Silicon con al menos 16 GB de memoria unificada para lecturas cortas; para lecturas de 32K tokens se recomienda 16 GB o más (pico medido de 8,9 GB).
- **Opciones de despliegue**: `mlx-lm` (0.32.2 o superior) sobre MLX 0.32.4; es necesario usar `decide_example.py` o una integración que ejecute las capas Ministral 3 sin máscara causal. **No** usar `mlx_lm.generate`, que aplica máscara causal y produce respuestas incorrectas. Para el checkpoint original BF16 en GPU NVIDIA se usaría el código de referencia de NVIDIA (`decision_utils.py`).
- **Latencia y throughput**: 0,32 s por decisión a 512 tokens, 2,93 s a 4.105 tokens, 16,61 s a 16.417 tokens y 46,95 s a 32.666 tokens; throughput de prompt de 1.611, 1.399, 989 y 696 tokens/s respectivamente, en Apple M5 Pro.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. La model card menciona los orígenes del modelo base: `nvidia/Nemotron-Labs-Diffusion-8B` (licencia NVIDIA Nemotron Open Model License) y `mistralai/Ministral-3-8B-Instruct-2512-BF16` (Apache 2.0), pero no ofrece comparativas de rendimiento frente a ellos ni frente a otros modelos de decisión.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B (BF16) | 8,49 B denso | 128K | Decisión/clasificación | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| pratikgx/NVIDIA-Nemotron-3.5-Decision-8B-mlx-4bit | 8,49 B denso (4 bits) | 128K | Decisión/clasificación | OpenMDW 1.1 | Hugging Face (conversión no oficial) |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8 B aprox. | no disponible | Chat/instrucciones | Apache 2.0 | Hugging Face |
| nvidia/Nemotron-Labs-Diffusion-8B | no disponible | no disponible | no disponible | NVIDIA Nemotron Open Model License | Hugging Face |

## Limitaciones y advertencias

- **No es un modelo de chat**: no debe usarse con generación autoregresiva (`mlx_lm.generate` aplica máscara causal y da respuestas incorrectas). Requiere ejecución con atención sin máscara y lectura de logits en el token de readout.
- **Conversión no oficial**: el repositorio no está respaldado ni afiliado a NVIDIA; la precisión puede diferir del checkpoint original (diferencia máxima observada de 0,1890 en probabilidad de opción frente a la referencia PyTorch).
- **Solo inglés**: el modelo está etiquetado únicamente para `en`; no hay soporte multilingüe documentado.
- **Riesgo de alucinación y errores de clasificación**: la verificación manual reporta 29/30 en decisiones cortas, por lo que existe una tasa de error no despreciable en producción.
- **Latencia creciente con la longitud**: a 32K tokens la latencia alcanza 46,95 s por decisión en Apple M5 Pro, lo que puede ser inviable para aplicaciones interactivas.
- **Licencia OpenMDW 1.1**: permite usar, modificar y redistribuir los materiales del modelo, pero obliga a conservar una copia del acuerdo y los avisos de origen originales al distribuir cualquier parte. Revisar las obligaciones de atribución antes de uso comercial.
- **Sin datos de entrenamiento ni de sesgos**: no se dispone de información sobre la composición del dataset, sesgos conocidos ni procesos de alineación (RLHF/DPO).
- **Alcance de los benchmarks**: las mediciones de velocidad corresponden a un único hardware (Apple M5 Pro, 64 GB) y no son extrapolables a otras configuraciones; los Decision Index de NVIDIA se midieron en NVFP4 sobre GPU NVIDIA y no son comparables con esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pratikgx/NVIDIA-Nemotron-3.5-Decision-8B-mlx-4bit
- Modelo base (NVIDIA, BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Dataset con datos de benchmark y scripts: https://huggingface.co/datasets/pratikgx/nemotron-3.5-decision-8b-m5-pro-mac-mini-bench
- Origen mencionado en NOTICE: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-8B
- Origen mencionado en NOTICE: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
