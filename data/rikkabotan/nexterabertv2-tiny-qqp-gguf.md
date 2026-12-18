# RikkaBotan/NexteraBERTv2-tiny-qqp-gguf

## Resumen

NexteraBERTv2-tiny-qqp-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-tiny-qqp, desarrollado por el investigador independiente japones RikkaBotan. Se trata de un encoder basado en la arquitectura NexteraBERTv2, afinado para la tarea QQP (Quora Question Pairs, deteccion de preguntas duplicadas), con 34.191.124 parametros y un pipeline de text-classification en ingles.

El modelo resuelve el problema de clasificacion binaria de pares de frases (determinar si dos preguntas son semanticamente equivalentes) en un formato extremadamente compacto: el archivo Q4_K_M ocupa 28,8 MiB y mantiene una precision del 91,20 % frente al 90,80 % del modelo fp32 original. Su relevancia radica en que permite ejecutar un clasificador de texto con precision practicamente identica al modelo completo en entornos con recursos muy limitados, aunque requiere un runtime especifico (NexteraBERTv2.cpp) porque llama.cpp no reconoce esta arquitectura.

La cuantizacion conserva los tensores pequenos (normas, sesgos, kernels de convolucion) en fp32 y solo cuantiza las matrices bidimensionales de las capas lineales y la matriz de embeddings, lo que explica la escasa degradacion observada incluso en 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2) |
| Parametros totales | 34.191.124 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, una arquitectura derivada de BERT orientada a clasificacion de secuencias. El modelo base RikkaBotan/NexteraBERTv2-tiny-qqp fue afinado para QQP, una tarea de clasificacion binaria de pares de frases. Los archivos GGUF se generaron con la herramienta NexteraBERTv2.cpp y son autocontenidos: incluyen pesos, hiperparametros, tokenizador y la cabeza de clasificacion en un unico archivo.

La cuantizacion aplica formatos ggml (los mismos tipos que usa llama.cpp) solo a las matrices bidimensionales de las capas lineales y a la matriz de embeddings; las normas, kernels de convolucion, sesgos y demas tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; en caso contrario se aplica el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de secuencias en ingles: salida de logits para clasificacion binaria de pares de frases (tarea QQP).
- Deteccion de preguntas duplicadas o semanticamente equivalentes.
- Inferencia sobre pares de frases o frases individuales (el tokenizador admite un segundo argumento opcional).
- Ejecucion en CPU o GPU mediante el runtime NexteraBERTv2.cpp, que deserializa los pesos GGUF a un modelo PyTorch.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: es un encoder de clasificacion puro.
- Capacidades multilingues: no disponibles; solo ingles.

## Casos de uso

- Deduplicacion de preguntas en foros o plataformas de Q&A: el modelo clasifica pares de preguntas como equivalentes o no, permitiendo fusionar hilos duplicados en tiempo real con un archivo de 28,8 MiB.
- Moderacion de contenido en comunidades: clasificacion binaria de pares de mensajes para detectar duplicados o spam repetido, desplegable en entornos con poca memoria.
- Enrutamiento de tickets de soporte: dado un par (consulta entrante, consulta de la base de conocimiento), el modelo puntua la equivalencia semantica para asignar el ticket al articulo correcto.
- Clasificacion en dispositivos edge: al ocupar menos de 30 MiB en Q4_K_M, cabe en microcontroladores con Python o en contenedores minimos sin GPU.
- Filtrado previo en pipelines de busqueda: como etapa de re-ranking barata que descarta pares no equivalentes antes de un modelo mas costoso.
- Investigacion y evaluacion de cuantizacion: el modelo sirve como banco de pruebas para medir la degradacion de precision de formatos ggml en encoders, con datos publicados de accuracy y cosine frente a fp32.
- Prototipado de clasificadores QQP en entornos sin acceso a GPU: la carga mediante `nexterabert_v2_gguf.load_model` permite ejecutar el modelo en PyTorch sobre CPU con pesos cuantizados.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Archivo | Precision | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 90,80 | - | - |
| F32 | 90,80 | 100,00 | 1,0000 |
| F16 | 90,80 | 100,00 | 1,0000 |
| Q8_0 | 90,80 | 100,00 | 1,0000 |
| Q6_K | 90,80 | 100,00 | 1,0000 |
| Q5_K_M | 90,80 | 100,00 | 0,9982 |
| Q4_K_M | 91,20 | 99,60 | 0,9957 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 150 MiB en F32 (133,9 MiB de pesos) y aproximadamente 30 MiB en Q4_K_M (28,8 MiB), mas el overhead del runtime PyTorch.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe en tarjetas integradas y en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en consumer GPU y en CPU sin problemas; el cuello de botella es el runtime, no la memoria.
- Opciones de despliegue: exclusivamente mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que deserializa los pesos a PyTorch. No carga en `llama-server`, `llama-embedding`, vLLM, TGI, Ollama ni llama.cpp, porque llama.cpp no reconoce la arquitectura NexteraBERTv2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| NexteraBERTv2-tiny-qqp-gguf | 34,2 M | no disponible | Clasificacion QQP (en) | MIT | GGUF |
| RikkaBotan/NexteraBERTv2-tiny-qqp (base) | 34,2 M | no disponible | Clasificacion QQP (en) | MIT | PyTorch/safetensors (no confirmado) |
| BERT-tiny (referencia de la familia) | ~4,4 M | 512 tokens (tipico) | Clasificacion general (en) | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Es un modelo de clasificacion, no generativo: no puede usarse para generacion de texto, razonamiento ni agentes.
- No carga en llama.cpp ni en los servidores estandar basados en GGUF; requiere el runtime propietario NexteraBERTv2.cpp, lo que limita su portabilidad.
- La precision reportada (90,80-91,20 %) procede de 500 ejemplos de validacion; no hay evaluacion en conjuntos de test independientes ni comparacion con modelos de referencia.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en pares ambiguos o fuera de dominio.
- Licencia MIT: permite uso comercial con atribucion, pero el runtime asociado (NexteraBERTv2.cpp) debe verificarse por separado.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso en produccion.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni longitud de contexto soportada.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-qqp-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-qqp
- Runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Twitter del autor: https://twitter.com/peony__snow
