# PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX

## Resumen

Muse-Glimmer-1.5-30B-oQe-9.2G-MLX es una cuantización mixta en formato MLX del modelo denso Muse-Glimmer-1.5-30B de Meta, publicada por el usuario PokeBench. El objetivo del artefacto no es otro que hacer viable un backbone de texto de 27,85B parámetros en un Mac Apple Silicon base de 16 GB de memoria unificada, respetando el límite de working set de Metal de 12.124 MiB sin necesidad de `sudo` ni de ajustes de `sysctl`. Para ello se aplica una receta propia denominada `oQe` (weighted least-squares con imatrix), que asigna precisión por capas según su sensibilidad.

El modelo base es un transformer denso con torre de visión que aquí se elimina por completo (solo se conserva el backbone de texto). La cuantización combina capas en 8, 4, 3 y 2 bits con group size 128 (y algunas en 64), lo que reduce el repositorio a 9,9 GB. El autor reporta entre 22,1 y 34,0 tok/s en un M2 Pro de 16 GB cuando se empareja con un drafter de decodificación especulativa DFlash-2, y una perplejidad de 9,8112 en WikiText-2 (frente a 7,7682 del Q8_0 de referencia).

Es relevante porque demuestra una técnica de cuantización extrema (media de ~2,6 bits por peso) aplicada a un modelo de casi 28B con calidad utilizable y sin swap, algo poco habitual en el ecosistema MLX para hardware de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone de texto; torre de visión eliminada) |
| Parametros totales | 27,85B (backbone de texto del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; el autor valida prefill en frío de 4.562 tokens |
| Tipos de cuantizacion | Mixta: 8-bit, 4-bit, 3-bit y 2-bit (group size 128; 6 tensores en 2-bit con group size 64) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B, es un transformer denso de Meta con un backbone de texto de 27,85B parámetros y un encoder de visión acoplado. Esta versión cuantizada descarta por completo `vision_tower`, `vision_adapter` y `vision_projection`, de modo que el artefacto resultante es exclusivamente de texto; `mlx-vlm` desactiva la visión automáticamente al cargar. El autor indica que se aplicó una permutación exacta de RoPE y una inversión de CenteredRMSNorm con factor -1,0 para mantener la equivalencia funcional con el modelo original.

La cuantización se realizó directamente desde pesos `Q8_0` usando una imatrix de 417 tensores y 24 chunks, junto con un cuantizador propio de mínimos cuadrados ponderados en C++ con OpenMP (`recipe/quant/oqe_wls.cpp`). Según el autor, esta receta reduce el RMSE entre un 11% y un 17% respecto a la cuantización RTN estándar de MLX en 2 y 3 bits. La asignación de precisión es: 107 tensores en 8 bits (todos los `k_proj`, todos los `v_proj` y capas `o_proj` atípicas), 13 en 4 bits (`embed_tokens`, `lm_head`, `o_proj` sensibles y `up_proj` atípicas), 181 en 3 bits (`ffn_down`, `attn_gate`, `q_proj` y resto de `o_proj`), y 117 en 2 bits (`ffn_gate`, `ffn_up` y los `ffn_down` menos sensibles).

No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO. El autor recomienda los parámetros de muestreo de Meta: `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Capacidades

- Generación de texto conversacional y de razonamiento en cadena de pensamiento (CoT) sostenido: el autor valida trazas coherentes de 3.072 tokens.
- Razonamiento matemático exacto: se valida un problema de recuento y suma de divisores con resultado correcto (`COUNT=60, SUM=38440`).
- Generación de código ejecutable: se valida la generación de una clase Python `AsyncLRUTTLCache` con tres tests que pasan.
- Tool calling / function calling: se valida una llamada OpenAI `query_metrics` con extracción correcta de argumentos (`checkout-api`, `prod`, `45`, `99.0`).
- Decodificación especulativa: compatible con el drafter DFlash-2 del mismo autor, con tasas de aceptación del 65,6% al 93,2% según tarea.
- Capacidades multilingües: no disponibles declaradas.
- Capacidad de visión: eliminada en esta cuantización (torre de visión descartada).

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe en 9,67 GB en modo solo y 11,02 GB con drafter, por debajo del límite de 12.124 MiB de Metal, lo que permite ejecutar un modelo de ~28B en un portátil Apple Silicon base sin swap ni privilegios de administrador.
- Automatización de tool calling en agentes: la precisión validada del 93,2% en la llamada `query_metrics` con 6,33 tokens por ciclo lo hace adecuado para agentes que encadenan llamadas a funciones en local, con latencia de 34 tok/s.
- Generación de código en pipelines locales: la validación de código Python ejecutable con tests pasando permite usarlo en tareas de autocompletado o generación de utilidades dentro de un flujo de desarrollo en el propio equipo, sin depender de APIs externas.
- Razonamiento matemático asistido: el resultado exacto en el problema de divisores y la traza CoT de 3.072 tokens lo hacen útil para resolución de problemas paso a paso en entornos sin conexión.
- Prototipado de investigación en MLX: el repositorio incluye la receta de cuantización (`recipe/quant/oqe_wls.cpp`), el script de arranque y el servidor `omlx_serve_m2.py`, lo que permite reproducir y extender la técnica `oQe` sobre otros modelos.
- Servidor local compatible con OpenAI: `serve.sh` expone una API en `http://127.0.0.1:8099/v1` con ID de modelo `Muse-Glimmer-1.5-30B-oQe-9.2G-MLX`, utilizable como backend de aplicaciones que ya hablan el protocolo OpenAI.
- Procesamiento de prompts largos en local: el autor valida prefill en frío de 4.562 tokens con chunked prefill y memory guard activos, adecuado para resumir o analizar documentos extensos en el propio equipo.

## Benchmarks y rendimiento

Resultados reportados por el autor en Apple M2 Pro de 16 GB (200 GB/s), alimentación por red, límite de 12.124 MiB, con `oMLX` + `DFlash2-Mix2-MLX`, decodificación greedy y 11,02 GB cargados:

| Tarea | Tokens | Decode (t/s) | Aceptación draft | tok/ciclo | Resultado |
|---|---:|---:|---:|---:|---|
| OpenAI tool calling (`query_metrics`) | 132 | 34,0 | 93,2% | 6,33 | PASS |
| CoT sostenido | 3.072 | 29,7 | 88,7% | 5,49 | traza coherente |
| Matemáticas exactas (divisores) | 532 | 27,4 | 85,7% | 4,85 | PASS (`COUNT=60, SUM=38440`) |
| Python ejecutable (`AsyncLRUTTLCache`) | 2.929 | 22,1 | 79,5% | 4,06 | PASS (3 tests OK) |

Suite estandarizada (CODE 256t, THINK 256t, 5K 4.562t→192t):

| Modo | Cargado | Muestreo | Code tg | Think tg | 5K pp/tg | Aceptación | OOM |
|---|---:|---|---:|---:|---:|---|---:|
| Solo (`oQe-9.2G-MLX`, KV `affine4`) | 9,67 GB | greedy | 14,6 t/s | 14,9 t/s | 80,2 / 14,5 t/s | — | No (+0,0 MiB swap) |
| + `DFlash2-Mix2-MLX` (block=8) | 11,02 GB | greedy | 19,2 t/s | 19,0 t/s | 80,1 / 14,5 t/s | 72,5% / 71,8% / 65,6% | No |
| + `DFlash2-Mix2-MLX` (block=8) | 11,08 GB | Meta t=1.0 | 15,1 t/s | 19,8 t/s | 80,1 / 10,7 t/s | 62,9% / 72,5% / 53,2% | No |

- WikiText-2 PPL (16×512): 9,8112, frente a 7,7682 del Q8_0 de referencia.
- El autor compara su rendimiento con el GGUF `INT4-Q4_K` oficial de Meta, que reporta 0,08 t/s por swap thrash en 16 GB, y con cuantizaciones IQ de `llama.cpp`, que describe como 2,3x-3,5x más lentas. Estas cifras provienen únicamente del autor.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,67 GB en modo solo y 11,02-11,08 GB con drafter DFlash-2 (1,11 GiB), según el autor.
- GPU recomendadas: Apple Silicon con al menos 16 GB de memoria unificada; el autor valida en Apple M2 Pro de 16 GB con ancho de banda de 200 GB/s.
- Cabe en GPU de consumo: sí, en Apple Silicon de 16 GB; no se reportan pruebas en GPU NVIDIA.
- Restricción específica: debe respetarse el límite de working set de Metal de 12.124 MiB; el autor indica que no hay que desactivar `--memory-guard` cuando se espera prefill chunked de prompts largos.
- Opciones de despliegue: `oMLX v0.8.7` (servidor compatible con OpenAI en `127.0.0.1:8099/v1`), con los scripts `setup-omlx.sh`, `serve.sh` y `omlx_serve_m2.py` incluidos en `recipe/`. Formato MLX, por lo que no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14,6-14,9 t/s en modo solo; 19,0-19,2 t/s con drafter en greedy; hasta 34,0 t/s en tool calling. Prefill de 5K a 80,1-80,2 t/s.
- Ajustes críticos de rendimiento en 16 GB: fijar `dflash_block_size: 8` (B=9 cruza la frontera de tile simdgroup de 8 filas y pasa de 156,6 ms a 255,2 ms, +63%), desactivar `verify_qmm` de M3-Ultra en M2 Pro (evita una regresión del +37%), y poner `omlx.speculative.dflash.drafter._KEPT_REQUESTS = 0` con `dflash_draft_window_size: 512` para liberar ~300 MB de contextos inactivos del drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQe-9.2G-MLX (este) | 27,85B (cuantizado mixto) | No disponible (validado 4.562 tokens) | Apache 2.0 | MLX safetensors | HF, 0 descargas, 0 likes |
| Muse-Glimmer-1.5-30B (base, Meta) | 30B nominales, 27,85B backbone | No disponible | Apache 2.0 | safetensors | HF |
| GGUF `INT4-Q4_K` oficial de Meta | 30B nominales | No disponible | Apache 2.0 | GGUF | HF |
| Cuantizaciones IQ de `llama.cpp` | 30B nominales | No disponible | Apache 2.0 | GGUF | HF |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría fuera de las referencias que hace el propio autor a los GGUF oficiales e IQ de `llama.cpp`, cuyas cifras no se han verificado de forma independiente.

## Limitaciones y advertencias

- La cuantización media es de ~2,6 bits por peso, con 117 tensores en 2 bits; la perplejidad en WikiText-2 sube de 7,7682 (Q8_0) a 9,8112, lo que implica una degradación de calidad medible que puede afectar a tareas sensibles.
- El artefacto tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-19); no hay validación independiente de los benchmarks reportados.
- La torre de visión está eliminada: no admite entrada de imágenes.
- Los idiomas soportados no están declarados; no se puede asumir cobertura multilingüe.
- Solo funciona en el ecosistema MLX sobre Apple Silicon; no hay soporte para CUDA, vLLM, llama.cpp ni Ollama.
- El rendimiento depende críticamente de ajustes específicos de `oMLX v0.8.7` y del hardware M2 Pro; el autor advierte de regresiones del 37% al 63% si no se aplican los ajustes descritos.
- La licencia Apache 2.0 se hereda del modelo base de Meta; el autor indica que los pesos siguen la licencia upstream de Meta, por lo que conviene revisar el `LICENSE` del repositorio antes de uso comercial.
- No se dispone de información sobre sesgos, datos de entrenamiento ni tasa de alucinación del modelo base.
- Los scripts de arranque y cuantización se distribuyen en el repositorio; el autor indica que no requieren `sudo`, pero no hay auditoría independiente del código.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/PokeBench/Muse-Glimmer-1.5-30B-DFlash2-Mix2-MLX
- oMLX v0.8.7: https://github.com/jundot/omlx/releases/tag/v0.8.7
