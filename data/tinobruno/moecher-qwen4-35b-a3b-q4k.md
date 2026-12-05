# TinoBruno/moecher-qwen4-35b-a3b-q4k

## Resumen

Moecher Qwen4 35B-A3B Q4K es una cuantización nativa de precisión mixta (Q4_K, 4.5 bits por peso) del modelo Qwen4-35B-A3B de Alibaba, empaquetada por TinoBruno para el runtime bare-metal C++/CUDA MinnieTheMoEcher. No se trata de un fine-tune ni de una variante de pesos, sino de un formato de despliegue propietario que reorganiza los pesos del modelo base en ficheros binarios especializados (trunk denso, expertos enrutados, tabla PLE, torre de visión) para maximizar el rendimiento en GPUs de consumo.

El modelo subyacente es un transformer disperso de tipo MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, equipado con atención DeltaNet, atención lineal QSA, RoPE multidimensional (mrope), embeddings por capa (PLE) y decodificación especulativa multi-token (NextN/MTP). Soporta entrada imagen-texto, tool calling y flujos agénticos, con vocabulario BPE de 248.320 tokens y etiquetas especiales de razonamiento y llamada a herramientas.

La relevancia de este paquete reside en su perfil de despliegue: consigue 58,84 tok/s de decodificación y 745,95 tok/s de prefill en una RTX 5060 Ti de 16 GB con 32 GB de DDR5, mediante un esquema de tres niveles (VRAM L1 estática, LRU dinámico, RAM fijada y CPU AVX2 sin bloqueos). En GPUs de 24 GB o más carga el 100 % de los 10.496 expertos en VRAM. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con DeltaNet, atención QSA, mrope, PLE y NextN/MTP |
| Parametros totales | 35.000 millones (aproximado, por el nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, por el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (4,5 bpw) en expertos; Q8_0/BF16/F32 en trunk; IQ4_NL en tabla PLE; BF16 en visión |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario nativo MinnieTheMoEcher (resident.bin, experts.bin, ple_ngram.bin, vision.bin) + manifest JSON; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 41 capas con 256 expertos enrutados por capa (10.496 en total), de los que se activan 8 por token (3.000 millones de parámetros activos sobre 35.000 millones totales). Incorpora atención DeltaNet y atención lineal QSA para reducir el coste de contexto largo, RoPE multidimensional (mrope) para posiciones, embeddings por capa (PLE) con una tabla de n-gramas de 16 cabezas y decodificación especulativa NextN/MTP con aceptación medida del 92,0 % en `mtp_k=1`. La torre de visión consta de 27 bloques BF16 con un merger espacial.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base en la información proporcionada. La cuantización Q4_K fue calibrada por el autor del paquete para preservar la fidelidad de los expertos, con una similitud coseno de logits de 0,994 o superior frente a BF16 según la model card.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y otros idiomas.
- Razonamiento con etiquetas think (modo de pensamiento explícito).
- Entrada imagen-texto: la torre de visión de 27 bloques se carga de forma perezosa al recibir una imagen.
- Tool calling y function calling mediante la etiqueta especial `<|tool_call|>`.
- Flujos agénticos y razonamiento multi-paso (tag `agentic`).
- Decodificación especulativa NextN/MTP integrada en el runtime.
- Enrutamiento MoE con perfil empírico de activación de expertos (`expert_freq.bin`) para optimizar la residencia en VRAM.

## Casos de uso

- Asistente conversacional con imágenes: el modelo acepta entradas image-text-to-text, por lo que puede responder preguntas sobre capturas, diagramas o documentos escaneados cargando la torre de visión bajo demanda.
- Agente con tool calling en producción: la etiqueta `<|tool_call|>` y el soporte agéntico permiten encadenar llamadas a APIs externas en pipelines automatizados.
- Despliegue en estación de trabajo con GPU de consumo: con 16 GB de VRAM y 32 GB de RAM se obtienen 58,84 tok/s de decodificación, suficiente para asistentes interactivos locales.
- Servicio de inferencia en GPU de 24 GB o más: al cargar el 100 % de los expertos en VRAM, el modelo es adecuado para atender varias sesiones concurrentes con baja latencia.
- Procesamiento de documentos largos en chino e inglés: el soporte bilingüe y multilingüe cubre casos de extracción y resumen en ambos idiomas.
- Razonamiento con modo de pensamiento: útil para tareas de análisis que requieren trazas intermedias antes de la respuesta final.
- Prototipado de investigación sobre MoE: el manifest nativo y el perfil de frecuencia de expertos permiten estudiar el enrutamiento y la localidad de expertos.

## Benchmarks y rendimiento

Rendimiento medido por el autor en RTX 5060 Ti 16 GB con Windows 11 y 32 GB DDR5:

| Motor / paquete | Decode (tok/s) | Prefill (tok/s, prompt ~1,6K) | Aceptación NextN MTP | Residencia de expertos |
|---|---:|---:|---:|---|
| MinnieTheMoEcher `16g_fast` | 80,12 | 1.085,49 | 90,3 % (`mtp_k=1`) | 100 % en VRAM L1 |
| MinnieTheMoEcher `16g_q4k` (este repo) | 58,84 | 745,95 | 92,0 % (`mtp_k=1`) | 54,4 % L1 VRAM + RAM fijada + AVX2 |
| PolyStrata `strata-poly` v0.1.33 | ~50,0 | ~976,7 | Sí | Pack `.strata` por niveles |
| llama.cpp `b8672+` con `-ot` | ~20–32 | ~220–450 | No | Offload MoE parcial |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 16 GB con esquema de tres niveles (54,4 % de expertos en VRAM L1) o 24 GB o más para cargar el 100 % de los expertos.
- RAM del sistema: 32 GB DDR5 recomendados para el esquema de 16 GB; la tabla PLE de 10,73 GiB se sirve por MMap desde SSD o caché de standby del sistema operativo.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida), RTX 3090, RTX 4090 y RTX 5090 para el modo all-VRAM.
- Almacenamiento: el repo ocupa 15,9 GB; se recomienda SSD para el MMap de la tabla PLE.
- Despliegue: exclusivamente mediante el runtime MinnieTheMoEcher (`./moecher -m models/qwen4_35b_a3b_q4k/moecher_manifest.json --port 8001`); no compatible con vLLM, llama.cpp, Ollama ni TGI en el formato empaquetado.
- Throughput medido: 58,84 tok/s decode y 745,95 tok/s prefill en RTX 5060 Ti 16 GB; 80,12 tok/s decode y 1.085,49 tok/s prefill en el paquete `16g_fast` alternativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Moecher Qwen4 35B-A3B Q4K (este repo) | 35B totales / 3B activos | no disponible | Apache 2.0 | Binario MinnieTheMoEcher |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Moecher Qwen4 35B-A3B `16g_fast` | 35B totales / 3B activos | no disponible | Apache 2.0 | Binario MinnieTheMoEcher, 100 % VRAM |
| PolyStrata `strata-poly` v0.1.33 | no disponible | no disponible | no disponible | Pack `.strata` por niveles |

La comparativa se limita a variantes del mismo modelo base y al motor alternativo citado en la model card; no se dispone de datos de otros modelos MoE comparables en la información proporcionada.

## Limitaciones y advertencias

- El formato de pesos es propietario del runtime MinnieTheMoEcher; no es portable a otras herramientas de inferencia sin conversión.
- La cuantización Q4_K introduce una pérdida mínima pero no nula respecto a BF16 (similitud coseno de logits de 0,994 o superior según el autor).
- El rendimiento medido corresponde a una única configuración (RTX 5060 Ti 16 GB, Windows 11, 32 GB DDR5); no hay datos de otras plataformas.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo base.
- La longitud de contexto no está documentada en la información disponible.
- Los idiomas declarados son inglés, chino y multilingüe; no se garantiza un rendimiento homogéneo en castellano.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar las condiciones del runtime MinnieTheMoEcher por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de un paquete recién publicado sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TinoBruno/moecher-qwen4-35b-a3b-q4k
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime MinnieTheMoEcher: https://github.com/tinobruno/MinnieTheMoEcher
- Paquete alternativo `16g_fast`: https://huggingface.co/TinoBruno/moecher-qwen4-35b-a3b-16g
