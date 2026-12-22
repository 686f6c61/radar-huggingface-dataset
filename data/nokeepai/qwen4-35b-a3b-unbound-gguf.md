# nokeepai/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-Unbound v2.0, publicado por nokeep labs (nokeepai) a partir de los pesos BF16 verificados del checkpoint base. Se trata de un modelo Mixture-of-Experts (MoE) de 35 000 millones de parametros totales con aproximadamente 3 000 millones de parametros activos por token, afinado para responder sin rechazos de seguridad en capa ("uncensored"), y con soporte multimodal de imagen y texto.

El repositorio destaca por su escalera de cuantizacion: 20 variantes GGUF verificadas entre `Q8_0` y `IQ2_M` (13 base y 7 `-Paired` con gate/up fusionados), calibradas con una importance matrix propia del v2.0 sobre 2 528 tensores. Incluye ademas MTP para decodificacion especulativa, proyectores de vision `mmproj`, tablas de embeddings por capa intercambiables ("engram") y un preset de SillyTavern. Por su tamano activo reducido y su licencia Apache 2.0, es relevante para despliegues locales en GPU de consumo con offload parcial a CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, con MTP y soporte de vision |
| Parametros totales | 56 376 690 560 segun metadatos del Hub; 35B segun nombre y model card |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | No disponible (el ejemplo de quickstart usa `--ctx-size 16384`) |
| Tipos de cuantizacion | 20 variantes GGUF: `Q8_0`, `Q6_K`, `Q6_K-Paired`, `Q5_K_M`, `Q5_K_M-Paired`, `Q4_K_M`, `Q4_K_M-Paired`, `Q4_K_S`, `IQ4_XS`, `IQ3_M`, `IQ3_M-Paired`, `Q3_K_M`, `Q3_K_M-Paired`, `Q3_K_S`, `IQ3_XXS`, `IQ3_XXS-Paired`, `RCO-IQ3_S`, `RCO-IQ3_XXS`, `IQ2_M`, `IQ2_M-Paired` |
| Idiomas soportados | Ingles (`en`), chino (`zh`) y multilingue (segun tags de la model card) |
| Licencia | Apache 2.0 (+ NOTICE) |
| Formato de pesos | GGUF (con shards), mas `mmproj` para vision, `MTP/` y `engram/` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia a pesar del tamano del checkpoint. La model card menciona explicitamente soporte de MTP (multi-token prediction) para decodificacion especulativa y un modulo de vision mediante proyectores `mmproj` (BF16 y Q8_0), lo que confirma capacidad image-text-to-text. Tambien se incluyen "PLE engrams", tablas de embeddings por capa intercambiables entre `Q2` y `Q8`, una innovacion del autor para ajustar el comportamiento del modelo en tiempo de ejecucion.

La cuantizacion se realizo con una importance matrix propia del v2.0 calibrada sobre 2 528 tensores, y las variantes `-Paired` fusionan gate y up del bloque MoE para kernels mas eficientes. La model card indica que los 13 quants base y los 7 `-Paired` pasaron verificacion en vivo (decodificacion y chat con `llama-server`). No se proporcionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de alineamiento; el modelo se presenta explicitamente como "uncensored", es decir, sin las capas de rechazo tipicas de modelos afinados con RLHF de seguridad.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones complejas (modelo tipo chat).
- Capacidad multimodal image-text-to-text mediante `mmproj`.
- Soporte de tool calling / function calling heredado del modelo base Qwen4 (no detallado en la model card).
- Decodificacion especulativa mediante el modulo MTP incluido.
- Multilingue: ingles, chino y otros idiomas (tags `en`, `zh`, `multilingual`).
- Modo "uncensored": responde a prompts sensibles o dañinos sin rechazos por capas de seguridad.
- Compatible con endpoints (tag `endpoints_compatible`) y con el preset de SillyTavern incluido.
- PLE engrams intercambiables para ajustar comportamiento sin reentrenar.

## Casos de uso

- **Asistente conversacional local sin filtros**: para prototipos de investigacion sobre comportamiento de modelos sin capas de rechazo, usando `llama-server` con `Q4_K_M` en una GPU de 24 GB y offload de embeddings a CPU.
- **Analisis de imagenes en pipelines internos**: gracias a `mmproj-BF16.gguf` o `mmproj-Q8_0.gguf`, se puede integrar en flujos de extraccion de informacion de capturas o documentos escaneados en entornos controlados.
- **Generacion de codigo asistida en IDE local**: el modelo cabe en GPU de consumo con cuantizaciones `IQ3`/`Q4` y permite autocompletado y explicacion de codigo sin enviar datos a la nube.
- **Investigacion sobre seguridad y red-teaming**: al responder directamente a prompts sensibles, es util para evaluar riesgos, generar conjuntos de datos de ataque y entrenar clasificadores de moderacion.
- **Personajes y narrativa interactiva**: el preset de SillyTavern y el modo conversacional lo hacen adecuado para juegos de rol y ficcion generativa local.
- **Despliegue en servidores con RAM abundante**: las variantes `Q8_0` y `Q6_K` (50-56 GiB) permiten servir el modelo casi sin perdida de calidad en estaciones con 64 GB de VRAM/RAM.
- **Ajuste fino de comportamiento en inferencia**: los PLE engrams (`engram/`) permiten cambiar tablas de embeddings por capa para adaptar el estilo o el conocimiento sin reentrenar.

## Benchmarks y rendimiento

La model card de esta variante GGUF no incluye tablas de benchmarks; remite a la model card del BF16 principal para 16 benchmarks emparejados, tablas de chat multilingue en 10 idiomas y el desglose de `unboundBench v3`. El unico dato disponible en la busqueda web es el resultado agregado de `unboundBench`: **78.4 sobre 100**, puesto **11 de 37** modelos evaluados, segun nokeep.ai.

| Benchmark | Resultado | Fuente |
|---|---|---|
| unboundBench (agregado) | 78.4 / 100 (puesto 11 de 37) | nokeep.ai/labs/bench |
| MMLU, HumanEval, GSM8K y similares | No disponible en la informacion proporcionada | - |

## Requisitos de hardware

- **VRAM/RAM por cuantizacion** (segun tabla de la model card):
  - `Q8_0`: 55.87 GiB, 64 GB+ VRAM/RAM.
  - `Q6_K` / `Q6_K-Paired`: ~50 GiB, 56 GB+.
  - `Q5_K_M` / `Q5_K_M-Paired`: ~40-41 GiB, 48 GB+.
  - `Q4_K_M`: 34.75 GiB, 24 GB GPU + CPU PLE / 48 GB RAM (recomendado).
  - `IQ4_XS` / `IQ3_M`: ~29-30 GiB, 24 GB GPU + CPU PLE / 36 GB RAM.
  - `IQ2_M`: 23.77 GiB, 16-24 GB GPU + CPU PLE.
- **GPU recomendadas**: A100 80 GB, H100, o GPUs de 48-64 GB para cuantizaciones altas; RTX 4090 (24 GB) o similar para `Q4_K_M`/`IQ3`/`IQ2` con offload de PLE a CPU.
- **Cabe en GPU de consumo**: si, en GPUs de 24 GB con cuantizaciones `Q4_K_M` o inferiores y `-ot per_layer_token_embd=CPU`.
- **Opciones de despliegue**: `llama.cpp` (`llama-server`), `llama-cli`; teoricamente compatible con cualquier runtime GGUF (Ollama, LM Studio), aunque la model card solo verifica `llama.cpp`.
- **Latencia y throughput**: no disponibles en la informacion proporcionada. El modulo MTP permite decodificacion especulativa para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound (este, GGUF) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Uncensored, multimodal, MoE, 20 quants GGUF |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Checkpoint base del que deriva este GGUF |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Version original con capas de seguridad |
| Otros MoE de ~30-40B (p. ej. familia Mixtral) | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- **Modelo "uncensored"**: la propia model card advierte que sigue instrucciones dañinas y no aplica rechazos por capas de seguridad. Requiere moderacion independiente y controles de aprobacion antes de exponerlo a usuarios finales o conectar herramientas.
- **Riesgo de alucinacion**: no se han publicado metricas especificas de alucinacion en la informacion disponible; el comportamiento sin filtros puede aumentar la confianza en respuestas incorrectas.
- **Idiomas limitados**: solo ingles, chino y multilingue generico; el rendimiento en otros idiomas (incluido el español) no esta documentado.
- **Contexto**: la longitud de contexto no se declara; el ejemplo de quickstart usa 16 384 tokens, pero no se garantiza como maximo.
- **Licencia**: Apache 2.0 con obligacion de conservar el archivo `NOTICE` (seccion 4(d)); se agradece atribucion en APIs alojadas.
- **Uso en produccion**: al ser un modelo sin salvaguardas, no es adecuado como chatbot publico sin capas adicionales de moderacion; la model card lo califica explicitamente como "not a drop-in public chatbot".
- **Tamanos de repositorio**: 2 437.7 GB en el Hub; descargar solo los archivos necesarios mediante `--include`.
- **Dependencia de `llama.cpp`**: la verificacion se realizo exclusivamente con `llama.cpp`; otros runtimes GGUF no estan validados oficialmente.
- **Datos de entrenamiento no publicados**: no se detalla el dataset, numero de tokens ni proceso de alineamiento, lo que dificulta evaluar sesgos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Checkpoint BF16 base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pagina del modelo en nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Resultados de unboundBench: https://nokeep.ai/labs/bench/models/qwen4-35b-a3b-unbound/
- Web de nokeep labs: https://nokeep.ai/
- Listado de archivos del repo: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF/tree/main
- Ficha en Hugging Peers: https://huggingpeers.co/models/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
