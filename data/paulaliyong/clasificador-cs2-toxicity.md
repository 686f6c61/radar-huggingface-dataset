# paulaliyong/clasificador-cs2-toxicity

## Resumen

El modelo `clasificador-cs2-toxicity` es un clasificador de texto obtenido mediante ajuste fino (fine-tuning) de `distilbert-base-uncased`, la variante destilada de BERT desarrollada por Hugging Face. Lo publica el usuario paulaliyong en Hugging Face y esta pensado para la deteccion de toxicidad en texto, presumiblemente orientado al dominio del videojuego Counter-Strike 2 (CS2) segun sugiere el nombre, aunque la model card no documenta el conjunto de datos de entrenamiento.

Tecnicamente se trata de un transformer encoder de tipo BERT con 66.958.086 parametros (aproximadamente 67 millones), 6 capas y una ventana de contexto de 512 tokens, la habitual en la familia DistilBERT. Es un modelo ligero, adecuado para inferencia de baja latencia en CPU o GPU de consumo, pero de proposito muy especifico: clasificacion binaria o multiclase de toxicidad, no generacion de texto.

Su relevancia es limitada en el panorama general de IA open source: las descargas y likes son cero en el momento de la consulta, la model card esta mayoritariamente sin completar ("More information needed") y los resultados declarados son modestos (accuracy de 0,7474 en validacion). Debe tratarse como un experimento academico o personal mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.958.086 (aproximadamente 67 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo base entrenado principalmente en ingles; el autor no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parametros obtenido por destilacion de conocimiento de BERT-base (12 capas, 110 M de parametros). DistilBERT conserva aproximadamente el 97 % del rendimiento de BERT en tareas de comprension del lenguaje con un 40 % menos de parametros y un 60 % mas rapido, lo que lo convierte en una base habitual para clasificacion de texto con requisitos de latencia bajos. La cabeza de clasificacion se anade sobre el token `[CLS]` y se ajusta de extremo a extremo.

El entrenamiento se realizo con el `Trainer` de Hugging Face sobre un dataset no identificado en la model card (aparece como "None dataset"). Los hiperparametros documentados son: learning rate 5e-05, batch size de entrenamiento y evaluacion de 64, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y 3 epocas. El numero de pasos registrados (472 por epoca) sugiere un conjunto de entrenamiento de aproximadamente 30.000 ejemplos (472 × 64 ≈ 30.208). No se documenta el uso de RLHF, DPO ni tecnicas de aumento de datos. Las versiones de framework declaradas son Transformers 5.26.0, PyTorch 2.11.0+cu128, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto: asigna una etiqueta de toxicidad a una secuencia de entrada (pipeline `text-classification`).
- Deteccion de contenido toxico en mensajes cortos, presumiblemente en el contexto de chat de Counter-Strike 2.
- Inferencia rapida y ligera: 67 M de parametros permiten ejecucion en CPU con latencias de milisegundos.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no declaradas; el modelo base es uncased en ingles, por lo que el rendimiento en castellano es incierto y probablemente pobre.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Moderacion de chat en servidores de Counter-Strike 2: el modelo puede clasificar mensajes de jugadores en tiempo real e integrarse en un bot de moderacion que marque o silencie mensajes toxicos, gracias a su bajo coste computacional y su contexto de 512 tokens.
- Filtrado previo en pipelines de moderacion de comunidades gaming: usar el clasificador como primera etapa barata que descarte mensajes claramente no toxicos antes de pasar el resto a un modelo mas grande y costoso.
- Etiquetado automatico de datasets de toxicidad: procesar grandes volumenes de logs de chat para generar etiquetas preliminares que luego se revisan manualmente, reduciendo el coste de anotacion.
- Investigacion academica sobre toxicidad en videojuegos: servir como baseline reproducible (hiperparametros y semilla documentados) para comparar con modelos mas grandes en estudios sobre lenguaje toxico en CS2.
- Prototipado rapido de sistemas de alerta: desplegar en una API ligera (FastAPI + transformers) para validar la viabilidad de un producto de moderacion antes de invertir en modelos mayores.
- Clasificacion por lotes en entornos sin GPU: al ser un modelo de 67 M de parametros, puede ejecutarse en CPU en servidores modestos para procesar historicos de chat de forma offline.
- Integracion en pipelines de Hugging Face Inference Endpoints: la etiqueta `endpoints_compatible` y `text-embeddings-inference` indica compatibilidad con el despliegue gestionado de Hugging Face.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los declarados por el autor en la model card durante el entrenamiento. El model-index oficial no contiene resultados (`results: []`).

| Metrica | Epoca 1 (step 472) | Epoca 2 (step 944) | Epoca 3 (step 1416) |
|---|---|---|---|
| Validation loss | 0,6920 | 0,6775 | 0,7232 |
| Accuracy | 0,7552 | 0,7532 | 0,7474 |
| Training loss | no registrado | 0,7867 | 0,5842 |

El mejor resultado de validacion se obtiene en la primera epoca (accuracy 0,7552); a partir de ahi la perdida de validacion empeora mientras la de entrenamiento baja, lo que indica sobreajuste. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (aproximadamente 268 MB de pesos mas activaciones y overhead); en FP16 alrededor de 134 MB.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada para este modelo; una NVIDIA T4, RTX 3060 o incluso una GTX 1650 son suficientes.
- Cabe holgadamente en cualquier GPU de consumo e incluso en CPU: la inferencia en CPU con un solo nucleo es viable para peticiones individuales.
- Opciones de despliegue: `transformers` con pipeline de `text-classification`, Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`), Text Embeddings Inference (etiqueta `text-embeddings-inference`), ONNX Runtime para aceleracion en CPU. Tambien es posible convertirlo a GGUF para llama.cpp, aunque no esta documentado por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de pocos milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-cs2-toxicity | 67 M | 512 | Clasificacion de toxicidad | Apache 2.0 | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face, ampliamente usado |
| unitary/toxic-bert | 110 M | 512 | Clasificacion de toxicidad | Apache 2.0 | Hugging Face, varios miles de descargas |

La comparacion con `unitary/toxic-bert` es la mas directa por tarea, aunque este ultimo esta basado en BERT-base (110 M de parametros) y cuenta con una model card documentada y una comunidad de uso considerable. El modelo de paulaliyong no ofrece datos de rendimiento comparables ni documentacion suficiente para una evaluacion rigurosa frente a alternativas establecidas.

## Limitaciones y advertencias

- Model card incompleta: el dataset de entrenamiento, la taxonomia de etiquetas, los idiomas y los usos previstos no estan documentados ("More information needed").
- Rendimiento modesto: accuracy de 0,7474 en el conjunto de evaluacion declarado, con sobreajuste evidente a partir de la segunda epoca.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos demograficos, linguisticos o de dominio.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si de falsos positivos y falsos negativos en la deteccion de toxicidad, con impacto directo en moderacion automatica.
- Limitacion de idioma: el modelo base es `uncased` en ingles; el rendimiento en castellano u otros idiomas no esta validado y probablemente sea deficiente.
- Contexto limitado a 512 tokens: mensajes mas largos se truncan, lo que puede perder informacion relevante.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion y de evaluacion independiente desaconseja su uso en produccion sin una validacion previa sobre datos propios.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validacion por parte de la comunidad.
- Fecha de creacion en el repositorio (2026-12-05) posterior a la fecha habitual de consulta; conviene verificar la integridad y procedencia del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulaliyong/clasificador-cs2-toxicity
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentacion de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentacion de Transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Alternativa comparable en tarea: https://huggingface.co/unitary/toxic-bert
