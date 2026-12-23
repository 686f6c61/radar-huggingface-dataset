# Parth0124/vlm-grounded-chart-qa

## Resumen

`Parth0124/vlm-grounded-chart-qa` es un adaptador LoRA/QLoRA publicado por el usuario Parth0124 sobre el modelo base `Qwen/Qwen3-VL-2B-Instruct`, orientado a la tarea de *chart question answering* (responder preguntas sobre graficos) con capacidades de *grounding* (localizar visualmente la region del grafico que justifica la respuesta) y *abstention* (abstenerse de responder cuando la informacion no esta en la imagen). El repositorio se distribuye en formato PEFT, con pesos en safetensors y un tamano aproximado de 0.6 GB, lo que corresponde al adaptador y no al modelo base completo.

El modelo esta etiquetado con el dataset `ahmed-masry/ChartQA` y la libreria PEFT, lo que indica un ajuste fino supervisado sobre ese corpus de preguntas y respuestas sobre graficos. La pipeline declarada es `image-text-to-text` y el unico idioma soportado es ingles. El acceso al repositorio esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia practica es limitada pero concreta: se trata de un adaptador ligero y de bajo coste computacional (modelo base de 2B parametros) que anade a un VLM generico la capacidad de responder preguntas sobre graficos citando la region relevante y de rechazar preguntas no respondibles, dos requisitos habituales en pipelines de analisis documental y generacion de informes automatizados. No hay informacion publicada sobre benchmarks, licencia ni detalles de entrenamiento mas alla de las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/QLoRA) sobre un VLM transformer multimodal; arquitectura exacta del modelo base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (modelo base Qwen3-VL-2B-Instruct: aproximadamente 2B parametros; tamano del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio indica QLoRA en el entrenamiento, no cuantizaciones de inferencia publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio PEFT, tamano aproximado 0.6 GB) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador PEFT (LoRA/QLoRA) que se carga sobre el modelo base `Qwen/Qwen3-VL-2B-Instruct`, un modelo de vision-lenguaje de aproximadamente 2B parametros. La arquitectura subyacente es, por tanto, la del VLM base: un transformer multimodal que procesa imagenes y texto y genera texto. La informacion disponible no detalla la arquitectura interna del adaptador ni la configuracion exacta de LoRA (rango, alpha, modulos objetivo).

El entrenamiento se asocia al dataset `ahmed-masry/ChartQA`, segun las etiquetas del repositorio, lo que sugiere ajuste fino supervisado sobre pares pregunta-respuesta de graficos. Las etiquetas `grounding` y `abstention` indican que el ajuste busca ensenar al modelo a localizar la region del grafico relevante para la respuesta y a rechazar preguntas cuya respuesta no es deducible de la imagen. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni hiperparametros.

## Capacidades

- Respuesta a preguntas sobre graficos (chart question answering) en ingles.
- Grounding visual: localizacion de la region del grafico que sustenta la respuesta, segun las etiquetas del repositorio.
- Abstention: capacidad declarada de abstenerse cuando la pregunta no es respondible a partir de la imagen.
- Procesamiento de entrada imagen-texto y generacion de texto (pipeline `image-text-to-text`).
- Capacidades heredadas del modelo base Qwen3-VL-2B-Instruct (razonamiento visual general, generacion de texto); no detalladas en la informacion proporcionada.
- Soporte de tool calling, agentes, modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis automatizado de informes financieros: el modelo recibe graficos de resultados (barras, lineas, dispersion) y responde preguntas como "que trimestre tuvo mayor crecimiento", citando la region del grafico que justifica la respuesta gracias a la capacidad de grounding.
- Extraccion de datos de dashboards en pipelines de BI: integrado en un flujo que envia capturas de paneles y genera resumenes textuales de las metricas visibles, con abstención cuando un valor no aparece en la imagen.
- Control de calidad de publicaciones cientificas: revision automatica de figuras en articulos para verificar que los valores citados en el texto coinciden con los representados en el grafico.
- Asistente de accesibilidad para graficos: generacion de descripciones y respuestas a preguntas sobre figuras para usuarios con discapacidad visual, aprovechando el bajo coste del modelo de 2B.
- Educacion y tutoria: un sistema de preguntas y respuestas sobre graficos de libros de texto o examenes, donde la abstención evita respuestas inventadas cuando la pregunta excede la informacion de la figura.
- Verificacion de consistencia en informes regulatorios: comprobacion de que las cifras reportadas en tablas y graficos de un documento son coherentes, marcando como no respondibles las consultas que requieren datos ausentes.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador sobre un modelo de 2B parametros, puede desplegarse en una unica GPU de consumo para experimentacion con chart QA sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un VLM de 2B parametros en precision bf16 requiere del orden de 4-6 GB de VRAM solo para pesos, mas memoria para el procesador de vision y el cache KV; el adaptador anade una sobrecarga pequena (el repositorio ocupa aproximadamente 0.6 GB).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base, cabria esperar funcionamiento en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 2B del modelo base, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3-VL-2B-Instruct, el despliegue requiere cargar el modelo base y el adaptador con la libreria PEFT (por ejemplo, via Transformers). Soporte especifico en vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parth0124/vlm-grounded-chart-qa | Adaptador sobre base de ~2B | No disponible | Chart QA con grounding y abstention | No disponible | Gated en Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct (modelo base) | ~2B | No disponible en la informacion proporcionada | VLM generalista | No disponible en la informacion proporcionada | Publico en Hugging Face |
| Otros adaptadores de ChartQA sobre VLMs | No disponible | No disponible | Chart QA | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- Solo soporta ingles; cualquier consulta en otro idioma queda fuera del ambito declarado.
- El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar su uso automatizado en pipelines.
- La licencia no esta disponible, por lo que no puede asumirse permiso para uso comercial sin verificacion previa con el autor.
- Al ser un adaptador LoRA/QLoRA, su funcionamiento depende de la version exacta del modelo base Qwen3-VL-2B-Instruct; cambios en el base pueden degradar el comportamiento.
- La capacidad de abstention y grounding se declara en las etiquetas del repositorio, pero no hay benchmarks publicados que cuantifiquen su fiabilidad; existe riesgo de respuestas erroneas o de abstenerse en exceso.
- Riesgo de alucinacion inherente a los VLMs de 2B parametros, especialmente en graficos densos o con valores poco legibles.
- No hay informacion sobre sesgos, datos de entrenamiento detallados ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Parth0124/vlm-grounded-chart-qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset citado: https://huggingface.co/datasets/ahmed-masry/ChartQA
