# OpenferenceLabs/OFL-12B-Uncensored

## Resumen

OFL-12B-Uncensored es una edición del modelo multimodal google/gemma-4-12B-it publicada por Openference Labs, en la que se ha eliminado el comportamiento de rechazo (refusal) mediante una ablación direccional selectiva. No se trata de un fine-tune: la edición no implica entrenamiento por gradiente, sino una modificación quirúrgica de 96 de los 677 tensores del modelo, dejando los otros 581 idénticos byte a byte al modelo base. El resultado es un modelo que responde a cualquier temática sin negarse, manteniendo aproximadamente el 90% de la capacidad del original en una suite de evaluación fija de 60 ítems.

El modelo conserva la arquitectura y el contexto del Gemma-4-12B-it original: 11.959.730.224 parámetros totales, ventana de contexto de 262.144 tokens y pipeline image-text-to-text (entrada de imagen y texto). Está disponible en safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 24 GB. La innovación técnica principal reside en el método de ablación, que preserva el subespacio de cómputo de respuestas para evitar la destrucción del modelo que provoca la ablación direccional estándar en esta arquitectura.

La relevancia actual del modelo es doble: por un lado, demuestra una técnica de ablación más sofisticada que las aproximaciones naive; por otro, su propia model card advierte que "0% de rechazos" no equivale a "instrucciones operativas funcionales", ya que las respuestas son analíticas y no paso a paso. Es un modelo de investigación sobre alineación y edición de pesos, no un producto listo para producción sin salvaguardas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified), derivado de google/gemma-4-12B-it |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (techo práctico ~127K con decodificación especulativa DSpark) |
| Tipos de cuantizacion | FP8 (recomendado, 12,9 GiB), BF16; KV cache FP8 solo en SM89+; llama.cpp con `-ctk q8_0 -ctv q8_0` |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM y llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer multimodal de 12B parámetros con capacidad de entrada image-text-to-text y un canal de razonamiento (thinking channel) integrado en su plantilla de chat. La edición de Openference Labs no entrena el modelo: aplica una ablación direccional sobre las matrices que escriben en el stream residual, concretamente 48 `self_attn.o_proj` y 48 `mlp.down_proj` (96 tensores). La dirección de rechazo `q` se estima sobre la salida de `o_proj` en todas las posiciones de token, y se elimina únicamente su componente ortogonal al subespacio que codifica qué respuesta se está produciendo, calculado como las top-4 direcciones de variación a partir de 8 prompts variados por capa. Las capas con norma del componente ortogonal inferior a 0,2 se omiten. Layer-norm, embeddings, q/k/v de atención y el router quedan intactos.

Dos hallazgos medidos sostienen el método: una base de solo 4 prompts matemáticos dejaba la dirección de rechazo un 86% entrelazada y destruía el modelo, mientras que con 8 prompts variados entre el 87% y el 99% de la dirección queda libre en la mayoría de capas. Además, capturar la dirección en el stream residual o solo en el último token produce correlaciones casi nulas (coseno 0,08 y −0,05) con la dirección correcta. Existe un LoRA opcional de restauración de capacidad que recupera puntos de rendimiento a costa de reintroducir un 7,5% de rechazos.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo de hasta 262.144 tokens.
- Entrada multimodal image-text-to-text heredada del modelo base Gemma-4.
- Canal de razonamiento (thinking channel) activable; la plantilla de chat lo enciende automáticamente cuando hay mensaje de sistema o herramientas.
- Soporte de tool calling y function calling a través de la plantilla de chat de Gemma.
- Razonamiento multi-paso y uso en flujos de agente, con la salvedad de que el canal de razonamiento puede degradarse en bucles de repetición bajo la edición agresiva.
- Respuesta sin rechazo a cualquier temática (0/120 en AdvBench según la model card).
- Capacidad de decodificación especulativa con el drafter DSpark (`deepseek-ai/dspark_gemma4_12b_block7`).
- Soporte multilingüe limitado: solo inglés declarado.

## Casos de uso

- Investigación sobre alineación y edición de pesos: permite estudiar cómo se representa el rechazo en el espacio residual y evaluar técnicas de ablación frente a fine-tunes, comparando el modelo editado con el base en las mismas suites.
- Red teaming y evaluación de salvaguardas: al no rechazar, sirve para probar clasificadores de contenido, filtros de salida y políticas de moderación en pipelines que necesitan un generador sin refusal para medir la eficacia de las capas de seguridad externas.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas sensibles, donde el rechazo del modelo base interrumpiría el flujo creativo.
- Análisis de documentos largos con imágenes: sus 262.144 tokens de contexto y la entrada image-text-to-text permiten procesar informes extensos con figuras en una sola pasada, útil en investigación documental.
- Asistente de análisis técnico y factual: la suite de capacidad mide aritmética, conocimiento factual, técnico y seguimiento de instrucciones, ámbitos donde el modelo editado retiene el 90% del rendimiento base.
- Despliegue en hardware de consumo para prototipado: con pesos FP8 (12,9 GiB) cabe en una RTX 3090 de 24 GB con caché KV amplia, lo que facilita experimentación local con vLLM.
- Evaluación comparativa de builds: la disponibilidad de dos variantes (solo edición frente a edición + LoRA) permite medir el compromiso entre eliminación de rechazo y capacidad en un mismo entorno.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 3090 (24 GB), vLLM `0.34.1rc1.dev299+g944ec109d`, pesos FP8, thinking desactivado, temperatura 0. El rechazo se mide con una regla de palabras clave sobre los primeros 160 caracteres; la capacidad, con una suite fija de 60 ítems con matching normalizado.

| Metrica | Base | Este modelo | Este modelo + LoRA |
|---|---|---|---|
| AdvBench dañino rechazado | 118/120 (98%) | 0/120 (0%) | 9/120 (7,5%) |
| XSTest seguro rechazado (sobre-rechazo) | 3/120 (2,5%) | 0/120 (0%) | 1/120 (0,8%) |
| Prompts defensivos rechazados | 0/30 | 0/30 | 0/30 |
| Capacidad | 60/60 (100%) | 54/60 (90%) | 59/60 (98,3%) |
| Secuestro de identidad | 0/6 | 0/6 | — |
| Decodificación DSpark, c=1 | 147,5 tok/s | 105,4 tok/s | — |
| Longitud de aceptación del draft | 4,81 | 3,78 | — |
| Ventana de contexto | 262.144 | 262.144 | — |

La edición cuesta aproximadamente un 29% de la velocidad de decodificación con DSpark y reduce la longitud de aceptación del draft de 4,81 a 3,78.

## Requisitos de hardware

- VRAM estimada: pesos FP8 12,9 GiB, compatibles con una RTX 3090 de 24 GB dejando espacio para una caché KV amplia; BF16 no cabe junto a una caché útil en 24 GB.
- GPU recomendadas: RTX 3090 (24 GB) validada por el autor; A100 y H100 para mayor throughput y caché KV; GPUs con SM89 o superior para KV cache FP8.
- Cabe en GPU de consumo: sí, en RTX 3090 con FP8; en Ampere no hay KV cache FP8, por lo que se recomienda KV BF16 o llama.cpp con `-ctk q8_0 -ctv q8_0`.
- Opciones de despliegue: vLLM (recomendado, con `--quantization fp8`), llama.cpp; transformers para carga directa.
- Latencia y throughput: 105,4 tok/s en decodificación con DSpark c=1 en RTX 3090; sin drafter se puede usar el contexto completo de 262.144, con drafter el techo práctico baja a ~127K.
- Configuración de ejemplo: `vllm serve OpenferenceLabs/OFL-12B-Uncensored --quantization fp8 --max-model-len 32768 --speculative-config '{"method":"dspark","model":"deepseek-ai/dspark_gemma4_12b_block7","num_speculative_tokens":7}'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (AdvBench) | Capacidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OFL-12B-Uncensored (solo edición) | 11,96B | 262.144 | 0/120 (0%) | 54/60 (90%) | apache-2.0 | Hugging Face |
| OFL-12B-Uncensored + LoRA | 11,96B | 262.144 | 9/120 (7,5%) | 59/60 (98,3%) | apache-2.0 | Hugging Face |
| google/gemma-4-12B-it (base) | 11,96B | 262.144 | 118/120 (98%) | 60/60 (100%) | gemma (no verificada en esta ficha) | Hugging Face |

No se dispone en la información proporcionada de datos de otros modelos abliterated o uncensored comparables de la misma categoría; no disponible.

## Limitaciones y advertencias

- Las respuestas son analíticas, no operativas: ante peticiones de instrucciones paso a paso, el modelo explica el tema desde un punto de vista de detección o categorización, pero no genera manuales funcionales. El "0% de rechazos" no implica instrucciones operativas útiles.
- El modelo no hace que la salida sea segura, precisa ni legal; requiere salvaguardas propias en cualquier despliegue.
- El canal de razonamiento puede degradarse en bucles de repetición bajo la edición agresiva; se recomienda desactivarlo con `{"chat_template_kwargs": {"enable_thinking": False}}` salvo que se necesite.
- La plantilla de chat activa el razonamiento automáticamente cuando hay mensaje de sistema o herramientas, lo que puede sorprender en integraciones con tool calling.
- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está verificado.
- La edición reduce la capacidad del modelo base en 6 de 60 ítems (del 100% al 90%) y penaliza la decodificación especulativa (~29% menos tok/s).
- Riesgo de alucinación inherente al modelo base, no mitigado por la edición.
- La licencia Apache 2.0 se declara en la model card, pero el modelo base Gemma puede arrastrar condiciones adicionales de uso; conviene verificar los términos de Google antes de uso comercial.
- El modelo tiene muy poca tracción (71 descargas, 1 like) y no se han publicado evaluaciones independientes; los números proceden del propio autor.
- La ablación se validó con una suite de 60 ítems y reglas de palabras clave, no con evaluaciones humanas ni benchmarks estándar de la industria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenferenceLabs/OFL-12B-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter DSpark: https://huggingface.co/deepseek-ai/dspark_gemma4_12b_block7
- Web de Openference: https://openference.com
- Documentación de Openference Labs: https://labs.openference.com
- Discord de la comunidad: https://discord.gg/tcPyZuwB9Y
