# veau/DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw-3x80GB

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw-3x80GB es un paquete de pesos precompilado del modelo multimodal `deepseek-ai/DeepSeek-V4.1-Flash-1214`, cuantizado con FITQ 2.0 y empaquetado en formato `.1cw` TP=3 (224 GiB) para servir en tres GPU NVIDIA Ampere de 80 GB (`sm_80`, por ejemplo A100 80GB). Lo publica el usuario `veau` como modelo derivado del checkpoint oficial de DeepSeek y se distribuye bajo licencia MIT.

El paquete reduce los expertos enrutados del MoE a una media de 3,24 bpw (objetivo del planificador 3,287 bpw) mientras mantiene en FP8 las capas densas, de atencion y compartidas. Ademas incluye la torre de vision (`vision.safetensors`), un borrador especulativo DSpark5 de 5 capas (`dsv41_dspark/`), una tabla de embeddings de palabras en RAM de host (`word_table.1cw`) y una ventana de contexto KV utilizable de 684.880 tokens en tres A100 80GB.

Es relevante porque demuestra que un modelo MoE multimodal de gran tamano puede servirse íntegro, con contexto de ~685K tokens y decodificacion especulativa, en hardware Ampere de gama enterprise sin necesidad de H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), cuantizado FITQ 2.0 con capas densas/atencion/compartidas en FP8 |
| Parametros totales | No disponible |
| Parametros activos | No disponible (modelo MoE con expertos enrutados) |
| Longitud de contexto | 684.880 tokens de capacidad KV utilizable en 3x A100 80GB (contexto nominal del base no disponible) |
| Tipos de cuantizacion | FITQ 2.0: expertos ~3,24 bpw (objetivo 3,287 bpw), capas densas/atencion/compartidas en FP8, sumas de 8 bits u 16 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.1cw` (TP=3) + `.safetensors` (torre de vision) + JSON/Jinja de configuracion |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `8108c1f4`), un transformer MoE multimodal con pipeline `image-text-to-text`. El empaquetado de `veau` aplica cuantizacion FITQ 2.0 sobre los expertos enrutados y conserva en FP8 las capas densas, de atencion y compartidas; los pesos se dividen en tres ficheros `rank0.1cw`, `rank1.1cw` y `rank2.1cw` (TP=3). La carga incluye una tabla de embeddings en RAM de host (`word_table.1cw`) que libera 1,23 GiB de VRAM por tarjeta y permite encajar contexto KV adicional. Tambien incorpora una torre de vision nativa y un borrador especulativo DSpark5 de 5 capas.

Del proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no hay informacion disponible en la informacion proporcionada. El paquete reporta metricas de calidad frente a la version anterior: KL de API de 0,0158 (97,54% top-1) frente a 0,0198 (97,29% top-1) de FITQ 1.0, con un 20% menos de divergencia. La version actual corrige un fallo de la primera subida (faltaban los pesos `indexer.wq_b` e `indexer.weights_proj` en las capas 24, 28, 32 y 36) que afectaba a prompts de mas de 512 tokens; con la correccion, los errores en su test bajan de 17-18 de 20 prompts a 0 de 72.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidad multimodal de entrada (texto + imagen) con torre de vision nativa.
- Reconocimiento de texto en imagenes (OCR): exactitud reportada como PASS en el test del autor.
- Recuperacion de hechos en contexto largo: 3/3 en la prueba "150K Needle".
- Generacion de codigo: HumanEval 156/164; Aider Polyglot 33/34 con `thinking: high`.
- Decodificacion especulativa nativa mediante el borrador DSpark5 de 5 capas.
- Capacidad de modo de razonamiento extendido ("thinking: high" en la evaluacion Aider).
- Tool calling / function calling y agentes: no disponible en la informacion proporcionada.
- Lista detallada de idiomas soportados: no disponible.

## Casos de uso

- Analisis de documentacion tecnica extensa: con 684.880 tokens de capacidad KV utilizable, el modelo puede cargar libros, memorias o repositorios completos y responder preguntas sobre ellos sin trocear el contenido, algo que permite la `word_table` en RAM de host.
- Procesamiento de PDFs escaneados y formularios con OCR: la torre de vision nativa extrae texto de imagenes y el modelo continua la conversacion con ese texto como contexto.
- Asistencia de programacion en pipelines de CI/CD: los resultados HumanEval (156/164) y Aider Polyglot (33/34) lo hacen apto como generador de parches y correcciones de codigo en tareas de varios archivos.
- Agente de razonamiento de varios pasos: el modo `thinking: high` y la decodificacion especulativa permiten amortiguar el coste de razonamiento en tareas complejas como Aider Polyglot (33/34 con 124K tokens).
- Servicio conversacional multiusuario en hardware Ampere: con 3x A100 80GB el rendimiento medido es de 208 / 321 / 446 tok/s para 1 / 2 / 4 usuarios simultaneos.
- Analisis visual de graficos, capturas o interfaz de usuario: la entrada `image-text-to-text` permite preguntar sobre diagramas y pantallas dentro de una conversacion.
- Recuperacion de informacion en repositorios o corpus largos (RAG con ventana muy grande): los 3/3 en Needle 150K indican fiabilidad practica en recuperacion de hechos en contexto largo.

## Benchmarks y rendimiento

| Metrica | FITQ 1.0 | Este paquete (FITQ 2.0) |
|---|---|---|
| KL de API (40 textos, 13.888 posiciones) | 0,0198 (97,29% top-1) | 0,0158 / 0,0159 (97,54% top-1) |
| Decode 1 / 2 / 4 usuarios | 14,62 / 21,34 / 30,22 ms/rd | 208 / 321 / 446 tok/s (12,46 / 16,50 / 22,27 ms/rd) |
| Prefill (20K tokens) | ~4.450 tok/s | 5.249 tok/s |
| Capacidad KV utilizable | 676.240 tokens | 684.880 tokens |
| HumanEval | 159/164 | 156/164 |
| Aider Polyglot (`thinking: high`) | 22/34 → 33/34 (169K tok) | 25/34 → 33/34 (124K tok, 583/584 tests) |
| Needle 150K / Vision OCR | — | 3/3 hechos · OCR exacto |

Nota: los valores de la primera columna corresponden a la primera subida; el autor indica que tras la correccion la velocidad de escritura no cambia y la capacidad KV baja en unos 12.000 tokens (no se detalla la cifra exacta actualizada). No hay MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: el paquete pesa 224 GiB en TP=3, es decir, aproximadamente 74,7 GiB por tarjeta; hay que sumar KV cache y activaciones. Recomendado como minimo 3 GPU de 80 GB.
- GPU recomendadas: NVIDIA A100 80GB (sm_80, PCIe) es el hardware verificado. Las H100 y otras Ampere 80GB son compatibles a nivel de `sm_80` pero no hay mediciones en la informacion proporcionada.
- Consumer GPU: no cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) ni en consumer de gama alta; requiere tres aceleradores de 80 GB.
- Despliegue: exclusivamente mediante `mattbelli/r80` (compilado para `sm_80`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Dependencia critica local: hay que generar localmente las dos tablas de palabras Engram (198 GB en total, capas 1 y 14) con `r80 engram` y enlazarlas en `engram/` antes de servir.
- Rendimiento medido en 3x A100 80GB PCIe: 208 / 321 / 446 tok/s de decode para 1 / 2 / 4 usuarios; prefill 5.249 tok/s con 20K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este paquete (veau/DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw-3x80GB) | No disponible (MoE) | 684.880 tokens KV utiles en 3x A100 80GB | MIT | `.1cw` TP=3 + safetensors | Requiere `r80` y tablas Engram locales |
| veau/DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw | No disponible (MoE) | Programador 3,287 bpw; contexto no disponible | MIT | FITQ 2.0 | Origen del que se deriva este empaquetado |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible | safetensors | Modelo base oficial de DeepSeek |
| DeepSeek-V4.1-Flash-1214-FITQ1.0 | No disponible | 676.240 tokens en el mismo hardware | MIT | FITQ 1.0 | Version anterior: mas KL y menos velocidad |

No hay en la informacion proporcionada datos detallados de otros modelos de la misma categoria para una comparacion de parametros y contexto.

## Limitaciones y advertencias

- El paquete no incluye las tablas Engram (198 GB, capas 1 y 14); sin generarlas localmente con `r80 engram` y enlazarlas en `engram/`, el modelo no arranca correctamente.
- Depende exclusivamente de `mattbelli/r80` (probado en `sm_80`); cualquier otro motor de inferencia (vLLM, llama.cpp, Ollama, TGI) no tiene soporte documentado.
- La primera subida tenia un fallo de indices de atencion (capas 24-36) que provocaba errores en prompts de mas de 512 tokens; hay que verificar que los archivos `rank*.1cw` sean la version posterior al 29 de diciembre de 2026.
- La cuantizacion a ~3,24 bpw en expertos introduce divergencia frente al base (KL 0,0158 en el test del autor); en tareas muy sensibles a precision conviene validar.
- Los resultados de HumanEval y Aider Polyglot son mediciones del autor sobre su propio test, no benchmarks oficiales del modelo base.
- No hay informacion sobre sesgos, idiomas soportados ni restricciones adicionales del modelo base; aunque la licencia es MIT, el modelo original de DeepSeek puede tener terminos propios que no se detallan.
- Riesgo de alucinacion: no hay datos publicados en la informacion proporcionada.
- El modelo es multimodal y pesa cientos de GiB: no es viable en hardware consumer.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/veau/DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw-3x80GB
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paquete FITQ 2.0 de origen: https://huggingface.co/veau/DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw
- Repositorio `r80`: https://github.com/mattbelli/r80
- Commit de `r80` que rechaza la primera subida: https://github.com/mattbelli/r80/commit/cfbc7a3
