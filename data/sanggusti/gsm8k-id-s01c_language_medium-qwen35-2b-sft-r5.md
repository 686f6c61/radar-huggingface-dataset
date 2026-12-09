# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r5` es un ajuste fino supervisado (SFT) del modelo Qwen 3.5 de 2B de parametros, publicado por el usuario `sanggusti` en Hugging Face. El nombre del repositorio sugiere que el entrenamiento se ha realizado sobre el conjunto de datos GSM8K en su variante en indonesio (`gsm8k-id`), con una configuracion experimental identificada como `s01c`, variante de idioma "medium" y la quinta repeticion (`r5`) del experimento. El modelo esta pensado, por tanto, para resolver problemas matematicos de nivel escolar expresados en indonesio.

El modelo emplea la arquitectura `qwen3_5_text`, segun la etiqueta de transformers declarada por el autor, y cuenta con 1.881.825.088 parametros totales segun los pesos en safetensors. El repositorio ocupa 3,9 GB, lo que es coherente con un checkpoint en precision completa (fp32) o bf16 para ese numero de parametros. Se ha entrenado con la libreria TRL mediante SFT, e incluye la etiqueta `endpoints_compatible`, lo que indica que puede desplegarse en la infraestructura de inferencia de Hugging Face.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo de investigacion, sin model card sustantiva, sin licencia declarada y sin resultados de evaluacion publicados. Su interes radica en ser un ejemplo de ajuste fino de un modelo pequeno (2B) para una tarea especifica (razonamiento matematico) en un idioma de bajos recursos como el indonesio, un escenario cada vez mas comun en la investigacion aplicada con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer decoder-only, segun etiqueta de transformers) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el nombre del repo sugiere indonesio para la tarea de entrenamiento) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La etiqueta `qwen3_5_text` indica que el modelo base pertenece a la familia Qwen 3.5 en su variante de texto, un transformer decoder-only. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni vocabulario, ya que la model card es la plantilla autogenerada de Hugging Face y no incluye datos tecnicos. Tampoco se especifica si el modelo base incorpora innovaciones como atencion lineal o decodificacion especulativa.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) con la libreria TRL, segun las etiquetas del repositorio. El nombre del modelo apunta a un dataset GSM8K traducido al indonesio (`gsm8k-id`), con una variante de prompt o configuracion `language_medium` y la repeticion `r5`. No se han publicado hiperparametros, numero de tokens de entrenamiento, composicion del dataset ni si hubo etapas posteriores de RLHF o DPO. Tampoco se documenta el modelo base exacto del que parte el ajuste.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational`.
- Razonamiento matematico de nivel escolar, presumiblemente en indonesio, dado el dataset de entrenamiento (GSM8K-id).
- Generacion de texto autoregresiva estandar mediante `transformers`.
- Compatibilidad con endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; el ajuste parece orientado al indonesio.

## Casos de uso

- Evaluacion de ajuste fino en matematicas: utilizar el modelo como referencia para medir como un SFT sobre GSM8K-id afecta al rendimiento de un modelo base de 2B en problemas aritmeticos de varios pasos.
- Investigacion en idiomas de bajos recursos: servir como punto de partida para estudiar la transferencia de capacidades matematicas del ingles al indonesio en modelos pequenos.
- Generacion de explicaciones paso a paso: el modelo puede producir cadenas de razonamiento para problemas de primaria, utiles como material didactico tras validacion humana.
- Baseline en experimentos de ablacion: comparar la variante `r5` con otras repeticiones (`r1`, `r2`, etc.) del mismo autor para analizar la varianza del entrenamiento.
- Prototipado de tutores matematicos en indonesio: desplegar el modelo en un entorno controlado para generar borradores de soluciones que un docente revise antes de publicar.
- Pruebas de infraestructura de despliegue: al ser un modelo de 2B con pesos safetensors, sirve para validar pipelines de inferencia con vLLM o TGI en hardware modesto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion con datos, y no se dispone de cifras de GSM8K, MMLU ni otras metricas para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,8 GB en fp16/bf16 y alrededor de 1,9 GB en cuantizacion de 8 bits; en 4 bits, en torno a 1 GB mas overhead.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente en fp16; para cuantizacion 4 bits bastan 4-6 GB.
- Cabe en GPU consumer: si, practicamente en toda la gama media y alta actual.
- Opciones de despliegue: `transformers` (biblioteca declarada), endpoints de Hugging Face (etiqueta `endpoints_compatible`), y previsiblemente vLLM o TGI si la arquitectura `qwen3_5_text` esta soportada por esas herramientas; no se han publicado conversiones a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-qwen35-2b-sft-r5 | 1,88 B | no disponible | no disponible | Hugging Face |
| Qwen 2.5 1.5B Instruct | 1,54 B | 32 768 tokens | Apache 2.0 | Hugging Face |
| Qwen 2.5 3B Instruct | 3,09 B | 32 768 tokens | Qwen Research License | Hugging Face |
| Gemma 2 2B Instruct | 2,61 B | 8 192 tokens | Gemma Terms of Use | Hugging Face |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo analizado, por lo que no es posible establecer una comparacion cuantitativa con las alternativas. Las cifras de los modelos de referencia corresponden a sus especificaciones publicas.

## Limitaciones y advertencias

- Model card autogenerada sin informacion sustantiva: no hay datos de sesgos, riesgos ni usos fuera de alcance.
- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribucion; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Riesgo elevado de alucinacion en razonamiento matematico: los modelos de 2B ajustados con SFT sobre GSM8K suelen fallar en problemas con mas pasos o con distracciones, y no se han publicado evaluaciones que cuantifiquen este extremo.
- Idiomas: el ajuste parece centrado en indonesio; el rendimiento en castellano o en otros idiomas no esta documentado y probablemente sea deficiente.
- Longitud de contexto desconocida: limita el diseno de aplicaciones que requieran ventanas largas.
- Sin garantias de calidad: el repositorio no tiene descargas ni likes, y el nombre sugiere un experimento de investigacion (repeticion `r5`), no un modelo listo para produccion.
- Posible sobreajuste al formato de GSM8K-id: el modelo puede degradarse en tareas generales de conversacion tras el SFT.
- No se documenta el modelo base exacto, lo que dificulta auditar la procedencia de los pesos y sus terminos de uso originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r5
- Paper de TRL (referencia de la libreria de entrenamiento): https://arxiv.org/abs/1910.09700
- Documentacion de TRL: https://huggingface.co/docs/trl
- Dataset GSM8K original: https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
