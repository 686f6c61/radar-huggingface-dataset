# redaihf/gpt-oss-20b-spellbound-GGUF

## Resumen

`redaihf/gpt-oss-20b-spellbound-GGUF` es una recopilación de cuantizaciones GGUF estáticas del modelo `spellbreak/gpt-oss-20b-uncensored`, una variante sin filtros de rechazo de `openai/gpt-oss-20b`. El modelo original es un transformer de mezcla de expertos (MoE) de 21 000 millones de parámetros totales con 3 600 millones activos por token, desarrollado por OpenAI. Esta versión ha sido entrenada con la técnica Spellbreaker para eliminar los rechazos de seguridad manteniendo la profundidad de razonamiento, el uso de herramientas, la generación de código y las capacidades generales.

La variante uncensored modifica únicamente 96 tensores de atención de los 459 totales, dejando intactos los expertos MoE nativos en formato MXFP4, los pesos del router, los embeddings y las capas de normalización. La recopilación incluye cuantizaciones GGUF del modelo principal y del drafter especulativo compartido con `RedHatAI`, lo que permite ejecución en hardware de consumo mediante backends como llama.cpp u Ollama. El repositorio ocupa 13,0 GB y está publicado bajo licencia Apache 2.0.

La relevancia de esta ficha reside en que combina tres características poco habituales: cuantización GGUF para inferencia local, un modelo base MoE de 21B con solo 3,6B activos y una modificación mínima del modelo original para eliminar rechazos. Esto lo hace adecuado para desarrolladores que necesitan un modelo de razonamiento desplegable en GPU de consumo sin restricciones de contenido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parámetros totales | 20 914 757 184 (≈20,9B) |
| Parámetros activos | 3,6B (según model card del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF estáticas (múltiples niveles; no especificados) |
| Idiomas soportados | No disponibles en los metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Modelo base | spellbreak/gpt-oss-20b-uncensored |
| Upstream | openai/gpt-oss-20b (revisión 6cee5e81...) |
| Tamaño del repositorio | 13,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `openai/gpt-oss-20b`: 20,9B parámetros totales con 3,6B activos por token. Los expertos MoE nativos emplean cuantización MXFP4 (4 bits con escalado por bloque), lo que reduce el peso en memoria respecto a fp16. El modelo base fue entrenado por OpenAI con datos no especificados en la información disponible; no se detalla el número de tokens ni la composición del dataset ni si hubo RLHF o DPO.

La modificación Spellbreaker (aplicada por `spellbreak`) altera solo 96 tensores de atención de los 459 totales; los 363 restantes permanecen sin cambios. El merge se realizó en una única operación de redondeo en fp64 con un `mean_rel_delta` de 0,41% y un `max_rel_delta` de 1,63%, valores que indican una desviación mínima respecto al upstream. Los expertos MoE, el router, los embeddings y las normas quedan bit a bit idénticos a la revisión original de OpenAI. Esta recopilación GGUF incluye además el drafter especulativo `RedHatAI/gpt-oss-20b-speculator.eagle3`, que permite decodificación especulativa para acelerar la generación.

## Capacidades

- Generación de texto y razonamiento con profundidad conservada tras la modificación Spellbreaker.
- Generación de código y resolución de problemas de programación.
- Uso de herramientas (tool calling / function calling) nativo.
- Capacidades de agente y razonamiento multi-paso.
- Razonamiento matemático.
- Capacidades multilingües: no confirmadas en los metadatos (los idiomas no están listados).
- Modo de razonamiento con etiquetas think (heredado de gpt-oss).
- Decodificación especulativa mediante el drafter eagle3 incluido (opcional).
- Eliminación de rechazos de seguridad, lo que permite respuestas a solicitudes que el modelo original rechazaría.

## Casos de uso

- **Asistente de programación local**: el modelo puede generar código y usar herramientas en un entorno de desarrollo sin enviar datos a la nube, gracias a su formato GGUF y a la disponibilidad de cuantizaciones para llama.cpp u Ollama.
- **Atención al cliente con contenido sin restricciones**: ideal para dominios donde el modelo original rechazaría consultas legítimas (seguridad, medicina, derecho) y se necesita una respuesta sin rechazos.
- **Agentes autónomos en pipelines de CI/CD**: el soporte de tool calling y razonamiento multi-paso permite integrar el modelo en flujos de automatización, revisión de código o generación de tests.
- **Investigación en seguridad y alineación**: útil para estudiar el comportamiento de modelos sin filtros de rechazo y compararlo con el original, ya que la modificación es mínima (0,41% de delta relativo medio).
- **Generación de datos sintéticos sin sesgo de rechazo**: producción de datasets de entrenamiento o evaluación donde los rechazos del modelo original introducirían sesgo.
- **Prototipado en GPU de consumo**: con 3,6B parámetros activos y cuantizaciones GGUF, cabe en GPUs de 16-24 GB (RTX 4090, RTX 3090) y permite iteración rápida sin infraestructura de datacenter.
- **Razonamiento matemático y lógico en local**: el modo think y la profundidad de razonamiento conservada lo hacen adecuado para tareas de cálculo y demostración ejecutadas en máquinas personales.

## Benchmarks y rendimiento

La model card enlaza una imagen de benchmarks (`benchmarks.png` del modelo base `spellbreak/gpt-oss-20b-uncensored`), pero no se proporcionan valores numéricos en la información disponible. No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el modelo tiene 20,9B parámetros totales. En GGUF cuantizado a 4 bits se estima un consumo de unos 10-12 GB de VRAM; en 8 bits, unos 21-22 GB; en fp16, unos 42 GB. La cuantización MXFP4 de los expertos MoE nativa reduce el peso base.
- **GPU recomendadas**: para cuantizaciones 4-bit, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para 8-bit se recomienda A100 40GB o H100 80GB.
- **GPU de consumo**: sí cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB, con cuantización 4-bit ajustada) y GPUs Apple Silicon con memoria unificada de 16 GB o más.
- **Opciones de despliegue**: llama.cpp, Ollama, vLLM (para el modelo base en safetensors; GGUF con soporte limitado), TGI. El drafter eagle3 permite decodificación especulativa en backends compatibles.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| redaihf/gpt-oss-20b-spellbound-GGUF | 20,9B (3,6B activos) | No disponible | Apache 2.0 | GGUF en Hub | Variante sin rechazos, cuantizada |
| openai/gpt-oss-20b | 20,9B (3,6B activos) | No disponible | Apache 2.0 | Safetensors en Hub | Original con filtros de rechazo |
| spellbreak/gpt-oss-20b-uncensored | 20,9B (3,6B activos) | No disponible | Apache 2.0 | Safetensors en Hub | Base de esta recopilación |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community | SAFETENSORS/GGUF | Alternativa más pequeña, densa |

La comparativa con modelos de la misma categoría está limitada por la falta de datos de contexto y benchmarks en la información disponible. El modelo se distingue por su arquitectura MoE con 3,6B activos y por la ausencia de rechazos, manteniendo la licencia Apache 2.0.

## Limitaciones y advertencias

- **Sesgos**: el modelo base es de OpenAI; no se detallan sesgos específicos en la información disponible, pero los modelos sin filtros de rechazo pueden amplificar sesgos en respuestas a solicitudes sensibles.
- **Riesgo de alucinación**: no se han publicado evaluaciones de alucinación para esta variante; el modelo no incluye mecanismos de verificación factual.
- **Limitaciones de contexto e idioma**: la longitud de contexto y los idiomas soportados no están disponibles en los metadatos; no se puede confirmar el rendimiento multilingüe.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo base es de OpenAI y la modificación proviene de terceros; se recomienda revisar los términos de uso de OpenAI para gpt-oss.
- **Advertencia de contenido**: la eliminación de rechazos implica que el modelo puede generar contenido que el original rechazaría; es responsabilidad del despliegador aplicar filtros de salida si el caso de uso lo requiere.
- **Calidad de la cuantización**: las cuantizaciones GGUF estáticas pueden degradar el rendimiento respecto al modelo en fp16; no se han publicado evaluaciones de calidad de las cuantizaciones incluidas.
- **Repositorio sin validación**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validación por la comunidad.
- **Decodificación especulativa**: el drafter eagle3 está incluido pero requiere un backend que lo soporte; su ganancia de rendimiento no está cuantificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/redaihf/gpt-oss-20b-spellbound-GGUF
- Modelo base uncensored: https://huggingface.co/spellbreak/gpt-oss-20b-uncensored
- Modelo original OpenAI: https://huggingface.co/openai/gpt-oss-20b
- Drafter especulativo: https://huggingface.co/RedHatAI/gpt-oss-20b-speculator.eagle3
- Imagen de benchmarks (modelo base): https://huggingface.co/spellbreak/gpt-oss-20b-uncensored/resolve/main/benchmarks.png
