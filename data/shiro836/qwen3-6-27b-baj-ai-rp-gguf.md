# Shiro836/Qwen3.6-27B-BAJ-AI-RP-GGUF

## Resumen
Qwen3.6-27B-BAJ-AI-RP-GGUF es un fine-tune orientado a roleplay de personajes de Twitch, diálogo multi-personaje, routing/planning en JSON estructurado y filtrado de moderación en tiempo real, publicado por el usuario Shiro836 bajo el paraguas del proyecto BAJ AI. Parte de la cadena de modelos base Qwen3.6-27B, pasando por las variantes HauhauCS-Uncensored-Aggressive y DreamFast-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark. Se distribuye como GGUF `Q6_K` protegido (GDN-PRO) junto con dos adaptadores LoRA (un `T=1` fusionado en el GGUF y un `T=2` Looped) y una matriz de importancia (`imatrix`) híbrida.

El modelo cubre una necesidad concreta: disponer de un LLM local listo para producción en entornos de roleplay y moderación con una cuantización que preserva las partes sensibles de la arquitectura Qwen3.6 (bloques Gated DeltaNet y proyecciones de atención/salida), evitando las pérdidas de calidad que produce el `Q6_K` estándar en los picos de KLD. La arquitectura del modelo base es un transformer híbrido con 48 bloques Gated DeltaNet (lineales/SSM) y 16 bloques de atención completa, con aproximadamente 27.000 millones de parámetros según el nombre del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 bloques Gated DeltaNet (lineales/SSM) + 16 bloques de atención completa; variante Looped disponible como adaptador `T=2` (capas 24-39 en bucle + coda 40-51) |
| Parametros totales | ~27.000 millones (según identificador del modelo; recuento no verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q6_K` con `imatrix` y protección de tensores (F32 para `ssm_beta_alpha`, Q8_0 para `ssm_out`, `attn_qkv_gate`, atención, `output`, `token_embd` y `ffn_down` en capas LoRA y de borde; Q6_K en FFN restantes; Q4_K en `blk.64` MTP no usado) |
| Idiomas soportados | en, ru, multilingual (según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`llama.cpp`), LoRA en safetensors, `imatrix` GGUF, `mmproj` f16 para visión |

## Arquitectura y entrenamiento
El backbone es Qwen3.6-27B, un modelo híbrido que combina bloques Gated DeltaNet (lineales/SSM) con bloques de atención completa. Sobre la cadena `Qwen/Qwen3.6-27B → HauhauCS/Qwen3.6-27B-Uncensored-HauhauCS-Aggressive → DreamFast/Qwen3.6-27B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark`, el autor aplica fine-tuning LoRA (`r=16`, `alpha=32`) sobre las capas 24-51 (96 módulos del núcleo L24-39 y 72 módulos de coda L40-51), durante 420 pasos, sobre 2.761 ejemplos multi-tarea sin modo think: 1.725 de roleplay (character + dialogue), 525 de filtro de moderación (`llmfilter`) y 511 de JSON estructurado (`memory_router` + `detect`). El adaptador `T=1` se fusiona en el GGUF mediante acumulación FP64 y un único cast a BF16.

La innovación destacable es la cuantización selectiva `Q6_K_GDN_PRO`: parte de `Q6_K` con una `imatrix` híbrida (119 chunks a 512 tokens, `--parse-special`, 61% de transcripts estratificados de cinco tareas y 39% de anclas de alta entropía) y fija tensores críticos en F32 o Q8_0 mediante `--tensor-type-file`, para evitar los picos de KLD que el `Q6_K` estándar provoca en las proyecciones de decaimiento/puerta Gated DeltaNet. La tabla de ablación del autor muestra que el `Q6_K` de fábrica alcanza un KLD 99% de 0,4633 y un max KLD de 10,41, mientras que la variante `Q6_K_AUTO_22G8` (con pins GDN) reduce el KLD 99% a 0,2068 y mejora el top-1 coincidente con BF16 del 96,31% al 97,49% (10.240 tokens held-out, cinco tareas).

## Capacidades
- Generación de texto orientada a roleplay de personajes, con control de fugas de acotaciones `*action*` (6 fugas frente a 31 del adaptador Looped `T=2`).
- Diálogo multi-personaje y conversaciones multi-turno con plantilla de chat exacta.
- Routing y planning en JSON estructurado (`plan`, `memory_router`, `detect`) con salida restringida a esquema.
- Filtrado de moderación en tiempo real (`llmfilter`) con eco verbo a verbo sobre corpus de 400 casos, con 374/400 en un intento y 384/400 con reintento de tres intentos.
- Compatibilidad drop-in con `llama.cpp`, decodificación especulativa `DFlash` (`ngram-simple,draft-dflash`) y proyector de visión `mmproj-Qwen3.6-27B-Uncensored-HauhauCS-Aggressive-f16.gguf` sin modificar.
- Capacidad multilingüe (en, ru, multilingual según la card).
- Modo `T=2` (adaptador Looped) que mejora el planning estructurado (20-13 frente a 17-16) y el filtrado a un intento (380/400), a costa de requerir un runtime looped propio.
- No se citan capacidades de tool calling ni function calling en la información disponible.
- La card no menciona etiquetas think; el entrenamiento se realizó en modo no-thinking.

## Casos de uso
- **Roleplay de personajes (BAJ AI / Twitch)**: el GGUF `Q6_K_GDN_PRO` está entrenado específicamente sobre transcripts de torneos y DeepSeek sin datos sintéticos sanitizados, con control de acotaciones; se puede servir directo con `llama.cpp` a temperatura `T=1`.
- **Moderación de chat en tiempo real**: el adaptador `llmfilter` con 525 ejemplos consenso permite filtrar mensajes de chat con eco verbo a verbo y esquema JSON fijo; la variante Looped `T=2` sube a 380/400 en un solo intento si se dispone del runtime looped.
- **Routing y planning en JSON**: los ejemplos de `memory_router` (8-0-22, 30/30 JSON válidos) permiten orquestar agentes y despachar herramientas mediante salidas con esquema restringido.
- **Despliegue local con decodificación especulativa**: al estar preparado para `DFlash` + `ngram-simple` y mantener `mmproj-f16`, apto para inferencia de baja latencia con capacidades de visión sobre el proyector original.
- **Investigación de cuantización selectiva**: el paquete incluye `q6k_gdn_pro.txt` y la `imatrix` híbrida, de modo que otros equipos pueden reproducir o variar la receta de cuantización sobre arquitecturas híbridas GDN + atención.
- **Ablación `T=1` vs `T=2` en bucle**: los adaptadores y sus metadatos (`control_t1_v2_ckpt_420.json`, `looped_t2_v2_ckpt_420.json`) permiten comparar el efecto de repetir el núcleo L24-39 en tareas estructuradas frente a roleplay.

## Benchmarks y rendimiento

Resultados del autor sobre BF16 (harness Looped-Qwen3.6) frente al base `T=1`:

| Variante | Roleplay solo (n=100) | Diálogo multi-personaje (n=30) | `plan` (n=33) | `memory_router` (n=30) | `llmfilter` 400 casos (1 intento) | Compatible `llama.cpp` + DFlash + mmproj |
|---|---|---|---|---|---|---|
| `Control LoRA T=1` (fusionado en GGUF) | 56-42-2 (57,1%) | 18-12-0 (60,0%) | 17-16-0 | 8-0-22 (30/30 JSON) | 374/400 (384/400 con reintento Go, 3 intentos) | Si, nativo |
| `Looped LoRA T=2` (solo adaptador) | 41-57-2 (41,8%) | 14-16-0 (46,7%) | 20-13-0 | 8-0-22 (30/30 JSON) | 380/400 | No (requiere runtime looped) |

Cara a cara en roleplay, `T=1` supera a `T=2` (54-42-4 en character, 17-13-0 en dialogue) y reduce las fugas `*action*` de 31 a 6.

KLD medido sobre 10.240 tokens held-out de cinco tareas frente a BF16:

| Cuantizacion | Tamano (disco / VRAM activa) | KLD 99,0% | KLD max | Δp 99,0% | Top-1 igual que BF16 |
|---|---|---|---|---|---|
| `Q6_K` de fábrica (sin imatrix ni pins) | 21,0 GiB | 0,4633 | 10,41 | 5,56% | 96,31% |
| `Q5_K_M_GDN_PRO` | 21,0 GiB | 0,3195 | 15,52 | 5,43% | 96,39% |
| `Q6_K_AUTO_22G8` | 22,79 GiB / 22,58 GiB | 0,2068 | 20,42 | 4,97% | 97,49% |
| `Q6_K_GDN_PRO` (principal) | no disponible en el fragmento | no disponible | no disponible | no disponible | no disponible |

Los datos de la tabla de KLD para la variante principal `Q6_K_GDN_PRO` no estaban completos en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: ~23,48 GiB de VRAM activa para el GGUF principal (`Q6_K_GDN_PRO`, 23,69 GiB en disco, 7,45 BPW, excluyendo el bloque `blk.64` MTP no usado).
- GPU recomendadas: A100 40GB o H100 80GB para servir con margen; dentro de GPU de consumo, RTX 4090 (24 GB) es el mínimo justo dado el peso activo de 23,48 GiB (no deja margen apenas para contexto, KV cache y proyector de visión).
- Cabe en GPU de consumo solo en la RTX 4090 24 GB de forma ajustada; no cabe en 16 GB ni 12 GB.
- Opciones de despliegue: `llama.cpp` (nativo, compatible con decodificación especulativa `DFlash` con `ngram-simple,draft-dflash`) y `mmproj-f16` para visión; no se mencionan vLLM, Ollama, TGI ni otros runtimes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Roleplay solo | Diálogo multi | `plan` | `llmfilter` 400 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| `Qwen3.6-27B-BAJ-AI-RP-GGUF` (`T=1`) | ~27B | no disponible | 57,1% | 60,0% | 17-16 | 374/400 | apache-2.0 | GGUF + adaptadores |
| `Qwen3.6-27B-BAJ-AI-RP` variante `T=2` | ~27B | no disponible | 41,8% | 46,7% | 20-13 | 380/400 | apache-2.0 | Solo adaptador LoRA (mismo repo) |
| `Qwen3.6-27B-Uncensored-HauhauCS-Aggressive` (base del fine-tune) | ~27B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | safetensors |
| `Qwen3.6-27B` (base original) | ~27B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | pesos base |

El fragmento de información no incluye datos comparativos frente a otros modelos de roleplay de similar tamaño; las únicas comparaciones disponibles son `T=1` frente a `T=2` dentro del mismo repositorio.

## Limitaciones y advertencias
- El modelo está afinado para roleplay "uncensored" y filtrado de moderación; los casos de uso no alineados con el dataset de fine-tune (roleplay de personajes, diálogo multi-personaje, JSON estructurado y moderación) no están evaluados y pueden degradar respecto al base.
- El adaptador `T=2` requiere un runtime looped personalizado; no es compatible drop-in con `llama.cpp`. Si se despliega solo el GGUF (que fusiona `T=1`), no se aprovechan las mejoras de `T=2` en `plan` y `llmfilter`.
- La cuantización `Q6_K_GDN_PRO` está justificada frente a `Q6_K` estándar, pero la tabla de ablación del autor para la variante exacta no se pudo verificar completa en el fragmento disponible.
- Los datos de parámetros (~27B) provienen del identificador del modelo y no están verificados; el autor advierte explícitamente de que el recuento de parámetros no debe usarse para inferir el tamaño de pesos ni VRAM.
- La licencia es `apache-2.0`, por lo que se permite uso comercial; sin embargo, el contenido generado con un modelo "uncensored" entrenado en roleplay y moderación debe filtrarse o revisarse antes de exponerlo a usuarios finales.
- El modelo está entrenado sin modo think; no se garantiza el comportamiento esperado si el runtime inserta etiquetas think por defecto.
- El conjunto de evaluación de roleplay es pequeño (n=100 character, n=30 dialogue); las métricas son indicativas y proceden del propio autor.
- Se desaconseja confiar en los resultados de `llmfilter` sin un corpus de validación propio, ya que el conjunto de entrenamiento (525 ejemplos) se describe como estrictamente disjunto del corpus de 400 casos de evaluación, pero el autor no publica particiones.
- Todos los datos proceden de un único contribuyente sin revisión independiente (0 descargas y 0 likes en el momento de la ficha).

## Enlaces
- Hugging Face: https://huggingface.co/Shiro836/Qwen3.6-27B-BAJ-AI-RP-GGUF
- Proyecto BAJ AI (repositorio del servidor): https://github.com/Shiro836/forsen_ai_api
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Decodificación especulativa `DFlash`: https://huggingface.co/z-lab/Qwen3.6-27B-DFlash
- Modelo base HauhauCS: https://huggingface.co/HauhauCS/Qwen3.6-27B-Uncensored-HauhauCS-Aggressive
- Benchmark del base DreamFast: https://huggingface.co/DreamFast/Qwen3.6-27B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark
- Base original Qwen: https://huggingface.co/Qwen/Qwen3.6-27B
