# zenlm/zen6-nano

## Resumen

Zen 6 Nano (`zenlm/zen6-nano`) es un modelo multimodal y agentico de pesos abiertos bajo licencia Apache 2.0, desarrollado por Hanzo AI y Zen LM en colaboracion con Zoo Labs Foundation. Se distribuye como una familia de tres tamanos (9B por defecto, mas variantes de 4B y 2B orientadas a portatil y CPU/CI) entrenadas con pesos ternarios de 1,58 bits, lo que reduce el peso en disco de la variante 9B a unos 2 GB y el de la 2B a 429 MB.

El modelo cubre el pipeline `image-text-to-text` e incluye un proyector de vision (`mmproj`) separado, ademas de un modo de *tool calling* nativo orientado a agentes con herramientas MCP. Su propuesta principal es habilitar agentes locales y pipelines de integracion continua en CPU a coste cero por token, sin claves de API.

El repositorio ocupa 20,5 GB e incluye el conjunto completo de artefactos GGUF (pesos ternarios, cabezas especulativas MTP y DFlash2, proyectores de vision en Q8_0 y BF16). Los metadatos del Hub registran 1.881.825.088 parametros de pesos completos y 1.292 descargas. El estado declarado por el autor es pre-release staging, pendiente de certificacion completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: bloques Gated-DeltaNet (atencion lineal) intercalados 3:1 con atencion completa Grouped-Query, MLPs SwiGLU y proyector de vision multimodal |
| Parametros totales | 1.881.825.088 (metadatos del Hub); el autor describe la familia como 9B por defecto, con variantes 4B y 2B |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria 1.58-bit: PQ2_0 (2.13 bpw), PTQ1_0 (1.75 bpw), Q2_0 (2.25 bpw); complementos Q8_0, BF16 y MLX 2-bit/4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp y hanzo-engine); packs MLX 2-bit para Apple Silicon |

## Arquitectura y entrenamiento

El backbone es hibrido: tres bloques de Gated-DeltaNet (atencion lineal con compuertas) por cada bloque de atencion completa Grouped-Query, con MLPs SwiGLU. Los pesos lineales y los embeddings de tokens se almacenan en una base ortonormal de Sylvester-Walsh-Hadamard, con vectores de signo por canal embebidos en metadatos KV (`prism.hadamard.*`). Esta rotacion elimina valores atipicos en las activaciones y permite que los pesos ternarios en grupos de 128 (`{-d, 0, +d}`) conserven precision densa.

El entrenamiento se realiza directamente en el espacio ternario mediante Quantization-Aware Training con Straight-Through Estimator y un optimizador hibrido Muon + AdamW. Segun el autor, los ajustes de alineacion primarios se ejecutan sobre maestros BF16 (`zen6-*-aligned-bf16`) y despues se exportan a Q8_0, Q4_0 y MLX 4-bit, con recuperacion QAT asistida por maestro BF16 para los formatos ternarios extremos PTQ1_0 y PQ2_0. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El soporte de decodificacion especulativa incluye cabezas Multi-Token Prediction (MTP), un borrador de difusion en bloques DFlash2, busqueda por automata de sufijos `SA_SPEC` y `GuardedDraft` en `hanzo-engine`.

## Capacidades

- Generacion de texto conversacional con identidad de pesos nativa y respeto de personas definidas por el desarrollador (personajes NPC, extractores JSON).
- Razonamiento multimodal de imagen y texto mediante el proyector de vision (`mmproj` en Q8_0 o BF16).
- Tool calling nativo con ejecucion multi-paso (`tool_call`, `tool_response`), sintesis de respuestas de herramienta, recuperacion de errores y abtencion calibrada de herramientas.
- Soporte de herramientas MCP para `fs`, `exec`, `code`, `git`, `test`, `hanzo` y directores de motor de juego.
- Ejecucion agentica multi-paso en bucle cerrado.
- Decodificacion especulativa mediante MTP y DFlash2 para acelerar la inferencia.
- Compatible con puntos finales OpenAI (`/v1/chat/completions`) a traves de `hanzo-engine`.
- Soporte multilingue: no disponible.

## Casos de uso

- Agente de programacion en local: con tool calling sobre `fs`, `exec`, `git` y `test`, el modelo lee un repositorio, ejecuta la suite de pruebas y propone parches dentro de un bucle agentico sin salir de la maquina.
- Integracion continua en CPU con coste cero: cargar `zen6-nano-2b-PTQ1_0.gguf` (429 MB) con `-ngl 0` en un runner de GitHub Actions y validar de extremo a extremo el LLM y el tool calling sin claves de API ni coste por token.
- NPC de videojuego en tiempo real: la variante 4B (950 MB a 1,15 GB) cabe en portatil, movil o cliente de juego, y las herramientas de director de motor permiten gobernar estados de juego mediante las etiquetas de tool call.
- Escritorio con vision en GPU de consumo: `zen6-nano-9b-PQ2_0.gguf` (2,42 GB) mas `mmproj-Q8_0` (624 MB) ocupan unos 3 GB, lo que permite conversar sobre imagenes en portatiles con GPU discreta modestas.
- Extraccion estructurada de datos: las personas de desarrollador se respetan sin sobrecarga de system prompt, util para tareas de extraccion JSON como extractor de campos a partir de documentos e imagenes.
- Backend de chat autoalojado compatible con OpenAI: servir el modelo en `http://127.0.0.1:36900/v1` con `hanzo up` y reutilizar clientes OpenAI existentes con un `base_url` local.
- Prototipado rapido con decodificacion especulativa: usar la variante con cabeza MTP (`PQ2_0-MTP-Q8_0`, 2,68 GB) o DFlash2 en equipos donde la latencia de generacion es el cuello de botella.
- Inferencia en Apple Silicon: los packs MLX 2-bit (ternaria a 2 bits con `q in {0,1,2}`) se ejecutan con `mlx-lm` en Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los recibos de evaluacion (`eval_receipts/*.json`) y `SHA256SUMS` se publicaran al completarse la certificacion `hanzo-gate`.

## Requisitos de hardware

- VRAM estimada segun tamano y cuantizacion (sin contar el proyector de vision):
  - 9B: 2,00 GB (PTQ1_0), 2,42 GB (PQ2_0), 2,56 GB (Q2_0); con MTP, 2,68 GB.
  - 4B: 950 MB (PTQ1_0), 1,15 GB (PQ2_0).
  - 2B: 429 MB (PTQ1_0), 517 MB (PQ2_0).
  - Vision: anadir 624 MB (mmproj Q8_0) o 922 MB (mmproj BF16).
- GPU recomendadas: el autor no publica una lista de hardware validado; por memoria, la variante 9B cabe en GPUs de consumo desde 4-6 GB de VRAM y la 2B en la mayoria de GPUs integradas.
- Caben en GPU de consumo: si; incluso la 9B con vision completa queda por debajo de 4 GB de memoria de pesos.
- Opciones de despliegue: `hanzo-engine` en CUDA, Metal, ROCm, Vulkan y CPU; llama.cpp para Q2_0 (upstream b11556 o posterior); `mlx-lm` en Apple Silicon; servidor compatible con OpenAI en el puerto 36900.
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible. No obstante, por categoria y memoria, los competidores directos serian modelos de 2-9 B bajo licencia permisiva (familias Qwen2.5/Qwen3, Llama 3.2, Gemma 2) con cuantizaciones Q4_0/Q4_K_M. La diferencia medible segun el autor es el peso en disco: el 9B ocupa 2,00-2,56 GB con ternaria de 1,58 bits frente a lo habitual en un 9B a 4 bits, a cambio de una perdida de calidad que el autor afirma mitigar con rotacion Hadamard y QAT. No se han encontrado cifras de calidad que permitan respaldar esa afirmacion.

## Limitaciones y advertencias

- Estado pre-release staging: la certificacion completa `hanzo-gate` (12/12) esta pendiente y los recibos de evaluacion no se han publicado, por lo que el rendimiento no esta verificado de forma independiente.
- Formato Q2_0 compatible con llama.cpp solo desde la version upstream b11556; PQ2_0 y PTQ1_0 se ejecutan de forma nativa unicamente en `hanzo-engine`.
- La cuantizacion ternaria de 1,58 bits implica degradacion de calidad frente a BF16; el autor afirma recuperarla con QAT pero no aporta datos.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado; al ser un modelo pequeno de 2-4 B en las variantes extremas, es esperable en tareas de conocimiento factual.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide planificar usos que requieran ventanas largas o idiomas distintos del ingles/documentados.
- Licencia Apache 2.0: uso comercial permitido con atribucion; revisar `LICENSE` y `NOTICE` del repositorio.
- Repositorio de 20,5 GB: la descarga completa es costosa; conviene obtener solo el artefacto GGUF necesario con `--include` o `--local-dir`.
- Las cifras de parametros del Hub (1.881.825.088) no coinciden con la denominacion "9B" del autor, lo que puede deberse a pesos ligados o a la capa de proyector; no esta aclarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen6-nano
- Zen LM: https://zenlm.org
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Motor de inferencia hanzo-engine: https://github.com/hanzoai/engine
- Papers, blogs y demos adicionales: no disponibles.
