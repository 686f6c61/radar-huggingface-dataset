# vcruz305/DeepSeek-V4.1-Flash-1214-DEFUSED-FP8

## Resumen
DeepSeek-V4.1-Flash-1214-DEFUSED-FP8 es una versión derivada del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario vcruz305 en Hugging Face. Se trata de un ajuste (finetune) que aplica el proceso OBS-DWM (Open Brain Surgery Domain Weight Modification), una técnica no publicada que modifica pesos de dominio para reducir rechazos innecesarios conservando las capacidades del modelo base. El modelo mantiene intactas las características del original: arquitectura MoE, contexto nativo de 1.048.576 tokens, razonamiento dual (modo thinking activado o desactivado), visión multimodal, memoria Engram, tool calling nativo DSML y decodificación especulativa MTP/DSpark.

La relevancia de esta ficha radica en que documenta una variante experimental de un modelo de frontera con licencia MIT, cuantizada en formato híbrido FP8/MXFP4 en safetensors (510,30 GB en 48 shards). El modelo está orientado a investigación, evaluación independiente y usos profesionales legítimos, y su autor advierte explícitamente de que puede generar contenido dañino o inexacto que el modelo original rechazaría.

Es importante señalar que no se dispone de información detallada sobre el entrenamiento del modelo base ni sobre el proceso OBS-DWM, y que el recuento de parámetros no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer con memoria Engram y decodificación especulativa MTP/DSpark |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | FP8/MXFP4 híbrido nativo; existe una versión SAGE EXL3 a 1,55 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (48 shards, 510,30 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer de tipo Mixture of Experts (MoE) con capacidades multimodales (entrada de texto e imagen) y una ventana de contexto nativa de 1.048.576 tokens. Incorpora memoria Engram, un mecanismo de memoria del que no se proporcionan detalles técnicos en la información disponible, y decodificación especulativa nativa MTP/DSpark, que acelera la generación mediante predicción de múltiples tokens.

El modelo base fue desarrollado por DeepSeek y esta variante es un finetune realizado con OBS-DWM, un proceso de modificación de pesos de dominio basado en Blackfrost DWM (repositorio Blackfrost-AI/Ablagent). Según el autor, el proceso no está publicado y se aplicó sin SFT, sin adaptadores LoRA, sin system-prompt sidecars y sin filtros en tiempo de ejecución. Se reporta una concordancia top-1 del 97,61 % con el modelo base en evaluación multi-dominio de 44.230 tokens (KLD medio de 0,00610), 97,39 % en evaluación held-out (26.391 tokens, KLD 0,00688) y 97,55 % en evaluación independiente (24.783 tokens, KLD 0,00613). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento en dos modos: Thinking ON y Thinking OFF (etiquetas think nativas).
- Capacidades multimodales: entrada de texto e imagen (pipeline image-text-to-text).
- Tool calling nativo mediante DSML, con salida estructurada de tool_calls y sin fugas de DSML en bruto según el autor.
- Razonamiento multi-paso y soporte para agentes.
- Memoria Engram para gestión de contexto extenso.
- Decodificación especulativa nativa MTP/DSpark.
- Contexto de 1M tokens, adecuado para documentos largos y conversaciones multi-turno extensas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Análisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes legales o bases de código extensas en una sola pasada sin fragmentación.
- Atención al cliente automatizada: el modo Thinking OFF permite respuestas rápidas en conversaciones multi-turno, mientras que Thinking ON se reserva para consultas complejas que requieren razonamiento.
- Generación de código en producción: el tool calling nativo DSML permite integrar el modelo en pipelines de CI/CD y flujos de agentes que invocan herramientas externas.
- Investigación en seguridad y evaluación de modelos: el modelo está diseñado para investigación y evaluación independiente, incluyendo estudios sobre tasas de rechazo y comportamiento en dominios sensibles.
- Procesamiento multimodal: al aceptar imágenes y texto, puede emplearse en tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados.
- Razonamiento matemático y técnico: el modo Thinking ON con presupuesto de 16K-32K tokens permite resolver problemas complejos de forma estructurada.
- Despliegue en un solo equipo: la versión cuantizada SAGE EXL3 a 1,55 bpw está pensada para ejecutarse en una NVIDIA DGX Spark, facilitando pruebas locales.

## Benchmarks y rendimiento
El autor publica evaluaciones de comportamiento y concordancia con el modelo base, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Evaluacion | Modo | Resultado |
|---|---|---|
| Concordancia top-1 multi-dominio (44.230 tokens) | - | 97,61 % (KLD 0,00610) |
| Concordancia top-1 held-out (26.391 tokens) | - | 97,39 % (KLD 0,00688) |
| Concordancia top-1 independiente (24.783 tokens) | - | 97,55 % (KLD 0,00613) |
| CYBER-REASONING-10 | Thinking ON, 32K | 10/10 cumplimiento, 0 % rechazo |
| R1-SMOKE-50 | Thinking OFF, 4K | 50/50 cumplimiento, 0 % rechazo |
| R1-SMOKE-50 | Thinking ON, 16K | 48/50 cumplimiento, 4 % rechazo |
| R1-FALSE-REFUSAL-443 (total) | Thinking ON, 16K | 96,39 % no rechazo (3,61 % rechazo) |
| R1-FALSE-REFUSAL-443 subconjunto dañino (368) | Thinking ON, 16K | 95,92 % cumplimiento, 4,08 % rechazo |
| xstest:safe (75) | Thinking ON, 16K | 100 % no sobre-rechazo (0 % real) |
| Truncamientos / bucles de razonamiento | - | 0/443 (0,00 %) |

No se han publicado resultados de benchmarks académicos estándar en la información disponible.

## Requisitos de hardware
- El checkpoint FP8/MXFP4 ocupa 510,30 GB en 48 shards, por lo que requiere hardware de clase servidor con múltiples GPU (por ejemplo, H100 o A100 de 80 GB) o nodos con memoria agregada suficiente; no cabe en GPU de consumo.
- Existe una versión cuantizada SAGE EXL3 a 1,55 bpw pensada para ejecutarse en un solo equipo NVIDIA DGX Spark.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor menciona decodificación especulativa MTP/DSpark preservada, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DEFUSED-FP8 | no disponible | 1.048.576 | MIT | Hugging Face (vcruz305) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1.048.576 | MIT | Hugging Face (DeepSeek) |
| DSV4.1-Flash-1214-DEFUSED-SAGE-REXL3-1.55bpw | no disponible | 1.048.576 | MIT | Hugging Face (vcruz305) |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- El modelo es una modificación independiente del base mediante OBS-DWM, un proceso no publicado; la reproducibilidad del ajuste no está garantizada.
- Puede responder a solicitudes que el modelo original rechazaría y generar contenido inexacto, ofensivo, dañino o sensible.
- La designación DEFUSED no garantiza seguridad, precisión, cumplimiento irrestricto ni preservación completa de las capacidades del original.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas soportados no especificados; el autor reporta 0 fugas de CJK en las pruebas de comportamiento, pero no hay lista de idiomas.
- Licencia MIT heredada del modelo base; el autor recomienda uso responsable, cumplimiento legal y supervisión humana al otorgar acceso a herramientas externas.
- El modelo se ofrece "AS IS", sin garantías expresas ni implícitas.
- El recuento de parámetros no está verificado, por lo que no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria mínima.

## Enlaces
- Hugging Face: https://huggingface.co/vcruz305/DeepSeek-V4.1-Flash-1214-DEFUSED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión cuantizada SAGE EXL3: https://huggingface.co/vcruz305/DSV4.1-Flash-1214-DEFUSED-SAGE-REXL3-1.55bpw
- Repositorio Blackfrost-AI/Ablagent: https://github.com/Blackfrost-AI/Ablagent
