# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2` es un ajuste fino del modelo Qwen 3.5 de 2B de parametros, desarrollado por el usuario sanggusti y publicado en Hugging Face. El modelo parte de la familia Qwen3.5 (identificada en los tags como `qwen3_5_text`) y ha sido entrenado mediante KTO (Kahneman-Tversky Optimization), una variante de optimizacion por preferencias implementada en la libreria TRL. El nombre del repositorio sugiere que el ajuste se ha realizado sobre el conjunto de datos GSM8K (problemas matematicos de primaria) en su version en indonesio, con una configuracion experimental etiquetada como "s01c language medium r2".

El modelo cuenta con 1.881.825.088 parametros totales (aproximadamente 1,88 mil millones) almacenados en formato safetensors, con un tamano de repositorio de 3,9 GB. Es un modelo de generacion de texto de tipo conversacional, disenado para su uso con la libreria transformers. La informacion publicada por el autor es practicamente inexistente: la model card es la plantilla autogenerada por Hugging Face y no contiene datos sobre arquitectura, datos de entrenamiento, hiperparametros, evaluacion ni licencia.

La relevancia de este modelo es limitada y de caracter experimental: se trata de un ajuste de preferencias sobre una tarea especifica (razonamiento matematico en indonesio) partiendo de un modelo pequeno, con cero descargas y cero likes en el momento de la consulta. Resulta util como referencia para quienes investigan tecnicas de KTO aplicadas a modelos compactos, pero no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`); detalles especificos no disponibles |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio; al ser safetensors, admite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponibles (el nombre del dataset sugiere indonesio; el modelo base Qwen3.5 es multilingue) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3.5 de 2B de parametros, un transformer decoder-only de la familia Qwen. No se dispone de informacion publicada por el autor sobre la configuracion exacta (numero de capas, dimension oculta, cabezas de atencion, tipo de atencion, uso de RoPE, etc.). El tag `qwen3_5_text` confirma que se trata de la variante exclusivamente de texto de la familia Qwen3.5, sin modulo de vision.

El entrenamiento se realizo mediante KTO (Kahneman-Tversky Optimization), una tecnica de optimizacion por preferencias que, a diferencia de DPO, no requiere pares de respuestas preferidas/rechazadas emparejadas, sino solo etiquetas binarias de deseabilidad sobre respuestas individuales. La libreria utilizada es TRL. El nombre del repositorio indica que el conjunto de datos es GSM8K en indonesio (`gsm8k-id`), con una variante de configuracion `s01c_language_medium` y una segunda ronda (`r2`). No se han publicado hiperparametros, numero de pasos, composicion del dataset ni detalles del proceso de filtrado.

## Capacidades

- Generacion de texto conversacional en formato de chat (tag `conversational`).
- Razonamiento matematico basico, presumiblemente orientado a problemas de tipo GSM8K (aritmetica de varios pasos), aunque no hay evaluacion publicada.
- Capacidad multilingue heredada del modelo base Qwen3.5; el ajuste especifico parece orientado al indonesio.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite su despliegue mediante la infraestructura de Inference Endpoints de Hugging Face.
- Soporte de tool calling, agentes o modo thinking: no disponible (no se documenta).
- Capacidades de vision o audio: no disponibles (variante de texto).

## Casos de uso

- Investigacion en optimizacion por preferencias: el modelo sirve como caso de estudio reproducible para analizar como afecta KTO a un modelo de 2B en una tarea de razonamiento matematico acotada; util para comparar con variantes DPO o RLHF sobre el mismo base.
- Evaluacion comparativa de ajustes en indonesio: permite medir la degradacion o mejora del razonamiento aritmetico en indonesio frente al Qwen3.5-2B original, siempre que se disponga de un conjunto de evaluacion propio.
- Prototipado de tutores de matematicas en indonesio: con 1,88 B de parametros cabe en GPU de consumo y puede desplegarse para demos de resolucion de problemas aritmeticos paso a paso, asumiendo verificacion manual de resultados.
- Generacion de datos sinteticos de razonamiento: el modelo puede emplearse para producir cadenas de razonamiento en indonesio que luego se filtren y se usen en el entrenamiento de modelos mayores, aunque la calidad no esta validada.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de menos de 2B, es viable en GPUs de 8-16 GB con cuantizacion, para tareas de generacion de texto de baja latencia y sin requisitos de alta precision.
- Baseline para experimentos de alineacion: util como punto de partida en laboratorios que estudien el efecto de KTO con distintos tamanos de modelo y datasets, comparando el comportamiento frente al base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion completada (todas las entradas aparecen como "[More Information Needed]"), y el repositorio no contiene ficheros de resultados ni tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,8 GB en fp16/bf16 (1,88 B de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 5 y 7 GB para contextos moderados.
- En cuantizacion de 8 bits (int8): alrededor de 2 GB de pesos, con un total estimado de 3-4 GB de VRAM.
- En cuantizacion de 4 bits (GGUF Q4): alrededor de 1,1-1,3 GB de pesos, con un total estimado de 2-3 GB.
- GPU recomendadas: cualquier GPU de consumo con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) es suficiente; para despliegue en servidor, A10G, L4 o A100 con amplio margen.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 8 GB o mas, e incluso en GPUs de 6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria nativa), vLLM, TGI, llama.cpp y Ollama tras conversion a GGUF, y Hugging Face Inference Endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles; al no haber datos publicados, no es posible dar cifras fiables. Por tamano, se espera un throughput alto en GPUs modernas, pero sin medicion verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2 | 1,88 B | no disponible | no disponible | Hugging Face (0 descargas) | Ajuste KTO sobre Qwen3.5-2B, orientado a GSM8K en indonesio; sin evaluacion publicada |
| Qwen3.5-2B (modelo base) | aprox. 2 B | no disponible en esta ficha | segun la familia Qwen (habitualmente Apache 2.0, no confirmado para esta version) | Hugging Face | Base sin ajuste de preferencias; referencia natural para medir el efecto del KTO |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (segun model card de Qwen2.5) | Apache 2.0 | Hugging Face | Alternativa compacta con contexto largo documentado y evaluacion publicada |
| SmolLM2-1.7B-Instruct | 1,71 B | 8.192 tokens (segun model card) | Apache 2.0 | Hugging Face | Modelo pequeno con model card detallada y benchmarks publicados |

La comparacion con el modelo base Qwen3.5-2B es la mas directa, pero no se dispone de sus especificaciones exactas en la informacion proporcionada. Las alternativas Qwen2.5-1.5B-Instruct y SmolLM2-1.7B-Instruct se incluyen como referencia de categoria por tamano, no como equivalentes funcionales.

## Limitaciones y advertencias

- Model card autogenerada y sin completar: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto, lo que impide validar el comportamiento del modelo.
- Licencia no especificada: no es posible determinar si se permite uso comercial; debe consultarse al autor antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: como todo modelo de lenguaje de 2B, especialmente tras un ajuste de preferencias sobre un dataset acotado, puede generar razonamientos plausibles pero incorrectos en matematicas.
- Sesgos desconocidos: al no documentarse la composicion del dataset ni el proceso de filtrado, no se pueden evaluar sesgos de genero, idioma o contenido.
- Limitacion de idioma: el ajuste parece orientado al indonesio; el rendimiento en castellano u otros idiomas no esta verificado y podria degradarse respecto al base.
- Contexto desconocido: se desconoce la longitud de contexto soportada, lo que impide planificar su uso en tareas de contexto largo.
- Cero adopcion: sin descargas ni likes, no hay evidencia de uso en la comunidad ni reportes de calidad independientes.
- Fecha de creacion futura (2026-12-10): el repositorio presenta metadatos anomalos en la fecha, lo que sugiere que puede tratarse de un artefacto de pruebas o de un error de publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2
- Libreria TRL (KTO): https://github.com/huggingface/trl
- Paper de KTO (Kahneman-Tversky Optimization): https://arxiv.org/abs/2402.01306
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- Conjunto de datos GSM8K (paper original): https://arxiv.org/abs/2110.14168
