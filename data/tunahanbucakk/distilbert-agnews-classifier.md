# tunahanbucakk/distilbert-agnews-classifier

## Resumen
`tunahanbucakk/distilbert-agnews-classifier` es un modelo de clasificacion de texto en ingles obtenido al ajustar el checkpoint `distilbert-base-uncased` de Hugging Face sobre el dataset AG News. Lo publica el usuario tunahanbucakk y resuelve una tarea acotada: asignar una noticia a una de cuatro categorias (World, Sports, Business, Sci/Tech). Se complementa con un motor de busqueda semantica basado en Mean Pooling y similitud del coseno, desplegado en una demo con Modal y FastAPI.

El modelo tiene 66.956.548 parametros totales (un encoder-only Transformer destilado) y una ventana de contexto efectiva de 128 tokens, fijada en el entrenamiento. Es relevante para desarrolladores que necesitan un clasificador ligero, facil de desplegar en CPU o Apple Silicon y con licencia permisiva Apache 2.0, sin depender de modelos generativos de mayor coste.

Los resultados declarados por el autor en un subconjunto de 2.000 muestras de test son 90,85 % de accuracy y 90,94 de Macro F1, con mejor rendimiento en Sports (F1 0,9745) y mayor confusion entre Business y Sci/Tech (F1 0,8708 y 0,8730 respectivamente). No esta verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (Transformer encoder-only, 6 capas destiladas de BERT-base) |
| Parametros totales | 66.956.548 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en entrenamiento; el backbone base soporta hasta 512) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en fp32/bf16 en safetensors; no se publican variantes GGUF/ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB, tag pytorch) |

## Arquitectura y entrenamiento
DistilBERT es un encoder-only Transformer de 6 capas obtenido por destilacion de conocimiento a partir de `bert-base-uncased`. Este checkpoint parte de `distilbert-base-uncased` y anade una cabeza de clasificacion de 4 clases entrenada con CrossEntropyLoss. No incorpora atencion lineal, decodificacion especulativa ni mecanismos MoE.

El ajuste fino se hizo sobre un subconjunto balanceado del dataset `fancyzhx/ag_news` (8.000 muestras de entrenamiento y 2.000 de test, seed 42), con AdamW, learning rate 2e-5, batch size 32, longitud maxima de 128 tokens, 3 epocas y gradient clipping con max_norm 1.0. La perdida final de entrenamiento reportada es 0,1485. El hardware de entrenamiento fue Apple Silicon (MPS). No se menciona RLHF, DPO ni datos sinteticos.

## Capacidades
- Clasificacion de texto en ingles en cuatro categorias fijas: World (id 0), Sports (id 1), Business (id 2) y Sci/Tech (id 3).
- Salida de etiqueta con score de confianza mediante el pipeline `text-classification` de `transformers`.
- Recuperacion semantica mediante embeddings con Mean Pooling y similitud del coseno, expuesta en una demo publica y API REST (FastAPI/Swagger) desplegada en Modal.
- Integracion directa con el ecosistema Hugging Face (transformers, safetensors, PyTorch).
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision, audio, ni modo thinking.
- Capacidad multilingue: no; el modelo solo esta entrenado y evaluado en ingles.

## Casos de uso
- Filtrado de noticias por categoria en un agregador: el modelo asigna World, Sports, Business o Sci/Tech a titulares y descripciones breves con 90,85 % de accuracy reportada, suficiente para enrutar contenido en un pipeline de ingesta.
- Enrutamiento automatico de incidencias por area de negocio: usar la salida de probabilidades para derivar tickets con tematica economica o tecnologica hacia el equipo correspondiente.
- Etiquetado previo en tareas de anotacion: pre-clasificar un corpus de noticias en ingles y revisar solo los casos con score bajo, reduciendo el trabajo manual de anotadores.
- Clasificacion en streaming con recursos limitados: al tener 67M parametros, puede ejecutarse en CPU sin GPU, en un contenedor ligero dentro de un pipeline de Kafka o similar.
- Busqueda semantica ligera sobre un archivo de noticias: la demo del autor combina Mean Pooling y similitud del coseno para recuperar articulos similares a una consulta.
- Filtro de seguridad o de tematica en foros y comentarios en ingles: descartar o etiquetar mensajes segun su area tematica antes de pasarlos a un modelo generativo mas caro.
- Prototipado rapido en entornos sin GPU: el autor lo entreno en Apple Silicon (MPS) y la inferencia cabe en portatiles, lo que lo hace util para pruebas de concepto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el subconjunto de 2.000 muestras held-out de AG News (no verificados de forma independiente):

| Clase | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| World (0) | 0,9448 | 0,8954 | 0,9194 | 497 |
| Sports (1) | 0,9617 | 0,9876 | 0,9745 | 483 |
| Business (2) | 0,9050 | 0,8391 | 0,8708 | 522 |
| Sci/Tech (3) | 0,8324 | 0,9177 | 0,8730 | 498 |
| Macro avg / Accuracy | 0,9110 | 0,9099 | 0,9094 | 2.000 (90,85 % acc) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos (67M parametros x 4 bytes) mas activaciones; con longitudes cortas de 128 tokens cabe en menos de 1 GB.
- En fp16/bf16: unos 135 MB de pesos; el modelo completo cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no necesita GPU; funciona en CPU y en Apple Silicon (MPS), que fue el hardware de entrenamiento. En GPU, cualquier RTX con 4 GB o superior es suficiente; en entornos de servidor, cualquier A100, H100, L4 o T4.
- Cabe en GPU consumer: si, incluso en tarjetas integradas o portatiles con memoria compartida.
- Opciones de despliegue: `transformers` (pipeline), `FastAPI` + `uvicorn` (como en la demo del autor), Modal Serverless. No se publican conversiones a GGUF, ONNX ni despliegues con vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo se espera inferencia en decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tunahanbucakk/distilbert-agnews-classifier | 67M | 128 tokens | 90,85 % (2.000 muestras, no verificado) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased (base sin ajuste) | 66M | 512 tokens | No aplica (no esta ajustado a AG News) | Apache 2.0 | Hugging Face |
| bert-base-uncased ajustado a AG News | 110M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Modelos contrastivos tipo BGE-small / E5-small | 33M-118M | 512 tokens | No aplica (son de embeddings, no de clasificacion) | MIT / Apache | Hugging Face |

La comparativa detallada con pesos alternativos ajustados a AG News no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos: no se documentan analisis de sesgo en la model card. Al entrenar sobre un subconjunto de AG News, puede heredar sesgos del dataset y de DistilBERT base.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si de sobreconfianza; los scores de softmax pueden ser altos incluso en entradas fuera de dominio o no inglesas.
- Limitacion de contexto: 128 tokens de longitud maxima efectiva; textos mas largos se truncan y pueden perder informacion decisiva.
- Idioma: solo ingles; en castellano u otros idiomas el rendimiento no esta garantizado.
- Dominio: entrenado con noticias historicas de AG News; el vocabulario moderno o jerga reciente puede degradar la precision.
- Etiquetas fijas: solo clasifica en 4 clases; cualquier otro esquema requiere reentrenamiento.
- Usos no previstos: el autor advierte que, aunque expone un buscador semantico con Mean Pooling, este no fue entrenado con objetivo contrastivo; para RAG en produccion recomienda modelos contrastivos (BGE, E5, text-embedding-3) con busqueda hibrida y reranking.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de cambios.
- Produccion: resultados de benchmarks no verificados externamente; el autor no publica evaluaciones fuera de AG News, ni latencias, ni firmware cuantizado. Se recomienda validar en el conjunto de datos real antes de desplegar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tunahanbucakk/distilbert-agnews-classifier
- Demo interactiva (Modal Serverless + FastAPI): https://tunahanbucak--distilbert-semantic-search-web-app.us-east.modal.run
- Documentacion Swagger de la API: https://tunahanbucak--distilbert-semantic-search-web-app.us-east.modal.run/docs
- Repositorio en GitHub: https://github.com/tunahanbucak/distilbert-semantic-search
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
