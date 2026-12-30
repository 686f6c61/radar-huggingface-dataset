# ZoshinCyberX/atcns-a3-text-only

## Resumen

atcns-a3-text-only es un modelo de clasificacion de texto en ingles derivado de prajjwal1/bert-tiny, afinado por el usuario ZoshinCyberX sobre el dataset SST-2 (Stanford Sentiment Treebank, disponible en el Hub como stanfordnlp/sst2). Por su pipeline declarado (`text-classification`) y su origen, esta disenado para tareas de analisis de sentimiento binario (positivo/negativo) en frases cortas.

Se trata de un modelo muy pequeno: los metadatos del Hub indican 4.386.178 parametros totales, lo que lo situa en la gama de modelos "tiny" pensados para entornos con recursos limitados, prototipado rapido e inferencia en CPU. El repositorio usa formato safetensors y libreria transformers, y esta publicado bajo licencia MIT.

Su relevancia practica es limitada pero clara: sirve como ejemplo minimo de fine-tuning de clasificacion de sentimiento y como componente ligero para pipelines que necesiten un clasificador de polaridad de baja latencia, sin pretensiones de calidad cercana a los modelos BERT-base o RoBERTa. No incluye vision, generacion de texto ni capacidades de razonamiento o tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (bert-tiny, encoder transformer) |
| Parametros totales | 4.386.178 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (bert-tiny original: 512 tokens) |
| Tipos de cuantizacion | no disponible (compatible con cuantizacion dinamica via transformers/GGUF) |
| Idiomas soportados | no disponibles en la informacion del Hub; el entrenamiento SST-2 es en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en prajjwal1/bert-tiny, un transformer encoder de 2 capas, dimension oculta de 128 y 2 cabezas de atencion, con 4.386.178 parametros. Sobre esa arquitectura se ha anadido una cabeza de clasificacion y se ha afinado en el dataset SST-2 (Stanford Sentiment Treebank), tarea de clasificacion binaria de sentimiento sobre frases del ambito cinematografico.

La model card no aporta detalles sobre hiperparametros, numero de epocas, composicion del dataset de entrenamiento, uso de tecnicas de regularizacion, RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional. El pipeline declarado es `text-classification`, y el repo emplea solo 2 capas del encoder original, por lo que la capacidad de representacion semantica es reducida.

## Capacidades

- Clasificacion de texto binaria (polaridad de sentimiento positivo/negativo) en frases cortas en ingles.
- Inferencia muy rapida en CPU y GPU por su reducido numero de parametros.
- Compatible con la libreria transformers y con text-embeddings-inference (segun los tags del Hub).
- Compatible con endpoints del Hub (tag `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidades multilingues no documentadas (el dataset de entrenamiento es en ingles).

## Casos de uso

- Analisis de resenas cortas de productos o peliculas en ingles: clasificacion de polaridad en tiempo real sobre frases de hasta ~1-2 frases.
- Filtrado previo en pipelines de NLP: clasificador ligerisimo para separar comentarios negativos antes de enviarlos a un modelo mayor.
- Clasificacion de polaridad en formularios y encuestas: aplicar el modelo en el borde (edge) o en CPU en entornos con presupuesto de memoria minimo.
- Experimentos docentes y benchmarking: referencia minima para comparar coste/latencia frente a BERT-base o RoBERTa en tareas SST-2.
- Prototipado rapido de clasificadores: servir como punto de partida para fine-tuning sobre un dataset propio mediante transformers.
- Microservicio de inferencia en CPU: empaquetado como endpoint ligero para tareas de polaridad en aplicaciones web.
- Validacion de sentimiento en pipelines de monitorizacion de redes sociales en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en fp32 (4.386.178 parametros, ~17 MB de pesos), cara inferior en fp16/bf16.
- Compatible con CPU en inferencia, ideal para entornos sin GPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en entornos embebidos.
- Opciones de despliegue: transformers, text-embeddings-inference y endpoints del Hub; llama.cpp/GGUF y vLLM compatibles si se exporta, aunque no documentado oficialmente.
- Latencia y throughput: no documentados; por tamano, apropiado para lotes grandes y respuestas en milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atcns-a3-text-only | 4.386.178 | no disponible | no disponible | MIT | Hugging Face (ZoshinCyberX) |
| prajjwal1/bert-tiny | 4.386.178 | 512 tokens (arquitectura original) | no disponible en la info | Apache 2.0 | Hugging Face (prajjwal1) |
| distilbert-base-uncased-finetuned-sst-2 | 66.9M aprox. | 512 tokens | no disponible en la info | Apache 2.0 | Hugging Face (distilbert) |
| bert-base-uncased | 110M aprox. | 512 tokens | no disponible en la info | Apache 2.0 | Hugging Face (google) |

## Limitaciones y advertencias

- El modelo se ha afinado exclusivamente sobre SST-2 (frases en ingles de resenas cinematograficas); generaliza mal a otros dominios o a otros idiomas.
- Capacidad representacional muy limitada por provenir de bert-tiny: precision inferior a BERT-base o RoBERTa en la misma tarea.
- Riesgo de alucinacion nulo al no ser un modelo generativo, pero si hay riesgo de clasificaciones erroneas en frases ambiguas o largas.
- El repositorio tiene 0 descargas y 0 likes; no consta validacion comunitaria ni evaluaciones publicas.
- Aunque la licencia es MIT (permite uso comercial sin restricciones adicionales), el modelo base prajjwal1/bert-tiny se distribuye bajo Apache 2.0; conviene revisar las obligaciones de atribucion derivadas.
- El tamano del repo indica 0.0 GB y la informacion disponible no detalla identificador de padding, max-length de entrenamiento ni cabecera de clasificacion exacta; en produccion conviene verificar el `config.json` y la salida real del pipeline antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ZoshinCyberX/atcns-a3-text-only
- Modelo base: https://huggingface.co/prajjwal1/bert-tiny
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
