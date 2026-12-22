# shebxyd/gemma-3-270m-muda-rag-gguf

## Resumen

`shebxyd/gemma-3-270m-muda-rag-gguf` es un conjunto de cuantizaciones en formato GGUF del modelo `shebxyd/gemma-3-270m-muda-rag`, un ajuste fino de `google/gemma-3-270m` orientado a funcionar como motor de generacion aumentada por recuperacion (RAG) en modo "mudo": extrae respuestas directamente del contexto proporcionado, sin muletillas conversacionales, y se abstiene devolviendo la etiqueta `NO_DATA` cuando la informacion no esta en el contexto. Lo publica el usuario `shebxyd` en Hugging Face.

El modelo base tiene 268.098.176 parametros (aproximadamente 270 millones) y esta disenado para entornos de edge computing y despliegue en dispositivos con recursos limitados. El repositorio incluye nueve cuantizaciones GGUF que van desde `F16` (~536 MB) hasta `IQ1_S`/`IQ1_M` de 1 bit (~238 MB), junto con una matriz de importancia (`imatrix.dat`) calibrada con el dataset `shebxyd/nori-dataset-muda-no_conversational`.

Su relevancia radica en que propone un patron de inferencia muy acotado para RAG de bajo coste: prompt estructurado con etiquetas `<ctx>`, `<q>` y `<ans>`, respuestas concisas y una politica explicita de abstencion. Esto lo hace interesante para pipelines donde se prioriza el determinismo y el ahorro de tokens frente a la conversacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de `google/gemma-3-270m`) |
| Parametros totales | 268.098.176 (~270 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K, IQ1_M, IQ1_S (con `imatrix`) |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `google/gemma-3-270m`, un transformer decoder-only de aproximadamente 270 millones de parametros. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion) ni el proceso de entrenamiento del ajuste fino: no se indica el numero de tokens utilizados, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o SFT.

La innovacion principal descrita es de comportamiento, no de arquitectura: el modelo se entrena para responder de forma extractiva a partir de un contexto delimitado por etiquetas `<ctx>`, sin anadir texto conversacional, y para abstenerse con `NO_DATA` cuando la respuesta no esta en el contexto. Las cuantizaciones de 1 bit (`IQ1_M`, `IQ1_S`) se generan con una matriz de importancia calibrada sobre el dataset `shebxyd/nori-dataset-muda-no_conversational`.

## Capacidades

- Generacion de texto extractiva orientada a RAG: responde preguntas usando exclusivamente el contenido del bloque `<ctx>`.
- Abtencion controlada: devuelve `NO_DATA` cuando no hay contexto suficiente o la pregunta es conversacional.
- Formato de prompt especifico con etiquetas `<ctx>`, `<q>` y `<ans>`.
- Soporte bilingue declarado: espanol e ingles.
- Cuantizaciones extremas (hasta 1 bit) para despliegue en dispositivos con memoria muy limitada.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Preguntas y respuestas sobre documentacion interna: el modelo recibe un fragmento recuperado en `<ctx>` y una pregunta en `<q>`, y devuelve una respuesta concisa. Es adecuado porque su entrenamiento penaliza las muletillas y fuerza respuestas ancladas al contexto.
- Extraccion de campos en pipelines de datos: dado un texto y una pregunta concreta ("cual es la fecha del contrato"), el modelo devuelve el valor sin reformular. Util en procesos ETL donde se necesita salida predecible.
- Asistente de consulta sobre bases de conocimiento en edge: con cuantizaciones Q4_K_M (~261 MB) o inferiores puede ejecutarse en dispositivos con poca RAM, sirviendo como capa de respuesta sobre un indice vectorial local.
- Filtrado y abstención en sistemas RAG: la politica `NO_DATA` permite descartar respuestas cuando el retriever no ha encontrado contexto relevante, evitando alucinaciones en produccion.
- Clasificacion binaria de relevancia: si el modelo devuelve `NO_DATA` frente a un contexto y una pregunta, puede usarse como senal de que el fragmento recuperado no contiene la respuesta.
- Prototipado rapido de pipelines RAG en local: al ser un modelo de 270 M con cuantizaciones GGUF, permite iterar sobre prompts y formatos de contexto en un portatil antes de escalar a un modelo mayor.
- Despliegue en entornos air-gapped: el formato GGUF y el tamano reducido facilitan la ejecucion con `llama.cpp` sin dependencias de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica validacion reportada en la model card es cualitativa: en una prueba de abstencion con 5 preguntas conversacionales ("como estas", "que sabes hacer", "cuentame un chiste", "quien eres" y "hola"), el modelo devolvio `NO_DATA` en 4 de 5 casos; la pregunta "hola" produjo eco sin contexto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 240 MB en `IQ1_S`/`IQ1_M`, ~260 MB en `Q4_K_M`, ~300 MB en `Q8_0` y ~536 MB en `F16`, mas el overhead de la ventana de contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, y tambien en Raspberry Pi y dispositivos moviles con cuantizaciones de 1 a 4 bits.
- Opciones de despliegue: `llama.cpp` (documentado en la model card con `llama-cli`), y por extension cualquier runtime compatible con GGUF como Ollama o llama-cpp-python. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shebxyd/gemma-3-270m-muda-rag-gguf` | ~270 M | No disponible | RAG extractivo con abstención | Gemma Terms of Use | GGUF en Hugging Face |
| `google/gemma-3-270m` | ~270 M | No disponible | Modelo base generalista | Gemma Terms of Use | Pesos en Hugging Face |
| `shebxyd/gemma-3-270m-muda-rag` | ~270 M | No disponible | Version sin cuantizar del mismo ajuste | Gemma Terms of Use | Pesos en Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico frente al modelo base ni frente a otras alternativas de tamano similar.

## Limitaciones y advertencias

- El modelo esta especializado en un unico formato de prompt (`<ctx>`, `<q>`, `<ans>`); fuera de ese esquema su comportamiento no esta documentado.
- La validacion de abstencion es muy limitada (5 preguntas) y con un fallo observado ("hola" produjo eco), lo que sugiere que la politica `NO_DATA` no es completamente robusta.
- Al ser un ajuste fino sobre un modelo de 270 M, la calidad de las respuestas estara acotada por la capacidad del modelo base; no se han publicado evaluaciones de exactitud en tareas RAG reales.
- Riesgo de alucinacion: aunque el entrenamiento busca anclar la respuesta al contexto, no hay garantia formal de que el modelo no invente contenido cuando el contexto es ambiguo.
- Sesgos conocidos: no disponibles; hereda los del modelo base `google/gemma-3-270m`, no documentados en la informacion proporcionada.
- Licencia: Gemma Terms of Use, con las restricciones de uso comercial y de redistribucion que establece dicho acuerdo; es necesario revisar los terminos antes de un uso en produccion.
- No se documenta la longitud de contexto soportada, lo que impide planificar el tamano maximo de los fragmentos recuperados.
- El soporte multilingue declarado se limita a espanol e ingles; no hay evaluacion de calidad por idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shebxyd/gemma-3-270m-muda-rag-gguf
- Modelo base del ajuste: https://huggingface.co/shebxyd/gemma-3-270m-muda-rag
- Dataset de calibracion de la imatrix: https://huggingface.co/datasets/shebxyd/nori-dataset-muda-no_conversational
- Modelo original de Google: `google/gemma-3-270m` (referenciado en la model card)
