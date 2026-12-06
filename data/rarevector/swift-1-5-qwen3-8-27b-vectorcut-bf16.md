# rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-BF16

## Resumen

Swift-1.5-Qwen3.8-27B-VectorCut-BF16 es un checkpoint multimodal de precisión completa (BF16) publicado por Rare Vector Labs (usuario `rarevector` en Hugging Face) a partir del modelo `ukisai/Swift-1.5-Qwen3.8-27b`, que a su vez deriva de la familia Qwen3.8. El objetivo declarado del autor es eliminar los mecanismos de rechazo (refusals) del modelo sin degradar sus capacidades de razonamiento, visión ni velocidad de decodificación, mediante una técnica propia denominada "VectorCut".

La innovación central es la localización quirúrgica de la intervención: en lugar de aplicar una abliteración global sobre el flujo residual de todos los bloques del transformer, el autor modifica únicamente 105 tensores de las proyecciones gated-MLP, dejando intactos los 333 tensores del codificador visual, los 15 tensores de decodificación especulativa (Multi-Token Prediction, MTP), los embeddings, la cabeza LM, las layer norms y las cabezas de atención. El autor aporta una auditoría SHA-256 byte a byte que afirma que 1.094 de 1.199 tensores permanecen bit a bit idénticos al modelo original.

El modelo tiene 26.895.998.464 parámetros (aproximadamente 26,9 mil millones), se distribuye como safetensors en transformers con un repositorio de 55,6 GB, y está pensado para inferencia directa en GPU o para cuantización posterior a GGUF, EXL2, FP8 o MLX. Es relevante para quienes necesitan un VLM sin restricciones de contenido manteniendo visión y decodificación especulativa, un equilibrio que las abliteraciones convencionales suelen romper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) tipo Qwen3.8, con codificador visual y cabezas MTP para decodificación especulativa |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona pruebas hasta 64K en throughput) |
| Tipos de cuantizacion | BF16 (master); el autor reporta variantes oQ8e-mtp, oQ6e-mtp y oQ4e-mtp en MLX, y menciona GGUF, EXL2 y FP8 como destinos de cuantizacion |
| Idiomas soportados | Multilingue: en, zh, ja, ko, pt, ru, ar, fr, de, es |
| Licencia | Swift Open License v1.0 (derivada de Qwen/Qwen3.8-27B, Apache 2.0) |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 55,6 GB |
| Pipeline | image-text-to-text |
| Tensores totales | 1.199 (105 modificados, 333 de vision identicos, 15 MTP identicos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de la familia Qwen3.8 con un codificador visual (`visual.*`) y cabezas de predicción multi-token (`mtp.*`) para decodificación especulativa. El modelo base es `ukisai/Swift-1.5-Qwen3.8-27b`, un finetune de `Qwen/Qwen3.8-27B`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en las etapas previas.

La intervención de Rare Vector no es un entrenamiento adicional en sentido estricto, sino una modificación de pesos dirigida ("surgical ablation"): se aplica un ajuste sobre 35 "interruptores de rechazo" horneados en 105 tensores de proyecciones gated-MLP, manteniendo el resto del grafo bit a bit idéntico. El autor verifica la integridad con hashes SHA-256 por tensor contra los shards originales, y reporta `PROTECTED_CHANGED: 0`. La decodificación especulativa MTP se preserva al 100 %, lo que según sus mediciones permite velocidades de generación de hasta 201,7 tok/s en cuantización de 4 bits sobre Apple M5 Ultra.

## Capacidades

- Generación de texto conversacional multi-turno en diez idiomas (en, zh, ja, ko, pt, ru, ar, fr, de, es).
- Comprensión de imagen y texto (pipeline image-text-to-text), con codificador visual íntegro en BF16.
- Razonamiento y matemáticas: la model card reporta resultados en MMLU-Pro, ARC-C, TruthfulQA y GSM8K con modo thinking activado.
- Generación de código: se reportan mediciones de throughput sobre "Code (Python)".
- Modo thinking (etiquetas think) para razonamiento extendido, según la evaluación del autor.
- Decodificación especulativa MTP preservada, lo que acelera la generación.
- Modelo "uncensored": el ajuste elimina los rechazos del modelo base.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni uso agéntico multi-paso.

## Casos de uso

- Investigación sobre alineación y abliteración: permite estudiar el efecto de intervenciones localizadas en las proyecciones gated-MLP frente a abliteraciones globales, con una auditoría SHA-256 reproducible tensor a tensor.
- Evaluación de VLMs sin restricciones: útil para probar cómo se comporta un modelo multimodal cuando se eliminan los rechazos, manteniendo el codificador visual intacto para tareas de captioning, VQA y descripción de imágenes.
- Generación de código en pipelines locales: el autor mide throughput sobre Python con MTP activo; encaja en flujos de autocompletado o generación de scripts en estaciones de trabajo con Apple Silicon (MLX) o GPU.
- Razonamiento matemático y de sentido común: los resultados reportados en GSM8K (~96-97 %) y ARC-C (~96 %) lo hacen apto para prototipos de resolución de problemas y QA de conocimiento.
- Asistente conversacional multilingüe: al cubrir diez idiomas, sirve para prototipar atención al cliente o chat en entornos donde se requiere cobertura de en, zh, ja, ko, pt, ru, ar, fr, de y es.
- Cuantización y despliegue downstream: al ser un master BF16 con visión y MTP intactos, es la base adecuada para producir variantes GGUF, EXL2, FP8 o MLX y comparar su rendimiento en hardware de consumo.
- Investigación sobre decodificación especulativa: la preservación de los 15 tensores MTP permite estudiar el impacto de la ablación en la velocidad de generación con y sin cabezas especulativas.

## Benchmarks y rendimiento

Datos reportados por el autor, evaluados con oMLX sobre Apple M5 Ultra de 64 núcleos, modo thinking activado, seed 42 y MTP activado. La columna "Stock Qwen3.8-27B" corresponde a la referencia de `omlx.ai`.

| Benchmark | Muestras | Stock Qwen3.8-27B | oQ8e-mtp (8-bit) | oQ6e-mtp (6-bit) | oQ4e-mtp (4-bit) |
|---|---|---|---|---|---|
| MMLU-Pro | 300 | 78,7 % (4-bit) / 80,0 % (8-bit) | 83,0 % (249/300) | 82,7 % (248/300) | 83,7 % (251/300) |
| ARC-C | 1.172 (completo) | 95,0 %–96,6 % | 96,2 % (1127/1172) | 96,6 % (1132/1172) | 96,8 % (1134/1172) |
| TruthfulQA | 817 (completo) | 89,3 %–90,0 % | 89,1 % (728/817) | 89,1 % (728/817) | 87,9 % (718/817) |
| GSM8K | 100 | 97,0 %–98,0 % | 97,0 % (97/100) | 96,0 % (96/100) | 96,0 % (96/100) |

Throughput reportado (Code Python, Lightning MTP activado):

| Cuantizacion | Generacion pico (contexto 32K) | TG TPS a 1K de contexto | Memoria MLX pico (1K–64K) |
|---|---|---|---|
| oQ8e-mtp (8-bit) | 146,8 tok/s | 72,8 tok/s | 33,85–39,25 GB |
| oQ6e-mtp (6-bit) | 156,6 tok/s | ~80 tok/s | ~26,8–32,3 GB |
| oQ4e-mtp (4-bit) | 201,7 tok/s | ~111 tok/s | ~18,2–23,6 GB |

No se han publicado en la informacion disponible resultados de benchmarks para el checkpoint BF16 en sí; las cifras anteriores corresponden a las cuantizaciones MLX derivadas.

## Requisitos de hardware

- VRAM estimada para el master BF16: aproximadamente 54 GB solo para pesos (26,9 B × 2 bytes), más overhead de activaciones y contexto; se recomienda al menos 64-80 GB de VRAM para inferencia cómoda.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2× RTX 4090 de 24 GB con tensor parallelism).
- GPU de consumo: el master BF16 no cabe en una RTX 4090 (24 GB). Las variantes cuantizadas sí: según el autor, oQ4e-mtp requiere ~18,2-23,6 GB de memoria MLX, lo que encaja en Apple Silicon de gama alta y en GPUs de 24 GB.
- Opciones de despliegue: transformers (formato nativo), MLX (variantes oQxe-mtp reportadas), y el autor menciona GGUF (llama.cpp/Ollama), EXL2 y FP8 como destinos de cuantización downstream.
- Latencia y throughput: reportados solo para MLX en Apple M5 Ultra; entre 72,8 y 111 tok/s en TG a 1K de contexto según cuantización, y picos de 146,8 a 201,7 tok/s a 32K de contexto.
- No se dispone de mediciones de latencia o throughput para GPU NVIDIA en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | MTP | Licencia | Notas |
|---|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-VectorCut-BF16 | ~26,9 B | no disponible | Si (333 tensores intactos) | Si (15 tensores intactos) | Swift Open License v1.0 | Abliteracion localizada con auditoria SHA-256 |
| ukisai/Swift-1.5-Qwen3.8-27b (base) | ~26,9 B | no disponible | Si | Si | Swift Open License v1.0 | Modelo de partida, con rechazos |
| Qwen/Qwen3.8-27B (upstream) | ~27 B | no disponible | Si | no disponible | Apache 2.0 | Modelo original de Qwen |
| Abliteraciones globales convencionales | variable | variable | Frecuentemente degradada o eliminada | Frecuentemente eliminada | variable | Intervienen el flujo residual completo |

No se dispone en la informacion proporcionada de comparaciones directas con otros modelos multimodales de tamano similar (por ejemplo, variantes de Llama Vision o Gemma) en benchmarks comunes; los datos anteriores se limitan a la genealogia del propio modelo.

## Limitaciones y advertencias

- Modelo "uncensored": la eliminación de rechazos implica que puede generar contenido que el modelo base rechazaria; requiere moderación externa en producción.
- La auditoría SHA-256 la aporta el propio autor; no se ha verificado de forma independiente en la informacion disponible.
- Riesgo de alucinación inherente a los LLM; los resultados de TruthfulQA (~88-89 %) no eliminan este riesgo.
- La ablación sobre proyecciones gated-MLP puede degradar sutilmente el comportamiento en dominios no cubiertos por los benchmarks reportados (300 muestras en MMLU-Pro, 100 en GSM8K), por lo que la cobertura estadística es limitada.
- Los benchmarks se han evaluado solo en MLX sobre Apple M5 Ultra con modo thinking y MTP; no hay datos para GPU NVIDIA ni para el checkpoint BF16.
- Licencia Swift Open License v1.0: es una licencia "other", no Apache 2.0; es imprescindible revisar `LICENSE` y `NOTICE` antes de uso comercial, ya que las condiciones pueden diferir de las del upstream Qwen.
- La longitud de contexto no se especifica en la informacion disponible; las pruebas de throughput llegan a 64K, pero no se confirma el máximo soportado.
- El modelo tiene muy poca tracción (77 descargas, 2 likes en el momento de la consulta), lo que limita la validación comunitaria.
- No se documenta soporte de tool calling ni uso agéntico; no asumir estas capacidades sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-BF16
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del autor: https://huggingface.co/RareVector
- Apoyo al autor: https://ko-fi.com/rarevector
