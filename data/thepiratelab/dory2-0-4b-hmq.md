# thepiratelab/Dory2.0-4B-HMQ

## Resumen

Dory2.0-4B-HMQ es un checkpoint cuantizado de forma propietaria (HMQ, ABI v2) del modelo NVIDIA Nemotron-Labs Dory2.0-4B en BF16, empaquetado por thepiratelab para inferencia nativa sobre Apple Silicon mediante Metal 4.1 y el motor HeavyMetal. El modelo base es un transformer con capas recurrentes en bucle (*looped transformer*), descrito como `5b6b`, con 52 capas lógicas compuestas por 14 capas de entrada, 24 capas recurrentes que se ejecutan entre 1 y 4 veces según el esfuerzo de razonamiento, y 14 capas de salida.

La relevancia inmediata de este checkpoint está en dos frentes: el empaquetado reduce el peso a 3,362 GiB con cuantización calibrada por Hessian (`5b6b`) manteniendo embeddings, normas y conv1d en BF16, y la arquitectura base expone una ventana de contexto de 262.144 tokens con caché KV paginada en `Q8_0`. Además, incorpora profundidad de razonamiento dinámica (`effort_scales_loops`) y decodificación especulativa nativa `loop_draft`.

El modelo está orientado a generación de texto y conversación en inglés, y su licencia es OpenMDW-1.1. Las mediciones publicadas corresponden a un Apple M5 Max con 128 GB de RAM unificada sirviendo por HTTP con `hm serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory2ForCausalLM: transformer híbrido con capas recurrentes en bucle (looped), 52 capas (14 input + 24 recurrentes con K ∈ {1,2,3,4} + 14 output); GDP Householder Gated Delta Product (H=3, 23 capas), GQA (6 capas) y MLP ReLU² (23 capas) |
| Parametros totales | Nombre comercial "4B" / sufijo "5b6b"; no disponible el desglose exacto de parámetros |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (caché KV paginada Q8_0) |
| Tipos de cuantizacion | HMQ ABI v2 calibrado `5b6b`: `RHT128_LM5_G128` (block-128 Hadamard + LDLQ 5-bit Lloyd-Max), `AFFINE6_G64_T_INLINE` (6-bit en transposición para `down_proj`), `AFFINE6_G64` / `AFFINE8_G64`, y BF16 exacto en embeddings, normas, conv1d y LUT de conditioning de loop |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW-1.1 (hereda la del modelo base NVIDIA) |
| Formato de pesos | HeavyMetal HMQ (`weights.hmq`, 3.610.050.560 bytes), verificado con BLAKE3-256 en `manifest.json` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Dory2 de NVIDIA Nemotron Labs, descrita en el checkpoint como `Dory2ForCausalLM`: un transformer híbrido de 52 capas donde 14 capas de entrada y 14 de salida envuelven un bloque central de 24 capas recurrentes que se aplican K veces (K ∈ {1, 2, 3, 4}). Dentro del bloque se combinan capas GDP (Householder Gated Delta Product con H=3, 23 capas), capas de atención GQA (6 capas) y MLP con activación ReLU² (23 capas). Esta mezcla busca combinar el coste lineal de los mecanismos de estado con la precisión de la atención clásica en un subconjunto de capas.

La cuantización HMQ aplicada por thepiratelab es calibrada con Hessian y emplea esquemas distintos por tipo de tensor: 5 bits con transformada de Hadamard aleatorizada y código Lloyd-Max para mixers y adaptadores de bucle, 6 bits en bloque de 64 para `down_proj` del MLP (alineado de forma que permite decodificación dispersa sin atómicos sobre la activación ReLU²), y 6/8 bits para proyecciones densas y cabeza LM. El checkpoint conserva en BF16 los embeddings, las normas, las conv1d y las tablas de conditioning del bucle.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El checkpoint cuantizado es un derivado de inferencia: no se describe fine-tuning adicional, solo un proceso de cuantización calibrada.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento profundo con profundidad dinámica: `reasoning_effort` (off/low → K=1, medium → K=2, high → K=3, xhigh → K=4) y `output_config.effort` en la API de Anthropic.
- Contexto largo de 262.144 tokens, útil para documentos extensos y sesiones persistentes.
- Decodificación especulativa nativa `loop_draft` (`K_draft=1 → K_target ∈ {3, 4}`) con pool KV de draft privado y anillos de verificación GDP por slot.
- Compatibilidad con APIs OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`) mediante el servidor `hm serve`.
- Activación dispersa en la ruta sparse decode (≈87% de activación vacía con ReLU²), lo que reduce cómputo.
- No se documentan capacidades de visión, audio, tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Asistente de código local en Mac con perfil de razonamiento medio (K=2): el servidor HTTP expone la API compatible con OpenAI y permite invocar `dory2-4b` desde editores y scripts, con ~124 tok/s en Apple M5 Max.
- Razonamiento matemático profundo con `reasoning_effort: "xhigh"` (K=4): peticiones puntuales como demostraciones de irracionalidad de √2, con ~95 tok/s gracias a `loop_draft` (1→4).
- Resúmenes y análisis de documentos extensos: la ventana de 262.144 tokens permite pasar contratos, informes o libros completos sin trocear en una única llamada.
- Chat rápido y de baja latencia con `reasoning_effort: "low"` (K=1): burbujas de ~178 tok/s para interacciones cortas en apps de escritorio sobre Mac.
- Inferencia 100% local en portátil Apple Silicon: el modelo libera la GPU en reposo (0 GiB idle) y despierta en 160 ms, apto para herramientas que arrancan y paran demanda.
- Servicio local compatible con la API de Anthropic: un cliente que ya usa `anthropic-version` contra `/v1/messages` puede apuntar a `http://localhost:8080` sin cambiar su código, ajustando el esfuerzo con `output_config.effort`.
- Evaluación de razonamiento con profundidad controlada: gracias a `effort_scales_loops`, se puede medir el coste/beneficio de K=1..4 sobre la misma consulta sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K, etc.).

Rendimiento medido en el checkpoint (Apple M5 Max, 128 GB, `hm serve` por HTTP):

| Modo / ajuste | Profundidad recurrente | Ruta de ejecución | Throughput HTTP en vivo |
|---|---:|---|---:|
| `reasoning_effort: "off"` / `"low"` | K=1 | GPU-resident burst | 178,5 tok/s |
| Por defecto / `"medium"` | K=2 | GPU-resident burst | 124,6 tok/s |
| `"high"` (OpenAI y Anthropic) | K=3 | `loop_draft` multi-slot (1 → 3) | 100,4 tok/s |
| `"xhigh"` | K=4 | `loop_draft` multi-slot (1 → 4) | 95,3 tok/s |

Otros datos del checkpoint: latencia de auto-wake 160 ms, 0,00 GiB de GPU en reposo, 13,79 GiB de GPU activa con 4.096 páginas L1 `Q8_0` de KV más el pool de draft.

## Requisitos de hardware

- Máquina y sistema: Apple Silicon con macOS 26 o superior y Metal 4.1; requiere HeavyMetal >= v0.3.0. No se documenta despliegue en GPU discretas NVIDIA/AMD ni CPU x86.
- Peso en disco: 3,6 GB (repo), `weights.hmq` de 3.610.050.560 bytes.
- VRAM/GPU activa estimada: 13,79 GiB medidos con 4.096 páginas de KV `Q8_0`; el autor indica que el uso se reduce en Macs con 16–32 GB.
- Reposo: 0,00 GiB de GPU en reposo y 160 ms de latencia de despertar.
- Memoria unificada: se recomienda al menos 16 GB para un uso reducido de caché KV, y 128 GB en las mediciones de referencia (M5 Max).
- Despliegue: servidor `hm serve` (LaunchAgent de HeavyMetal), con APIs OpenAI y Anthropic; no se documenta vLLM, llama.cpp, Ollama ni TGI (el formato `weights.hmq` es propio).
- Throughput esperado: entre 95,3 y 178,5 tok/s según K y modo, medidos en M5 Max.

## Comparativa con modelos similares

| Modelo | Tamaño indicado | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Dory2.0-4B-HMQ (este) | 4B / `5b6b` | 262.144 | en | OpenMDW-1.1 | HMQ (Apple Silicon) | Cuantizado por thepiratelab para Metal 4.1 |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B / `5b6b` | 262.144 | no disponible | OpenMDW-1.1 | safetensors BF16 | Modelo base sin cuantizar; no soporta la ruta HMQ |
| Otros modelos de ~4B en inglés | no disponible | no disponible | no disponible | no disponible | no disponible | No se aportan datos suficientes para comparar |

No hay en la información proporcionada resultados de benchmarks ni otros checkpoints que permitan una comparación numérica de rendimiento. La única comparación directa es contra el modelo base BF16 del que deriva.

## Limitaciones y advertencias

- Solo inglés: no se documenta soporte multilingüe.
- No se reportan benchmarks ni evaluaciones de seguridad; sin MMLU, HumanEval o GSM8K no es posible verificar calidad frente a competidores.
- Riesgo de alucinación no cuantificado: no se publican tasas de error, verificación factual ni procesos de calibración de incertidumbre.
- Confinado a Apple Silicon con Metal 4.1 y macOS 26+: no se puede desplegar en CUDA, Linux ni CPU x86 con este empaquetado.
- Requiere HeavyMetal >= v0.3.0; es un runtime de terceros (repositorio comunitario) y no el ecosistema estándar de inferencia.
- La cuantización es propietaria (`hmq`) y no se garantiza la paridad de calidad con el modelo BF16 original; no se publican evaluaciones de degradación por cuantización.
- Licencia OpenMDW-1.1: es una licencia de modelos abiertos con condiciones; conviene revisar los términos exactos antes de uso comercial.
- El nombre comercial "4B" y el sufijo `5b6b` (5 mil millones de parámetros, 6 mil millones con overhead?) no coinciden con un desglose publicado: tratarlo con cautela en estimaciones de memoria o coste.
- La caché KV en `Q8_0` es una elección fija del runtime, no configurable en el checkpoint.
- No se documenta tool calling, function calling, agentes ni multimodalidad; no asumir esas capacidades.
- Sin garantías de soporte, versión estable ni mantenimiento por parte de NVIDIA: es un derivado de la comunidad.

## Enlaces

- Repo Hugging Face: https://huggingface.co/thepiratelab/Dory2.0-4B-HMQ
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Motor de inferencia HeavyMetal: https://github.com/kacper-daftcode/HeavyMetal
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Manifest con BLAKE3: incluido en el repo (`manifest.json`), con el hash del archivo `weights.hmq` y el campo `content_blake3`
