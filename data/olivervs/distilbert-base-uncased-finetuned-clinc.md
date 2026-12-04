# OliverVS/distilbert-base-uncased-finetuned-clinc

## Resumen

El modelo `OliverVS/distilbert-base-uncased-finetuned-clinc` es un ajuste fino (fine-tuning) de DistilBERT base uncased sobre el dataset CLINC, orientado a clasificación de texto (text-classification). Lo desarrolla el usuario OliverVS y se publica bajo licencia Apache 2.0. Su proposito es resolver tareas de clasificacion de intenciones en dominios conversacionales, un componente habitual en pipelines de asistentes y sistemas de atencion automatizada.

Se trata de una destilacion de BERT (DistilBERT) con 67.069.591 parametros, encoder de 6 capas y tokenizador WordPiece en minusculas (uncased). El ajuste se realizo con el Trainer de Hugging Face durante 5 epocas, con un learning rate de 2e-05, batch de 48 y optimizador AdamW fused. El checkpoint final alcanza una exactitud (accuracy) de 0,9161 y una perdida de validacion de 0,8061 sobre el conjunto de evaluacion declarado por el autor.

Es relevante porque ejemplifica el patron de modelos pequenos y economicos para clasificacion de intenciones: cabe en CPU y en GPUs de consumo, se sirve con `text-embeddings-inference` y es compatible con endpoints de Hugging Face. Su tamano reducido lo hace adecuado para despliegues de baja latencia y alto volumen, aunque la informacion publicada sobre el dataset de entrenamiento y los idiomas es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilacion de BERT) |
| Parametros totales | 67.069.591 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizador uncased en ingles por herencia del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un encoder transformer de 6 capas obtenido por destilacion de BERT base. El modelo parte de `distilbert-base-uncased` y se ajusta para clasificacion de texto, presumiblemente sobre el dataset CLINC (clasificacion de intenciones en dominios de asistente conversacional), aunque la model card indica explicitamente "unknown dataset". No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; en un modelo de clasificacion de este tamano lo habitual es un ajuste supervisado con entropia cruzada, sin etapas de alineamiento.

Los hiperparametros declarados son: learning rate 2e-05, batch de entrenamiento y evaluacion de 48, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 5 epocas. El entrenamiento se ejecuto con Transformers 5.23.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. No se menciona ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.); es un ajuste fino convencional.

## Capacidades

- Clasificacion de texto: asigna una etiqueta de intencion a una secuencia de entrada, con exactitud declarada de 0,9161 en evaluacion.
- Clasificacion de intenciones conversacionales: por el dataset CLINC, esta orientado a distinguir intents en dominios de asistente.
- Inferencia economica: 67 M de parametros permiten ejecucion en CPU y en GPUs de consumo.
- Compatibilidad con `text-embeddings-inference` y endpoints de Hugging Face.
- No soporta generacion de texto, razonamiento generativo, codigo ni matematicas: es un modelo discriminativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el tokenizador uncased sugiere vocabulario en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de intenciones en chatbots: el modelo asigna una etiqueta de intent a cada turno del usuario, lo que permite enrutar la conversacion a la respuesta o al flujo adecuado; su tamano reducido permite procesar muchos turnos por segundo en CPU.
- Enrutamiento de tickets de soporte: clasificar mensajes entrantes en categorias (facturacion, cuenta, envio, etc.) antes de asignarlos a un agente humano o a un flujo automatico.
- Preprocesado en pipelines RAG: etiquetar la consulta del usuario para seleccionar la base de conocimiento o el indice vectorial correcto antes de la recuperacion.
- Moderacion y triaje de formularios: clasificar texto libre en categorias predefinidas para priorizar revisiones o disparar alertas.
- Analitica de conversaciones: etiquetar grandes volumenes de transcripciones para construir metricas de distribucion de intenciones y detectar temas emergentes.
- Filtrado previo a un LLM grande: usar este clasificador como primera etapa barata que descarta o redirige consultas, reduciendo el coste de invocar modelos generativos de mayor tamano.
- Prototipado rapido de clasificadores: servir de linea base para comparar contra modelos mayores antes de invertir en un ajuste mas costoso.

## Benchmarks y rendimiento

El model-index oficial no contiene resultados (`results: []`). La model card declara los siguientes valores en el conjunto de evaluacion:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,8061 |
| Accuracy | 0,9161 |

Evolucion por epoca declarada por el autor:

| Epoca | Step | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1.0 | 318 | 4,3300 | 3,3394 | 0,7323 |
| 2.0 | 636 | 2,6891 | 1,9300 | 0,8458 |
| 3.0 | 954 | 1,6037 | 1,2025 | 0,8968 |
| 4.0 | 1272 | 1,0561 | 0,8954 | 0,9113 |
| 5.0 | 1590 | 0,8333 | 0,8061 | 0,9161 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en fp32 (67 M de parametros x 4 bytes), alrededor de 135 MB en fp16 y en torno a 70 MB en int8. Cifras orientativas calculadas a partir del numero de parametros, no declaradas por el autor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; A100, H100, L4, T4, RTX 4090, RTX 3090 o incluso GPUs integradas son suficientes.
- Cabe en cualquier GPU de consumo e incluso en CPU; el cuello de botella sera el throughput, no la memoria.
- Opciones de despliegue: `transformers` con pipeline de text-classification, `text-embeddings-inference` (tag declarado), endpoints de Hugging Face, ONNX Runtime y contenedores de inferencia estandar. No se declara soporte explicito de vLLM, llama.cpp u Ollama, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OliverVS/distilbert-base-uncased-finetuned-clinc | 67,1 M | no disponible | 0,9161 | apache-2.0 | Hugging Face |
| distilbert-base-uncased (modelo base, sin ajuste) | 66,9 M | 512 tokens | no aplica (no clasificador) | apache-2.0 | Hugging Face |
| bert-base-uncased (ajustado a clasificacion) | 110 M | 512 tokens | no disponible | apache-2.0 | Hugging Face |
| roberta-base (ajustado a clasificacion) | 125 M | 512 tokens | no disponible | mit | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de resultados de benchmarks comparables publicados para este checkpoint concreto.

## Limitaciones y advertencias

- La model card es autocontenida y generada automaticamente: no documenta el dataset, los idiomas ni los usos previstos ("More information needed").
- El dataset de entrenamiento figura como "unknown dataset"; no se puede verificar la composicion ni la calidad de las etiquetas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea fuera de la distribucion de entrenamiento.
- Idiomas: no disponibles; el tokenizador uncased y el modelo base sugieren un sesgo hacia el ingles, por lo que el rendimiento en castellano no esta garantizado.
- Sesgos conocidos: no documentados; hereda los sesgos del corpus de preentrenamiento de DistilBERT.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del dataset CLINC si se redistribuye el modelo.
- El repositorio ocupa 9,1 GB, muy superior al tamano de los pesos (unos 270 MB), lo que sugiere artefactos de entrenamiento o checkpoints intermedios; conviene revisar que archivos se descargan.
- Solo 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni evidencia de uso en produccion.
- Para produccion, se recomienda validar el modelo sobre un conjunto propio y monitorizar la deriva de distribucion de intenciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OliverVS/distilbert-base-uncased-finetuned-clinc
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentacion de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Dataset CLINC (referencia habitual para clasificacion de intenciones): https://github.com/clinc/oos-eval
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
