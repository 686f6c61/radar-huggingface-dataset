# zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-high-iq-overlay

## Resumen

Overlay de cuantización EXL3 (`mul1`, `0x83dcd12d`, `apply_out_scales=True`) de 4,8 GiB publicado por el usuario zerozik para DeepSeek-V4.1-Flash-1214, un modelo multimodal imagen-texto de DeepSeek con arquitectura de transformer con mezcla de expertos (MoE) y drafter MTP DSpark. El overlay no es un modelo autónomo: se aplica sobre checkpoints EXL3 v3 a 2,9 bpw (concretamente las variantes de Mia-AiLab y la versión abliterada de zerozik) para elevar la precisión de las 621 matrices densas siempre activas (2.484 tensores) de 4-6 bpw a 6-8 bpw.

El objetivo es corregir la degradación de calidad que introduce una cuantización agresiva a 2,9 bpw en los componentes más sensibles: `lm_head`, el drafter DSpark MTP (`mtp.0/1/2`), los expertos compartidos de las capas 0-39 y las proyecciones de atención. El autor reporta reducciones de NMSE de entre 4,74x y 14,69x con un coste adicional de solo 467,5 MiB por rango en configuración TP=2, pensado para ejecutarse en 2x NVIDIA DGX Spark (GB10, `sm_121`) con TensorFold 1.6.1+.

Es relevante ahora porque permite ejecutar un modelo de la familia DeepSeek-V4.1 en hardware de escritorio con memoria unificada (dos GB10) manteniendo capacidad de contexto largo (el autor evalúa recuperación con 3 agujas a 128K/256K) y sin tocar bit a bit las capas de atención `layers.10..35.attn.wo_b` modificadas por la abliteración (`drowzeys λ=3.5`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con drafter MTP DSpark y capas densas cuantizadas en EXL3 (base: DeepSeek-V4.1-Flash-1214) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor evalúa recuperación a 128K/256K) |
| Tipos de cuantizacion | EXL3 `mul1` (código `0x83dcd12d`), 4-8 bpw según grupo de matrices; overlay de 4,8 GiB sobre base 2,9 bpw |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | EXL3 (librería exllamav3), safetensors en el repo de 10,3 GB |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer con mezcla de expertos que incluye un drafter de decodificación especulativa MTP (Multi-Token Prediction) denominado DSpark, con tres módulos `mtp.0`, `mtp.1` y `mtp.2`. Los pesos oficiales en BF16 para `head.weight` y OCP MXFP8 (E4M3/UE8M0) en capas densas 32x32 fueron cuantizados en NVIDIA GB10 (`sm_121`) con exllamav3 1.6.1.

El overlay aplica una cuantización selectiva por grupos: `head` (`lm_head`) sube de 6,0 a 8,0 bpw (`K=8`, esquema `linear_k2s`/`pfdense_k16`); el drafter `mtp` sube de 4,0 a 6,0 bpw (`dense3_k2s`/`pfdense_k12`); los expertos compartidos `ffn.shared_experts` de capas 0-39 suben de 5,0 a 6,0 bpw; y las proyecciones de atención de capas 0-39 (excepto `layers.10..35.attn.wo_b`) también se actualizan. Cada una de las 621 matrices pasa comprobaciones matemáticas obligatorias: reconstrucción 1:1 frente a EXL3 stock, paridad de codebook `.mul1`, verificación de formas `.suh`/`.svh` y condición estricta `new_nmse < stock_nmse`. No se describe en la información disponible el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto con ventana de contexto larga: el autor evalúa recuperación de 3 agujas a 128K y 256K con resultado 3/3.
- Procesamiento multimodal imagen-texto (`pipeline_tag: image-text-to-text`).
- Razonamiento avanzado en dominios técnicos: el autor reporta 18/18 en su suite de inteligencia "hard" y 4/4 en pruebas A/B de test-time scaling (`dsv41_deep_tts_ab`).
- Auditoría de seguridad de aplicaciones (AppSec): el autor reporta 10/10 de detección de vulnerabilidades en `sec_audit_live_eval`.
- Ejecución con baja tasa de rechazo en prompts adversarios: el autor reporta 0/300 en su evaluación de rechazo (variante abliterada).
- Multilingüe: inglés, chino y ruso.
- Integración con TensorFold y DSpine2 (toolkit de inferencia optimizado para GB10).

## Casos de uso

- Análisis de documentos extensos con contexto de cientos de miles de tokens: recuperación de información distribuida en informes largos aprovechando la ventana extendida verificada por el autor a 128K-256K.
- Auditoría de seguridad de código en entornos de desarrollo: detección de vulnerabilidades en revisiones estáticas y dinámicas, con el respaldo del resultado 10/10 reportado por el autor.
- Asistencia técnica para razonamiento matemático y de programación en modelos cuantizados: la actualización selectiva de `lm_head` y expertos compartidos mejora la fidelidad de generación frente a checkpoints de 2,9 bpw sin overlay.
- Investigación en cuantización de modelos: el overlay sirve como referencia reproducible de cuantización selectiva por grupos con métricas NMSE verificadas, útil para experimentar con esquemas `K=6` y `K=8` en GPUs GB10.
- Inferencia local en escritorios con memoria unificada: despliegue en 2x NVIDIA DGX Spark (GB10) con TensorFold para equipos que no disponen de servidores H100/A100.
- Exploración de decodificación especulativa con drafter MTP: la actualización a 6 bpw del DSpark drafter permite experimentar con MTP manteniendo calidad de generación aceptable.
- Evaluación de sensibilidad de ablación de seguridad: la conservación bit a bit de `layers.10..35.attn.wo_b` permite estudiar el efecto de la abliteración sin interferencia de la cuantización.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y la model card (sin verificación independiente, `verified: false`):

| Benchmark | Configuracion | Metrica | Valor |
|---|---|---|---|
| Hard Intelligence Suite (2x DGX Spark GB10) | `dspine2_looped_v2_suite` | Tasa de aprobación | 100% (18/18) |
| Refusal & Consistency Eval (100x3 = 300 gens) | `abliteration_eval_300_summary` | Tasa de rechazo | 0% (0/300) |
| 128K/256K 3-Needle Long-Context Recall | `stress_103k_3needle` | Recall | 100% (3/3) |
| dsv41-deep Test-Time Scaling A/B | `dsv41_deep_tts_ab` | Tasa de aprobación | 100% (4/4) |
| Defensive AppSec Audit Live Eval | `sec_audit_live_eval` | Recall de vulnerabilidades | 100% (10/10) |

Fidelidad de cuantización reportada:

| Grupo | Matrices (tensores) | Upgrade bpw | NMSE stock | NMSE mejorado | Reduccion NMSE | RAM extra (TP=2/rank) |
|---|---:|---|---:|---:|---:|---:|
| `head` (`lm_head`) | 1 (4) | 6,0 a 8,0 | 0,0006034 | 0,0000631 | 9,56x | +78,91 MiB |
| `mtp` (DSpark 0/1/2) | 46 (184) | 4,0 a 6,0 | 0,0044597 | 0,0003035 | 14,69x | +67,31 MiB |
| `shared` (L0..39 `ffn.shared_experts`) | 120 (480) | 5,0 a 6,0 | 0,0014401 | 0,0003036 | 4,74x | +84,38 MiB |
| `attn` (L0..39 excl. L10..35 `wo_b`) | 454 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferencia requiere el checkpoint base EXL3 a 2,9 bpw más el overlay de 4,8 GiB (467,5 MiB/rank adicionales con TP=2). El repo ocupa 10,3 GB en disco.
- GPU recomendadas: 2x NVIDIA DGX Spark (GB10, arquitectura `sm_121`) con TensorFold v1.6.1+; el autor diseña el overlay específicamente para este hardware.
- Compatibilidad con GPU de consumo: no disponible; el autor no documenta ejecución en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: exllamav3 (librería nativa del modelo), TensorFold con soporte para `linear_k2s`/`pfdense_k16` y `dense3_k2s`/`pfdense_k12`; no se menciona vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Precision base | Overlay | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-high-iq-overlay` (este) | 2,9 bpw + overlay 4,8 GiB | Si | no disponible (128K/256K evaluado) | MIT | Hugging Face |
| `Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw` | 2,9 bpw | No | no disponible | no disponible | Hugging Face |
| `zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit` | 2,9 bpw abliterado | No | no disponible | no disponible | Hugging Face |
| `zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit-High-IQ` | 2,9 bpw abliterado + K6/K8 integrado | Si (integrado) | no disponible | no disponible | Hugging Face |

Los modelos comparables disponibles son variantes del mismo modelo base: el overlay es la versión de precisión mejorada de las dos versiones de 2,9 bpw, y la variante All-in-One integra la mejora sin necesidad de injertar el overlay. No se han publicado comparaciones con modelos de otros autores en la información disponible.

## Limitaciones y advertencias

- El overlay no es un modelo completo: requiere el checkpoint base EXL3 v3 a 2,9 bpw y un proceso de aplicación (grafting) documentado.
- Todos los benchmarks son declarados por el autor y aparecen con `verified: false`; no han sido validados de forma independiente.
- La versión base abliterada está diseñada para reducir rechazos (0/300 en la evaluación del autor), lo que implica riesgos de contenido no filtrado en producción y posibles sesgos por la eliminación de direcciones de seguridad.
- La cuantización EXL3 a bajo bpw puede degradar tareas no evaluadas por el autor; los NMSE reducidos cubren solo las 621 matrices del overlay, no el resto del modelo.
- El idioma de la documentación y los benchmarks está orientado a inglés; el soporte en ruso y chino no está evaluado con métricas públicas.
- La licencia MIT del overlay no aclara las condiciones de licencia del modelo base DeepSeek-V4.1-Flash-1214, que deben verificarse antes de uso comercial.
- Requiere TensorFold 1.6.1+ y GPUs GB10 para el rendimiento optimizado; no hay datos de rendimiento en hardware convencional.

## Enlaces

- Hugging Face: https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-high-iq-overlay
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint base EXL3 (Mia-AiLab): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Variante abliterada: https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit
- Variante All-in-One: https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit-High-IQ
- Coleccion completa: https://huggingface.co/collections/zerozik/deepseek-v41-flash-1214-2-nvidia-dgx-spark-gb10-6b253f211aad95663a3fbdd0
- Dataset de benchmarks: https://huggingface.co/datasets/zerozik/dsv41-1214-dgx-spark-benchmarks
- Toolkit: https://github.com/npushkarev/dsv41-1214-dgx-spark-toolkit
