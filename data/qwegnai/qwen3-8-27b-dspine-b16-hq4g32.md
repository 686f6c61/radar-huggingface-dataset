# qwegnai/Qwen3.8-27B-DSpine-b16-hq4g32

## Resumen

`qwegnai/Qwen3.8-27B-DSpine-b16-hq4g32` es un paquete de pesos cuantizados en formato propietario `QWP1` de un modelo borrador (drafter) de decodificación especulativa denominado DSpine-b16, derivado de `tencent/Qwen3.8-27B-DSpine-b16`. Lo publica el usuario `qwegnai` dentro del ecosistema de su propio runtime, Qwegn, orientado a Apple Silicon y Metal 4. No es un modelo generativo generalista: su función es proponer bloques de tokens candidatos que el modelo objetivo `Qwen3.8-27B` verifica después, acelerando la decodificación autorregresiva.

El artefacto ocupa 1,46 GiB en un único fichero `model.qwp` con 67 tensores, cuantizados en INT4 con grupo de 64 y activaciones INT8 (`Tile16_W4A8_G64`, RTN), más 31 tensores en BF16 para el codebook de prefijo seleccionado, los pesos del puente y las normalizaciones. El paquete está pensado para emparejarse con `qwegnai/Qwen3.8-27B-QWP_4` y obtener paridad bit-exacta frente a la decodificación serial del objetivo. Su relevancia es práctica: en las mediciones publicadas por el autor sobre un Apple M5 Max, el par completo pasa de 24,20 a 58,39 tokens por segundo en contexto de 2K, con una tasa de aceptación del 62,2 % y una latencia por paso de borrador y verificación de 56 ms.

Es importante señalar que este repositorio no contiene un modelo utilizable fuera de Qwegn: no hay safetensors, GGUF ni MLX, y no puede cargarse en vLLM, llama.cpp, Ollama o TGI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `DSpineDraftModel` sobre base `qwen3`: drafter block-causal de 5 capas, `block_size = 16`, 5120 de dimensión oculta, 17408 intermedios, GQA con 32 cabezas Q y 8 KV, vocabulario de 248.320, puente de código de prefijo seleccionado y cola de refinamiento serial con `topK = 16` |
| Parámetros totales | no disponible (el paquete cuantizado pesa 1,46 GiB y contiene 67 tensores; el recuento de parámetros no se publica) |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | ventana deslizante de 8.192 tokens en el drafter; `max_position_embeddings = 262.144`; borradores de `B = 2..16` bloques para el objetivo |
| Tipos de cuantización | `Tile16_W4A8_G64` RTN: INT4 afín con grupo de 64 y activaciones INT8, `clip_search = false`; 36 proyecciones `w4a8_g64` y 31 tensores BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de `tencent/Qwen3.8-27B-DSpine-b16`) |
| Formato de pesos | `QWP1` (`model.qwp` + `manifest.json`), contenedor propietario de Qwegn; no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa de tipo block-causal: genera propuestas de hasta 16 tokens por bloque que el modelo objetivo valida en paralelo. Consta de 5 capas con dimensión oculta de 5120, anchura intermedia de 17408, atención GQA (32 cabezas de consulta y 8 de clave-valor) y un vocabulario de 248.320 tokens heredado del objetivo. Un puente de código de prefijo seleccionado conecta el drafter con el espacio de representaciones del modelo objetivo, y una cola de refinamiento serial con `topK = 16` corrige las propuestas antes de la verificación.

La cuantización aplicada es RTN (round-to-nearest) en base estándar, con bloques de 16 y grupo de 64, activaciones INT8 y búsqueda de recorte desactivada (`clip_search = false`). El paquete conserva 31 tensores en BF16 para el codebook, el puente y las normalizaciones, lo que explica que el fichero pese 1,46 GiB en lugar de un cuarto de los parámetros nominales. No se dispone de información sobre el corpus de entrenamiento, el número de tokens, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento. El autor indica que la decodificación con este paquete es bit-exacta frente a la decodificación serial del objetivo (`sha=f02cfbdbfe153899`), con cero asignaciones estables y cero fallos de PSO tras el congelado.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa en bloques de hasta 16 posiciones, con `B = 2..16` bloques por paso.
- Refinamiento serial de propuestas mediante cola `topK = 16` antes de la verificación por el modelo objetivo.
- Emparejamiento bit-exacto con `qwegnai/Qwen3.8-27B-QWP_4`, lo que garantiza que el resultado greedy coincide con la decodificación serial.
- Ventana deslizante de 8.192 tokens para el drafter, suficiente para contextos cortos y medios durante la especulación.
- Integración nativa en Qwegn como backend `--mtp-backend dspine` con `--dflash-draft-pack`, con servidor compatible OpenAI, Anthropic y Ollama, y REPL interactivo.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento por sí mismo: esas capacidades residen en el modelo objetivo `Qwen3.8-27B`.

## Casos de uso

- Aceleración de inferencia local en Mac: emparejar este drafter con `Qwen3.8-27B-QWP_4` en Qwegn para multiplicar el throughput de decodificación. En las mediciones del autor sobre M5 Max, el par pasa de 24,20 a 58,39 tok/s en contexto de 2K, con picos de 161,8 tok/s.
- Servidor compatible OpenAI/Anthropic/Ollama en estación de trabajo Apple Silicon: `qwg serve` con `--mtp-backend dspine --mtp-drafts 5` expone el modelo objetivo con especulación activada sin cambiar el código cliente.
- REPL interactivo para desarrollo: `qwg repl --model Qwen3.8-27B-QWP_4 --kv-mode q4 --mtp-backend dspine --mtp-drafts 7` reduce la latencia percibida en sesiones de chat técnico con contexto moderado.
- Evaluación de decodificación especulativa: el paquete sirve como referencia reproducible para medir tasa de aceptación (62,2 % en la configuración publicada) y latencia por paso (56 ms) frente a configuraciones anteriores como `HQ4_G32`.
- Prototipado de pipelines de generación con presupuesto de memoria ajustado: el drafter añade solo 1,46 GiB de memoria unificada frente a los 17,47 GiB del objetivo, con un delta de huella de -0,87 GiB respecto al par anterior.
- Investigación sobre cuantización W4A8 con bloques de 16 y grupo de 64 en Metal 4: el paquete permite comparar kernels INT8 NAX de Apple10 (M5 y posteriores) frente a configuraciones previas en tareas de decodificación especulativa.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en un Apple M5 Max (`Mac17,6`, CPU de 18 núcleos, GPU Apple10 NAX de 40 núcleos, 128 GB de memoria unificada, 585 GB/s de DRAM, 950 GB/s de SLC, macOS 26.2+), con A/B intercalado, `ctx2k`, `T=0`, KV en `q4`, `--no-load-vision` y `allocs=0`:

| Métrica | Par anterior `HQ4_G32` | Par `Tile16_W4A8_G64` RTN (este paquete) | Ganancia |
|---|---|---|---|
| Throughput de decodificación emparejado (2K) | 24,20 tok/s | 58,39 tok/s (pico 161,8 tok/s) | +141,3 % (2,41×) |
| Tasa de aceptación | 52,4 % | 62,2 % | +9,8 pp |
| Latencia por paso de borrador y verificación | 119 ms/paso | 56 ms/paso | -52,9 % |
| Delta de huella | línea base | -0,87 GiB | Menor huella en memoria unificada |
| Paridad greedy frente al objetivo serial | — | Bit-exacta (`sha=f02cfbdbfe153899`) | 0 asignaciones estables, 0 fallos de PSO |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es coherente con la naturaleza de drafter del modelo.

## Requisitos de hardware

- Memoria unificada: 1,46 GiB para el drafter más 17,47 GiB para el objetivo `Qwen3.8-27B-QWP_4`, es decir, unos 19 GiB en total, más el overhead de KV en `q4`.
- Plataforma: Apple Silicon `M1`–`M6` con macOS 26.2+ recomendado; los kernels Metal 4 INT8 NAX se ejecutan en `Apple10` (M5 y posteriores).
- No cabe en GPU de consumo x86 ni en GPUs NVIDIA: el formato `QWP1` solo lo carga el runtime Qwegn en Metal.
- Despliegue: únicamente Qwegn `v0.56.0+` (build de `master` con kernels `Tile16_W4A8_G64`). No hay soporte en vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: 56 ms por paso de borrador y verificación y 58,39 tok/s emparejados en M5 Max con 128 GB; el rendimiento variará según chip, memoria y temperatura.
- Descarga: `hf download qwegnai/Qwen3.8-27B-DSpine-b16-QWP_4 --local-dir ~/.qwg/models/Qwen3.8-27B-DSpine-b16-QWP_4` o `qwg pull qwegnai/Qwen3.8-27B-DSpine-b16-QWP_4`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño del paquete | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `qwegnai/Qwen3.8-27B-DSpine-b16-hq4g32` (este) | Drafter DSpine-b16 cuantizado `Tile16_W4A8_G64` | 1,46 GiB | Ventana deslizante 8.192; `max_position_embeddings` 262.144 | 58,39 tok/s emparejados, 62,2 % de aceptación en M5 Max | Apache-2.0 | Solo Qwegn en Apple Silicon |
| `tencent/Qwen3.8-27B-DSpine-b16` | Drafter DSpine-b16 original sin cuantizar | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face, formato original |
| `qwegnai/Qwen3.8-27B-QWP_4` (`HQ4_G32`) | Objetivo Qwen3.8-27B en QWP1, configuración previa | 17,47 GiB (objetivo) | no disponible | 24,20 tok/s emparejados con el drafter anterior | Apache-2.0 | Solo Qwegn en Apple Silicon |
| `qwegnai/Qwen3.8-27B-QWP_4` (`Tile16_W4A8_G64`) | Objetivo Qwen3.8-27B en QWP1, configuración actual | 17,47 GiB (objetivo) | no disponible | 58,39 tok/s emparejados con este drafter | Apache-2.0 | Solo Qwegn en Apple Silicon |

No se dispone de datos de otros drafters comparables (EAGLE, Medusa, MTP nativo) en la información proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo autónomo: sin el objetivo `Qwen3.8-27B-QWP_4` y el runtime Qwegn no produce texto utilizable.
- Formato propietario `QWP1`: no es safetensors, GGUF ni MLX, y no puede cargarse en vLLM, llama.cpp, Ollama, TGI ni MLX. La portabilidad fuera de Qwegn es nula.
- Dependencia de plataforma: requiere Apple Silicon con macOS 26.2+ y Qwegn `v0.56.0+`; los kernels INT8 NAX solo se aprovechan en `Apple10` (M5 y posteriores).
- Ventana deslizante de 8.192 tokens en el drafter: en contextos muy largos la especulación puede degradarse, aunque el objetivo soporte hasta 262.144 posiciones. El autor indica que este drafter no tiene sidecar LSA.
- Las mediciones de rendimiento proceden de una única configuración (M5 Max de 128 GB, `ctx2k`, `T=0`, KV en `q4`) y variarán con chip, memoria y temperatura.
- Licencia Apache-2.0 heredada del modelo base; el crédito del drafter corresponde a los autores originales de `tencent/Qwen3.8-27B-DSpine-b16`. No se documentan restricciones adicionales de uso comercial, pero tampoco se detallan obligaciones de atribución más allá de la licencia.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática del drafter; estas propiedades dependen del modelo objetivo.
- Repositorio con 146 descargas y 0 likes en el momento de la consulta: ecosistema muy reducido y poca validación externa de las cifras publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-27B-DSpine-b16-hq4g32
- Modelo base: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Objetivo emparejado: https://huggingface.co/qwegnai/Qwen3.8-27B-QWP_4
- Runtime Qwegn: https://github.com/qwegnai/qwegn
