# tardellirs/DoZero-Embed-PT-7.5M-GGUF

## Resumen

DoZero-Embed-PT-7.5M-GGUF es la version en formato GGUF de DoZero-Embed-PT-7.5M, un modelo de embeddings en portugues entrenado desde cero por el autor tardellirs. El modelo resuelve la tarea de representar textos en vectores densos para similitud semantica (pipeline sentence-similarity), con un enfoque en eficiencia: es un encoder extremadamente pequeno, con 10.600.192 parametros totales, pensado para entornos con recursos limitados y para despliegue con llama.cpp.

La relevancia de esta publicacion es doble. Por un lado, ofrece una via de inferencia en C++ puro mediante llama.cpp, sin dependencia de PyTorch, con licencia Apache-2.0 y un tamano de repositorio de 0.1 GB. Por otro, documenta una arquitectura propia (`dozero`) que aun no esta integrada en el llama.cpp upstream, lo que obliga a compilar un parche especifico y descarta el uso directo en Ollama o LM Studio.

El modelo esta especializado exclusivamente en portugues (idioma `pt`) y expone la vista de vector unico mediante mean pooling. Para busqueda de maxima calidad, el autor recomienda la vista multi-vector (MaxSim), que no esta incluida en estos ficheros GGUF. El modelo base es tardellirs/DoZero-Embed-PT-7.5M y cuenta con un paper asociado, arXiv:2612.13444.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | dozero (encoder propio, no integrado en llama.cpp upstream) |
| Parametros totales | 10.600.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; los ejemplos de uso invocan `-c 8192` |
| Tipos de cuantizacion | F16 y Q8_0 |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16: 21.6 MB; Q8_0: 11.7 MB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la composicion interna de la arquitectura `dozero` mas alla de que se trata de un encoder propio del autor, entrenado desde cero sobre corpus en portugues y que requiere un parche especifico para llama.cpp. El modelo produce embeddings de vector unico mediante mean pooling, y existe una vista multi-vector basada en MaxSim que no se distribuye en estos ficheros GGUF.

No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones de decodificacion o atencion. El unico dato tecnico de entrenamiento verificable es la existencia de un paper (arXiv:2612.13444) que documenta el modelo original.

## Capacidades

- Generacion de embeddings de frases y pasajes en portugues para similitud semantica.
- Extraccion de caracteristicas (feature-extraction) y tarea sentence-similarity.
- Pooling por media (mean pooling) para producir un unico vector por texto.
- Tokenizador con mapa de normalizacion propio (reglas de comillas y espacios Unicode), que replica el tokenizador de Hugging Face en 1.018 de 1.020 textos de prueba, incluidos los 1.000 pasajes del corpus.
- Servicio de endpoint compatible con OpenAI `/v1/embeddings` mediante `llama-server`.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision ni audio: es un encoder de embeddings, no un modelo generativo.

## Casos de uso

- Busqueda semantica en portugues: indexar un corpus de documentos y recuperar pasajes por similitud coseno usando `llama-embedding` con pooling mean y normalizacion de embeddings, aprovechando el bajo coste computacional del modelo.
- Deduplicacion de textos: comparar embeddings de registros para detectar duplicados o near-duplicates en bases de datos en portugues, con un modelo que cabe holgadamente en memoria.
- Clasificacion de textos por similitud: asignar etiquetas comparando el embedding de un documento con embeddings de prototipos por categoria.
- Servicio de embeddings autoalojado: desplegar `llama-server` con `--embeddings` y exponer un endpoint compatible con OpenAI para integrarlo en aplicaciones existentes sin cambiar el cliente.
- Filtrado previo en pipelines RAG: usar el modelo como primera etapa de recuperacion en portugues antes de un reranker mas costoso, dado su throughput de aproximadamente 76 pasajes por segundo en 4 vCPU.
- Entornos con recursos muy limitados: ejecutar inferencia en CPU sin GPU, con ficheros de 11.7 MB (Q8_0) o 21.6 MB (F16), adecuado para dispositivos embebidos o contenedores pequenos.
- Evaluacion de similitud en investigacion: reproducir resultados de MTEB-BR con la vista de vector unico (48.7) como linea base ligera.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| MTEB-BR (vista de vector unico) | 48.7 |
| Similitud coseno con PyTorch (F16, media) | 0.999996 |
| Similitud coseno con PyTorch (Q8_0, media) | 0.99986 |
| Throughput en 4 vCPU AMD EPYC 7B12 (4 contextos monohilo, batch 1) | ~76 pasajes/s (~130 tokens cada uno) |
| Throughput PyTorch v1.1 (batches de 32) | 63 pasajes/s |
| Throughput sentence-transformers (benchmark uniforme de la model card) | 80 pasajes/s |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 21.6 MB en F16 y 11.7 MB en Q8_0, por lo que la inferencia puede ejecutarse integramente en CPU sin GPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de llama.cpp puede alojar el modelo, pero el cuello de botella no sera la memoria.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el rendimiento medido se obtuvo en CPU (4 vCPU AMD EPYC 7B12).
- Opciones de despliegue: exclusivamente llama.cpp con el parche de `github.com/tardellirs/dozero-embed/tree/main/gguf`, mediante los binarios `llama-embedding` y `llama-server`. Ollama y LM Studio no pueden cargar estos ficheros con builds estandar.
- Latencia y throughput: aproximadamente 76 pasajes por segundo con 4 contextos monohilo y batch 1 en la configuracion de CPU indicada. La cuantizacion reduce el tamano de los ficheros pero no acelera la inferencia.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de embeddings en portugues (parametros, contexto, rendimiento o licencia) para construir una comparativa rigurosa. Los unicos puntos de referencia internos son el modelo base tardellirs/DoZero-Embed-PT-7.5M y su vista multi-vector (MaxSim), que no se incluye en estos GGUF.

## Limitaciones y advertencias

- Requiere un llama.cpp parcheado: las builds estandar, Ollama y LM Studio no pueden cargar la arquitectura `dozero`.
- Solo soporta portugues; no esta entrenado ni evaluado para otros idiomas.
- Es un modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- La vista incluida es de vector unico (mean pooling); la vista multi-vector (MaxSim), recomendada por el autor para busqueda de maxima calidad, no esta en estos ficheros.
- El tokenizador replica el de Hugging Face en 1.018 de 1.020 textos de prueba; las dos excepciones son la `İ` turca con punto y una secuencia de 300 caracteres de una misma letra, lo que puede producir divergencias en casos limite.
- La cuantizacion Q8_0 introduce una pequena perdida de fidelidad respecto a PyTorch (coseno 0.99986 frente a 0.999996 en F16).
- No se han publicado datos sobre sesgos, riesgo de alucinacion (no aplica a un encoder) ni limitaciones de contexto mas alla de los ejemplos de uso con `-c 8192`.
- Licencia Apache-2.0, que permite uso comercial sin restricciones adicionales conocidas, igual que el modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tardellirs/DoZero-Embed-PT-7.5M-GGUF
- Modelo base: https://huggingface.co/tardellirs/DoZero-Embed-PT-7.5M
- Paper: https://arxiv.org/abs/2612.13444
- Repositorio con el parche GGUF: https://github.com/tardellirs/dozero-embed/tree/main/gguf
- Repositorio del paquete dozero: https://github.com/tardellirs/dozero-embed
- llama.cpp: https://github.com/ggml-org/llama.cpp
