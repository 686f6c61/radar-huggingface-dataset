# ntirth005/full30k-gemma-3-1b-it-lr0.0005

## Resumen

`ntirth005/full30k-gemma-3-1b-it-lr0.0005` es un adaptador LoRA entrenado sobre el modelo base `google/gemma-3-1b-it` para la tarea de reconocimiento de entidades nombradas (NER) en hindi, con salida en formato JSON. Lo desarrolla el usuario de Hugging Face `ntirth005` y se distribuye como un repositorio PEFT de 1,6 GB con pesos en safetensors y licencia Apache 2.0.

El adaptador se entrena sobre 30.000 filas derivadas del conjunto `naamapadam-hi`, con configuracion LoRA de rango 16, alpha 32, dropout 0,05 aplicada a todas las capas lineales. El modelo resuelve la extraccion estructurada de entidades de tipo persona (PER), organizacion (ORG) y localizacion (LOC) a partir de texto en hindi, devolviendo un objeto JSON con la lista de entidades detectadas.

Es relevante porque demuestra un caso de ajuste fino ligero y reproducible (Tesla T4, 230 minutos de entrenamiento, fp32) para una tarea de extraccion de informacion en un idioma de bajos recursos como el hindi, con metricas de validacion publicadas y una tasa de JSON invalido del 0,3 %. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el checkpoint se selecciona por perdida de validacion sobre etiquetas generadas automaticamente, no por revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only `google/gemma-3-1b-it` |
| Parametros totales | No disponible (modelo base de 1B; el adaptador LoRA r=16, alpha=32 sobre todas las capas lineales, tamano del repo 1,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 de Google. El ajuste se realiza con LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a todas las capas lineales del modelo base, lo que permite adaptar un modelo de 1B de parametros con un coste de entrenamiento reducido.

El entrenamiento usa 30.000 filas del fichero `train_rules_30k.jsonl`, generado a partir del conjunto procesado `naamapadam-hi`. Hiperparametros documentados: learning rate 0,0005 con scheduler coseno, batch efectivo de 16, 1.875 pasos, semilla 0, precision fp32 y una GPU Tesla T4 con un tiempo de entrenamiento de 230,1 minutos (235,4 minutos de GPU totales). El checkpoint se elige por perdida de validacion (mejor valor 0,1064) y no se usa el conjunto de test. La validacion se realiza sobre 300 frases etiquetadas automaticamente con coincidencia exacta estricta.

## Capacidades

- Reconocimiento de entidades nombradas en hindi con tres tipos: PER (persona), ORG (organizacion) y LOC (localizacion).
- Generacion de salida estructurada en JSON con el esquema `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`.
- Sigue el formato de prompt definido en la funcion `hindi_ner.build_messages` del repositorio del proyecto.
- Tasa de JSON invalido del 0,3 % en validacion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- Capacidad multilingue limitada al hindi segun la etiqueta de idioma declarada.

## Casos de uso

- Extraccion de entidades en documentos administrativos en hindi: el adaptador recibe el texto de un formulario o comunicado y devuelve las personas, organizaciones y localizaciones mencionadas en JSON, listo para indexar en una base de datos.
- Enriquecimiento de articulos de prensa en hindi: se procesa el cuerpo de la noticia y se extraen entidades para construir grafos de conocimiento o etiquetado tematico, aprovechando la salida JSON directamente consumible por un pipeline.
- Anonimizacion previa a la publicacion: el modelo identifica nombres de personas y organizaciones en textos en hindi para sustituirlos antes de compartir datos, aunque con las cautelas de precision indicadas en la seccion de limitaciones.
- Indexacion y busqueda semantica de corpus en hindi: las entidades extraidas se usan como metadatos filtrables en un motor de busqueda sobre documentos en hindi.
- Analisis de redes de menciones en redes sociales: se procesan publicaciones en hindi para detectar personas y organizaciones recurrentes y construir co-ocurrencias, siempre que el volumen lo justifique frente a un modelo NER dedicado.
- Prototipado de tareas de informacion estructurada con Gemma 3: el adaptador sirve como ejemplo reproducible de ajuste LoRA de bajo coste (Tesla T4, 230 minutos) para equipos que quieran replicar el flujo con otro dominio o idioma.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (300 frases etiquetadas automaticamente, coincidencia exacta estricta, 0,3 % de JSON invalido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,691 | 0,761 | 0,725 |
| ORG | 0,605 | 0,595 | 0,600 |
| LOC | 0,764 | 0,817 | 0,790 |
| Global | 0,689 | 0,722 | 0,705 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al estar sobre un modelo base de 1B en precision fp32 durante el entrenamiento, la inferencia en fp16/bf16 o cuantizacion de 4/8 bits cabe holgadamente en GPU consumer.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4; para inferencia son suficientes GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y tambien A100/H100 si se despliega a escala.
- Cabe en GPU consumer: si, dado que el modelo base es de 1B de parametros y el adaptador LoRA es ligero (repo de 1,6 GB).
- Opciones de despliegue: PEFT con `transformers` para cargar el adaptador sobre `google/gemma-3-1b-it`; no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles. El tiempo de entrenamiento documentado es de 230,1 minutos en Tesla T4 para 1.875 pasos con batch efectivo 16.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el adaptador se apoya en `google/gemma-3-1b-it` (modelo base de 1B de parametros, licencia Gemma) y se distribuye con licencia Apache 2.0, pero no hay cifras comparativas de otros adaptadores NER en hindi en la informacion disponible.

## Limitaciones y advertencias

- El conjunto de validacion esta etiquetado automaticamente y se evalua con coincidencia exacta estricta, por lo que las metricas pueden no reflejar el rendimiento frente a anotaciones humanas.
- El F1 global es 0,705, con un F1 de 0,600 en ORG, lo que indica un rendimiento moderado y riesgo de errores en entidades de organizacion.
- El modelo esta especializado en hindi y en tres tipos de entidad (PER, ORG, LOC); no se documenta soporte para otros idiomas ni otras categorias.
- La salida es JSON y depende del formato de prompt de `hindi_ner.build_messages`; un prompt distinto puede degradar el resultado o producir JSON invalido (0,3 % en validacion).
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera del conjunto de validacion.
- La licencia del adaptador es Apache 2.0, pero el uso del modelo base `google/gemma-3-1b-it` queda sujeto a los terminos de la licencia de Gemma; conviene revisarlos antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de uso en produccion ni mantenimiento posterior.
- No se documentan requisitos de contexto maximo ni comportamiento con textos largos.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/full30k-gemma-3-1b-it-lr0.0005
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
