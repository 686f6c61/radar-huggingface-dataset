# RikkaBotan/NexteraBERTv2-tiny-sst2-gguf

## Resumen

NexteraBERTv2-tiny-sst2-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-tiny-sst2, un encoder de tipo BERT fine-tuneado para clasificacion de secuencias (text-classification) sobre el dataset SST-2 (analisis de sentimiento en ingles). Lo publica RikkaBotan, investigador independiente japones centrado en NLP, y esta pensado para ejecutar la tarea de clasificacion con un consumo de memoria minimo (hasta 28,8 MiB en Q4_K_M).

El modelo base tiene 34.191.124 parametros y esta disponible en seis niveles de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), generados con NexteraBERTv2.cpp. Cada archivo GGUF es autocontenido: incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion. Es relevante porque demuestra que arquitecturas encoder distintas de las de llama.cpp pueden empaquetarse en GGUF con perdida de precision practicamente nula (acuerdo con fp32 entre el 99,6 % y el 100 % segun la cuantizacion).

La principal advertencia tecnica es que estos GGUF no son compatibles con `llama-server` ni `llama-embedding`: requieren el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos y los carga en el modelo PyTorch original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder tipo BERT, segun los tags de la model card) |
| Parametros totales | 34.191.124 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml; pesos en safetensors/PyTorch en el modelo base) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un encoder de la familia NexteraBERTv2 fine-tuneado para clasificacion de secuencias (`pipeline_tag: text-classification`), con 34,19 millones de parametros. No se detalla en la informacion disponible el numero de capas, dimensiones de atencion, numero de cabezas ni la composicion del dataset de entrenamiento del modelo base; solo se indica que la tarea es SST-2, el corpus clasico de analisis de sentimiento binario en ingles.

En cuanto a la cuantizacion, solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, kernels de convolucion, sesgos y tensores pequenos se mantienen en float de 32 bits. Los tipos K requieren filas multiples de 256 pesos y, en caso contrario, se aplica el tipo uniforme mas cercano siguiendo la regla de llama.cpp. La evaluacion de fidelidad se hizo descomprimiendo cada archivo y ejecutandolo en el mismo modelo PyTorch, de modo que la unica variable es la cuantizacion.

## Capacidades

- Clasificacion de secuencias en ingles (analisis de sentimiento binario, tarea SST-2).
- Inferencia con pares de frases o frase unica: el ejemplo de uso acepta dos frases y la segunda es opcional.
- Ejecucion con bajo consumo de memoria gracias a las cuantizaciones de 4 a 8 bits.
- Carga autocontenida: cada GGUF incluye tokenizador, hiperparametros, pesos y cabeza de clasificacion.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, capacidades de agente, vision, audio ni modo de pensamiento segun la informacion disponible.
- Soporte multilingue: no disponible; el modelo declara unicamente ingles.

## Casos de uso

- Clasificacion de sentimiento en resenas de producto en ingles: el modelo devuelve logits sobre SST-2 y puede integrarse en un pipeline de analisis de opiniones con latencia muy baja gracias a sus 34 M de parametros y a los archivos de 28,8-38,6 MiB.
- Filtrado de comentarios en linea: desplegado en un servicio ligero que puntua cada comentario entrante y lo enruta a moderacion humana o a publicacion automatica segun el logit.
- Analisis de encuestas abiertas: procesamiento por lotes de respuestas de texto libre en ingles para agregar polaridad a nivel de encuesta.
- Monitorizacion de redes sociales: clasificacion en tiempo real de menciones en ingles con un modelo que cabe en CPU y no requiere GPU dedicada.
- Etiquetado de datasets para entrenamiento: uso como preetiquetador rapido de corpus en ingles antes de revision humana, aprovechando el acuerdo del 99,6-100 % con el modelo fp32.
- Evaluacion comparativa de cuantizaciones: banco de pruebas para medir el impacto de F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M en una tarea concreta, con metricas de acuerdo y coseno ya publicadas.
- Despliegue en entornos con restricciones de memoria: dispositivos embebidos o contenedores pequenos donde un archivo Q4_K_M de 28,8 MiB es viable frente a los 133,9 MiB del F32.

## Benchmarks y rendimiento

La model card publica la exactitud frente al modelo fp32 sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Archivo | Exactitud | Acuerdo con fp32 | Coseno con fp32 | Tamano |
|---|---:|---:|---:|---:|
| PyTorch fp32 | 92,60 | - | - | - |
| F32 | 92,60 | 100,00 | 1,0000 | 133,9 MiB |
| F16 | 92,60 | 100,00 | 1,0000 | 69,0 MiB |
| Q8_0 | 92,60 | 100,00 | 0,9999 | 38,6 MiB |
| Q6_K | 92,60 | 100,00 | 0,9999 | 38,6 MiB |
| Q5_K_M | 92,80 | 99,80 | 0,9955 | 30,5 MiB |
| Q4_K_M | 92,60 | 99,60 | 0,9951 | 28,8 MiB |

No se han publicado en la informacion disponible resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 200 MiB en todas las variantes; el archivo mas grande (F32) ocupa 133,9 MiB y el mas pequeno (Q4_K_M) 28,8 MiB, a lo que hay que sumar el overhead del runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090 o incluso en iGPU con memoria compartida. En GPU de datacenter (A100, H100) el cuello de botella sera el lanzamiento de kernels, no la memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, y tambien en CPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama, TGI ni `llama-server`/`llama-embedding`; la unica via documentada es `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos y los carga en el modelo PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-tiny-sst2-gguf | 34,19 M | No disponible | Clasificacion de sentimiento (SST-2) | MIT | GGUF, 6 cuantizaciones |
| RikkaBotan/NexteraBERTv2-tiny-sst2 (base) | 34,19 M | No disponible | Clasificacion de sentimiento (SST-2) | MIT | Pesos PyTorch/safetensors en el Hub |
| Otros modelos SST-2 de la misma categoria | No disponible | No disponible | Clasificacion de sentimiento | No disponible | No disponible |

La informacion proporcionada no incluye datos de rendimiento de alternativas, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- La longitud maxima de contexto no esta documentada, lo que impide garantizar el comportamiento con secuencias largas.
- Al ser un modelo de 34 M de parametros fine-tuneado sobre SST-2, su uso fuera de la clasificacion de sentimiento binaria en ingles no esta respaldado por datos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas en dominios distintos al de entrenamiento; no se han publicado analisis de sesgos.
- Los archivos GGUF no cargan en llama.cpp, `llama-server` ni `llama-embedding`; cualquier intento de usarlos con esas herramientas fallara. Es obligatorio emplear el loader de NexteraBERTv2.cpp.
- La licencia MIT permite uso comercial, pero el modelo base y el codigo de carga deben verificarse por separado antes de llevarlo a produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad ni soporte documentado mas alla de la model card.
- Las metricas publicadas corresponden a 500 ejemplos de validacion; no hay evaluacion en conjuntos de test independientes ni intervalos de confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-sst2-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-sst2
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
