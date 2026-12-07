# tardellirs/DoZero-Embed-PT-1.5M-GGUF

## Resumen

DoZero-Embed-PT-1.5M-GGUF es la version en formato GGUF del modelo de embeddings DoZero-Embed-PT-1.5M, desarrollado por el usuario tardellirs. Se trata de un modelo de embeddings de texto en portugues entrenado desde cero, con una arquitectura propia denominada `dozero`, pensado para tareas de similitud semantica y recuperacion de informacion. Esta variante GGUF esta orientada especificamente a llama.cpp y expone la vista de vector unico mediante mean pooling.

El modelo es extremadamente pequeno: 3.033.984 parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de modelos de embeddings ultraligeros. Su interes reside en que permite ejecutar busqueda semantica en portugues en entornos con recursos minimos (CPU, dispositivos embebidos) y en que ofrece una velocidad de inferencia notable: aproximadamente 400 pasajes por segundo en 4 vCPU de un AMD EPYC 7B12.

Es relevante ahora porque demuestra que es viable entrenar modelos de embeddings desde cero para idiomas distintos del ingles con un coste computacional minimo, y porque publica artefactos GGUF con paridad casi exacta respecto a la implementacion en PyTorch. La contrapartida es que la arquitectura `dozero` aun no esta integrada en llama.cpp upstream, por lo que requiere un parche para poder cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `dozero` (arquitectura propia, no integrada en llama.cpp upstream) |
| Parametros totales | 3.033.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 8192`) |
| Tipos de cuantizacion | F16 y Q8_0 |
| Idiomas soportados | Portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16 y Q8_0); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base DoZero-Embed-PT-1.5M se entrena desde cero con una arquitectura propia llamada `dozero`, disenada especificamente para generacion de embeddings. Esta variante GGUF corresponde a la vista de vector unico, que agrega las representaciones mediante mean pooling. No se dispone de informacion detallada sobre la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el propio pipeline de conversion a GGUF: el autor mantiene un parche para llama.cpp que anade soporte para la arquitectura `dozero` y reproduce el tokenizer de Hugging Face con alta fidelidad (1.209 de 1.212 textos reales identicos, con diferencias debidas unicamente a la normalizacion de comillas tipograficas). Ademas, el modelo base ofrece una vista multi-vector (MaxSim) para busqueda de mayor calidad, aunque esa vista no esta incluida en estos ficheros GGUF.

## Capacidades

- Generacion de embeddings de texto en portugues para similitud semantica (`sentence-similarity`).
- Extraccion de caracteristicas (`feature-extraction`) con pooling de media y normalizacion configurable.
- Servido de un endpoint compatible con OpenAI `/v1/embeddings` mediante `llama-server`.
- Inferencia por lotes de alta velocidad en CPU (~400 pasajes/s en 4 vCPU con contextos monohilo y batch 1).
- No dispone de generacion de texto, razonamiento, codigo ni vision: es exclusivamente un modelo de embeddings.
- No soporta tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al portugues.

## Casos de uso

- Busqueda semantica en portugues sobre corpus pequenos o medianos: el modelo genera embeddings normalizados que pueden indexarse en una base vectorial para recuperacion por similitud, con un coste de almacenamiento minimo (3,6 MB en Q8_0).
- Deduplicacion de documentos y deteccion de near-duplicates en portugues: la similitud coseno entre embeddings permite agrupar textos casi identicos en pipelines de limpieza de datos.
- Clasificacion de textos por similitud con prototipos: se calculan embeddings de frases de referencia por categoria y se asigna la clase mas cercana, sin necesidad de entrenar un clasificador adicional.
- Enrutamiento de consultas en asistentes conversacionales: dado un mensaje del usuario, el modelo lo compara contra un conjunto de intents predefinidos para decidir la accion, con latencia muy baja al ejecutarse en CPU.
- Sistemas de recomendacion de contenido textual: embeddings de articulos o productos en portugues para calcular afinidad entre elementos y usuarios a partir de sus historiales.
- Despliegue en entornos con recursos restringidos: al ocupar pocos megabytes y funcionar en CPU, es adecuado para dispositivos embebidos, funciones serverless o contenedores con limites estrictos de memoria.
- Filtrado previo en pipelines RAG: como primera etapa de recuperacion rapida antes de un reranker mas costoso, aprovechando su throughput de cientos de pasajes por segundo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MTEB-BR (vista de vector unico) | 46,0 |
| Similitud coseno GGUF F16 vs PyTorch (mean) | 0,999998 |
| Similitud coseno GGUF Q8_0 vs PyTorch (mean) | 0,99981 |
| Throughput en 4 vCPU AMD EPYC 7B12 | ~400 pasajes/s (~130 tokens cada uno) |
| Throughput PyTorch v1.1 (batches de 32) | 345 pasajes/s |

No se han publicado resultados comparativos con otros modelos de embeddings en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo esta pensado para CPU. El fichero F16 ocupa 6,5 MB y el Q8_0, 3,6 MB.
- GPU recomendadas: no aplica; cualquier GPU con soporte de llama.cpp puede ejecutarlo, pero no aporta ventaja significativa frente a CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU.
- Opciones de despliegue: llama.cpp con el parche de la arquitectura `dozero` (comandos `llama-embedding` y `llama-server`). No funciona en builds estandar de llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: ~400 pasajes/s en 4 vCPU AMD EPYC 7B12 con 4 contextos monohilo y batch 1.
- Nota: la cuantizacion reduce el tamano del fichero pero no acelera la inferencia en estos modelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| DoZero-Embed-PT-1.5M-GGUF | 3,03 M | no disponible | pt | Apache-2.0 | GGUF |
| Modelos de embeddings multilingues tipo sentence-transformers | no disponible | no disponible | multi | variable | safetensors, GGUF |
| Modelos de embeddings en portugues de mayor tamano | no disponible | no disponible | pt | variable | safetensors |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Requiere un parche de llama.cpp: la arquitectura `dozero` no esta en upstream, por lo que las builds estandar, Ollama y LM Studio no pueden cargar estos ficheros.
- Solo portugues: no esta entrenado para otros idiomas, y su uso en castellano u otras lenguas producira embeddings de baja calidad.
- Calidad moderada: la puntuacion MTEB-BR de 46,0 como vector unico es baja en terminos absolutos; para busqueda de maxima calidad el autor recomienda la vista multi-vector (MaxSim), que no esta incluida en estos GGUF.
- Paridad de tokenizer no exacta: 3 de 1.212 textos difieren por normalizacion de comillas tipograficas; es necesario sustituirlas previamente para una paridad exacta.
- La cuantizacion no acelera la inferencia, solo reduce el tamano del fichero.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero la similitud semantica puede producir falsos positivos en corpus con vocabulario muy especializado.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del parche de llama.cpp utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tardellirs/DoZero-Embed-PT-1.5M-GGUF
- Modelo base: https://huggingface.co/tardellirs/DoZero-Embed-PT-1.5M
- Repositorio con el parche GGUF: https://github.com/tardellirs/dozero-embed/tree/main/gguf
- Repositorio del paquete `dozero`: https://github.com/tardellirs/dozero-embed
- llama.cpp: https://github.com/ggml-org/llama.cpp
