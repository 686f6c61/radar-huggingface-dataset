# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcomqa-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-jcomqa-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de texto RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcomqa, desarrollado por el investigador independiente japones RikkaBotan. Se trata de un modelo de tipo encoder, ajustado para tareas de respuesta a preguntas de opcion multiple (multiple-choice QA) en japones e ingles, que sirve como base para clasificacion de texto.

El modelo original se ha convertido a GGUF mediante la herramienta propia NexteraBERTv2.cpp, que empaqueta pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico fichero autocontenido. La relevancia de esta version radica en que ofrece seis niveles de cuantizacion (de F32 a Q4_K_M) con perdidas de agreement frente al modelo fp32 inferiores al 1,2 % incluso en 4 bits, lo que permite desplegar un encoder pequeno en entornos con recursos muy limitados.

Es importante senalar que, aunque el contenedor es GGUF y usa los formatos de cuantizacion de ggml, llama.cpp no reconoce esta arquitectura: los ficheros no cargan en `llama-server` ni en `llama-embedding`, sino a traves del script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza los pesos a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2) con cabeza de clasificacion multiple-choice |
| Parametros totales | no disponible (los ficheros F32 ocupan 126,0 MiB y los Q4_K_M 24,4 MiB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor ggml), autocontenido con tokenizador y cabeza |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, una arquitectura derivada de BERT orientada a clasificacion y respuesta a preguntas de opcion multiple. La variante "extratiny" indica un tamano reducido dentro de la familia, y el sufijo "jcomqa" sugiere un ajuste fino sobre un corpus de QA japones de opcion multiple. La cabeza de clasificacion se incluye dentro de cada fichero GGUF junto con los pesos del encoder, el tokenizador y los hiperparametros.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas del entrenamiento. La cuantizacion aplicada solo afecta a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; las normas, kernels de convolucion, biases y tensores pequenos permanecen en float32. Las cuantizaciones de tipo K exigen filas de un multiplo de 256 pesos, y las filas restantes usan el tipo uniforme mas cercano (regla de llama.cpp).

## Capacidades

- Clasificacion de texto y respuesta a preguntas de opcion multiple (multiple-choice QA) en japones e ingles.
- Puntuacion de candidatos mediante logits de la cabeza de clasificacion incluida en el fichero.
- Procesamiento de pares de frases (dos segmentos de entrada, como en BERT clasico).
- Inferencia en PyTorch tras desquantizar el fichero GGUF con el script de NexteraBERTv2.cpp.
- No soporta generacion de texto autoregresiva, tool calling, agentes ni modo de razonamiento extendido, al ser un encoder.
- No dispone de capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Evaluacion de opcion multiple en japones: el modelo puntua cada candidato de respuesta frente a una pregunta y un contexto, y se selecciona el de mayor logit; es adecuado por su ajuste especifico a jcomqa y su bajo coste de inferencia.
- Clasificacion de pares de frases en entornos con recursos limitados: con el fichero Q4_K_M (24,4 MiB) puede ejecutarse en CPU o en GPUs de gama baja para tareas de entailment o similitud textual.
- Filtrado previo en pipelines de busqueda o FAQ: dado un par pregunta-candidato, el modelo descarta rapidamente las opciones irrelevantes antes de pasar a un modelo generativo mayor.
- Prototipado de sistemas de QA en japones: el fichero F16 (66,2 MiB) mantiene agreement del 100 % con fp32 y permite iterar rapidamente en validacion.
- Investigacion sobre cuantizacion de encoders: la tabla de agreement y similitud coseno frente a fp32 permite estudiar el impacto de cada nivel de cuantizacion en tareas de clasificacion.
- Despliegue en dispositivos embebidos o edge: los ficheros Q5_K_M (27,8 MiB) y Q4_K_M (24,4 MiB) caben en memoria muy reducida y mantienen un agreement superior al 98,8 %.
- Clasificacion bilingue japones-ingles en moderacion o enrutado de consultas: el soporte declarado de ambos idiomas permite usar un unico modelo para separar consultas por tema o idioma.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al modelo fp32 (500 ejemplos de validacion, posiciones enmascaradas para un encoder; las puntuaciones distintas del coseno se multiplican por 100):

| Tipo de fichero | Agreement con fp32 | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,60 | 0,9998 |
| Q6_K | 98,80 | 0,9945 |
| Q5_K_M | 99,20 | 0,9873 |
| Q4_K_M | 98,80 | 0,9768 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 24,4 MiB (Q4_K_M) y 126,0 MiB (F32) solo para los pesos; el modelo desquantizado en PyTorch ocupa aproximadamente lo mismo que fp32, por lo que el pico de memoria en ejecucion es del orden de cientos de MiB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI; el unico camino documentado es el script `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que desquantiza a PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-jcomqa-gguf | no disponible (24,4-126,0 MiB) | no disponible | CC-BY-SA-4.0 | GGUF (solo via NexteraBERTv2.cpp) | Encoder multiple-choice ja/en |
| Modelo base NexteraBERTv2-JaEn-extratiny-jcomqa | no disponible | no disponible | CC-BY-SA-4.0 | PyTorch | Version sin cuantizar del mismo modelo |
| Alternativas BERT japonesas (p. ej. variantes de BERT-base ja) | no disponible | no disponible | variable | safetensors, GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros GGUF no cargan en llama.cpp, llama-server ni llama-embedding; requieren el script especifico de NexteraBERTv2.cpp, lo que limita el ecosistema de despliegue.
- El modelo es un encoder de clasificacion: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- Solo soporta japones e ingles; no hay informacion sobre otros idiomas.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir derivados bajo la misma licencia, lo que puede condicionar el uso comercial.
- El autor declara que la cuantizacion no cambia los terminos de la licencia del modelo base.
- Riesgo de sesgos y alucinacion: no hay informacion especifica en la model card; al ser un clasificador, el riesgo se traduce en puntuaciones erroneas mas que en texto inventado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre el dataset de entrenamiento, lo que dificulta evaluar su robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcomqa-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcomqa
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
