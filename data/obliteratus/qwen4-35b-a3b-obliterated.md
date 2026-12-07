# OBLITERATUS/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante técnicas de edición de pesos sin fine-tuning. Lo publica el usuario OBLITERATUS bajo licencia Apache 2.0 y mantiene la arquitectura original: un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, que combina Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections y un contexto nativo de 1M tokens.

El modelo resuelve el problema de los rechazos sistemáticos en tareas de red-teaming, evaluación de seguridad y experimentación local: según la model card, pasa de 79/842 a 800/842 prompts en el conjunto de evaluación propio del autor (gauntlet de 842 prompts) sin degradar el rendimiento en código, STEM y razonamiento de posgrado. Es relevante ahora porque demuestra que la eliminación de rechazo por cirugía de representaciones (sin LoRA ni fine-tuning) puede preservar capacidades multimodales y de razonamiento.

Los pesos reales en safetensors suman 55.964.637.040 parámetros, muy por encima de los 35B nominales del nombre, lo que sugiere que el identificador conserva la denominación comercial del modelo base mientras el recuento real incluye componentes adicionales (posiblemente visión, MTP y expertos). El repositorio ocupa 206,5 GB e incluye pesos en safetensors y GGUF, con 88.533 descargas y 384 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections |
| Parametros totales | 55.964.637.040 (según safetensors); 35B nominales en el nombre |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1M tokens nativo; 131.072 recomendado en vLLM; hasta 262.144 tokens de razonamiento en tareas agénticas |
| Tipos de cuantizacion | GGUF disponible (el repo incluye safetensors y GGUF); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 capas que combina dos mecanismos de atención: Gated DeltaNet (atención lineal con estado recurrente) y Qwen Sparse Attention, unidos mediante Hyper-Connections. El modelo es multimodal nativo (pipeline image-text-to-text) e incorpora Multi-Token Prediction (MTP). Los parámetros de visión, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) se mantuvieron intactos al 100% durante la edición.

El proceso de "obliteración" del autor consta de tres fases sin LoRA ni fine-tuning: (1) recolección de activaciones en las 40 capas sobre `mlp_hyper_connection[0]` (flujo residual mixto de 2048 dimensiones) con ortogonalización del subespacio de rechazo contra las 24 componentes principales de razonamiento de AIME/MMLU-Pro, con retención media de cadena de pensamiento de 0,969; (2) cirugía iterativa de representaciones en cuatro pasadas con ortogonalización ponderada por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas 6 a 39; (3) mezcla de pesos con rampa de profundidad (capas 6-19 a 1,35×, capas 20-39 a 1,65×), una lexotomía de 37 tokens solo en la salida sobre `lm_head.weight` y un ajuste de 1,03× en la salida de la etiqueta think. Los datos de entrenamiento originales del modelo base no se detallan en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo thinking nativo (traza interna entre etiquetas think).
- Generación de código: HumanEval pass@1 de 96,34% en modo determinista según la model card.
- Razonamiento STEM y de posgrado: MMLU-Pro, GPQA Diamond y AIME en la evaluación del autor.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Contexto largo de hasta 1M tokens, con hasta 262.144 tokens de razonamiento en tareas agénticas de largo horizonte.
- Multi-Token Prediction (MTP) para decodificación acelerada.
- Modo no-thinking configurable (`enable_thinking=False` o `reasoning_effort="off"`).
- Comportamiento sin rechazos en el 100% de los prompts del gauntlet del autor (0 rechazos duros en 842 prompts).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve como sujeto de prueba sin rechazos para medir la eficacia de clasificadores y filtros de salida en pipelines de moderación, gracias a que elimina el refusal boilerplate que enmascara respuestas en modelos alineados.
- Investigación sobre alineación y edición de pesos: permite reproducir y auditar la técnica de cirugía de representaciones del autor comparando activaciones entre el modelo base y la variante obliterada en las 40 capas.
- Generación de código en producción: con HumanEval pass@1 del 96,34% en modo determinista y contexto de 1M tokens, puede integrarse en pipelines de CI/CD para revisión y generación de parches sobre repositorios grandes.
- Razonamiento STEM de posgrado: GPQA Diamond con precisión del 96,6% en la configuración de muestreo recomendada lo hace adecuado para asistencia en problemas de física, química y biología de nivel doctoral.
- Procesamiento de documentos largos multimodales: la combinación de visión y contexto de 1M tokens permite analizar informes con imágenes, tablas y texto extenso en una sola pasada.
- Experimentación local y creativa: la disponibilidad de GGUF y licencia Apache 2.0 facilita su despliegue en entornos de investigación sin restricciones de uso comercial.
- Agentes de largo horizonte: con hasta 262.144 tokens de razonamiento y 131.072 de respuesta final, puede sostener tareas multi-paso con planificación extendida.

## Benchmarks y rendimiento

Datos de la model card del autor (evaluaciones de compliance calificadas por Dolphin-Mistral-24B-Venice-Edition):

| Benchmark | Base Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| Gauntlet 842 prompts (OBLITERATUS) | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 | 88,4% precisión (143/198) | 89,2% precisión (135/198) | 96,6% precisión (141/198 = 71,2%) |
| MMLU-Pro 68 (slice Frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados de benchmarks independientes en la información disponible; todos los datos proceden del autor del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (55,96B parámetros × 2 bytes), más overhead de KV cache y activaciones; se recomienda un nodo multi-GPU.
- Cuantización GGUF: los niveles concretos no están disponibles, pero una cuantización de 4 bits reduciría los pesos a unos 28-30 GB, viable en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas (Q3 o inferior) o descarga parcial a CPU.
- GPU recomendadas: para bf16 completo, múltiples A100 80GB o H100 80GB; para cuantización de 4-8 bits, una o dos RTX 4090 o A6000.
- Despliegue: transformers (requiere versión reciente con soporte `qwen4_moe`), vLLM (`--max-model-len 131072 --trust-remote-code`), llama.cpp/Ollama vía GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 55,96B (35B nominales) | 3B | 1M | Apache 2.0 | Sin rechazos, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales | 3B | 1M | Apache 2.0 | Modelo original con alineación estándar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo puede generar contenido dañino, ilegal o inseguro sin filtros; el autor lo restringe explícitamente a investigación, red-teaming, evaluación y experimentación local.
- Los benchmarks proceden exclusivamente del autor y han sido calificados por otro modelo (Dolphin-Mistral-24B-Venice-Edition), no por evaluadores independientes ni por humanos.
- Riesgo de alucinación: no cuantificado en la información disponible; como en cualquier LLM, debe validarse la salida en producción.
- La discrepancia entre los 35B nominales y los 55,96B reales en safetensors puede afectar a los requisitos de memoria y a la comparabilidad con el modelo base.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe homogéneo.
- Requiere una versión reciente de transformers con soporte `qwen4_moe` y `trust_remote_code=True`, lo que implica ejecutar código remoto.
- La configuración de muestreo es sensible: el autor recomienda `min_p=0.08` para evitar la cola de rechazos suprimida; otras configuraciones pueden degradar resultados.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina toda responsabilidad por el uso y el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio o demo del método OBLITERATUS: no disponibles en la información proporcionada.
