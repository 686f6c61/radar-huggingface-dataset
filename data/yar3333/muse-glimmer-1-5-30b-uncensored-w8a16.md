# yar3333/Muse-Glimmer-1.5-30B-Uncensored-W8A16

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-W8A16 es una cuantización en formato compressed-tensors (int8 con grupos de 128 en pesos y activaciones en bf16, esquema W8A16) del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario yar3333. El objetivo concreto es permitir la ejecución del modelo original en bf16 (55,5 GiB) sobre configuraciones multi-GPU de consumo basadas en AMD RDNA3, donde FP8 no está operativo, reduciendo el peso a unos 33 GiB en dos shards de safetensors.

El modelo es de tipo image-text-to-text, con torre de visión (`vision_tower`, `vision_adapter`, `vision_projection`) y `lm_head` mantenidos en bf16 sin cuantizar para preservar la entrada de imagen extremo a extremo en vLLM. La cuantización fue generada con llm-compressor 0.15.0 mediante un esquema weight-only, por lo que no requiere dataset de calibración. La ficha del autor documenta despliegue verificado en vLLM 0.36.0+rocm101 con tensor parallelism 4 sobre 4× AMD RX 7900 XTX y ventana de contexto de hasta 512K tokens, además de decodificación especulativa con un modelo draft DFlash2 de ~2,8B y 5 capas.

Su relevancia es práctica: demuestra un camino reproducible para servir un modelo multimodal de 30B con contexto muy largo en hardware AMD consumer, un escenario históricamente limitado por memoria y por la falta de soporte FP8 en RDNA3. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión; detalles internos no disponibles |
| Parametros totales | 30B según el nombre del modelo; el recuento no está verificado y no se infiere del tamaño de los pesos |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 512K tokens (524288 en la configuración de despliegue documentada) |
| Tipos de cuantizacion | W8A16: int8 group-128 en pesos, bf16 en activaciones; vision tower, adaptador, proyección y lm_head en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (incluye USAGE_POLICY.md de Meta sin cambios) |
| Formato de pesos | safetensors (compressed-tensors), 2 shards, ~33 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B parámetros orientado a imagen y texto, con un pipeline image-text-to-text. La modificación de yar3333 no altera la arquitectura: aplica cuantización weight-only con llm-compressor 0.15.0 bajo el formato compressed-tensors, usando int8 con grupos de 128 en los pesos lineales y dejando las activaciones en bf16. Los componentes de visión y la cabeza de salida (`lm_head`) permanecen en bf16 para no degradar la codificación de imágenes ni la proyección al vocabulario.

Al ser un esquema weight-only, no se empleó dataset de calibración, lo que simplifica la reproducibilidad del proceso (el autor incluye `recipe.yaml` y el script `scripts/quant_glimmer_w8a16.py`, ejecutable en CPU). La configuración se autodetecta desde `config.json` al indicar `quantization=compressed-tensors`. El autor documenta además el uso de decodificación especulativa con un modelo draft DFlash2 de 5 capas y ~2,8B parámetros (`block_size` 16), cuya aceptación se sitúa en torno a 1,7–1,85 tokens por bloque de 16 con una tasa de acierto en la posición 0 cercana al 64% y caída posterior. No se proporcionan datos sobre el dataset de entrenamiento, número de tokens, composición ni uso de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de contexto muy extensas (hasta 512K tokens).
- Razonamiento: el autor describe el modelo como un razonador fuerte y advierte que las tasas de generación medidas corresponden a tokens de razonamiento.
- Entrada de imagen: el pipeline image-text-to-text funciona extremo a extremo en vLLM, con torre de visión en bf16.
- Razonamiento multi-paso y perfil de agente inferido por la naturaleza del modelo y su contexto largo; no hay documentación explícita de tool calling ni function calling.
- Sistemas de etiquetas think: la información disponible no detalla su formato de razonamiento explícito.
- Multilingüismo: no disponible.
- Decodificación especulativa compatible mediante un modelo draft separado (DFlash2).
- Sin censura declarada en el modelo base (variante "Uncensored"), orientada a reducir rechazos temáticos.

## Casos de uso

- Análisis de documentos extensos con imágenes intercaladas: con 512K tokens de contexto, el modelo puede procesar informes técnicos, manuales o expedientes completos acompañados de figuras, gráficos o capturas, manteniendo el hilo de la conversación a lo largo de todo el documento.
- Asistente de revisión de código y documentación técnica: el contexto largo permite cargar repositorios o especificaciones completas y formular preguntas sobre ellos; el despliegue en vLLM permite mantener varias peticiones con `--max-num-seqs`.
- Extracción estructurada de información desde capturas de pantalla y formularios: la torre de visión en bf16 posibilita extraer datos de imágenes sin pasar por un OCR externo.
- Chat de atención al cliente con historial largo: la ventana de 512K tokens permite conservar sesiones extensas o múltiples conversaciones relacionadas sin truncamiento agresivo.
- Evaluación de modelos sin censura en entornos de investigación: útil para estudiar comportamiento de modelos abiertos en dominios sensibles donde los filtros de seguridad bloquean respuestas legítimas.
- Servicio local en estación de trabajo AMD: como referencia reproducible para servir un multimodal de 30B en 4× RX 7900 XTX con vLLM y ROCm, sin depender de GPUs NVIDIA.
- Generación y revisión de contenido técnico con especulación: la decodificación especulativa con DFlash2 casi duplica el throughput frente a la decodificación estándar (37 a ~74 tok/s en la tabla del autor), adecuado para cargas interactivas.

## Benchmarks y rendimiento

El autor publica mediciones con llm-bench sobre 4× RX 7900 XTX (TP=4), con prompt de ~45K tokens y 512 tokens generados. Son datos de inferencia, no de calidad de modelo:

| Configuración | Decode corto | Decode a 45K ctx | Prefill (frío) |
|---|---|---|---|
| W8A16 + DFlash draft + ROCM_SEGMENTED_ATTN | 73,8 tok/s | 73,8 tok/s | 2 311 tok/s |
| W8A16 + DFlash draft (atención por defecto) | 73,1 tok/s | 40,8 tok/s | 2 754 tok/s |
| W8A16 sin draft | 37,0 tok/s | 36,0 tok/s | 2 236 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos suman ~33 GiB en int8 group-128; el despliegue de referencia usa 4× 24 GiB (96 GiB totales) con contexto de 512K y `--max-num-seqs 2`, lo que deja margen para caché KV y estado de vLLM.
- GPU recomendadas: 4× AMD RX 7900 XTX (24 GiB, RDNA3) es la configuración probada. No hay referencias a GPUs NVIDIA en la información disponible.
- Compatibilidad con GPU de consumo: sí, específicamente las RX 7900 XTX con TP=4; el original en bf16 (55,5 GiB) no cabe en esa configuración.
- Despliegue: vLLM 0.36.0+rocm101 con `--tensor-parallel-size 4`, `--attention-backend ROCM_SEGMENTED_ATTN`, `--gpu-memory-utilization 0.97`, `--max-num-batched-tokens 4096`, `--limit-mm-per-prompt '{"image":4,"video":0}'` y `--max-model-len 524288`. No se documentan opciones como llama.cpp, Ollama ni TGI.
- Decodificación especulativa: se recomienda `--speculative-config` apuntando al modelo draft `yar3333/Muse-Glimmer-1.5-30B-assistant` con método `dflash` y 16 tokens especulativos.
- Notas de ROCm/RDNA3: la atención segmentada evita la degradación del backend Triton con contextos largos (vllm#59132). Con el backend por defecto y el draft activo, es necesario `--max-num-seqs 1` para evitar OOM por la captura de gráficos CUDA del draft.
- Throughput documentado: 73,8 tok/s en decodificación a 45K de contexto con especulación y segmentación; 37,0 tok/s sin draft; prefill en frío entre 2 236 y 2 754 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CUANTIZACIÓN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yar3333/Muse-Glimmer-1.5-30B-Uncensored-W8A16 | 30B (no verificado) | 512K | W8A16 int8 group-128 | Apache-2.0 | HF, vLLM en ROCm |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (bf16) | 30B (no verificado) | 512K | bf16, ~55,5 GiB | Apache-2.0 | HF |
| yar3333/Muse-Glimmer-1.5-30B-assistant (draft) | ~2,8B (DFlash2) | No aplica como modelo principal | bf16 | No disponible | HF |
| Modelos comparables de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de benchmarks de calidad que permitan comparar el rendimiento del modelo frente a otros multimodal de tamaño similar; la única comparación documentada es frente al propio modelo base en bf16 y a variantes de configuración del mismo despliegue.

## Limitaciones y advertencias

- Alucinaciones: como todo modelo generativo conversacional, puede producir contenido inventado, especialmente en contextos muy largos donde la información relevante queda lejos del final del prompt.
- Sesgos y contenido sin censura: la variante "Uncensored" elimina por diseño parte de los mecanismos de rechazo, por lo que se requiere moderación externa en entornos de producción; Apache-2.0 se acompaña del USAGE_POLICY.md de Meta, que conviene revisar antes de uso comercial o público.
- Calidad tras cuantización: la ficha no publica evaluaciones de degradación del modelo base frente a la versión cuantizada; el format W8A16 int8 group-128 suele introducir pérdida menor que cuantizaciones de 4 bits, pero no se cuantifica aquí.
- Idiomas: no se especifican los idiomas soportados ni datos de calidad por idioma, por lo que no hay garantía de cobertura multilingüe más allá de la del modelo base.
- Hardware: el despliegue documentado depende de ROCm y de una configuración concreta de 4× RX 7900 XTX; el comportamiento en NVIDIA u otras GPUs AMD no está validado. FP8 no está disponible en RDNA3 y por eso se recurrió a W8A16.
- Rendimiento con contexto largo: con el backend de atención por defecto en RDNA3 el decode cae a 40,8 tok/s; es obligatorio usar ROCM_SEGMENTED_ATTN para mantener el rendimiento.
- Memoria en decodificación especulativa: si se combina el draft con el backend de atención por defecto, hay riesgo de OOM; el autor recomienda `--max-num-seqs 1`.
- Video: la configuración de referencia desactiva el video (`"video":0`); sólo se valida la entrada de imagen, con hasta 4 imágenes por prompt.
- Despliegue con transformers: aunque los tags incluyen transformers, el despliegue de referencia y la configuración de vLLM sugieren que la vía práctica de uso es vLLM con ROCm.

## Enlaces

- Hugging Face model card: https://huggingface.co/yar3333/Muse-Glimmer-1.5-30B-Uncensored-W8A16
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo draft DFlash2: https://huggingface.co/yar3333/Muse-Glimmer-1.5-30B-assistant
- Draft original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Issue de vLLM sobre atención en RDNA3: https://github.com/vllm-project/vllm/issues/59132
