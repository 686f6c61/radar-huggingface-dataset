# RikkaBotan/NexteraBERTv2-base-qqp-gguf

## Resumen

NexteraBERTv2-base-qqp-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-base-qqp, un modelo encoder de clasificacion de secuencias afinado para la tarea QQP (Quora Question Pairs, deteccion de preguntas duplicadas) y publicado por el investigador independiente japones RikkaBotan. El modelo cuenta con 128.751.832 parametros y esta orientado exclusivamente al ingles.

El repositorio ofrece seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con la herramienta propia NexteraBERTv2.cpp. Cada archivo GGUF es autocontenido: incluye pesos, hiperparametros, tokenizer y cabeza de clasificacion. Es relevante porque permite ejecutar un encoder de clasificacion de pares de frases en entornos con recursos muy limitados (desde 90,6 MiB en Q4_K_M) manteniendo una precision practicamente identica a la del modelo en fp32.

La particularidad tecnica mas importante es que, aunque los archivos usan el contenedor GGUF y los formatos de cuantizacion de ggml, llama.cpp no reconoce esta arquitectura: la carga se realiza mediante el script `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descompone los pesos y los reconstruye en un modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), clasificacion de secuencias |
| Parametros totales | 128.751.832 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml); pesos originales en PyTorch/safetensors en el modelo base |

## Arquitectura y entrenamiento

Se trata de un encoder transformer de tipo BERT (familia NexteraBERTv2) con cabeza de clasificacion de secuencias, afinado sobre la tarea QQP. El modelo base es RikkaBotan/NexteraBERTv2-base-qqp; este repositorio solo contiene la conversion a GGUF y las cuantizaciones derivadas, no un entrenamiento nuevo.

La cuantizacion aplica formatos ggml (los mismos que usa llama.cpp) unicamente a los pesos bidimensionales de las capas lineales y a la matriz de embeddings. Las normas, kernels de convolucion, sesgos y demas tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion de pares de frases (sequence classification) orientada a la tarea QQP: determinar si dos preguntas son duplicadas o equivalentes.
- Inferencia sobre una sola frase o sobre un par de frases, segun la firma del tokenizer mostrada en la model card.
- Salida de logits de clasificacion para integrar en pipelines propios.
- Ejecucion con pesos cuantizados de 4 a 8 bits con perdida minima de precision frente a fp32.
- Carga autocontenida: el archivo GGUF incluye tokenizer, hiperparametros y cabeza de clasificacion.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Deteccion de preguntas duplicadas en foros y plataformas de Q&A: el modelo evalua pares de preguntas y devuelve logits que, tras aplicar softmax, permiten decidir si deben fusionarse; su tamano reducido (90,6 MiB en Q4_K_M) permite ejecutarlo en servidores modestos.
- Deduplicacion de FAQs en atencion al cliente: se comparan las preguntas entrantes de los usuarios con la base de conocimiento existente para reutilizar respuestas ya validadas.
- Moderacion y agrupacion de consultas en soporte tecnico: agrupar tickets o consultas semanticamente equivalentes antes de asignarlos a agentes humanos.
- Busqueda semantica de preguntas frecuentes en documentacion: prefiltrar candidatos duplicados antes de un reranking mas costoso.
- Clasificacion por lotes en entornos sin GPU: al ser un encoder de 128,7 M de parametros y estar disponible en cuantizaciones de 4 bits, puede ejecutarse en CPU con requisitos de memoria muy bajos.
- Integracion en pipelines de datos para limpieza de corpus: detectar pares de preguntas repetidas en datasets de entrenamiento o evaluacion.
- Prototipado rapido de clasificadores de similitud de texto: usar los logits del modelo como caracteristica en un sistema mayor o como linea base antes de entrenar un modelo propio.

## Benchmarks y rendimiento

La model card publica una evaluacion de precision frente al modelo fp32 original, con 500 ejemplos de validacion y desactivacion de posiciones enmascaradas propias de un encoder. Las puntuaciones distintas de la similitud coseno estan multiplicadas por 100.

| Tipo de archivo | Precision | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 92,60 | - | - |
| F32 | 92,60 | 100,00 | 1,0000 |
| F16 | 92,60 | 100,00 | 1,0000 |
| Q8_0 | 92,60 | 100,00 | 0,9999 |
| Q6_K | 92,80 | 99,80 | 0,9997 |
| Q5_K_M | 93,00 | 99,60 | 0,9963 |
| Q4_K_M | 92,80 | 99,00 | 0,9871 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GiB en todas las variantes; el archivo Q4_K_M ocupa 90,6 MiB y el F32 494,6 MiB, a lo que hay que sumar la memoria del modelo reconstruido en PyTorch durante la carga.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer, incluso en equipos integrados, dado el reducido tamano del modelo.
- Opciones de despliegue: la carga se realiza mediante `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descompone los pesos y los ejecuta en PyTorch. No es compatible con llama.cpp (`llama-server`, `llama-embedding`), vLLM, TGI ni Ollama, ya que estas herramientas no reconocen la arquitectura NexteraBERTv2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparaciones publicadas con otros modelos en la informacion proporcionada. Como referencia estructural, un encoder BERT-base tipico ronda los 110 M de parametros y una ventana de contexto de 512 tokens, pero no se ha confirmado la longitud de contexto de NexteraBERTv2. La comparativa con alternativas como MiniLM o DistilBERT queda como no disponible.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en la tarea QQP: no es un modelo generativo ni un encoder de proposito general.
- Solo soporta ingles; no hay capacidades multilingues.
- La longitud de contexto no esta documentada en la informacion disponible.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de falsos positivos o negativos en la clasificacion de pares de preguntas, especialmente con dominios distintos al de entrenamiento.
- Restricciones de licencia: MIT, uso comercial permitido con atribucion.
- Caveat critico para produccion: los archivos GGUF no son compatibles con llama.cpp ni con las herramientas habituales del ecosistema GGUF; requieren el script `nexterabert_v2_gguf.py` de NexteraBERTv2.cpp y una reconstruccion en PyTorch, lo que anula parte de las ventajas de rendimiento del formato GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion en produccion.
- No se han publicado datos sobre sesgos del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-qqp-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-qqp
- Herramienta de conversion: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
