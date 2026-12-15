# serialhex/gemma4-12b-biblical-qlora-gt

## Resumen

`gemma4-12b-biblical-qlora-gt` es un ajuste fino mediante QLoRA y SFT (Supervised Fine-Tuning con TRL) del modelo base `google/gemma-4-12B-it`, desarrollado por el usuario `serialhex`. Su objetivo es especializar el modelo en razonamiento teológico bíblico: leer pasajes completos (perícopas) en lugar de versículos aislados, mostrar cadenas de razonamiento internas y reconocer desacuerdos históricos reales entre tradiciones cristianas en lugar de ocultarlos.

La variante "Grug-Think" (GT) se diferencia de su modelo hermano `gemma4-12b-biblical-qlora` únicamente en la forma de las trazas de razonamiento: se reescribieron para ser cortas, densas y declarativas, eliminando relleno conversacional. El objetivo declarado es reducir el número de tokens generados por respuesta sin degradar la calidad, lo que se traduce en menor latencia y menor coste de inferencia.

El modelo se distribuye en formato `safetensors` con librería `transformers`, bajo licencia CC0-1.0, y el repositorio ocupa 47,3 GB. Existe también una build GGUF cuantizada del mismo ajuste para ejecución local con llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `google/gemma-4-12B-it`); detalles internos no disponibles |
| Parametros totales | 12B (según nombre del modelo y modelo base) |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio; existe build GGUF separada (`gemma4-12b-biblical-gguf-gt`) |
| Idiomas soportados | No disponibles (el modelo base es multilingüe, pero la ficha del ajuste no lo detalla) |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` y se ajusta con QLoRA mediante SFT usando la librería TRL. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas posteriores de RLHF o DPO.

La innovación técnica destacada es el tratamiento de las trazas de razonamiento (etiquetas think). En la variante GT, cada traza de entrenamiento pasó por una pasada de reescritura que la transforma en razonamiento corto, denso y declarativo, manteniendo la misma hipótesis y conclusión pero eliminando frases de relleno. El objetivo es que el modelo aprenda a razonar con muchos menos tokens para una calidad de salida equivalente, reduciendo latencia y coste.

Los datos de entrenamiento provienen de fuentes de dominio público: la World English Bible, los credos tempranos, la Didaché, escritos patrísticos y textos clásicos de lógica y filosofía. El dataset asociado (`serialhex/Open-Biblical-Dataset` y su variante `Open-Biblical-Dataset-GT`) es público y está bajo CC0.

## Capacidades

- Generación de texto con razonamiento teológico bíblico orientado a perícopas completas.
- Trazas de razonamiento internas (etiquetas think) en formato corto y denso, diseñadas para reducir tokens generados.
- Lectura a nivel de pasaje: incorpora contexto de quién habla, a quién y qué precede y sigue al texto citado.
- Manejo explícito de cuestiones teológicas históricamente disputadas (predestinación, naturaleza de la gracia, teología sacramental), mostrando la forma del desacuerdo en lugar de elegir una denominación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo produce trazas de razonamiento, pero no se documenta uso agéntico.
- Capacidades multilingües: no disponibles en la ficha del ajuste.
- Capacidad especial: modo de razonamiento "Grug-Think" optimizado para velocidad.

## Casos de uso

- Estudio bíblico asistido con RAG: el modelo está diseñado para razonar sobre un pasaje ya recuperado. Se integraría con un pipeline de búsqueda (grep o embeddings sobre la Biblia) que inyecte el capítulo relevante en el contexto antes de que el modelo responda, mejorando la precisión frente a depender de la memoria del modelo.
- Atención pastoral y educativa: para responder preguntas de usuarios sobre pasajes concretos ("¿qué significa Romanos 3?", "¿este versículo habla de mí o de Israel?") mostrando el razonamiento y las fuentes en lugar de una respuesta de una sola línea.
- Formación teológica y catequesis: útil para preparar material que exponga posturas históricas divergentes entre tradiciones cristianas, ya que el modelo está entrenado para señalar desacuerdos reales en lugar de ocultarlos.
- Comparación de interpretaciones confesionales: en contextos académicos o de diálogo interconfesional, el modelo puede articular la forma de una disputa (por ejemplo, gracia y respuesta humana) sin colapsarla en una sola posición.
- Despliegue local sin GPU: mediante la build GGUF (`gemma4-12b-biblical-gguf-gt`) y llama.cpp u Ollama, para usuarios que necesiten ejecutar el modelo en local sin nube ni cuenta.
- Reducción de coste en producción: la variante GT reduce tokens generados por respuesta, por lo que es adecuada para servicios con muchas consultas donde la latencia y el coste por token importan, manteniendo la misma calidad de salida que la variante no-GT.
- Investigación sobre trazas de razonamiento compactas: el dataset `Open-Biblical-Dataset-GT` y este ajuste sirven como caso de estudio reproducible de cómo reescribir trazas de razonamiento para reducir tokens sin perder calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 12B en `safetensors` a precisión completa (bf16/fp16), se requerirían del orden de 24 GB de VRAM; en cuantizaciones de 4 bits, aproximadamente 7-8 GB, aunque estos valores no están confirmados en la ficha.
- GPU recomendadas: no disponibles en la información proporcionada.
- ¿Cabe en consumer GPU?: no disponible explícitamente. La existencia de una build GGUF sugiere que puede ejecutarse en hardware de consumo con cuantización, pero no se detallan modelos concretos.
- Opciones de despliegue: `transformers` con `pipeline` y `device_map="auto"` (según el quick start de la model card); build GGUF con llama.cpp u Ollama; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles. La model card afirma que la variante GT reduce tokens generados por respuesta y, por tanto, latencia y coste, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `serialhex/gemma4-12b-biblical-qlora-gt` (este) | 12B | No disponible | Sin benchmarks publicados | CC0-1.0 | Hugging Face (0 descargas, 0 likes) |
| `serialhex/gemma4-12b-biblical-qlora` | 12B | No disponible | Sin benchmarks publicados | No disponible en la información | Hugging Face |
| `serialhex/gemma4-12b-biblical-gguf-gt` | 12B cuantizado | No disponible | Sin benchmarks publicados | No disponible en la información | Hugging Face |
| `google/gemma-4-12B-it` (base) | 12B | No disponible | No disponible en la información | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible. Al ser un ajuste sobre textos cristianos de dominio público, el modelo está orientado a esa tradición y puede no representar de forma equilibrada otras perspectivas religiosas o seculares.
- Riesgo de alucinación: la propia model card advierte de que el modelo no fue entrenado como motor de memorización bíblica; su recuerdo de redacciones exactas y referencias cruzadas se degrada como en cualquier LLM. Recomienda explícitamente usar RAG para obtener citas precisas.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; los idiomas soportados tampoco. El entrenamiento se basa en la World English Bible, por lo que el dominio principal es el inglés.
- Restricciones de licencia: el ajuste se publica bajo CC0-1.0, pero la licencia del modelo base `google/gemma-4-12B-it` no se detalla en la información proporcionada y debe verificarse antes de uso comercial.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria. No hay benchmarks publicados que respalden las afirmaciones de calidad. La variante GT asume que la reescritura de trazas no degrada la calidad, pero no se aportan métricas comparativas frente a la variante no-GT.
- El repositorio ocupa 47,3 GB, lo que implica requisitos de almacenamiento considerables para descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/serialhex/gemma4-12b-biblical-qlora-gt
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante sin Grug-Think: https://huggingface.co/serialhex/gemma4-12b-biblical-qlora
- Build GGUF (sin GT): https://huggingface.co/serialhex/gemma4-12b-biblical-gguf
- Build GGUF con GT: https://huggingface.co/serialhex/gemma4-12b-biblical-gguf-gt
- Dataset: https://huggingface.co/datasets/serialhex/Open-Biblical-Dataset
- Dataset GT: https://huggingface.co/datasets/serialhex/Open-Biblical-Dataset-GT
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
