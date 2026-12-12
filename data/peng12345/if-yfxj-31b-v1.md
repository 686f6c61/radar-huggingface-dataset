# peng12345/IF-YFXJ-31B-v1

## Resumen

IF-YFXJ-31B-v1 es un modelo de decisión construido por el autor peng12345 mediante fusión ponderada de cinco checkpoints de la familia Gemma 4 31B instruction-tuned. No es un modelo generativo de propósito general: su función es emitir decisiones tipadas (choice, entre otras) sobre un texto o una imagen aportada, devolviendo probabilidades normalizadas sobre un conjunto de opciones definido en la petición. La arquitectura subyacente es un transformer de 31.273.086.512 parámetros con backbone en BF16, atención empaquetada y un límite de 32.768 tokens con hasta ocho imágenes en línea.

La innovación principal reside en el mecanismo de lectura: el runtime incluido renderiza la petición en el formato entrenado y lee la posición de respuesta, aplicando un readout independiente en FP32 de 255 opciones y un soft cap de logits. Las capas de atención global pueden atender de forma bidireccional dentro del prompt visible, mientras que las capas de ventana deslizante permanecen causales. El modelo se distribuye con un servicio HTTP propio (`/v1/systemone`) que gestiona el formato, la normalización y la devolución de probabilidades bajo los identificadores de opción de la petición.

Es relevante por su enfoque poco habitual: en lugar de generar texto libre, convierte un modelo de 31B en un clasificador/decisor con salida probabilística estructurada, pensado para enrutamiento, triaje y decisiones con criterios explícitos. El repo ocupa 62,6 GB, requiere una GPU de 80 GB y se publica bajo licencia Apache 2.0, aunque el modelo base Gemma 4 31B IT tiene sus propias condiciones que deben respetarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 31B) con atención híbrida: capas globales bidireccionales en el prompt visible y capas de ventana deslizante causales |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (el servicio publicado usa backbone BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (sujeta además a las condiciones del modelo base google/gemma-4-31B-it) |
| Formato de pesos | safetensors (32 shards de backbone más readout) |
| Pipeline | image-text-to-text |
| Imagenes en linea | hasta 8 |
| Readout | 255 opciones independiente en FP32 con soft cap de logits |
| Tamano del repo | 62,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 31B instruction-tuned y se construye por fusión ponderada de cinco checkpoints: pesos de la familia Gemma 4 31B IT, incluyendo contribuciones de Munku y Cerno, y tres checkpoints ajustados para decisión, dos de los cuales derivan de Karpo. La fusión produce un backbone de 31B parámetros más un readout independiente en FP32 de 255 opciones que se aplica sobre la posición de respuesta.

El entrenamiento está orientado a la tarea de decisión, no a la generación libre. El runtime renderiza la petición en el formato entrenado y lee la respuesta en una posición concreta, aplicando después el readout y el soft cap de logits antes de normalizar sobre las opciones aportadas. La atención combina capas globales que pueden atender bidireccionalmente dentro del prompt visible con capas de ventana deslizante que permanecen causales. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Emisión de decisiones tipadas sobre texto o imagen, con salida de probabilidades normalizadas bajo los identificadores de opción de la petición.
- Soporte de preguntas de tipo choice con instrucciones y criterios explícitos (por ejemplo, enrutamiento de tickets entre equipos).
- Procesamiento de hasta ocho imágenes en línea junto con el estado textual.
- Ventana de contexto de 32.768 tokens, adecuada para prompts largos con criterios extensos.
- Servicio HTTP compatible con endpoints (`endpoints_compatible`) y endpoint propio `/v1/systemone`.
- Evaluación mediante la suite Decision Index 0.3 con runner HTTP oficial.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, thinking mode, audio ni multilingüismo explícito.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y un conjunto de opciones (billing, returns, support técnico) y devuelve la probabilidad de cada una, permitiendo umbrales de confianza para escalado humano.
- Triaje de incidencias con imagen: al aceptar hasta ocho imágenes, puede clasificar capturas de error, facturas dañadas o productos defectuosos junto con la descripción textual.
- Clasificación con criterios de negocio: las instrucciones y criterios se incluyen en la petición, de modo que el mismo modelo sirve para distintas políticas sin reentrenar, cambiando solo las opciones.
- Moderación y etiquetado de contenido: la salida probabilística permite fijar umbrales y auditar la distribución de decisiones en lugar de depender de texto generado.
- Evaluación comparativa de decisores: la suite Decision Index 0.3 y el runner HTTP oficial permiten medir el modelo frente a otros decisores sobre el mismo conjunto congelado.
- Decisión en pipelines automatizados: el servicio local en `127.0.0.1:8255` con endpoints de salud y decisión se integra en flujos internos que necesitan una respuesta estructurada y verificable.
- Investigación sobre fusión de checkpoints: al publicarse los shards y el script de ensamblado con verificación SHA-256, sirve como referencia reproducible para estudiar fusiones ponderadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la suite Decision Index 0.3 y a los artefactos públicos de resultados, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 63 GB en disco y un backbone BF16 que requiere una GPU de 80 GB según el autor.
- GPU recomendada: una NVIDIA de 80 GB (A100 80GB o H100 80GB) con driver compatible con CUDA 13.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) con el runtime publicado en BF16.
- Entorno declarado: Linux x86-64, Python 3.12, PyTorch 2.13.0+cu130 y Transformers 5.17.0.
- Estrategias de carga: `WEIGHT_LOAD_STRATEGY=eager` (por defecto, carga secuencial de shards) o `mmap` (ruta estándar de Transformers).
- Despliegue: servicio HTTP propio en `127.0.0.1:8255` con variables `PORT`, `HOST` y `GPU_ID`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluación permite hasta 1.800 segundos por petición en entradas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IF-YFXJ-31B-v1 | 31,27B | 32.768 | Decisión tipada con readout de 255 opciones | apache-2.0 (+ condiciones Gemma 4) | Hugging Face, runtime propio |
| google/gemma-4-31B-it | 31B (no confirmado en la información) | no disponible | Generación multimodal instruction-tuned | condiciones Gemma 4 | Hugging Face |
| Karpo decision 31B | no disponible | no disponible | Decisión (checkpoint de origen) | no disponible | Hugging Face |
| Cerno 31B v1 | no disponible | no disponible | Base de la fusión | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para decidir entre opciones aportadas, no para generar texto libre; usarlo como generador produciría salidas no alineadas con su entrenamiento.
- No se documentan idiomas soportados; el rendimiento fuera del inglés es incierto.
- No hay información sobre sesgos, tasas de alucinación ni calibración de las probabilidades devueltas.
- La licencia apache-2.0 del artefacto no exime de cumplir las condiciones del modelo base google/gemma-4-31B-it, que pueden restringir el uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.
- La fusión de cinco checkpoints con dos derivados de Karpo implica que las condiciones de licencia de esas fuentes deben revisarse en los avisos adjuntos.
- Requiere hardware de 80 GB y un stack muy específico (CUDA 13, PyTorch 2.13, Transformers 5.17), lo que limita su portabilidad.
- El límite de 1.800 segundos por petición en evaluación sugiere latencias altas en entradas largas, poco adecuadas para servicios interactivos de baja latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peng12345/IF-YFXJ-31B-v1
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Munku: https://huggingface.co/plantwaterer/munku/tree/05c1f7ab38cb2dabe8c7e21775fd5460ab2ac0f4
- Cerno: https://huggingface.co/apertixai/cerno-31b-v1/tree/cc9f8ec83ef2b0131db079c8feac147614ae9d9d
- Karpo: https://huggingface.co/MachinePulseAI/karpo-decision-31B/tree/1058445af377a288a9f0100adae06bd577ef9ce2
- Kit de evaluación Decision Index: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d#quickstart-local
- Resultados públicos: https://huggingface.co/datasets/peng12345/IF-YFXJ-31B-v1-decision-index-results
