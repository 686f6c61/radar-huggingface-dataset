# selective-lora/selective-lora-adapters

## Resumen

Los adaptadores Selective LoRA son un conjunto de adaptadores PEFT (LoRA) entrenados sobre Qwen2.5-1.5B-Instruct para la tarea de razonamiento sobre documentos DROP (Discrete Reasoning Over Paragraphs). Los desarrolla el equipo selective-lora en el marco del proyecto final del curso CS 6222 de Georgia Tech (otoño de 2026) y acompañan al articulo "Share the Bottom, Adapt the Top: Exact Cross-Adapter KV Sharing with Layer-Restricted LoRA".

La idea central es que un adaptador LoRA entrenado solo en las capas superiores (a partir de un corte k) deja intacta la KV cache de las capas inferiores, de modo que una unica pasada del modelo base sobre un documento puede reutilizarse para servir a multiples adaptadores sin recomputar el prefijo. El repositorio incluye adaptadores de referencia (LoRA completo en las 28 capas), adaptadores con restriccion de capas para distintos valores de k, variantes con mascara de prefijo, un adaptador elastico y controles de orden de pregunta.

El interes practico es de investigacion y de infraestructura de serving: demuestra como reducir el coste de atencion en escenarios multi-adaptador sobre un mismo contexto largo, con un modelo pequeno (1.500 millones de parametros) y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones en el modelo base; los adaptadores son de rango 16 (numero exacto de parametros por adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; heredada del modelo base Qwen2.5-1.5B-Instruct (32.768 tokens segun especificaciones publicas de Qwen, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible; los adaptadores se entrenaron en bf16 y el repo pesa 3,0 GB |
| Idiomas soportados | no disponibles (el dataset DROP es en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 16, alpha 32 y dropout 0,05, aplicado sobre un subconjunto de las 28 capas del transformer de Qwen2.5-1.5B-Instruct. La innovacion es la restriccion por capas: si el adaptador solo modifica las capas k y superiores, las proyecciones de clave y valor de las capas inferiores coinciden con las del modelo base, lo que permite compartir exactamente la KV cache del prefijo entre el modelo base y todos los adaptadores entrenados con el mismo corte. La variante con mascara de prefijo anade ademas una mascara de atencion modificada en la que los tokens del prompt asisten de forma bidireccional por encima del corte k.

El entrenamiento usa 77.400 preguntas del split de entrenamiento de DROP (ucinlp/drop), con programacion de learning rate coseno, 3 epocas y precision bf16 sobre GPUs H100/H200. Se entrenaron entre 3 y 5 semillas por configuracion. El repositorio incluye LoRA completo en las 28 capas como referencia, restricciones por capas para k = 9, 11, 12, 13 y 14, mascaras de prefijo para k = 0, 7, 9, 11, 12, 13 y 14, un adaptador elastico entrenado para cortes de 7 a 17 y controles de orden pregunta-pasaje (Qfirst, Qboth). Los nombres de ejecucion codifican la configuracion: `L<k>` indica capas desde k, `M<k>` mascara de prefijo desde k y `t<n>` la semilla.

## Capacidades

- Razonamiento extractivo y aritmetico sobre parrafos: la tarea DROP exige localizar y operar sobre cifras y entidades dispersas en un texto.
- Comprension lectora multi-hop dentro de un mismo documento.
- Servicio multi-adaptador con KV cache compartida: una sola pasada del modelo base sirve a varios adaptadores con el mismo corte k.
- Reutilizacion de prefijo (prefix caching) en escenarios de muchos adaptadores sobre el mismo contexto.
- Adaptador elastico que cubre cortes de capas de 7 a 17 con un unico conjunto de pesos.
- No soporta tool calling, agentes, vision ni audio de forma especifica; estas capacidades, si existen, provienen del modelo base Qwen2.5-1.5B-Instruct y no estan validadas en estos adaptadores.

## Casos de uso

- Serving multi-tenant de preguntas sobre documentos: varios adaptadores especializados comparten la KV cache del documento comun, reduciendo el coste de prefill en entornos con muchos clientes y un mismo corpus.
- Investigacion en eficiencia de atencion: banco de pruebas reproducible para medir el ahorro de memoria y computo al restringir adaptadores a capas superiores.
- Evaluacion de tecnicas de comparticion de KV cache: los adaptadores con distintos valores de k permiten trazar la curva de compromiso entre calidad (EM en DROP) y ahorro de cache.
- Prototipado de asistentes de analisis financiero o de informes: DROP esta centrado en operaciones sobre cifras en texto, un dominio cercano a la extraccion de metricas de documentos.
- Docencia y reproduccion de resultados: el repositorio incluye configuraciones, semillas y salidas de evaluacion para replicar las tablas del articulo.
- Experimentacion con mascaras de atencion no causales en el prompt: las variantes de mascara de prefijo permiten estudiar el efecto de la atencion bidireccional en el contexto.
- Despliegue ligero en una sola GPU: el modelo base de 1.500 millones de parametros y los adaptadores de rango 16 caben en GPUs de consumo, lo que facilita pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas del split de test de DROP del articulo y a un repositorio de dataset complementario con `runs.csv` y los `results.json` de cada ejecucion, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: el modelo base en bf16 ocupa aproximadamente 3 GB de pesos; con overhead de activaciones y KV cache para contexto largo, se recomienda un minimo de 8 GB de VRAM. La cuantizacion a 8 bits o 4 bits (no documentada en el repo) reduciria el peso a unos 1,5 GB o 0,8 GB respectivamente.
- GPUs recomendadas: H100/H200 fueron las usadas para entrenamiento; para inferencia basta una RTX 4090, RTX 3090, L4 o A10G.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Opciones de despliegue: `transformers` + `peft` es la via documentada; vLLM, TGI y llama.cpp no estan validados en la model card. Las variantes con mascara de prefijo requieren el codigo del proyecto `selective_lora`, ya que PEFT estandar aplica atencion causal y no reproduce los resultados reportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selective LoRA adapters (Qwen2.5-1.5B) | 1.500 M base + LoRA r16 | no disponible | Adaptadores con restriccion de capas y KV compartida | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens | Modelo base instruct | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7.000 M | 131.072 tokens | Modelo instruct de mayor tamano | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1.200 M | 128.000 tokens | Modelo instruct ligero | Llama 3.2 Community License | Hugging Face |

La comparacion relevante no es de calidad bruta sino de infraestructura: estos adaptadores no compiten con un modelo instruct generalista, sino que demuestran una tecnica de serving que puede aplicarse a otros modelos base.

## Limitaciones y advertencias

- Las variantes con mascara de prefijo no reproducen sus resultados con PEFT estandar; requieren el codigo `selective_lora` con la mascara de atencion modificada.
- El entrenamiento se limita a DROP en ingles; el rendimiento en otros dominios o idiomas no esta evaluado.
- El modelo base de 1.500 millones de parametros tiene una capacidad de razonamiento limitada frente a modelos de mayor tamano; los adaptadores solo especializan, no amplian esa capacidad.
- Riesgo de alucinacion en respuestas extractivas: en tareas DROP el modelo puede generar entidades o cifras no presentes en el pasaje.
- El repositorio pesa 3,0 GB y contiene multiples adaptadores y semillas; conviene descargar solo la subcarpeta concreta.
- Licencia Apache 2.0 permite uso comercial, pero el articulo y los resultados son de un proyecto academico sin garantia de mantenimiento.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion externa.
- No se documentan sesgos especificos; al heredar el modelo base Qwen2.5, arrastra los sesgos de sus datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/selective-lora/selective-lora-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/ucinlp/drop
- Repositorio de dataset complementario con `runs.csv` y `results.json`: no disponible (mencionado en la model card sin URL)
- Codigo del proyecto `selective_lora`: no disponible (mencionado en la model card sin URL)
- Articulo "Share the Bottom, Adapt the Top: Exact Cross-Adapter KV Sharing with Layer-Restricted LoRA": no disponible (solo referencia bibliografica)
