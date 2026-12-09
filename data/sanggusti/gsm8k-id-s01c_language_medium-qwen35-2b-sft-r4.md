# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

El modelo `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4` es un ajuste fino por supervisión (SFT) publicado en Hugging Face por el usuario sanggusti. Se trata de un derivado de la familia Qwen 3.5, concretamente de una variante de aproximadamente 2 mil millones de parámetros (1.881.825.088 según los pesos en safetensors), etiquetada internamente como `qwen3_5_text` en el campo de arquitectura de transformers. El nombre del repositorio sugiere que el ajuste se ha realizado sobre el conjunto de datos GSM8K en indonesio (`gsm8k-id`), con una configuración experimental identificada como `s01c_language_medium`, y que emplea la librería TRL para el entrenamiento supervisado.

El problema que aborda es el razonamiento aritmético de varios pasos en indonesio, un ámbito donde los modelos pequeños suelen degradarse respecto a su rendimiento en inglés. Al partir de una base Qwen 3.5 de 2B y aplicar SFT sobre ejemplos GSM8K traducidos, el autor busca un modelo compacto capaz de resolver problemas matemáticos elementales en ese idioma con un coste de inferencia bajo.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva (la existente es la plantilla automática de Hugging Face sin rellenar) y sin licencia declarada. Es útil como referencia para quienes experimentan con ajuste fino de modelos pequeños para matemáticas multilingües, pero no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer decoder-only, segun el campo `architecture` de transformers) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (el nombre sugiere indonesio para GSM8K, pero no se declara oficialmente) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `qwen3_5_text`, lo que indica un transformer decoder-only de la familia Qwen 3.5 en su variante textual. El tamaño real de los pesos (1,88 B de parámetros) corresponde a una base de aproximadamente 2B, coherente con la nomenclatura del repositorio (`qwen35-2b`). No se dispone de información sobre el número de capas, dimensión oculta, número de cabezas de atención ni longitud de contexto nativa, ya que la model card no aporta detalles técnicos.

En cuanto al entrenamiento, los tags confirman el uso de TRL y SFT (supervised fine-tuning). El identificador `gsm8k-id` apunta a un conjunto de datos GSM8K traducido al indonesio, y `s01c_language_medium` sugiere una configuración experimental concreta (posiblemente una semilla o variante de prompt/idioma). No se documentan hiperparámetros, número de tokens de entrenamiento, composición del dataset, ni si hubo etapas posteriores de RLHF o DPO. Tampoco se indica la precisión de entrenamiento (bf16, fp16, etc.) ni la infraestructura utilizada.

## Capacidades

- Generación de texto conversacional, según el tag `conversational`.
- Razonamiento aritmético de varios pasos, presumiblemente orientado a problemas tipo GSM8K en indonesio (por el nombre del repositorio).
- Soporte de tool calling / function calling: no disponible (no se declara).
- Soporte de agentes y razonamiento multi-paso: no disponible más allá del razonamiento aritmético implícito.
- Capacidades multilingües: no declaradas oficialmente; el identificador sugiere foco en indonesio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de ajuste fino para matemáticas en indonesio: usar el modelo como referencia para medir cuánto mejora una base Qwen 3.5 de 2B tras SFT sobre GSM8K traducido, comparando con la base sin ajustar en el mismo conjunto de evaluación.
- Prototipado de tutores de matemáticas elementales en indonesio: el modelo puede generar cadenas de razonamiento paso a paso para problemas aritméticos de primaria, adecuado por su bajo coste de inferencia en hardware modesto.
- Investigación sobre transferencia lingüística: analizar si el SFT en indonesio preserva o degrada las capacidades aritméticas en inglés de la base, útil para estudiar olvido catastrófico en modelos pequeños.
- Generación de datos sintéticos de razonamiento: emplear el modelo para producir soluciones paso a paso que luego se filtren y reutilicen en pipelines de destilación o aumento de datos.
- Pruebas de robustez y alucinación en modelos pequeños: servir como caso de estudio de hasta qué punto un modelo de 2B ajustado con SFT mantiene la coherencia en problemas de varios pasos.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de menos de 2B parámetros, puede ejecutarse en CPU o en GPUs de gama baja para tareas de generación corta, siempre que se acepte la ausencia de garantías de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 3,8 GB solo para pesos, más overhead de activaciones y caché KV (típicamente 4-6 GB en total según longitud de contexto).
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB para pesos; en 4 bits, alrededor de 1 GB (aunque no se publican cuantizaciones oficiales, es viable generarlas con herramientas estándar).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) es suficiente en fp16; también cabe en GPUs de 4-6 GB si se cuantiza.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas de gama media.
- Opciones de despliegue: transformers (nativo, dado el formato safetensors), vLLM y TGI para servir en producción, llama.cpp/Ollama tras conversión a GGUF (no publicada, pero factible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4 | 1,88 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Math-1.5B-Instruct | 1,54 B | 4.096 tokens | Apache 2.0 | Hugging Face |
| Gemma-2-2B-it | 2,6 B | 8.192 tokens | Gemma Terms | Hugging Face |

La comparación con Qwen2.5-Math es la más pertinente por tarea (matemáticas), aunque el modelo evaluado se orienta al indonesio y no declara métricas. Frente a alternativas consolidadas, este ajuste carece de licencia, benchmarks y documentación, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: la existente es la plantilla automática de Hugging Face sin rellenar, lo que impide conocer el dataset exacto, hiperparámetros y procedencia de los datos.
- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución; en la práctica, debe tratarse como no apto para producción hasta que el autor aclare la licencia.
- Riesgo elevado de alucinación en razonamiento aritmético: los modelos de 2B ajustados con SFT sobre GSM8K suelen fallar en problemas fuera de la distribución del conjunto de entrenamiento.
- Idiomas no declarados oficialmente: el foco parece ser el indonesio, pero no hay confirmación; el rendimiento en castellano o inglés es incierto.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones largas o documentos extensos.
- Cero tracción en la comunidad (0 descargas, 0 likes): no hay validación externa ni reportes de uso que respalden su calidad.
- Fecha de creación anómala (2026-12-09): conviene verificar la integridad del repositorio antes de confiar en él.
- Sin cuantizaciones publicadas: quien quiera desplegarlo en llama.cpp u Ollama deberá convertir los pesos por su cuenta.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4
- Repositorio TRL (librería de entrenamiento citada en los tags): https://github.com/huggingface/trl
- Paper de TRL citado en los tags (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) sobre emisiones: https://arxiv.org/abs/1910.09700
