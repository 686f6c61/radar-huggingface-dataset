# twaggs88/Nemotron-3.5-Embed-8B-pulsar-k4

## Resumen

Nemotron-3.5-Embed-8B-pulsar-k4 es un contenedor de inferencia listo para servir del modelo de embeddings NVIDIA Nemotron-3.5-Embed-8B, cuantizado a EXL3 de 4,0 bits por peso (bpw) y empaquetado para el motor pulsar. Lo publica el usuario twaggs88 (autor del motor pulsar) y su proposito es ofrecer un embedder de recuperacion de 8B en GPUs de gama profesional antigua, concretamente arquitecturas Turing (sm_75) como la Quadro RTX 5000, donde las pilas habituales de cuantizacion no estan soportadas.

El modelo base es un transformer de tipo Mistral 3 (tag `mistral3`) derivado de Ministral-3-8B-Instruct-2512, adaptado por NVIDIA como embedder de texto. El contenedor incluye solo el tronco de texto: se han eliminado la torre de vision y el proyector multimodal, por lo que los 7,95B de parametros declarados corresponden al encoder de texto. La longitud de contexto es de 16.384 tokens por entrada y los vectores resultantes son de 4096 dimensiones con normalizacion L2.

Su relevancia practica es doble: por un lado demuestra que un embedder de 8B puede ejecutarse en 5,7 GB de VRAM, lo que permite desplegar simultaneamente embedder, reranker y parser en una sola tarjeta de 16 GB; por otro, la calidad medida frente al modelo BF16 original (coseno minimo 0,9926 y misma precision top-1 en el conjunto de prueba) sugiere que la perdida por cuantizacion a 4 bits es marginal para retrieval denso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 3), adaptado a embeddings; solo tronco de texto |
| Parametros totales | 7,95B en el contenedor (8,38B en el modelo NVIDIA original, que incluye partes de vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens por entrada |
| Tipos de cuantizacion | EXL3 4,0 bpw en lineales del decoder; embeddings de tokens y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (modelo base Ministral-3-8B-Instruct-2512: Apache-2.0) |
| Formato de pesos | safetensors (contenedor pulsar, pesos EXL3 empaquetados) |
| Dimension del embedding | 4096 floats, longitud unitaria (normalizacion L2) |
| Pooling | media sobre los tokens de entrada, seguida de normalizacion L2 |
| Tamano en disco | 4,5 GB (repo: 4,8 GB) |
| VRAM en inferencia | aproximadamente 5,7 GB |
| Herramienta de cuantizacion | exllamav3 1.6.4 (250 x 2048 filas de calibracion, codebook `mul1`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Mistral 3, derivado de Ministral-3-8B-Instruct-2512 y reconvertido por NVIDIA en un modelo de embeddings de texto. El contenedor de twaggs88 conserva unicamente el tronco de texto: los lineales de atencion (q/k/v/o) y de la MLP (gate/up/down) estan cuantizados a EXL3 4,0 bpw, mientras que el embedding de tokens y las normas se mantienen en BF16 tal como los distribuye NVIDIA. La torre de vision y el proyector multimodal se han eliminado explicitamente.

La cuantizacion se realizo con exllamav3 1.6.4 usando 250 filas de calibracion de 2048 tokens y el codebook `mul1`, y los pesos resultantes se reempaquetaron byte a byte en el contenedor de pulsar. El autor indica que el recuento automatico de parametros de Hugging Face es inferior al real porque cuenta los bytes empaquetados de EXL3 como parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original; la model card del contenedor no los detalla.

## Capacidades

- Generacion de embeddings de texto para recuperacion densa (retrieval), con vectores de 4096 dimensiones normalizados a longitud unitaria.
- Soporte de roles mediante `input_type`: `query` para preguntas y `passage` para documentos; el servidor escribe automaticamente el prefijo de rol, por lo que el texto no debe prefijarse manualmente.
- Entradas de hasta 16.384 tokens, con opcion `"truncate": "END"` para conservar los primeros 16.384 tokens en lugar de rechazar la peticion.
- API compatible con la forma de OpenAI en `POST /v1/embeddings`, ampliada con el campo `input_type` de NVIDIA NIM.
- Salida en formato de coma flotante o en base64 (f32 little-endian) mediante `"encoding_format": "base64"`.
- Capacidad multimodal: no incluida (torre de vision y proyector eliminados; el modelo es solo texto).
- Tool calling, agentes, modo thinking, audio y generacion de texto: no disponibles (es un modelo de embeddings, no generativo).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Recuperacion aumentada en GPUs Turing: el contenedor permite montar un pipeline RAG completo en una Quadro RTX 5000 (sm_75) con 5,7 GB de VRAM, una arquitectura que muchas pilas de cuantizacion modernas ya no soportan. El autor lo ejecuta junto a un reranker y un parser en un solo proceso pulsar que ocupa 12,6 GB de 16 GB.
- Busqueda semantica sobre documentacion corporativa: con 16.384 tokens de contexto por fragmento se pueden indexar secciones largas sin trocear en exceso; el autor reporta hit@1 de 0,909 y MRR de 0,955 sobre 22 preguntas y 744 fragmentos de sus propios documentos.
- Servicio de embeddings como microservicio: la API `POST /v1/embeddings` con forma OpenAI permite sustituir proveedores externos por un endpoint local en `localhost:8400` sin reescribir los clientes existentes.
- Deduplicacion y agrupamiento de documentos largos: la ventana de 16.384 tokens y el pooling por media permiten generar un unico vector representativo de documentos extensos para clustering o near-duplicate detection.
- Reranking ligero de segunda etapa: aunque existe un contenedor especifico de reranking, los embeddings normalizados permiten calcular similitud coseno para filtrar candidatos antes de un reranker mas costoso.
- Filtrado de contenido y moderacion por similitud: comparar embeddings de consultas contra un conjunto de referencia de casos problematicos, aprovechando que el modelo mantiene la precision top-1 del original BF16 tras la cuantizacion.
- Indexacion por lotes en entornos con restricciones energeticas: el autor mide aproximadamente 1.100 tokens/s en una RTX 5000 limitada a 125 W, un regimen adecuado para trabajos de indexacion nocturnos en hardware de bajo consumo.

## Benchmarks y rendimiento

Calidad medida por el autor sobre 31 entradas fijas (consultas y pasajes de 5 a 5.100 tokens):

| Comparacion | Coseno minimo | Top-1 retrieval |
|---|---|---|
| Mismos pesos EXL3 en f32 sobre CPU | 0,99996 | 6 / 6 |
| Modelo BF16 original en f32 | 0,9926 | 6 / 6 |

Recuperacion densa sobre documentos propios del autor (22 preguntas, 744 fragmentos):

| Embedder | hit@1 | hit@3 | MRR |
|---|---|---|---|
| Nemotron Embed-8B original fp16 | 0,864 | 1,000 | 0,932 |
| Nemotron Embed-8B EXL3 4,0 bpw (este contenedor) | 0,909 | 1,000 | 0,955 |

Rendimiento: aproximadamente 1.100 tokens/s en modo por lotes sobre una RTX 5000 limitada a 125 W. El autor advierte que el conjunto de 22 preguntas es pequeno y que las dos filas de Nemotron difieren en una sola pregunta, por lo que la ventaja del modelo cuantizado no debe interpretarse como significativa.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,7 GB para inferencia; el repo ocupa 4,8 GB en disco.
- GPU probada: Quadro RTX 5000 (Turing, sm_75). El autor indica que solo lo ha servido en Turing.
- GPU recomendadas: cualquier tarjeta con al menos 6-8 GB de VRAM y soporte sm_75 o superior; el motor se compila por arquitectura con `CUDA_ARCH`.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 3070), aunque no se han publicado pruebas en estas.
- Despliegue: exclusivamente mediante pulsar (`make pulsar-server CUDA_ARCH=sm_75` y `pulsar-server -m /ruta/al/repo --host 0.0.0.0 --port 8400`), con commits del `dev` a partir de `5139ba62`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 1.100 tokens/s en modo por lotes en una RTX 5000 a 125 W; no se publican cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Embed-8B-pulsar-k4 (este) | 7,95B (texto) | 16.384 | EXL3 4,0 bpw | OpenMDW-1.1 | Hugging Face, motor pulsar |
| nvidia/Nemotron-3.5-Embed-8B-BF16 | 8,38B (incluye vision) | no disponible | BF16 | OpenMDW-1.1 | Hugging Face |
| Ministral-3-8B-Instruct-2512 (base) | 8B | no disponible | BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; las unicas cifras publicadas son las internas del autor frente al BF16 original, recogidas en la seccion anterior.

## Limitaciones y advertencias

- Modelo solo de texto: la torre de vision y el proyector multimodal se han eliminado, por lo que no admite entradas de imagen.
- Dependencia estricta del motor pulsar: no hay pesos en formatos estandar como GGUF o safetensors convencionales utilizables por otras pilas; migrar a vLLM o llama.cpp requeriria reconvertir los pesos.
- Probado unicamente en Turing (sm_75): el autor no garantiza el funcionamiento en Ampere, Ada o Hopper, aunque el codigo se compila por arquitectura.
- Conjunto de evaluacion muy reducido (22 preguntas, 31 entradas): las cifras de calidad tienen alta varianza y no deben tomarse como estimaciones robustas.
- Perdida por cuantizacion: el coseno minimo frente al BF16 original es 0,9926, aceptable para retrieval pero no identico; aplicaciones que requieran maxima fidelidad vectorial deberian usar el modelo original.
- Riesgo de alucinacion: no aplica en el sentido generativo (no produce texto), pero los embeddings pueden recuperar pasajes irrelevantes si el corpus esta mal fragmentado o si se usa el `input_type` incorrecto.
- Uso comercial: la licencia OpenMDW-1.1 debe revisarse en el enlace oficial; el modelo base Ministral-3-8B-Instruct-2512 es Apache-2.0, pero el modelo NVIDIA que se cuantiza impone sus propios terminos.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue en la model card del contenedor.
- Advertencia de integridad: el autor incluye `SHA256SUMS` para todos los ficheros; conviene verificarlo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twaggs88/Nemotron-3.5-Embed-8B-pulsar-k4
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Modelo base del base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Motor pulsar: https://github.com/tylerwagler/pulsar
- Contenedor de reranking relacionado: https://huggingface.co/ElytronSystems/Nemotron-3.5-Rerank-pulsar-k4
- Contenedor de parsing relacionado: https://huggingface.co/ElytronSystems/Nemotron-3.5-Parse-pulsar-f16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
