# Perry-DLC/upy-u2t02-simcse

## Resumen

upy-u2t02-simcse es un modelo de embeddings de frases (sentence embeddings) entrenado con SimCSE no supervisado a partir de google-bert/bert-base-uncased. Lo desarrolla un equipo de estudiantes de la Universidad Politécnica de Yucatán (Karen Cardiel Olea, Jorge Ramiro Chay Koyoc, Angeles Alejandra Cruz Legorreta, Diego Jesús Loría Campos y Brad Robles García) en el marco de la asignatura Trends in Data Science, con el profesor Dexter Enrique Gómez Ek. Resuelve la tarea de similitud semántica entre frases y extracción de características vectoriales de 768 dimensiones.

Se trata de un BERT base (109.482.240 parámetros, 12 capas, 768 de dimensión oculta) afinado con la receta SimCSE no supervisada: se generan dos vistas de cada frase mediante dropout independiente y se aplica una pérdida contrastiva con temperatura 0.05, usando la representación CLS antes del pooler denso/tanh de BERT. La ventana de entrada está limitada a 64 tokens, lo que lo hace adecuado para frases cortas y titulares, pero no para documentos largos.

Es relevante como ejemplo reproducible de un pipeline completo de embeddings contrastivos con recursos modestos (una sola GPU NVIDIA L4 en Google Colab, una época de entrenamiento sobre 100.000 registros de SNLI) y porque publica métricas de alineación y uniformidad además del Spearman en STS-B. No obstante, sus resultados quedan por debajo de los modelos de embeddings de referencia y su licencia no está declarada, lo que limita su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT base (12 capas, 768 ocultas, 12 cabezas), fine-tuning SimCSE no supervisado |
| Parametros totales | 109.482.240 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 64 tokens (truncado en entrada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32; compatible con cuantizacion estandar de sentence-transformers, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension del embedding | 768, normalizado L2 |
| Pooling | CLS antes del pooler denso/tanh de BERT |
| Funcion de similitud | coseno |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de bert-base-uncased y aplica SimCSE no supervisado (Gao, Yao y Chen, 2021). Para cada frase se generan dos embeddings a partir de dos pases con máscaras de dropout independientes (dropout de hidden y attention de 0,1) y se optimiza una pérdida contrastiva InfoNCE con temperatura 0,05, de modo que la misma frase con distintas vistas se acerque y las demás frases del lote se alejen. La representación usada es el token CLS tomado antes del pooler denso/tanh de BERT, y la salida se normaliza a norma unitaria.

Los datos de entrenamiento son un subconjunto de 100.000 registros del split de train de SNLI (165.529 frases distintas de premisa e hipótesis), usadas sin etiquetas. No se emplearon ejemplos de entrenamiento de STS-B, Wikipedia, MNLI ni corpus adicionales. La receta concreta: semilla 42, batch 64, una época, learning rate 3e-5, AdamW con weight decay 0, schedule lineal con 10% de warmup, gradient clipping de norma 1, evaluación en dev cada 250 pasos y guardado del mejor checkpoint (paso 1500). El entrenamiento se ejecutó en una NVIDIA L4 en Google Colab con PyTorch 2.11.0+cu130, Transformers 5.17.0, Sentence Transformers 6.1.0 y Datasets 5.0.1. El autor indica que se investigaron tres semillas y que el modelo publicado (unsup_s42) no es el de mayor dev entre todas ellas: unsup_s43 obtuvo 77,7050 frente a 77,1732, sin usar test para cambiar la elección.

## Capacidades

- Generacion de embeddings de frases de 768 dimensiones normalizados, orientados a similitud semantica por coseno.
- Extraccion de caracteristicas (feature-extraction) para pipelines de sentence-transformers y text-embeddings-inference.
- Similitud semantica entre pares de frases cortas, con truncado a 64 tokens.
- Recuperacion semantica basica (busqueda por similitud) sobre frases y titulares en ingles.
- Agrupamiento y deduplicacion semantica de textos cortos.
- No soporta tool calling ni function calling: es un modelo de embeddings, no genera texto.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Multilingue limitado al ingles; no validado en otros idiomas.

## Casos de uso

- Deduplicacion de titulares y noticias: al codificar cada titular como vector de 768 dimensiones y comparar por coseno, permite agrupar noticias que describen el mismo evento con redacciones distintas. El autor advierte, sin embargo, que el modelo asigna alta similitud a titulares con la misma plantilla de terremoto aunque cambien ubicacion y magnitud, por lo que requiere umbrales conservadores.
- Busqueda semantica sobre FAQs y soporte: indexar preguntas frecuentes cortas en ingles y recuperar la mas proxima a la consulta del usuario mediante similitud coseno, con un coste de inferencia bajo al tratarse de un BERT base.
- Clasificacion de textos por similitud a prototipos: usar los embeddings como caracteristicas para un clasificador ligero (regresion logistica o kNN) en tareas de etiquetado de frases cortas.
- Filtrado de pares en datasets de NLP: detectar pares de frases casi identicas o parafrasis para limpiar conjuntos de entrenamiento antes de usarlos en otros modelos.
- Evaluacion academica y docencia: sirve como referencia reproducible de SimCSE no supervisado con receta, semillas y metricas publicadas, util para comparar implementaciones en asignaturas de ciencia de datos.
- Preprocesamiento para RAG ligero: generar embeddings de fragmentos cortos (chunks de menos de 64 tokens) en un pipeline de recuperacion en ingles, siempre que el corpus se divida en unidades pequenas.
- Agrupamiento de comentarios o resenas cortas: clustering por embeddings para descubrir temas recurrentes en encuestas o feedback de producto en ingles.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre sentence-transformers/stsb (dev 1.500 pares, test 1.379 pares), con embeddings normalizados y similitud coseno, Spearman multiplicado por 100:

| Metrica | Checkpoint original | Recarga desde Hub |
|---|---:|---:|
| Dev Spearman x100 | 77,173179 | no reajustado |
| Test Spearman x100 | 69,841386 | 69,841380 |
| Test alignment | 0,227365896 | 0,227365896 |
| Test uniformity | -2,376543999 | -2,376543999 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de generacion, ya que el modelo no genera texto. No hay comparacion directa con otros modelos de embeddings en la informacion disponible.

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 0,44 GB de pesos (109,5 M de parametros), por lo que cabe holgadamente en cualquier GPU consumer.
- VRAM estimada: menos de 1 GB en FP32 para batches pequenos; en FP16 unos 0,22 GB de pesos, con overhead de activaciones minimo dado el contexto de 64 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). El autor entreno en una NVIDIA L4.
- Cabe en CPU para cargas moderadas, aunque con mayor latencia; en GPU el throughput es alto por el contexto corto y el tamano reducido.
- Opciones de despliegue: sentence-transformers (nativo), text-embeddings-inference (el repo incluye el tag endpoints_compatible), Hugging Face Inference Endpoints, y conversion a ONNX para inferencia optimizada. No se documenta soporte GGUF ni integracion con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| upy-u2t02-simcse | 109,5 M | 64 tokens | 768 | no disponible | Hugging Face (17 descargas) |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | 384 | Apache 2.0 | Hugging Face, ampliamente usado |
| princeton-nlp/unsup-simcse-bert-base-uncased | ~110 M | 512 tokens | 768 | MIT (segun repositorio original) | Hugging Face |
| BAAI/bge-base-en-v1.5 | ~109 M | 512 tokens | 768 | MIT | Hugging Face |

La comparacion de rendimiento en STS-B con estas alternativas no esta disponible en la informacion proporcionada; el autor solo publica sus propias metricas y no incluye comparaciones con modelos de referencia.

## Limitaciones y advertencias

- Sesgo de dominio NLI: el entrenamiento usa solo SNLI, por lo que los embeddings estan sesgados hacia el dominio de inferencia entre premisa e hipotesis y pueden no generalizar bien a otros tipos de texto.
- Truncado a 64 tokens: cualquier entrada mas larga se recorta, lo que degrada la representacion de documentos, parrafos o frases largas.
- Solo validado en ingles; sin validacion para otros idiomas ni dominios especializados (legal, medico, tecnico).
- El autor advierte que asigna alta similitud a titulares con la misma plantilla de terremoto aunque difieran en ubicacion y magnitud, lo que indica sensibilidad a patrones superficiales.
- La similitud coseno no es una calificacion humana calibrada ni prueba de identidad factual; no debe usarse como verificacion de hechos.
- No reproduce los resultados del paper original de SimCSE con el dataset completo; es un subconjunto de 100.000 registros.
- Solo se investigaron tres semillas en el informe asociado, y el modelo publicado no es el de mayor dev entre ellas.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- Modelo academico con 17 descargas y sin mantenimiento documentado; no hay garantias de soporte a largo plazo.
- No soporta generacion de texto, tool calling ni agentes; su uso esta limitado a embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Perry-DLC/upy-u2t02-simcse
- Paper de SimCSE (Gao, Yao y Chen, 2021): https://aclanthology.org/2021.emnlp-main.552/
- Paper de Wang e Isola (2020) sobre alineacion y uniformidad: https://proceedings.mlr.press/v119/wang20k.html
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Dataset STS-B: https://huggingface.co/datasets/sentence-transformers/stsb
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
