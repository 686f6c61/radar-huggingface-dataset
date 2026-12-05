# sumeyye42/watsons-sentiment-bert-tr

## Resumen

watsons-sentiment-bert-tr es un modelo de clasificacion de texto en turco obtenido mediante fine-tuning del checkpoint dbmdz/bert-base-turkish-cased. Lo publica el usuario sumeyye42 en Hugging Face bajo licencia MIT y esta orientado a analisis de sentimiento, presumiblemente sobre resenas o comentarios de clientes del entorno de la marca Watsons (drogueria y retail de salud y belleza). El problema que aborda es acotado: asignar una etiqueta de polaridad a un texto corto en turco, no la generacion libre ni el razonamiento multi-paso.

Tecnicamente es un BERT base de arquitectura transformer encoder-only, con 110.618.882 parametros totales, pesos en safetensors y un repositorio de 1,3 GB. La model card es la generada automaticamente por el Trainer de Hugging Face y no documenta ni el dataset de entrenamiento ni las etiquetas de salida, de modo que buena parte de las especificaciones habituales (idiomas declarados, composicion del corpus, numero de clases) figuran como no disponibles.

Su relevancia actual es limitada y muy especifica: sirve como ejemplo de fine-tuning ligero de un encoder turco para una tarea de clasificacion concreta, con un coste de inferencia bajo y una licencia permisiva que facilita su reutilizacion interna. No es un modelo de proposito general ni compite con los LLM generativos; su interes esta en el dominio vertical y en el idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT base) |
| Parametros totales | 110.618.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del BERT base turco, tipicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible en la model card; al ser BERT es viable cuantizacion dinamica INT8 y exportacion a ONNX, aunque no se documenta |
| Idiomas soportados | no disponible en la model card; el modelo base es especifico de turco |
| Licencia | MIT |
| Formato de pesos | safetensors (tambien compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de dbmdz/bert-base-turkish-cased, un BERT base con vocabulario en turco con distincion de mayusculas y minusculas. Sobre ese checkpoint se aplico un fine-tuning supervisado de clasificacion de secuencias con la libreria transformers (version 5.22.2 segun la model card), PyTorch 2.15.0 y Datasets 5.2.0. No hay indicios de RLHF, DPO ni tecnicas de alineacion: es un ajuste supervisado clasico con cabeza de clasificacion.

Los hiperparametros documentados son learning rate 2e-5, batch de entrenamiento y evaluacion de 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y 3 epocas, lo que corresponde a 1500 pasos de entrenamiento. La perdida de entrenamiento cae de 0,2269 en la primera epoca a 0,0367 en la tercera, mientras la perdida de validacion se estanca (0,1304, 0,1514 y 0,1298), senal de que el modelo empieza a sobreajustar en la segunda epoca y se recupera ligeramente en la tercera. No se especifica el corpus, el numero de ejemplos, el reparto train/validation ni el esquema de etiquetas.

## Capacidades

- Clasificacion de texto corto en turco, presumiblemente polaridad de sentimiento (positivo/negativo o esquema equivalente, no documentado).
- Inferencia rapida y de bajo coste al tratarse de un encoder de 110 millones de parametros.
- Devuelve puntuaciones por clase mediante la pipeline text-classification de transformers.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades de vision ni audio.
- Cobertura multilingue no disponible; el modelo base esta especializado en turco.

## Casos de uso

- Analisis de sentimiento de resenas de producto en turco: el modelo clasifica comentarios cortos de clientes sobre articulos de drogueria y belleza, un dominio coherente con el nombre del checkpoint y con la ventana de 512 tokens del BERT base.
- Monitorizacion de reputacion en redes sociales: procesar menciones y tuits en turco por lotes, aprovechando el bajo coste por inferencia de un encoder de 110 millones de parametros frente a un LLM generativo.
- Enrutado de tickets de atencion al cliente: usar la polaridad predicha para priorizar quejas negativas hacia agentes humanos y derivar comentarios neutros o positivos a respuestas automaticas.
- Etiquetado a gran escala de corpus turcos: preanotar datasets de sentimiento para entrenar modelos posteriores o para revision humana asistida, con un coste computacional minimo en CPU.
- Analisis de encuestas NPS o formularios abiertos: clasificar respuestas de texto libre en turco y agregar la distribucion de sentimiento por segmento de cliente.
- Filtrado de contenido en pipelines de moderacion: descartar o marcar comentarios con polaridad fuertemente negativa antes de un analisis mas profundo con modelos mayores.
- Servicio de clasificacion en produccion con requisitos de latencia estrictos: al ser un BERT base, puede servirse en CPU o en una GPU consumer con throughput alto y sin necesidad de infraestructura de inferencia de gran escala.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre el conjunto de evaluacion, sin especificar su composicion ni tamano. El model-index no contiene resultados adicionales.

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,1298 |
| Accuracy (evaluacion) | 0,98 |

Evolucion durante el entrenamiento:

| Epoca | Paso | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1.0 | 500 | 0,2269 | 0,1304 | 0,974 |
| 2.0 | 1000 | 0,0785 | 0,1514 | 0,971 |
| 3.0 | 1500 | 0,0367 | 0,1298 | 0,98 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB solo para pesos (110,6 millones de parametros), mas activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- En FP16 o BF16 los pesos ocupan unos 0,22 GB; en INT8 dinamico, alrededor de 0,11 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve (RTX 3060, RTX 4060, RTX 4090); para lotes grandes en produccion, una T4 o L4 es suficiente. A100 y H100 solo tendrian sentido para servir muchos modelos en paralelo.
- Cabe holgadamente en GPU consumer y tambien en CPU para inferencia por lotes con latencia aceptable.
- Opciones de despliegue: transformers con pipeline text-classification, Text Generation Inference no aplica (no es generativo), vLLM no aplica, llama.cpp no soporta BERT de forma nativa para esta tarea, Ollama no esta orientado a clasificadores. Alternativas realistas: ONNX Runtime, TorchScript, FastAPI con transformers o un endpoint de Hugging Face Inference.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput de cientos a miles de secuencias por segundo en GPU para secuencias cortas, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| watsons-sentiment-bert-tr | 110,6 M | no disponible (BERT base) | Clasificacion de sentimiento en turco | MIT | Hugging Face, 68 descargas |
| dbmdz/bert-base-turkish-cased | ~110 M | 512 tokens | Modelo base turco (MLM) | no disponible en esta ficha | Hugging Face, ampliamente usado |
| savasy/bert-base-turkish-sentiment-cased | no disponible en esta ficha | no disponible | Sentimiento en turco | no disponible en esta ficha | Hugging Face |
| xlm-roberta-base (fine-tune para sentimiento) | ~278 M | 512 tokens | Clasificacion multilingue | MIT | Hugging Face |

La comparacion cuantitativa de rendimiento con estas alternativas no esta disponible: no hay evaluaciones cruzadas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es la plantilla automatica del Trainer y no documenta el dataset, las etiquetas, el numero de clases ni el dominio exacto de aplicacion; usarla en produccion sin validar el esquema de salida es arriesgado.
- El 0,98 de accuracy se mide sobre un conjunto de evaluacion no descrito; no hay garantia de que se sostenga fuera de la distribucion de entrenamiento.
- Riesgo de sobreajuste: la perdida de validacion sube en la segunda epoca mientras la de entrenamiento cae, lo que sugiere un corpus pequeno o poco diverso.
- Sesgos conocidos: no documentados; al entrenarse sobre datos de un dominio comercial concreto, puede reflejar sesgos de ese corpus (tipo de cliente, producto o plataforma).
- Cobertura idiomatica no declarada; el modelo base es de turco, por lo que el rendimiento en otros idiomas sera previsiblemente pobre.
- Limitacion de contexto heredada del BERT base (tipicamente 512 tokens); textos mas largos se truncan.
- Licencia MIT: permite uso comercial y modificacion, pero no hay garantias del autor ni soporte; conviene conservar el aviso de copyright.
- Solo 68 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente por parte de la comunidad.
- No es un modelo generativo: no debe emplearse para tareas de generacion, resumen o dialogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumeyye42/watsons-sentiment-bert-tr
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Repositorio de transformers: https://github.com/huggingface/transformers
- Documentacion de la pipeline text-classification: https://huggingface.co/docs/transformers/main/en/main_classes/pipelines#transformers.TextClassificationPipeline
