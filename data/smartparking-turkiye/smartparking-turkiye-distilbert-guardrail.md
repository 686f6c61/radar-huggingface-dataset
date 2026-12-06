# smartparking-turkiye/smartparking-turkiye-distilbert-guardrail

## Resumen

El SmartParking Turkiye Multilingual DistilBERT Guardrail es un clasificador de texto derivado de `distilbert-base-multilingual-cased`, afinado por el usuario smartparking-turkiye para actuar como guardrail de seguridad y de proteccion de datos personales (Zero-PII) en turco e ingles. Con 135.326.210 parametros y un repositorio de 0,5 GB, es un modelo encoder-only de proposito especifico, no un generador: su funcion es etiquetar entradas de texto para decidir si una peticion o respuesta debe bloquearse o filtrarse antes de llegar a un sistema mayor.

El problema que aborda es el de la moderacion y la deteccion de informacion personal identificable en pipelines de atencion automatizada, donde un LLM generativo puede filtrar datos sensibles o aceptar instrucciones maliciosas. Al ser un DistilBERT multilingue, ofrece una huella de memoria reducida y una latencia de inferencia baja en comparacion con clasificadores basados en modelos grandes, lo que lo hace apto para colocarse como primera capa de un sistema de guardrails.

La relevancia actual del modelo es limitada por su escasa adopcion: cero descargas y cero likes en el momento de la consulta, y una model card de apenas dos lineas que no documenta el dataset, las etiquetas ni las metricas. Debe tratarse, por tanto, como un artefacto experimental o interno del proyecto SmartParking Turkiye, no como un componente validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, 6 capas, destilado de BERT) |
| Parametros totales | 135.326.210 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base admite 512 tokens) |
| Tipos de cuantizacion | no disponible; al ser un modelo pequeno admite cuantizacion a int8 y a fp16 sin documentacion oficial |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | distilbert/distilbert-base-multilingual-cased |
| Pipeline | text-classification |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es la de DistilBERT: un transformer encoder-only de 6 capas y 135 millones de parametros, obtenido por destilacion de conocimiento de `bert-base-multilingual-cased`. No emplea atencion lineal, mezcla de expertos ni decodificacion especulativa; es un encoder clasico que produce una representacion contextualizada por secuencia y la pasa a una cabeza de clasificacion. El vocabulario multilingue del modelo base cubre turco e ingles con tokenizacion WordPiece.

El unico dato de entrenamiento documentado es que el afinamiento se realizo sobre una GPU Kaggle Tesla T4 durante 4 epocas, alcanzando una perdida de validacion de 0,5120. La model card no especifica el numero de ejemplos, la composicion del dataset, el esquema de etiquetas, si hubo aumento de datos ni si se aplicaron tecnicas de balanceo. Tampoco se documenta si el objetivo Zero-PII se entreno como clasificacion binaria (contiene o no contiene PII) o como clasificacion multiclase, ni si el guardrail de seguridad es una etiqueta separada. Esta ausencia de informacion impide reproducir el entrenamiento o auditar sus sesgos.

## Capacidades

- Clasificacion de texto por secuencia: asigna una etiqueta a cada entrada, segun el esquema definido por el autor (no documentado).
- Deteccion de informacion personal identificable (Zero-PII) en textos en turco e ingles, presumiblemente como filtro previo o posterior a un LLM.
- Clasificacion de seguridad o guardrail: evaluacion de si una entrada cumple las politicas del sistema SmartParking Turkiye.
- Multilinguee limitado a turco e ingles; no se documenta cobertura de otras lenguas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling: es un clasificador, no un modelo de instrucciones.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Filtro previo de PII en un chatbot de atencion al cliente: el clasificador se ejecuta sobre el mensaje del usuario antes de enviarlo al LLM generativo; si detecta datos personales, se redactan o se bloquea el envio. Es adecuado por su baja latencia y su tamano reducido, que permite ejecutarlo en la misma GPU que el modelo principal.
- Filtro posterior de respuestas del LLM: se clasifica la salida del generador para evitar que se devuelvan numeros de tarjeta, direcciones o identificadores fiscales. Un DistilBERT de 135 millones de parametros anade pocos milisegundos frente a la generacion completa.
- Moderacion de comentarios en una plataforma de movilidad o aparcamiento: clasificacion de reseñas y mensajes de usuarios en turco e ingles para detectar contenido abusivo o datos sensibles antes de publicarlos.
- Enrutado de solicitudes en un sistema de tickets: la etiqueta de guardrail decide si un ticket se procesa automaticamente o se escala a revision humana, usando el clasificador como capa de triaje barata.
- Cumplimiento de proteccion de datos en pipelines de registro: clasificacion de formularios y correos para marcar aquellos que contienen PII y requieren tratamiento conforme a la normativa aplicable en Turquia (KVKK) o en la UE (RGPD).
- Deteccion de intentos de inyeccion de prompt en ingles y turco: como clasificador auxiliar que marca entradas sospechosas antes de que alcancen un agente con acceso a herramientas.
- Evaluacion de calidad de datasets: clasificacion masiva de corpus turcos e ingleses para separar documentos con PII de los que no la contienen antes de usarlos en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico aportado por el autor es la perdida de validacion de 0,5120 tras 4 epocas de entrenamiento, que no es comparable con metricas estandar como precision, recall o F1 y no permite evaluar el rendimiento real del clasificador.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 0,55 GB solo para pesos, mas activaciones y overhead del runtime; en la practica, menos de 1,5 GB para lotes pequenos.
- VRAM estimada en fp16: alrededor de 0,3 GB de pesos; en int8, en torno a 0,15 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia de baja concurrencia.
- GPU recomendadas para produccion de alto throughput: T4, L4, A10G, A100 o H100, aunque el cuello de botella sera la CPU de preprocesado antes que la GPU.
- Opciones de despliegue: Hugging Face Transformers, Text Embeddings Inference (TEI), vLLM no aplica a encoders de clasificacion en su configuracion habitual, ONNX Runtime, TorchScript y llama.cpp no soporta esta arquitectura de clasificacion.
- Latencia y throughput: no disponibles; para un DistilBERT de este tamano en una T4 se puede esperar del orden de milisegundos por secuencia corta, pero no hay medicion publicada para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| smartparking-turkiye-distilbert-guardrail | 135 M | no disponible (base: 512) | tr, en | Apache 2.0 | Sin benchmarks publicados, cero adopcion |
| distilbert-base-multilingual-cased | 135 M | 512 | 104 idiomas | Apache 2.0 | Modelo base sin afinar para guardrails |
| bert-base-multilingual-cased | 178 M | 512 | 104 idiomas | Apache 2.0 | Mayor precision potencial, mayor coste |
| xlm-roberta-base | 278 M | 512 | 100 idiomas | MIT | Mejor rendimiento multilingue, mas pesado |

La comparativa se limita a la familia de encoders multilingues porque no se dispone de informacion sobre otros guardrails especificos para turco con los que contrastar metricas.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset, el esquema de etiquetas y las metricas: no es posible verificar que el modelo detecte PII de forma fiable.
- Perdida de validacion de 0,5120 sin contexto: no indica si el modelo esta bien calibrado ni cual es su precision o recall.
- Riesgo de falsos negativos en PII: un clasificador afinado con pocos datos y sin auditoria puede dejar pasar identificadores, lo que en un contexto de cumplimiento normativo es grave.
- Sesgos desconocidos: al no documentarse la composicion del corpus de entrenamiento, no se puede evaluar el sesgo por genero, origen o variante dialectal del turco.
- Cobertura limitada a turco e ingles; el modelo base es multilingue, pero el afinamiento puede haber degradado el rendimiento en otras lenguas.
- Contexto maximo presumiblemente de 512 tokens, aunque no se documenta; textos mas largos requeriran truncado o segmentacion.
- Licencia Apache 2.0 permite uso comercial, pero la falta de garantias y de documentacion traslada al integrador toda la responsabilidad sobre el rendimiento.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni de validacion por terceros.
- No debe usarse como unico mecanismo de proteccion de datos; conviene combinarlo con expresiones regulares, detectores de entidades nombradas y revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smartparking-turkiye/smartparking-turkiye-distilbert-guardrail
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de BERT multilingue: https://arxiv.org/abs/1906.01502
- Documentacion de Transformers para clasificacion de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
