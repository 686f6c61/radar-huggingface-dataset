# RikkaBotan/NexteraBERTv2-small-rte-gguf

## Resumen

NexteraBERTv2-small-rte-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-small-rte, un encoder de tipo BERT fine-tuneado para clasificacion de secuencias (text-classification) en ingles. Lo desarrolla RikkaBotan, un investigador independiente japones, y se publica bajo licencia MIT. El modelo base tiene 62.002.200 parametros de pesos completos, lo que lo situa en la gama "small" de encoders.

El problema que resuelve es el de disponer de un clasificador de texto ligero y facilmente desplegable: al estar en GGUF con cuantizaciones de 4 a 8 bits, el artefacto final ocupa entre 44 y 67 MiB, lo que permite ejecutarlo en CPU o en GPUs de gama muy baja. La relevancia practica reside en que el autor ha publicado tambien las metricas de degradacion por cuantizacion frente al modelo fp32, algo poco habitual en repositorios GGUF de modelos de clasificacion.

Es importante senalar que estos ficheros GGUF no son compatibles con llama.cpp: usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero la arquitectura NexteraBERTv2 no esta soportada por llama.cpp. La carga se realiza mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder tipo BERT, sequence-classification) |
| Parametros totales | 62.002.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor GGUF con cuantizaciones ggml) |

## Arquitectura y entrenamiento

La arquitectura es un encoder de la familia NexteraBERTv2, es decir, un transformer bidireccional de tipo BERT orientado a clasificacion de secuencias, con una cabeza de clasificacion incluida en los propios ficheros GGUF. El modelo base es un fine-tune de RikkaBotan/NexteraBERTv2-small-rte, orientado a la tarea RTE (Recognizing Textual Entailment), aunque la model card no detalla el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en el proceso de cuantizacion: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido: incluye pesos, hiperparametros, tokenizer y cabeza del modelo.

## Capacidades

- Clasificacion de secuencias de texto en ingles (pipeline text-classification), con soporte para pares de frases (entrada de dos segmentos, como en tareas de inferencia textual).
- Salida de logits por clase, lo que permite tanto clasificacion directa como umbralizado o post-procesado de probabilidades.
- Encoder bidireccional con mascaras de atencion; la model card menciona explicitamente el uso de "masked positions for an encoder" en la validacion.
- No dispone de generacion de texto, razonamiento generativo, tool calling, capacidades de agente ni modo thinking: es un modelo discriminativo, no generativo.
- No tiene capacidades de vision, audio ni multilingues; solo ingles.
- Ejecucion en PyTorch tras descomprimir los pesos mediante el script de NexteraBERTv2.cpp.

## Casos de uso

- Clasificacion de pares de frases para deteccion de implicacion textual (NLI/RTE): el modelo acepta dos segmentos y devuelve logits de entailment/no entailment, por lo que puede integrarse en pipelines de validacion de respuestas o de coherencia documental.
- Filtrado de contenido en ingles: con 44 MiB en Q4_K_M, puede ejecutarse en CPU para descartar o priorizar textos antes de enviarlos a un modelo generativo mayor, reduciendo coste de inferencia.
- Clasificacion batch en entornos sin GPU: el formato GGUF y el tamano reducido permiten procesar grandes volumenes de texto en servidores sin acelerador.
- Prototipado rapido de clasificadores: cargando el fichero Q8_0 o F16 en PyTorch con `load_model`, se obtiene un clasificador funcional en pocos segundos sin necesidad de descargar el modelo base completo.
- Evaluacion comparativa de cuantizacion: las metricas de accuracy y acuerdo frente a fp32 publicadas en la model card permiten usar estos ficheros como caso de estudio de degradacion por cuantizacion en tareas discriminativas.
- Integracion en aplicaciones de escritorio o edge con presupuesto de memoria muy ajustado: Q4_K_M ocupa 44,2 MiB y Q5_K_M 49,6 MiB, lo que cabe en practicamente cualquier dispositivo.
- Clasificacion de intenciones o etiquetado de tickets en ingles dentro de un pipeline propio, siempre que se acepte la dependencia del script de carga de NexteraBERTv2.cpp en lugar de llama.cpp.

## Benchmarks y rendimiento

La model card publica metricas de accuracy y fidelidad frente al modelo fp32 sobre 277 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Fichero | Accuracy | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 80,87 | - | - |
| F32 | 80,87 | 100,00 | 1,0000 |
| F16 | 80,87 | 100,00 | 0,9997 |
| Q8_0 | 80,51 | 99,64 | 0,9990 |
| Q6_K | 81,59 | 99,28 | 0,9954 |
| Q5_K_M | 80,87 | 97,83 | 0,9925 |
| Q4_K_M | 80,51 | 98,19 | 0,9811 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, SuperGLUE, etc.) en la informacion disponible; las cifras anteriores corresponden unicamente a la evaluacion propia del autor sobre su conjunto de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 44,2 MiB (Q4_K_M) y 240,0 MiB (F32) solo para los pesos; al descomprimir a PyTorch en memoria, el consumo real sera mayor, del orden de los 240 MiB del modelo fp32 mas el overhead del runtime.
- GPU recomendadas: cualquier GPU, incluidas integradas; no requiere A100, H100 ni RTX 4090. El modelo cabe holgadamente en cualquier consumer GPU, incluso en GPUs con 2 GB de VRAM.
- Cabe en consumer GPU: si, en todas las gamas actuales y en la mayoria de equipos con CPU moderna.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, llama-server, llama-embedding, Ollama ni TGI, porque llama.cpp no conoce la arquitectura NexteraBERTv2. La unica via documentada es el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| NexteraBERTv2-small-rte-gguf | 62.002.200 | no disponible | Clasificacion de secuencias (en) | MIT | GGUF |
| RikkaBotan/NexteraBERTv2-small-rte | 62.002.200 (pesos completos) | no disponible | Clasificacion de secuencias (en) | MIT | PyTorch/safetensors (no confirmado) |
| Alternativas BERT-small de la misma gama | no disponible | no disponible | Clasificacion de secuencias | variable | variable |

No se han identificado en la informacion disponible modelos comparables concretos con metricas publicadas para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Es un modelo discriminativo: no genera texto, no razona de forma generativa y no soporta tool calling ni agentes.
- La evaluacion se ha realizado sobre solo 277 ejemplos de validacion, una muestra pequena que limita la fiabilidad estadistica de las cifras de accuracy.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de clasificaciones erroneas o sobreconfiadas en dominios distintos al de entrenamiento.
- No es compatible con llama.cpp ni con las herramientas habituales del ecosistema GGUF (Ollama, llama-server, llama-embedding); requiere el script propio de NexteraBERTv2.cpp, lo que anade una dependencia de codigo de terceros.
- La licencia MIT permite uso comercial, pero conviene verificar el cumplimiento de las condiciones de atribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La longitud de contexto no esta documentada, por lo que no se puede garantizar el comportamiento con entradas largas.
- La fecha de creacion indicada en los metadatos del Hub es 2026-12-18, dato que conviene contrastar con la fecha real de publicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-rte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-rte
- Proyecto NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
