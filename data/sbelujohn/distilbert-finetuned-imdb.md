# sbelujohn/distilbert-finetuned-imdb

## Resumen

distilbert-finetuned-imdb es un ajuste fino (fine-tuning) del modelo distilbert-base-uncased, publicado en Hugging Face por el usuario sbelujohn. DistilBERT es una version destilada de BERT desarrollada originalmente por Hugging Face que reduce el numero de capas a la mitad y conserva aproximadamente el 97 % del rendimiento de BERT en tareas de comprension del lenguaje, con un coste computacional notablemente menor. El modelo resultante cuenta con 66.985.530 parametros y se distribuye bajo licencia Apache 2.0.

El modelo se ha entrenado con la libreria Transformers y la clase Trainer, y la model card indica que se ha ajustado sobre un dataset no especificado (aunque el nombre sugiere el corpus IMDB de resenas de cine). La metrica declarada es una perdida de validacion de 2,2400 tras tres epocas, un valor alto que sugiere que el ajuste no esta orientado a una tarea de clasificacion supervisada clasica, sino probablemente a modelado de lenguaje enmascarado (fill-mask), tal y como indica el pipeline declarado.

Se trata de un modelo de caracter experimental, sin descargas ni likes en el momento de la consulta, y con una model card generada automaticamente que reconoce explicitamente que falta informacion sobre descripcion, usos previstos y datos de entrenamiento. Es relevante como ejemplo de ajuste fino ligero de DistilBERT, pero no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.985.530 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de Transformers, no documentada) |
| Idiomas soportados | no disponible (modelo base entrenado principalmente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder de 6 capas y 66 millones de parametros obtenido mediante destilacion de conocimiento de BERT-base (12 capas, 110 millones de parametros). DistilBERT elimina la arquitectura de pooler y la tarea de prediccion de siguiente frase, y se entrena con una combinacion de perdida de destilacion, perdida de modelado de lenguaje enmascarado y perdida de coseno entre representaciones ocultas.

El ajuste fino se realizo durante 3 epocas con un learning rate de 2e-05, batch size de 64, semilla 42, optimizador AdamW con betas (0,9, 0,999), scheduler lineal y precision mixta nativa (AMP). El conjunto de datos de entrenamiento no se especifica en la model card ("unknown dataset"). No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO (no aplicable en un encoder de este tipo). La perdida de validacion desciende de 2,3007 en la epoca 1 a 2,2395 en la epoca 3, sin indicios de sobreajuste en el rango observado.

## Capacidades

- Relleno de mascaras (fill-mask): tarea principal declarada en el pipeline del modelo.
- Generacion de representaciones contextuales de texto en ingles, util para extraccion de caracteristicas.
- Ajuste ligero sobre corpus de resenas (presumiblemente IMDB) para modelado de lenguaje.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el modelo base esta entrenado principalmente en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Experimentacion academica con destilacion: sirve como punto de partida para comparar el efecto del ajuste fino sobre DistilBERT en tareas de modelado de lenguaje enmascarado, con un coste de entrenamiento bajo.
- Prototipado rapido de pipelines de NLP: al ser un encoder pequeno (67 M de parametros), permite iterar en local sobre tareas de representacion de texto antes de escalar a modelos mayores.
- Extraccion de embeddings para busqueda semantica: las representaciones del encoder pueden alimentar indices vectoriales en prototipos, aunque la calidad no esta validada por benchmarks publicados.
- Clasificacion de resenas de cine (con ajuste adicional): dado el nombre del modelo y el corpus probable, puede servir de base para un clasificador de sentimiento, aunque requeriria una cabeza de clasificacion y validacion propia.
- Docencia y formacion: ejemplo reproducible de flujo Trainer con hiperparametros documentados, util para explicar ajuste fino de transformers pequenos.
- Pruebas de integracion en Hugging Face Endpoints: el modelo es compatible con endpoints (tag endpoints_compatible), lo que permite desplegarlo como servicio de inferencia para demos internas.

## Benchmarks y rendimiento

La model card declara un model-index sin resultados (`results: []`). Los unicos datos de evaluacion disponibles son las perdidas de validacion del entrenamiento:

| Epoca | Step | Perdida de entrenamiento | Perdida de validacion |
|---|---|---|---|
| 1 | 240 | 2,4942 | 2,3007 |
| 2 | 480 | 2,3969 | 2,2578 |
| 3 | 720 | 2,3617 | 2,2395 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (67 M de parametros, unos 268 MB de pesos) y aproximadamente 130 MB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso CPU son viables.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con suficiente memoria compartida.
- Opciones de despliegue: Transformers (pipeline fill-mask), Hugging Face Inference Endpoints, ONNX Runtime y llama.cpp no aplica (no es un modelo generativo causal). vLLM y TGI no estan orientados a encoders de este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos por lote en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-finetuned-imdb (este) | 66,9 M | no disponible | fill-mask | Apache 2.0 | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66,9 M | 512 tokens | encoder general | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 tokens | encoder general | Apache 2.0 | Hugging Face, ampliamente usado |
| roberta-base | 125 M | 512 tokens | encoder general | MIT | Hugging Face, ampliamente usado |

La comparativa se limita a arquitectura y licencia, ya que no hay benchmarks publicados para este ajuste fino que permitan comparar rendimiento downstream.

## Limitaciones y advertencias

- Model card generada automaticamente: el autor reconoce que falta informacion sobre descripcion, usos previstos y datos de entrenamiento.
- Dataset de entrenamiento no especificado ("unknown dataset"), lo que impide evaluar sesgos y dominio de aplicacion.
- Perdida de validacion alta (2,2395) para un modelo de este tamano; no hay evidencia de calidad downstream.
- Sin benchmarks publicados: no se puede afirmar superiority frente al modelo base ni frente a alternativas.
- Riesgo de alucinacion no aplicable en sentido estricto (es un encoder fill-mask, no un generador causal), pero las predicciones de mascaras pueden ser incorrectas o estereotipadas.
- Idiomas no documentados; el modelo base esta entrenado principalmente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion y de documentacion desaconseja su uso en produccion sin validacion previa.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa.
- Fechas de creacion y actualizacion (diciembre de 2026) y versiones de framework (Transformers 5.24.1, PyTorch 2.14.1) poco habituales; conviene verificar la reproducibilidad del entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbelujohn/distilbert-finetuned-imdb
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Documentacion de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
