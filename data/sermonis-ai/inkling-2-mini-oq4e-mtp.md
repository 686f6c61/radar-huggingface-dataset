# sermonis-ai/Inkling-2-Mini-oQ4e-mtp

## Resumen

Inkling-2-Mini-oQ4e-mtp es una cuantización de precisión mixta en formato MLX del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario sermonis-ai. El modelo original es un transformer con arquitectura de mezcla de expertos (MoE) de 26.388 millones de parámetros totales y 3.400 millones activos por token, con una ventana de contexto de 1 millón de tokens y capacidad nativa de procesamiento de imagen y texto. Esta versión está pensada para ejecutarse en Apple Silicon mediante la librería oMLX.

La cuantización emplea el esquema oQ4e con imatrix, que combina NVFP4 de grupo 16 y cuantización afín de 4 y 8 bits según el módulo, alcanzando 4,890 bits efectivos por peso y un tamaño de 16,212 GB en los shards principales más 0,636 GB del borrador DSpark, para un total de 16,847 GB. El resultado cabe en equipos con memoria unificada de 32 GB o superior, lo que permite desplegar un modelo de 26B con contexto de un millón de tokens en hardware de consumo de Apple.

Su relevancia actual reside en que preserva intacto el cabezal de decodificación especulativa DSpark (mtp.safetensors) del lanzamiento original, copiado byte a byte, lo que permite acelerar la decodificación sin alterar la salida greedy. Además, mantiene el codificador de visión en BF16 sin cuantizar, conservando las capacidades multimodales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de bucle (24 capas almacenadas, 12 centrales aplicadas 3 veces por token, 48 aplicaciones de capa) |
| Parametros totales | 26.388.646.400 (26,4B) |
| Parametros activos | 3,4B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | oQ4e de precisión mixta: NVFP4 grupo 16 (expertos, capas 0-19), afín 4 bits grupo 64 (expertos, capas 20-23), afín 8 bits grupo 64 (proyecciones de atención, embedding, cabeza), BF16 (codificador de visión), FP32 (router, controladores de bucle, queries de residual de atención, escalas NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); 1.098 tensores principales (780 BF16, 106 U32 empaquetados NVFP4, 172 F32, 40 U8) más 422 tensores BF16 del codificador de visión |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 128 expertos enrutados y activación top-8. Su rasgo arquitectónico distintivo es el esquema de bucle: almacena 24 capas, pero las 12 centrales se aplican tres veces por token, lo que resulta en 48 aplicaciones de capa por paso de decodificación. Esta repetición de capas permite aumentar la profundidad efectiva sin incrementar el número de parámetros almacenados. El modelo es nativamente multimodal, con un codificador de visión de 318.256.128 parámetros que en esta cuantización se conserva íntegro en BF16.

La cuantización se realizó con oMLX oQ4e usando los argumentos `oq_level=4`, `group_size=64`, `text_only=False`, `preserve_mtp=True`, `enhanced=True`, `imatrix_num_samples=128`, `imatrix_seq_length=512` y `dtype=bfloat16`. La matriz de importancia (imatrix) se calculó con 128 muestras de 512 tokens para guiar la asignación de precisión. El borrador DSpark de 3 capas (635.801.416 bytes, 54 tensores, `block_size=8`, `markov_rank=256`, `markov_head_type="rnn_hidden"`, taps de contexto en [5, 23, 41, 48]) se copió byte a byte con SHA-256 verificado y nunca se cuantiza. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con ventanas de hasta 1 millón de tokens.
- Procesamiento de imagen y texto de forma nativa (pipeline image-text-to-text), con codificador de visión sin cuantizar.
- Decodificación especulativa mediante el cabezal DSpark MTP, con salida greedy idéntica a la decodificación sin borrador (verificado 5/5 prompts en profundidad adaptativa 7, profundidad fija 3 y ambas dtypes de activación).
- Ajuste de precisión de activaciones entre BF16 y FP16 según la carga de trabajo: BF16 rinde un 1,3% más en decodificación y FP16 aproximadamente un 13% más en prefill.
- Servicio concurrente con planificador de hasta 8 peticiones simultáneas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo en Mac: el modelo puede mantener conversaciones multi-turno con documentos extensos gracias a su ventana de 1 millón de tokens, ejecutándose localmente en un M2 Max con 96 GiB de memoria unificada.
- Análisis de documentos con imágenes: al conservar el codificador de visión en BF16, permite extraer información de capturas, diagramas o páginas escaneadas combinadas con texto en un mismo prompt.
- Generación de código en local para desarrolladores con Apple Silicon: con 3,4B parámetros activos y decodificación de aproximadamente 39-45 tok/s en un M2 Max, resulta viable para autocompletado y revisión de código en el propio equipo sin conexión.
- Servicio concurrente en estación de trabajo: con el planificador configurado a 8 peticiones simultáneas, el rendimiento agregado escala hasta 1,69 veces respecto a una sola petición usando FP16 en activaciones (75,7 tok/s agregados frente a 44,8 tok/s).
- Procesamiento por lotes de prompts largos: la combinación de FP16 en activaciones y MTP desactivado maximiza el prefill (113,7 tok/s con MTP adaptativo en FP16), adecuada para tareas de resumen o clasificación sobre documentos extensos.
- Evaluación e investigación de cuantización: el repositorio documenta con detalle el esquema oQ4e, los argumentos del cuantizador y las pruebas T1-T6, lo que lo convierte en una referencia útil para estudiar el impacto de la precisión mixta en modelos MoE con bucle.

## Benchmarks y rendimiento

Rendimiento medido en un Apple M2 Max (96 GiB) con oMLX 0.8.4, 5 prompts de código de 512 tokens, decodificación greedy:

| Configuracion | Decode tok/s | Prefill tok/s | Exactitud |
|---|---:|---:|---|
| MTP off, activaciones BF16 | 39,12 | 96,7 | baseline |
| MTP adaptativo profundidad 7, BF16 | 37,69 | 109,7 | 5/5 idéntico |
| MTP fijo profundidad 3, BF16 | 31,22 | 109,4 | 5/5 idéntico |
| MTP off, activaciones FP16 | 38,61 | 109,4 | baseline |
| MTP adaptativo profundidad 7, FP16 | 36,67 | 113,7 | 5/5 idéntico |

Rendimiento agregado con peticiones concurrentes (512 tokens, planificador con tope de 8):

| Configuracion | 1x | 2x | 4x | 8x | 8x vs 1x |
|---|---:|---:|---:|---:|---:|
| MTP off, BF16 | 42,7 | 51,0 | 62,6 | 70,4 | 1,65x |
| MTP adaptativo profundidad 7, BF16 | 37,5 | 47,4 | 59,0 | 62,4 | 1,66x |
| MTP off, FP16 | 44,8 | 52,5 | 64,7 | 75,7 | 1,69x |

La decodificación por petición cae de aproximadamente 43-46 tok/s con 1 petición a 9-10 tok/s con 8. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria: 16,847 GB de pesos en total (16,212 GB de shards principales más 0,636 GB del borrador DSpark). Se recomienda un equipo con al menos 32 GB de memoria unificada; las mediciones se realizaron en un M2 Max con 96 GiB.
- GPU: exclusivamente Apple Silicon (M1, M2 y posteriores) mediante la librería MLX. No es compatible con CUDA ni con GPUs NVIDIA.
- Compatibilidad con hardware de consumo: sí, en Mac con chip de la serie M y memoria unificada suficiente. El perfil recomendado para M1/M2 es `mtp_enabled: false` y `activation_fp16_enabled: true` para servicio concurrente.
- Runtime mínimo: oMLX 0.8.3. En 0.8.2 la ruta MTP no es greedy-exacta y las activaciones FP16 devuelven logits no finitos; ambos problemas se corrigen en 0.8.3 (issues #5531 y #5523). Las cifras de rendimiento se midieron en 0.8.4, que es entre un 5% y un 15% más rápido en decodificación y entre un 23% y un 48% más rápido en prefill que 0.8.3.
- Opciones de despliegue: oMLX (servidor con planificador de hasta 8 peticiones concurrentes). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato es MLX.
- Latencia y throughput: 39-45 tok/s en decodificación de una sola petición y 96,7-113,7 tok/s en prefill en M2 Max. En M3 o posterior es necesario volver a medir `mtp_enabled`, ya que las notas de la versión 0.8.4 reportan ganancias de MTP en M5.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ4e-mtp (esta ficha) | 26,4B / 3,4B | 1M | Apache 2.0 | MLX, Apple Silicon, 4,890 bpw | Cuantización oQ4e con MTP preservado |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B / 3,4B | 1M | Apache 2.0 | safetensors BF16, requiere más memoria | Modelo original sin cuantizar |
| Alternativas MLX de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |
| Alternativas MoE multimodales de 20-30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- Exclusividad de plataforma: requiere Apple Silicon y la librería MLX; no puede desplegarse en GPUs NVIDIA ni en servidores x86 convencionales.
- Dependencia estricta de versión: con oMLX 0.8.2 la ruta MTP produce salidas no exactas y las activaciones FP16 generan logits no finitos. Es obligatorio usar 0.8.3 o superior.
- En M1/M2, activar MTP reduce el throughput de una sola petición entre un 3,7% (BF16) y un 5,0% (FP16) en prompts orientados a generación; solo compensa en prefill o en cargas con muchas peticiones concurrentes en hardware más reciente.
- La profundidad fija 3 del MTP es notablemente más lenta que la adaptativa (31,22 frente a 37,69 tok/s); si se activa MTP, debe usarse el controlador adaptativo.
- Las mediciones están acotadas a M2 Max y a 5 prompts de código; no hay datos de calidad (MMLU, HumanEval, GSM8G) que permitan comparar la degradación introducida por la cuantización de 4,890 bits.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingüe uniforme.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y citar adecuadamente el trabajo original de Thinking Machines.
- El borrador DSpark nunca se cuantiza y se copia byte a byte; cualquier modificación del mismo invalida la garantía de salida greedy idéntica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sermonis-ai/Inkling-2-Mini-oQ4e-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Issues de oMLX referenciados: #5523, #5528, #5531 (no se dispone de URL directa en la información proporcionada)
- Paper, blog, repositorio de código y demo: no disponible en la información proporcionada.
