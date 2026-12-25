# Quat3rnion/Hy4.1-Flash-INT4-Halogen-Loom

## Resumen

Hy4.1-Flash-INT4-Halogen-Loom es una conversión de precisión mixta del modelo tencent/Hy4.1-flash, empaquetada por el usuario Quat3rnion para el runtime Halogen (versión 0.24.1) sobre AMD Strix Halo (gfx1151, 128 GiB de memoria unificada). No es un checkpoint de Transformers ni un GGUF: es un paquete específico del ecosistema Loom 0.3.0 con pesos INT4 de grupo 128, Q4_0, representaciones trellis de 12 bits (`LDS12-HT5`), cabezal especulativo DFly2.1 y tablas Engram de n-gramas respaldadas por fichero.

El modelo base es un transformer MoE con atención MLA (Multi-head Latent Attention) y 41 capas de expertos enrutados (512 expertos por capa, top-16), lo que lo sitúa en la categoría de modelos de lenguaje de gran escala orientados a generación de texto. El paquete ocupa 206 GiB en disco y 91,2 GiB residentes en RAM, y está diseñado para ejecutarse en el hardware integrado de Strix Halo con velocidades de decodificación en torno a 31,7 t/s y prefill superior a 1.000 t/s.

Su relevancia actual es doble: por un lado, demuestra una metodología de cuantización mixta muy agresiva sobre un MoE de gran tamaño manteniendo pérdida de perplejidad mínima (-0,400 % frente al INT4 de referencia); por otro, es un ejemplo de despliegue local de modelos de cientos de miles de millones de parámetros en hardware de consumo de gama alta con memoria unificada, fuera del ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (Multi-head Latent Attention), 41 capas de expertos, más tablas Engram y cabezal especulativo DFly2.1 |
| Parametros totales | No disponible (el paquete ocupa 206 GiB en disco; 91,2 GiB residentes en RAM) |
| Parametros activos | No disponible (top-16 de 512 expertos por capa) |
| Longitud de contexto | No disponible de forma directa; `prefill_capacity=8192` por defecto y pruebas validadas hasta 47,1K tokens |
| Tipos de cuantizacion | INT4 grupo-128 (expertos), Q4_0 (dense, atención, lm_head, DFly2.1), LDS12-HT5 (trellis Hadamard 12 bits), BF16/F32 (normas, router, iHC, attn_kv_a) |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license-1.0 (Tencent-Hy-License-1.0) |
| Formato de pesos | safetensors (empaquetado Loom 0.3.0, no compatible con Transformers ni GGUF) |

## Arquitectura y entrenamiento

El modelo base combina un transformer de mezcla de expertos con atención de latente multi-cabeza (MLA), 41 capas con 512 expertos enrutados por capa y enrutamiento top-16. Sobre esa base, el paquete añade tres componentes propios del ecosistema Loom: tablas Engram de n-gramas (118 GiB en disco, respaldadas por fichero con lectura indirecta vía `experimental.hal.file.read_indirect`, con 0 GiB de RAM residente), un cabezal especulativo DFly2.1 de borrador en bloque (`draft_depth=7`, emparejado con un anillo de carry de 6-gramas) y pesos pre-tiled n16 en BF16 para GEMMs de prefill por encima de T=17.

La cuantización es mixta y jerárquica. Los expertos se almacenan en INT4 con grupo 128 en disposición tile-major simétrica coalescida (`experts_{01_10,11_20,21_30,31_41}.safetensors`, 74 GiB). Las capas densas y de atención se dividen entre Q4_0 y el esquema LDS12-HT5 basado en trellis Hadamard de 12 bits con decodificación Exact-Viterbi, aplicado a `kv_b_k`, `kv_b_v`, `routed_down`, `routed_up`, `attn_q_a`, `idx_q` y proyecciones de Engram. Las normas RMSNorm, los pesos de router, `attn_kv_a`, `idx_k`, `idx_head_w` y las compuertas iHC se conservan en BF16/F32. El `token_embd.weight` va en BF16 y el `lm_head` en Q4_0. Para el prefill se mantiene un fichero adicional pre-tiled en BF16 (12 GiB) que permite operaciones GEMM a 46,2 TF/s sobre el runtime Halogen.

No se detalla en la información disponible el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO); sí se indica que los pesos provienen de la cuantización oficial calibrada de tencent/Hy4.1-flash-INT4.

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa (DFly2.1) de borrador en bloque.
- Razonamiento y matemáticas (la evaluación BetterBench cubre `reasoning` y `math`).
- Generación y edición de código (evaluada en `code` y `file_edit`).
- Generación de JSON estructurado (`json` en BetterBench).
- Exposición de Engram: tablas de n-gramas que actúan como memoria externa respaldada por fichero sin consumo de RAM residente.
- Recuperación de clave en contexto (`PASSKEY-51829` evaluado como `exact PASS` entre 4K y 24K).
- Caché de prefijo y caché en disco (`prefix_cache_capacity=2`, ~18,6 MB más 16,9 KB/token por checkpoint; persistencia con `HALOGEN_CACHE_DISK_GIB=64`).
- Soporte multilingüe: no disponible en la información proporcionada.
- Modo de pensamiento / etiquetas think: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (pipeline `text-generation`).
- Concurrencia batched: mediciones de referencia con C1=29,8, C2=39,4, C4=52,8 y C8=53,0 t/s agregados.

## Casos de uso

- Copiloto de código en local: el modelo evalúa bien en `code` (32,5 t/s) y `file_edit` (36,0 t/s) bajo BetterBench `--quick`. Integrado en un servidor `halogen-flash-server` en `127.0.0.1:8731`, expone una API local que un IDE o un pipeline de CI/CD puede consumir sin salir del host Strix Halo.
- Edición de repositorios con contexto largo: la caché de prefijo y la capacidad de prefill (`prefill_capacity=8192`, con `PASSKEY` exacto hasta 24K) permiten reutilizar prefijos de un repositorio o base de código entre peticiones, reduciendo el coste por consulta.
- Generación de JSON estructurado en pipelines de datos: la medición `json 33,6 t/s` lo hace adecuado como transformador de registros o extractor de campos en trabajos por lotes que ejecutan el servidor en local.
- Recuperación de contexto largo para análisis documental: la ventana práctica supera los 47K tokens (cold prefill de 47,1K a 940,6 t/s), permitiendo pasar documentos extensos completos sin truncar.
- Evaluación de cuantizaciones INT4 para investigación: el paquete sirve como referencia reproducible de la metodología LDS12-HT5 y Q4_0 con métricas publicadas de `PPL`, `Top-1`, `Top-5` y `KL` frente al INT4 oficial, útil para estudiar el impacto de esquemas trellis en MoEs.
- Memoria externa de gran capacidad con Engram: las tablas de n-gramas respaldadas por fichero (118 GiB) permiten disponer de memoria de patrones largos sin ocupar RAM, útil en aplicaciones de autocompletado o recuperación de frases frecuentes sobre dominio específico.
- Servicio concurrente de baja concurrencia: las cifras C1–C8 (29,8 a 53,0 t/s agregados) permiten atender a varios clientes internos simultáneos en un único equipo Strix Halo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PPL (decodificacion vs stock Hy4.1-flash-INT4 BF16 dense/kv_b/lm_head) | 75,857 con ΔPPL = -0,400 % |
| Top-1 | 87,50 % |
| Top-5 | 100,0 % |
| KL mediana / media | 0,0496 / 0,4491 (98,13 % de masa) |
| PASSKEY-51829 exacto | PASS entre 4K y 24K |
| Prefill 4K | 1.023,6 t/s |
| Prefill 8K | 1.020,5 t/s |
| Prefill 16K | 1.014,0–1.017,2 t/s |
| Prefill 24K | 1.001,1–1.008,6 t/s |
| Prefill frio 11,8K / 23,5K / 47,1K | 966,4 / 967,2 / 940,6 t/s |
| BetterBench `--quick` (temp=0,7, cold nonce, draft_depth=7) combinado single-stream | 31,7 t/s |
| BetterBench por categoria (file_edit / json / code / math / reasoning) | 36,0 / 33,6 / 32,5 / 32,2 / 30,3 t/s |
| Concurrencia agregada C1 / C2 / C4 / C8 | 29,8 / 39,4 / 52,8 / 53,0 t/s |
| GEMM de prefill (pesos pre-tiled n16, T>=17) | 46,2 TF/s |

Las métricas fuerzan la comparación frente a `tencent/Hy4.1-flash-INT4` (no frente a benchmarks académicos como MMLU, HumanEval o GSM8K). No hay cifras publicadas de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el paquete ocupa 206 GiB en disco, de los cuales 91,2 GiB residen en RAM al cargar. Las tablas Engram (118 GiB) no se cargan en memoria y deben permanecer en NVMe local.
- Hardware objetivo: AMD Strix Halo con gfx1151 (Ryzen AI Max "Halo") y 128 GiB de memoria unificada. Es el único hardware validado en la documentación.
- GPU dedicadas (NVIDIA A100, H100, RTX 4090): no soportadas; el paquete depende del runtime Halogen y de las primitivas AMD ROCm. No es portable directamente a CUDA.
- Consumidor: no cabe en GPUs de consumo discreta (16-24 GiB) ni en portátiles \<=64 GiB por el perfil de 91,2 GiB residentes.
- Despliegue: imagen `ghcr.io/peonist-ai/halogen-flash-server:0.24.1` lanzada con Docker sobre `/dev/kfd` y `/dev/dri`; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: se recomienda NVMe local para las tablas Engram (118 GiB); el directorio del paquete puede montarse en solo lectura (`:ro`).
- Caché: `prefix_cache_capacity=2` activa por defecto (~18,6 MB más 16,9 KB/token por checkpoint); con `HALOGEN_CACHE_DISK_GIB=64` se persiste entre reinicios.
- Latencia y throughput: prefill >1.000 t/s entre 4K y 24K (964 a 940,6 t/s en frío hasta 47,1K), decodificación single-stream 31,7 t/s y hasta 53,0 t/s agregados con C8.

## Comparativa con modelos similares

| Modelo | Naturaleza | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quat3rnion/Hy4.1-Flash-INT4-Halogen-Loom | Paquete Loom cuantizado mixto de Hy4.1-flash para Halogen/Strix Halo | prefill_capacity 8.192, validado a 47,1K | 31,7 t/s single, 53,0 t/s C8, prefill ~1.000 t/s | tencent-hy-license-1.0 | HF, 206 GiB en disco; runtime propietario |
| tencent/Hy4.1-flash-INT4 | Cuantizacion oficial INT4 calibrada del mismo modelo base | No disponible | No disponible (referencia de la comparativa de calidad) | tencent-hy-license-1.0 | HF; pesa como referencia PPL/Top-1/Top-5 |
| tencent/Hy4.1-flash | Modelo base sin cuantizar | No disponible | No disponible | tencent-hy-license-1.0 | HF (base_model) |
| Otros MoE abiertos de escala comparable (p. ej. DeepSeek-V3, Qwen3 MoE, Llama 4) | Modelos de referencia de la categoria | No disponible en la informacion | No comparable directamente por ausencia de cifras publicadas del modelo | Distintas por modelo | No disponible como comparativa detallada |

La tabla refleja las alternativas mencionadas en la documentación del propio paquete (Hy4.1-flash, Hy4.1-flash-INT4). El fichero `tencent/Hy4.1-flash-INT4` se referencia como punto de partida cuantizado, pero la información proporcionada no incluye tablas de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan una comparativa numérica directa con otros MoEs, por lo que se indica "no disponible".

## Limitaciones y advertencias

- El paquete no es un checkpoint de Transformers ni GGUF: requiere el runtime Halogen 0.24.1 y los drivers ROCm de gfx1151. No funciona en CUDA ni en CPU sin el runtime propietario.
- Licencia `Tencent-Hy-License-1.0` (etiqueta "other" en Hugging Face): hay que revisar `TENCENT-HY-LICENSE.txt` antes de cualquier uso comercial.
- El titulo de la ficha y la documentación insisten en que no es un paquete de propósito general: es una conversión de precisión mixta para un objetivo de hardware concreto.
- Requisitos de disco y almacenamiento elevados (206 GiB; 118 GiB de Engram en NVMe local). No se puede servir desde un SSD externo lento sin degradar el acceso a las tablas Engram.
- Calidad: la cuantización INT4 + LDS12-HT5 introduce una pérdida medible (ΔPPL -0,400 %, KL media 0,4491). Es aceptable frente al INT4 oficial pero no equivale al modelo base en BF16.
- La evaluación publicada cubre BetterBench `--quick` y PASSKEY; no hay benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones frente a otros modelos, por lo que no se puede validar el rendimiento en tareas generales.
- Sesgos: no disponible.
- Idiomas: no disponible. No se documenta soporte multilingüe.
- Riesgo de alucinación: inherente al modelo base; no se reportan mediciones específicas de fidelidad factual.
- Etiquetas think: no disponible su comportamiento en este paquete.
- La caché de prefijo reside en memoria por defecto (~18,6 MB más 16,9 KB/token por checkpoint); sin configurar `HALOGEN_CACHE_DISK_GIB`, no se conserva entre reinicios.
- El autor del repo no publica número de descargas ni "likes" (0/0) en la fecha de creación: es un paquete recién publicado, por lo que la madurez y el soporte de la comunidad no están contrastados.
- El proyecto `peonist-ai/textiles` es la fuente de referencia del programa; conviene seguir sus actualizaciones por si cambia el formato Loom.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quat3rnion/Hy4.1-Flash-INT4-Halogen-Loom
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Cuantizacion base: https://huggingface.co/tencent/Hy4.1-flash-INT4 (revision 2e1120e7a523a05f1092f066e565e0b55c6e887b)
- Licencia: https://huggingface.co/Quat3rnion/Hy4.1-Flash-INT4-Halogen-Loom/blob/main/TENCENT-HY-LICENSE.txt
- Repositorio del programa: https://github.com/peonist-ai/textiles (`programs/Quat3rnion/hy41-flash`)
- Imagen del servidor: `ghcr.io/peonist-ai/halogen-flash-server:0.24.1`
