# SaroeaSaab/learn_hf_food_not_food_text_classifier-distilbert-base-uncased

## Resumen

`learn_hf_food_not_food_text_classifier-distilbert-base-uncased` es un modelo de clasificacion de texto binaria obtenido mediante ajuste fino de `distilbert/distilbert-base-uncased`, publicado por el usuario SaroeaSaab en Hugging Face. La tarea declarada es distinguir texto relacionado con comida de texto que no lo esta (clasificador «food / not food»), aunque la model card no documenta el etiquetado ni el dominio exacto del conjunto de datos.

Se trata de un ajuste fino de tipo `generated_from_trainer`, con 66.955.010 parametros almacenados, 10 epocas de entrenamiento y un pico de exactitud de 1,0 en el conjunto de evaluacion declarado por el autor. Su relevancia es practica: es un ejemplo reproducible de un clasificador ligero, desplegable en CPU o en GPU de gama baja, con licencia Apache 2.0 y compatible con text-embeddings-inference y endpoints de Hugging Face.

Al ser un modelo derivado de DistilBERT y con un conjunto de evaluacion no descrito, debe tratarse como un artefacto de demostracion o de experimentacion, no como un clasificador listo para produccion sin una validacion propia sobre datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, base sin carcasa superior de tipo BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card (arquitectura base DistilBERT: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es `distilbert-base-uncased`, orientado a ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder destilado del BERT base, con 6 capas y 66 millones de parametros, publicado originalmente por Hugging Face. Sobre esa base se ha aplicado un ajuste fino supervisado para clasificacion de texto con dos clases, con una cabeza de clasificacion sobre el token `[CLS]`. No se documenta ninguna innovacion tecnica adicional: no hay decodificacion especulativa, atencion lineal ni mecanismos MoE.

El entrenamiento se realizo con el `Trainer` de Transformers 5.24.1 y PyTorch 2.14.1+cu130. Los hiperparametros registrados son: `learning_rate` de 0,0001, `train_batch_size` de 32, `eval_batch_size` de 32, semilla 42, optimizador AdamW con betas (0,9; 0,999), `lr_scheduler_type` lineal y 10 epocas. El conjunto de datos aparece como «unknown dataset» y no se describe su tamano, composicion ni procedencia. La evolucion de la perdida de validacion va de 0,0312 en la epoca 1 a 0,0004 en la epoca 10, con exactitud 1,0 en todas las epocas registradas.

## Capacidades

- Clasificacion de texto binaria orientada a la tarea declarada «food / not food».
- Inferencia por pipeline de `text-classification` de Transformers, con salida de etiqueta y puntuacion.
- Compatibilidad con text-embeddings-inference y con los endpoints gestionados de Hugging Face (etiqueta `endpoints_compatible`).
- Procesamiento rapido y de bajo coste en CPU gracias al tamano reducido del encoder.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue no declarada; el vocabulario sin mayusculas del modelo base esta orientado a ingles.

## Casos de uso

- Moderacion o filtrado de contenido gastronomico en foros: el clasificador puede etiquetar rapidamente publicaciones como relacionadas con comida o no relacionadas, gracias a su coste de inferencia bajo en CPU.
- Enrutado de opiniones y reseñas en un agregador: separar opiniones de restaurantes y productos alimentarios del resto de categorias antes de aplicar analisis de sentimiento, para lo que basta un encoder de 66 millones de parametros.
- Etiquetado previo en un pipeline de anotacion humana: usar las puntuaciones como pre-etiquetas y revisar solo los casos de baja confianza, reduciendo el trabajo manual.
- Clasificacion de consultas en un chatbot de atencion al cliente: detectar si la consulta trata de alimentacion antes de derivarla a un flujo especifico o a un agente general.
- Monitorizacion de menciones en redes sociales: filtrar un flujo de texto para quedarse con publicaciones relevantes para una marca de alimentacion.
- Clasificacion de titulares o metadatos en un sistema de recomendacion de recetas: decidir si un elemento del catalogo es contenido culinario o no.
- Demostracion y docencia sobre ajuste fino de DistilBERT: el modelo sirve como ejemplo reproducible de un flujo `Trainer` completo con hiperparametros y metricas visibles.

## Benchmarks y rendimiento

Los unicos resultados publicados son los del conjunto de evaluacion del propio entrenamiento, declarados por el autor del modelo:

| Metrica | Valor |
|---|---|
| Loss (evaluacion final) | 0,0004 |
| Accuracy (evaluacion final) | 1,0 |

Evolucion por epoca declarada en la model card:

| Epoca | Perdida de entrenamiento | Perdida de validacion | Accuracy |
|---|---|---|---|
| 1 | 0,3273 | 0,0312 | 1,0 |
| 2 | 0,0152 | 0,0043 | 1,0 |
| 3 | 0,0031 | 0,0016 | 1,0 |
| 4 | 0,0014 | 0,0010 | 1,0 |
| 5 | 0,0009 | 0,0007 | 1,0 |
| 6 | 0,0007 | 0,0006 | 1,0 |
| 7 | 0,0006 | 0,0005 | 1,0 |
| 8 | 0,0006 | 0,0005 | 1,0 |
| 9 | 0,0006 | 0,0005 | 1,0 |
| 10 | 0,0005 | 0,0004 | 1,0 |

No se han publicado resultados de MMLU, GLUE, HumanEval, GSM8K ni de ningun benchmark estandar en la informacion disponible. La entrada `results` del `model-index` esta vacia.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 0,3 GB solo para los pesos (66,9 millones de parametros), mas el estado de activaciones, que para secuencias de 512 tokens es del orden de cientos de megabytes. En FP16 el peso ocupa unos 0,13 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3050, RTX 3060, RTX 4060, RTX 4090. Tambien funciona en CPU (inferencia de decenas de milisegundos por lote pequeno).
- GPU de datacenter (A100, H100) no son necesarias y resultan sobredimensionadas para este modelo.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, text-embeddings-inference (etiqueta declarada `text-embeddings-inference`), endpoints gestionados de Hugging Face (etiqueta `endpoints_compatible`), y exportacion a ONNX para entornos sin PyTorch. No hay pesos GGUF publicados, aunque una conversion a GGUF sin cuantizacion es viable dada la arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 0,3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (`SaroeaSaab/learn_hf_food_not_food_text_classifier-distilbert-base-uncased`) | 66.955.010 | no disponible (base: 512) | apache-2.0 | Ajuste fino binario, accuracy 1,0 en un conjunto de evaluacion no descrito |
| `distilbert/distilbert-base-uncased` | 66.955.010 | 512 | apache-2.0 | Modelo base sin ajustar; no clasifica la tarea food/not food sin fine-tuning |
| `textattack/bert-base-uncased-ag-news` | ~110 millones | 512 | apache-2.0 | Clasificador de 4 clases sobre AG News; tarea distinta pero referencia de encoder pequeno ajustado |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125 millones | 512 | apache-2.0 | Clasificador de sentimiento en 3 clases; mas grande y multilingue, tarea distinta |

No se han encontrado comparativas de rendimiento frente a estos modelos en la informacion disponible; la exactitud 1,0 declarada no es comparable con estas alternativas porque procede de un conjunto de evaluacion distinto y no descrito.

## Limitaciones y advertencias

- La exactitud de 1,0 en todos los epochs, incluido el primero, indica que el conjunto de evaluacion es probablemente muy pequeno o trivial; no debe interpretarse como rendimiento en produccion.
- El conjunto de entrenamiento se declara como «unknown dataset»: no se sabe su tamano, su procedencia ni su distribucion de clases, por lo que no se pueden evaluar sesgos por dominio o etiqueta.
- La model card contiene secciones vacias («Model description», «Intended uses & limitations», «Training and evaluation data»), lo que impide conocer el uso previsto declarado por el autor.
- No se documentan los nombres de las etiquetas (por ejemplo, si son `LABEL_0` / `LABEL_1` o `food` / `not_food`), por lo que la interpretacion de la salida requiere inspeccion del `config.json`.
- El modelo base esta entrenado sobre texto en ingles sin capitalizacion normalizada (`uncased`); en castellano o con mayusculas significativas el rendimiento es incierto.
- El riesgo de alucinacion se sustituye aqui por el de falsos positivos y negativos en la clasificacion: sin un conjunto de validacion externo no hay garantia de generalizacion.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, con obligacion de conservar aviso de licencia y de copyright. No se documentan restricciones adicionales por parte del autor.
- Solo se han registrado 0 descargas y 0 likes en el momento de la consulta, y la model card es autogenerada por `Trainer`; conviene validar el artefacto antes de integrarlo en cualquier pipeline.

## Enlaces

- https://huggingface.co/SaroeaSaab/learn_hf_food_not_food_text_classifier-distilbert-base-uncased
- https://huggingface.co/distilbert/distilbert-base-uncased
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
