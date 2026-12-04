# s-ds-hiro/ruri-v3-reranker-310m-matsuoken2-gp-v2

## Resumen

ruri-v3-reranker-310m-matsuoken2-gp-v2 es un modelo de reranking (cross-encoder) para recuperacion aumentada por generacion (RAG) en japones, desarrollado por el usuario s-ds-hiro como trabajo final del curso LLM 2 de 2026 del Matsuo Lab. Se trata de un ajuste fino completo del modelo cl-nagoya/ruri-v3-reranker-310m, que a su vez deriva de la familia ModernBERT. El modelo resuelve el problema de la reordenacion de pares pregunta-documento en la segunda etapa de un pipeline de recuperacion, y tambien se emplea para seleccionar el fragmento (chunk) relevante dentro de un articulo.

El modelo cuenta con 315.203.329 parametros y un repositorio de 2,5 GB en formato safetensors, con licencia Apache 2.0. Esta pensado para dos tareas concretas: la reordenacion de primer nivel de candidatos recuperados y la seleccion de fragmentos dentro de un segundo articulo, usando como consulta el nombre del articulo mas los terminos residuales de la pregunta.

Su relevancia radica en que aplica un entrenamiento listwise sobre datos japoneses de control de calidad (JEMHopQA, NIILC QA, JSQuAD/JGLUE y auto-wiki-qa), lo que lo hace util para sistemas RAG en japones que necesitan discriminar con precision entre fragmentos candidatos. Es un modelo de nicho, con muy pocas descargas (11) y sin likes, orientado a investigacion y experimentacion mas que a produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder, text-classification) |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (principal); no se detallan otros |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT, la arquitectura de encoder transformer actualizada que incorpora atencion con rotacion (rotary positional embeddings), alternancia entre atencion local y global, y un contexto nativo ampliado. Se usa como clasificador de pares (pregunta, fragmento) para producir una puntuacion de relevancia, siguiendo el pipeline de text-classification de transformers.

El ajuste fino se realizo sobre la revision 2c23c61a90583f0348880a2ffb2d7fd29e2d14f1 de cl-nagoya/ruri-v3-reranker-310m, actualizando todos los parametros. La funcion de perdida es listwise, con tasa de aprendizaje 2e-05 y 2 epocas. Cada grupo de entrenamiento consta de 1 ejemplo positivo y 7 negativos (2 de rango alto, 3 de rango medio y 2 aleatorios), con un total de 6620 grupos, de los cuales 2876 corresponden a seleccion de fragmentos dentro de articulo. Los datos de entrenamiento son JEMHopQA (train), NIILC QA (dev y test, excluyendo los problemas usados en validacion cruzada), JSQuAD/JGLUE (train) y cl-nagoya/auto-wiki-qa (train, revision 672dd0d49635). Los pares positivos y negativos se generaron de forma mecanica a partir de cadenas de texto, sin intervencion de un LLM, y se eliminaron de los negativos los fragmentos que contenian literalmente la respuesta correcta. No se uso JaQuAD. Los identificadores de los datos de supervision son ee3917a137637ca5 y evsel_data_20261123_190830.

## Capacidades

- Puntuacion de relevancia pregunta-fragmento en japones mediante cross-encoder.
- Reordenacion (reranking) de candidatos recuperados en la primera etapa de un pipeline RAG.
- Seleccion de fragmentos dentro de un articulo usando como consulta el nombre del articulo mas los terminos residuales de la pregunta.
- Clasificacion de pares de texto (text-classification) con salida de puntuacion de relevancia.
- Entrenamiento listwise que permite comparar directamente un positivo frente a multiples negativos.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes; es un modelo discriminativo, no generativo.
- No se documenta modo thinking ni capacidades multilingues mas alla del japones.

## Casos de uso

- Reordenacion en RAG japones: tras una primera recuperacion por similitud vectorial o BM25, el modelo puntua cada par pregunta-fragmento y reordena los candidatos para colocar los mas relevantes en las primeras posiciones antes de pasarlos al generador.
- Seleccion de fragmentos dentro de un articulo: dado un articulo candidato y una pregunta, se construye la consulta con el nombre del articulo y los terminos residuales, y el modelo elige el fragmento concreto que responde a la pregunta, reduciendo el ruido enviado al LLM.
- Busqueda documental en japones: integrado como segunda etapa de un buscador sobre Wikipedia japonesa u otras colecciones, mejora la precision de los resultados finales frente a una recuperacion de una sola etapa.
- Sistemas de preguntas y respuestas extractivas: el modelo identifica el pasaje exacto que contiene la respuesta en corpus como JEMHopQA o NIILC QA, adecuado porque fue entrenado con esos mismos conjuntos.
- Evaluacion y depuracion de pipelines RAG: al proporcionar una puntuacion de relevancia explicita por par, permite medir la calidad de la etapa de recuperacion y detectar fragmentos mal recuperados.
- Filtrado de contexto para generacion: al reducir el numero de fragmentos irrelevantes enviados al modelo generativo, disminuye el consumo de tokens de contexto y el riesgo de alucinacion por contexto ruidoso.
- Experimentacion academica: como punto de partida reproducible para investigar tecnicas de entrenamiento listwise y generacion mecanica de negativos en japones, dado que la model card documenta los identificadores de datos y los hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 315 millones de parametros, en precision completa (fp32) requiere aproximadamente 1,3 GB solo para los pesos; en fp16/bf16 unos 0,65 GB; en cuantizacion de 8 bits unos 0,35 GB y en 4 bits unos 0,2 GB. A esto hay que sumar la memoria de activaciones y del contexto, que depende de la longitud de entrada.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en fp16 con lotes pequenos; A100, H100 o L40S para despliegues de alto throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en GPUs con 4 GB si se usa cuantizacion.
- Opciones de despliegue: transformers (libreria nativa del modelo), text-embeddings-inference segun los tags del repositorio, y endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruri-v3-reranker-310m-matsuoken2-gp-v2 | 315 M | no disponible | Reranking japones (cross-encoder) | apache-2.0 | Hugging Face |
| cl-nagoya/ruri-v3-reranker-310m (modelo base) | 310 M aprox. | no disponible | Reranking japones (cross-encoder) | apache-2.0 | Hugging Face |
| cl-nagoya/ruri-v3-310m | 310 M aprox. | no disponible | Embeddings japoneses (bi-encoder) | apache-2.0 | Hugging Face |

El modelo comparado mas directo es su base cl-nagoya/ruri-v3-reranker-310m, del que se diferencia por el ajuste fino listwise con datos japoneses de QA. Frente a un bi-encoder como ruri-v3-310m, el cross-encoder evalua conjuntamente pregunta y fragmento, lo que suele dar mayor precision a costa de mayor coste computacional por par. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo discriminativo de reranking, no un generador: no produce texto ni respuestas, solo puntuaciones de relevancia.
- Entrenado principalmente para japones; su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de sesgo hacia los dominios de los datos de entrenamiento (Wikipedia japonesa, JEMHopQA, NIILC QA, JSQuAD), con posible perdida de rendimiento en dominios especializados o textos muy tecnicos.
- Los negativos se generaron de forma mecanica por reglas de cadena, lo que puede introducir negativos faciles o poco informativos y limitar la robustez del modelo.
- La longitud de contexto no esta documentada; entradas muy largas pueden truncarse o degradar la puntuacion.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias CC BY-SA 4.0, lo que conviene revisar si se redistribuye el modelo o se derivan obras.
- Modelo con muy poca traccion (11 descargas, 0 likes) y sin benchmarks publicados; no hay evidencia de calidad en produccion.
- No se documentan tecnicas de calibracion de puntuaciones, por lo que los umbrales de relevancia deben ajustarse empiricamente por cada despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/ruri-v3-reranker-310m-matsuoken2-gp-v2
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Dataset de fragmentos: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- NIILC QA: https://github.com/mynlp/niilc-qa
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
