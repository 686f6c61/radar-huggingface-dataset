# SergiioB/Qwen3.8-27B-XeBit3.6m

## Resumen

Qwen3.8-27B-XeBit3.6m es una cuantización de precisión mixta del modelo Qwen/Qwen3.8-27B, publicada por el usuario SergiioB. Emplea el formato propietario XeBit (variante `xebit_mixed/1`, layout `xebit_mixed_v1`) con una precisión efectiva de 3.595 bits por peso en el decodificador, y está optimizada específicamente para GPUs Intel Arc Xe2 (arquitectura Battlemage). No es un modelo nuevo: es un checkpoint cuantizado que conserva los pesos lógicos del modelo base de 27B, aunque el contador de parámetros de Hugging Face muestre solo 6.357.031.152 elementos porque el empaquetado `q_pack` agrupa varios pesos de baja precisión en cada `int32`.

La relevancia de esta ficha es doble. Por un lado, documenta un formato de cuantización poco habitual (XeBit) que combina módulos en 4 bits y 3 bits según su sensibilidad, con rotación Hadamard y verificación criptográfica de integridad. Por otro, demuestra que es posible servir un modelo de 27B en GPUs de consumo profesional Intel con 24-32 GB de VRAM, algo que con pesos BF16 sería inviable. El autor reporta que la variante de 3.60 bpw supera a GPTQ-G128 de 4 bits en divergencia KL sobre el conjunto WT2, con un coste de 10.19 GiB de decodificador.

El checkpoint requiere tooling específico: `xe-serve` (v0.2.0+, C++20 nativo) o el plugin `vllm-hf-int4-g16-xpu` (v0.8.0+) sobre vLLM XPU. No es un modelo que funcione con llama.cpp, Ollama o transformers estándar sin adaptaciones. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), cuantizacion post-entrenamiento XeBit mixed |
| Parametros totales | 27B (logicos, modelo base); 6.357.031.152 elementos safetensors empaquetados |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 131.072 tokens configurable via `--max-seq` (por defecto 32.768) |
| Tipos de cuantizacion | XeBit4 (4.255 bpw) en 136 modulos; XeBit3 (3.255 bpw) en 360 modulos; 3.595 bpw efectivo en decodificador |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3.8-27B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado `q_pack` en int32), manifiesto `tensor_sha256_manifest.json` |
| Tamano del repo | 17.8 GB |
| Grupo de cuantizacion | 16 |
| Rotacion | HadAutoNoPerm (`had_seed=101`, `had_block=128` o `64`) |
| Residuos en BF16 | `embed_tokens` + `lm_head` (4.74 GiB), vision tower, norms, pesos MTP |
| Hardware objetivo | Intel Arc Xe2 (Battlemage): Arc Pro B50, B60, B65, B70 |
| Runtime soportado | `xe-serve` v0.2.0+, `vllm-hf-int4-g16-xpu` v0.8.0+ |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer denso de 64 capas con atención lineal en determinados módulos (`linear_attn.out_proj` aparece entre los módulos de alta sensibilidad). La cuantización no reentrena el modelo: aplica GPTQ con grupo de 16 y una asignación de bits por capas basada en sensibilidad. Concretamente, 136 módulos considerados sensibles (capas de frontera L00, L01, L62, L63, todas las `mlp.down_proj` y las `linear_attn.out_proj`) se mantienen en XeBit4 a 4.255 bpw, mientras que los 360 módulos restantes (todas las proyecciones lineales grandes, 496/496 módulos cuantizados) pasan a XeBit3 a 3.255 bpw. Cada grupo de proyecciones fusionadas es homogéneo en bits, lo que simplifica los kernels.

La innovación técnica principal es el esquema de rotación y empaquetado: rotación Hadamard `HadAutoNoPerm` con semilla 101 y bloque de 128 (o 64 cuando la dimensión K no es múltiplo de 128), seguida de empaquetado en int32 y verificación fail-closed mediante `sign_sha256_by_k`. El manifiesto `tensor_sha256_manifest.json` (hash SHA-256 `0f4a666e8cd3969cfd22445728680627f1d21f9e7144fd1a9b56abd3a55b72ec`) cubre los 2.191 tensores, con verificación bit-exacta de los 496 pares empaquetados. Los pesos de embedding, `lm_head`, torre de visión, norms y MTP permanecen en BF16 sin atar (untied). No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO; esos datos corresponden a la model card de Qwen/Qwen3.8-27B, no reproducida aquí.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base Qwen3.8-27B.
- Generación de código: el autor reporta 152.2 tok/s en tareas de código con DFlash-2 en una Arc Pro B70.
- Razonamiento matemático: 107.1 tok/s en tareas de matemáticas con el mismo drafter.
- Modo thinking: el modelo base soporta etiquetas think; el checkpoint conserva los pesos MTP en BF16.
- Capacidades de visión: la torre de visión se mantiene en BF16, por lo que el modelo conserva entrada multimodal.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`) a través de `xe-serve` o vLLM XPU.
- Decodificación especulativa opcional con el drafter DFlash-2 (`SergiioB/Qwen3.8-27B-DFlash2-XeBit4`) y un `lm_head` C-INT4 de 32K.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; depende del modelo base.
- Capacidades de agente multi-paso: no confirmado explícitamente; el contexto de hasta 131.072 tokens lo permite técnicamente.

## Casos de uso

- Servicio de inferencia local en estaciones de trabajo con GPU Intel Arc: desplegar un modelo de 27B en una Arc Pro B70 de 32 GB usando `xe-serve`, con 31.1 tok/s en serie o 152.2 tok/s en código con DFlash-2, sin depender de GPUs NVIDIA.
- Generación de código en pipelines de CI/CD: servir el modelo con la API OpenAI-compatible de `xe-serve` y conectarlo a herramientas de revisión automática de parches, aprovechando el throughput reportado en tareas de código.
- Asistente de documentación técnica con contexto largo: configurar `--max-seq 65536` o `131072` para resumir repositorios o manuales extensos, siempre que la VRAM lo permita (el autor advierte que la ventana se ajusta al presupuesto de memoria).
- Razonamiento matemático asistido: usar el modo con DFlash-2 para tareas de resolución de problemas paso a paso, con 107.1 tok/s medidos en una B70.
- Investigación en cuantización de baja precisión: el checkpoint sirve como referencia reproducible para estudiar el impacto de 3.595 bpw frente a GPTQ-G128 de 4 bits, con métricas KL publicadas y manifiesto de integridad verificable.
- Prototipado multimodal en hardware Intel: al conservar la torre de visión en BF16, permite experimentar con entrada de imágenes en un entorno XPU sin necesidad de un segundo modelo.
- Evaluación de decodificación especulativa: comparar el rendimiento en serie (31.1 tok/s) frente al uso del drafter DFlash-2 (152.2 tok/s en código) para dimensionar infraestructura.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en 1× Intel Arc Pro B70 (32 GB, `bmg_g31`, 230 W), con divergencia KL causal verdadera de 64 capas frente a BF16:

| Formato | Bits/peso | Tamano decodificador | VRAM total @ 4K / 32K | WT2 KL ↓ | WT2 Top-1 ↑ | Code KL ↓ | Rendimiento (`xe-serve` v0.2.0, 1× B70) |
|---|---:|---:|---:|---:|---:|---:|---|
| XeBit4 (GPTQ-G16) | 4.26 bpw | 12.06 GiB | 17.3 / 19.05 GiB | 0.0164 | 95.01% | 0.0897 | 30.5 tok/s serie · 145.2 Code / 109.6 Math con DFlash-2 |
| **XeBit3.6m (este repo)** | **3.60 bpw** | **10.19 GiB** | **15.41 / 17.16 GiB** | **0.0436** | **91.54%** | **0.2370** | **31.1 tok/s serie · 152.2 Code / 107.1 Math con DFlash-2** |
| XeBit3 | 3.26 bpw | 9.23 GiB | 14.45 / 16.20 GiB | 0.0652 | 89.43% | 0.3245 | 30.5 tok/s serie · 145.6 Code / 109.2 Math con DFlash-2 |

El autor afirma que XeBit3.6m supera a GPTQ-G128 de 4 bits estándar (0.0494 WT2 KL / 0.3020 Code KL) con solo 3.60 bpw. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15.41 GiB con contexto de 4K y 17.16 GiB con 32K, incluyendo 1.00 GiB reservados por el driver. El decodificador ocupa 10.19 GiB; los residuos BF16 (`embed_tokens` + `lm_head`) suman 4.74 GiB.
- GPU recomendadas: Intel Arc Pro B60, B65 o B70 (24-32 GB). Verificación real realizada en 1× Arc Pro B70 de 32 GB (`bmg_g31`).
- GPUs de consumo: el modelo no está pensado para GPUs de consumo convencionales (NVIDIA/AMD); requiere el stack Intel Level-Zero y kernels Xe2. En Arc Pro B50 / B60 (`bmg_g21`) es necesario reconstruir el paquete AOT zebin con `HF_INT4_G16_OCLOC_DEVICE=bmg_g21 bash hf_int4_g16_xpu/native/build_kernels.sh`.
- Opciones de despliegue: `xe-serve` v0.2.0+ (binario C++20, más rápido, soporta DFlash-2) o `vllm-hf-int4-g16-xpu` v0.8.0+ dentro de `vllm/vllm-openai-xpu:v0.31.0` con `--quantization xebit` y `HF_INT4_G16_BACKEND=native`.
- Contexto: `--max-seq` configurable en 8192, 16384, 32768, 65536 o 131072; `xe-serve` comprueba el presupuesto de memoria antes de asignar.
- Latencia y throughput: 31.1 tok/s en serie en una B70; 152.2 tok/s en código y 107.1 tok/s en matemáticas con DFlash-2 y `lm_head` C-INT4 de 32K.
- Requisitos de sistema: Linux con runtime de cómputo Intel (`intel-level-zero-gpu` / `libze-dev`), CMake ≥ 3.20, g++ con C++20 y CLI de Hugging Face. Permisos sobre `/dev/dri/renderD128` (grupos `render` y `video`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Hardware | Notas |
|---|---|---|---|---|---|---|
| **Qwen3.8-27B-XeBit3.6m** | 27B (3.60 bpw) | hasta 131.072 | XeBit mixed (3/4 bits) | Apache 2.0 | Intel Arc Xe2 24-32 GB | WT2 KL 0.0436; 152.2 tok/s Code con DFlash-2 |
| Qwen3.8-27B-XeBit4 | 27B (4.26 bpw) | hasta 131.072 | XeBit4 | Apache 2.0 | Intel Arc Xe2 24-32 GB | WT2 KL 0.0164; 145.2 tok/s Code con DFlash-2 |
| Qwen3.8-27B-XeBit3 | 27B (3.26 bpw) | hasta 131.072 | XeBit3 | Apache 2.0 | Intel Arc Xe2 24-32 GB | WT2 KL 0.0652; 145.6 tok/s Code con DFlash-2 |
| GPTQ-G128 4-bit (referencia) | 27B (4 bpw) | no disponible | GPTQ grupo 128 | Apache 2.0 (base) | GPU NVIDIA/AMD | WT2 KL 0.0494; Code KL 0.3020 |

Las tres variantes XeBit comparten el mismo modelo base y tooling; la comparación con GPTQ-G128 procede de las métricas KL publicadas por el autor. No se dispone de comparación con otros modelos de 27B en la información proporcionada.

## Limitaciones y advertencias

- El contador de parámetros de Hugging Face (6.357.031.152) no refleja los 27B lógicos; puede inducir a error si se usa para dimensionar infraestructura.
- Requiere hardware Intel Arc Xe2 y tooling específico (`xe-serve` o el plugin vLLM XPU); no funciona con llama.cpp, Ollama, TGI ni transformers estándar.
- La cuantización a 3.595 bpw introduce degradación medible: WT2 KL 0.0436 y Code KL 0.2370 frente a 0.0164 y 0.0897 de XeBit4. En tareas de código la pérdida es notable (Top-1 WT2 cae de 95.01% a 91.54%).
- El autor no documenta sesgos del modelo base ni evaluación de alucinación; deben asumirse los del Qwen3.8-27B original.
- Idiomas soportados no declarados en la model card de esta cuantización; dependen del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el formato XeBit y los kernels asociados dependen de repositorios del autor (`xe-serve`, `vllm-hf-int4-g16-xpu`) cuya licencia y mantenimiento no se detallan en la información disponible.
- El rendimiento reportado (152.2 tok/s en código) depende del drafter DFlash-2 y de un `lm_head` C-INT4 específico; sin ellos el throughput cae a 31.1 tok/s.
- El contexto máximo práctico está limitado por la VRAM: 131.072 tokens puede no caber en GPUs de 24 GB.
- El modelo tiene 42 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (diciembre de 2026) sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen3.8-27B-XeBit3.6m
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash-2: https://huggingface.co/SergiioB/Qwen3.8-27B-DFlash2-XeBit4
- Runtime `xe-serve`: https://github.com/SergiioB/xe-serve
- Plugin vLLM XPU: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- Imagen vLLM XPU: `vllm/vllm-openai-xpu:v0.31.0` (no se proporciona URL directa)
