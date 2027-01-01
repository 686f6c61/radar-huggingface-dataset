# Tiendat88/MedEmbed-large-v0.1-mlx-8bit

## Resumen

MedEmbed-large-v0.1 MLX 8-bit es una cuantización de 8 bits del modelo de embeddings `abhinand/MedEmbed-large-v0.1`, una variante orientada a dominio biomedico del encoder BERT-large. La conversion, de caracter comunitario y no afiliada a los autores originales, la publica el usuario Tiendat88 y esta pensada para ejecutar busqueda semantica en equipos con chips de Apple mediante la libreria `mlx-embeddings`, que aprovecha el framework MLX de Apple.

El objetivo del modelo es convertir textos en vectores normalizados para tareas de similitud semantica y recuperacion de informacion, con enfasis en terminologia medica y cientifica en ingles. La cuantizacion reduce el tamano del repositorio a 356 MB frente a los 1,34 GB de la version original, manteniendo una correlacion coseno de 0,9999 con los embeddings del modelo base segun la evaluacion del autor de la conversion.

Su relevancia ahora es practica: permite desplegar un encoder de calidad de investigacion en portatiles Mac sin GPU dedicada, con una perdida de rendimiento marginal en las metricas publicadas (misma puntuacion en XQuAD en y 80,5 frente a 80,7 en SciFact, ambas nDCG@10).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, variante large) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluacion) |
| Tipos de cuantizacion | 8 bits (MLX); existe tambien una variante de 6 bits del mismo autor |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de 8 bits de `abhinand/MedEmbed-large-v0.1`, que a su vez deriva de un encoder BERT de tamano large adaptado al dominio medico. La conversion se ha realizado con el framework MLX de Apple y se distribuye en formato safetensors, con un repositorio de 0,4 GB (el archivo de pesos ocupa 356 MB). El pipeline declarado es `sentence-similarity`.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de tecnicas como contrastive learning, RLHF o DPO) en la informacion proporcionada; la model card remite al repositorio original para esos detalles. Un detalle tecnico relevante de esta arquitectura es que el embedding se obtiene del token CLS (posicion 0) y no mediante pooling promedio; la model card advierte explicitamente de no usar la salida `text_embeds` de la libreria, que aplica mean-pooling.

## Capacidades

- Generacion de embeddings de textos en ingles para similitud semantica y recuperacion.
- Busqueda semantica y ranking de documentos mediante producto escalar de vectores normalizados.
- Representacion de texto de dominio medico y cientifico (terminologia biomedica).
- Longitud maxima de entrada de 512 tokens.
- No es un modelo generativo: no produce texto, no razona de forma autoregresiva y no soporta tool calling ni uso como agente.
- Sin capacidades de vision, audio ni modo de razonamiento prolongado.
- Monolingue: solo ingles.

## Casos de uso

- Recuperacion de literatura biomedica en un Mac: indexar resumenes de articulos (como en la evaluacion con SciFact) y consultar por similitud semantica usando MLX en silicio de Apple, sin GPU NVIDIA.
- Motor de busqueda semantica en una aplicacion de salud local: el tamano de 356 MB permite incluirlo en una aplicacion de escritorio o una CLI que corra en portatiles Mac.
- Deduplicacion y agrupacion de notas clinicas o registros medicos anonimizados: calcular embeddings y agrupar por distancia coseno para detectar entradas redundantes, funcionando en local sin enviar datos a la nube.
- RAG en una intranet hospitalaria: usar el modelo como componente retriever de un pipeline de preguntas y respuestas sobre protocolos y guias clinicas, con 512 tokens por fragmento.
- Sistema de recomendacion de contenido educativo medico: construir un indice vectorial de cursos o articulos y recomendar por cercania semantica a la consulta o al perfil del usuario.
- Prototipado academico de investigacion en recuperacion de informacion: reproducir experimentos de ranking sobre XQuAD y SciFact en hardware consumer, sirviendo como linea base rapida frente a modelos mas pesados.

## Benchmarks y rendimiento

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con original |
|---|---|---|---|---|
| Original  | 1,34 GB | 95,3 | 80,7 | – |
| 8 bits | 356 MB | 95,3 | 80,5 | 0,9999 |
| 6 bits | 273 MB | 95,3 | 80,9 | 0,9990 |

Condiciones de la evaluacion segun la model card: XQuAD en con 600 consultas sobre 240 pasajes; SciFact con 300 consultas sobre una muestra de 2.000 resumenes de un corpus de 5.183, por lo que las puntuaciones no son comparables con los rankings publicos de SciFact. Textos truncados a 512 tokens. Solo se midio ingles. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales, al no ser un modelo generativo.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 0,4 GB para los pesos en 8 bits; con activaciones y el tokenizer, el uso de memoria cabe con holgura por debajo de 1 GB.
- Hardware objetivo: chips de Apple (serie M) por el uso de MLX; no esta pensado para GPU NVIDIA ni CUDA.
- Cabe sin problema en cualquier Mac con Apple silicon, incluidos modelos base con 8 GB de memoria unificada.
- Despliegue: mediante la libreria `mlx-embeddings` (carga con `mlx_embeddings.load`) y tokenizador de `transformers`. No hay soporte documentado en la informacion disponible para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedEmbed-large-v0.1 MLX 8-bit (este) | no disponible | 512 tokens | XQuAD en 95,3 / SciFact 80,5 | Apache 2.0 | Hugging Face, formato MLX |
| MedEmbed-large-v0.1 original | no disponible | 512 tokens | XQuAD en 95,3 / SciFact 80,7 | Apache 2.0 | Hugging Face, pesos completos (1,34 GB) |
| MedEmbed-large-v0.1 MLX 6-bit | no disponible | 512 tokens | XQuAD en 95,3 / SciFact 80,9 | Apache 2.0 | Hugging Face, formato MLX (273 MB) |

No se dispone de datos para comparar con otros encoders de dominio medico (por ejemplo, BioBERT o PubMedBERT) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo en ingles: cualquier consulta o documento en otro idioma dara resultados degradados.
- Limite de 512 tokens por fragmento: documentos mas largos deben trocearse, lo que puede perder contexto entre fragmentos.
- Calidad de la cuantizacion: el descenso medido es minimo (coseno 0,9999), pero puede acumularse en cadenas largas de recuperacion o con textos fuera del dominio evaluado.
- Conversion comunitaria: no esta validada ni mantenida por los autores originales de MedEmbed-large-v0.1; el autor de la conversion asume la responsabilidad tecnica.
- Muestreo de SciFact reducido: las cifras de SciFact no son directamente comparables con rankings publicos.
- Riesgo de alucinacion no aplica de forma directa (no genera texto), pero una recuperacion erronea puede inducir respuestas incorrectas en un RAG.
- Sesgos: no se ha documentado una evaluacion de sesgos; al ser un modelo de dominio medico, puede reflejar sesgos de las fuentes biomedicas de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones y la documentacion del modelo original, a la que remite la model card.
- Despliegue ligado a MLX: en entornos Linux/NVIDIA habria que convertir los pesos a otro formato, algo no cubierto por la model card.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Tiendat88/MedEmbed-large-v0.1-mlx-8bit
- Modelo base: https://huggingface.co/abhinand/MedEmbed-large-v0.1
- Variante 6 bits del mismo autor: https://huggingface.co/Tiendat88/MedEmbed-large-v0.1-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
