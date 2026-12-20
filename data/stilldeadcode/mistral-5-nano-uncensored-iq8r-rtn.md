# StillDeadcode/mistral-5-nano-uncensored-iq8r-rtn

## Resumen

StillDeadcode/mistral-5-nano-uncensored-iq8r-rtn es una conversión cuantizada del modelo Mistral 5 Nano (95B-A7B) en su variante sin censura, empaquetada en un único contenedor `.rad` para el motor de inferencia radiance (versión 2.11.0 o superior), orientado a GPUs AMD RDNA4 con ROCm. El modelo base es OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un fine-tune del Mistral 5 Nano 95B-A7B Preview al que se le ha eliminado la dirección de rechazo (abliteration) mediante un sidecar verificado.

Se trata de un modelo MoE (Mixture of Experts) con 95.000 millones de parámetros totales y 7.000 millones activos por token, con una ventana de contexto de 1.048.576 tokens (1M) y capacidad de visión mediante una torre Pixtral en bf16. La cuantización combina un tronco rotado en int8 con transformada de Hadamard (FWHT-128) y expertos enrutados nativos en OCP MXFP4, además de un cabezal MTP especulativo acoplado de 2 bits y caché KV en FP8 nativo.

Su relevancia radica en que demuestra un flujo de cuantización específico para hardware AMD RDNA4 (Radeon AI PRO R9700) con un formato propietario de contenedor, ofreciendo un modelo de 95B con contexto de 1M y visión en un único archivo de 55,15 GiB. La licencia es la mistral-5-ecosystem-open-weight-license, que restringe el uso comercial según sus términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con torre de visión Pixtral y cabezal MTP especulativo |
| Parametros totales | 95B |
| Parametros activos | 7B (95B-A7B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Tronco y MTP: int8 rotado (FWHT-128, escala bf16 por fila y por 128 de K, RTN con búsqueda de escala); expertos enrutados: OCP MXFP4 nativo; lm_head: int8 sin rotar (group=128); caché KV: FP8 nativo (528 bytes); drafter: MTP acoplado de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Contenedor `.rad` propietario (radiance 2.11.0+) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 95B parámetros totales y 7B activos por token. La conversión mantiene el tronco principal y el cabezal MTP (Multi-Token Prediction) en int8 con rotación de Hadamard FWHT-128 para reducir el error de cuantización, mientras que los 512 expertos enrutados por capa MoE (tanto en tronco como en MTP) se conservan en OCP MXFP4 nativo. El `lm_head` se cuantiza a int8 sin rotar con `group=128`.

Incluye un cabezal de borrador MTP acoplado de 2 bits con decodificación especulativa adaptativa (hasta 7 tokens especulativos, con profundidad adaptativa y verificación por traversal). La torre de visión es Pixtral en bf16. La caché KV usa FP8 nativo de 528 bytes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El proceso de abliteration eliminó la dirección de rechazo del modelo original.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1M tokens.
- Capacidad de visión (pipeline image-text-to-text) mediante torre Pixtral en bf16.
- Decodificación especulativa mediante cabezal MTP acoplado de 2 bits (hasta 7 tokens especulativos, profundidad adaptativa).
- Modo sin censura: responde a solicitudes que el modelo original rechaza (alineamiento de seguridad eliminado).
- Capacidades multilingües: no disponibles (los idiomas no están especificados en la información).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterated frente al original, comparando tasas de rechazo y calidad de respuesta en tareas sensibles.
- Procesamiento de documentos largos con visión: gracias a la ventana de 1M tokens y la torre Pixtral, puede analizar libros, informes o expedientes completos con imágenes intercaladas en una sola pasada.
- Despliegue en hardware AMD RDNA4: el contenedor `.rad` está optimizado para ROCm y Radeon AI PRO R9700, lo que permite servir un modelo de 95B en GPUs AMD de consumo profesional sin depender de CUDA.
- Generación de código y razonamiento técnico: los 7B parámetros activos por token ofrecen un equilibrio entre calidad y velocidad para tareas de programación y análisis técnico.
- Atención al cliente con contexto largo: la ventana de 1M tokens permite mantener historiales de conversación extensos y documentos de referencia simultáneamente.
- Experimentación con decodificación especulativa: el cabezal MTP acoplado permite medir ganancias de throughput en el motor radiance con distintas profundidades adaptativas.
- Análisis de imágenes en pipelines de visión-lenguaje: la torre Pixtral en bf16 permite tareas de descripción, extracción de información y VQA sobre imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo `.rad` ocupa 55,15 GiB; con `expert_tiered` y `host-pool-mib` configurable, parte de los expertos se descargan a RAM del host (6.144 MiB con `tp: 2`, 38.912 MiB con `tp: 1`).
- GPU recomendadas: Radeon AI PRO R9700 (RDNA4, ROCm). El modelo está diseñado específicamente para esta arquitectura.
- Configuración multi-GPU: soporta `tp: 2` en dos Radeon AI PRO R9700 con `tp-wire: exact` y `placement: expert_tiered`.
- Configuración mono-GPU: `tp: 1` en una Radeon AI PRO R9700 con 64 GB de RAM del host y `host-pool-mib: 38912`.
- Opciones de despliegue: motor radiance 2.11.0+ (ROCm, AMD RDNA4). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa con hasta 7 tokens y profundidad adaptativa está configurada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StillDeadcode/mistral-5-nano-uncensored-iq8r-rtn | 95B totales / 7B activos | 1M | Sí (Pixtral bf16) | mistral-5-ecosystem-open-weight-license | Contenedor `.rad` (radiance, ROCm/RDNA4) |
| StillDeadcode/mistral-5-nano-iq8r-rtn | 95B totales / 7B activos | 1M | Sí | mistral-5-ecosystem-open-weight-license | Contenedor `.rad` (misma receta de cuantización, sin abliteration) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | no disponible | no disponible | no disponible | Pesos originales sin cuantizar |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | no disponible | Modelo base original |

## Limitaciones y advertencias

- El alineamiento de seguridad ha sido eliminado (abliteration): el modelo responde a solicitudes que el original rechaza, lo que supone un riesgo relevante en producción y requiere filtros externos.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial; es necesario revisar el archivo LICENSE.md antes de desplegar.
- El formato `.rad` es propietario del motor radiance y solo es compatible con ROCm en AMD RDNA4; no es portable a CUDA ni a otros motores de inferencia convencionales.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La cuantización int8 con rotación de Hadamard y MXFP4 introduce pérdida de precisión respecto al modelo en bf16; no se publican evaluaciones de degradación.
- El modelo base es un preview (NemoChonk-Nano-95B-A7B-Preview), por lo que su estabilidad y calidad final no están garantizadas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/StillDeadcode/mistral-5-nano-uncensored-iq8r-rtn
- Modelo base sin censura: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Sidecar de abliteration: https://huggingface.co/Plus-Ten/Mistral-5-Nano-Uncensored-Sidecar
- Versión sin abliteration (misma receta): https://huggingface.co/StillDeadcode/mistral-5-nano-iq8r-rtn
