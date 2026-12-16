# pually1720/Swift-Qwen4-Omni-35B-A4.7B-JP-GGUF

## Resumen

Swift-Qwen4-Omni-35B-A4.7B-JP-GGUF es una cuantización GGUF multimodal ("any-to-any") derivada de `ukisai/Swift-Qwen4-35B-A3B`, un modelo Mixture-of-Experts de Qwen4 con enrutamiento nativo `top_k = 16` (etiquetado como A4.7B, es decir, unos 4.7B parámetros activos sobre un total de 35B). El autor, `pually1720`, publica una versión v2 que añade entrenamiento de refuerzo verificable online (RLVR-GRPO, 120 pasos con G=4 rollouts), una destilación KL pura de 500 pasos en dos perfiles de cuantización (`ScaleQAD × RCO v2`) y un paquete multimodal `Strata-Omni` con visión de imagen, vídeo 3D de 64 fotogramas y audio a 16 kHz.

El modelo está orientado al mercado japonés (etiquetas `ja` y `en`) y se distribuye bajo licencia Apache 2.0 en formato GGUF para `llama.cpp`. Su rasgo técnico más distintivo es una tabla PLE (per-layer token embedding) de 160M filas y 20.5B valores que permanece congelada y puede enlazarse externamente en precisión BF16 desde SSD NVMe sin ocupar VRAM adicional, lo que permite reducir el peso del tronco a 12.46–14.88 GiB manteniendo calidad de recuperación léxica.

Es relevante ahora porque demuestra un patrón de despliegue poco común: cuantizaciones agresivas (2.98–3.56 BPW) compensadas con una tabla de embeddings externa sin pérdida, más un LoRA creativo desacoplable de 31.9 MiB intercambiable en caliente vía `POST /lora-adapters`. Conviene señalar que el propio autor reconoce que, en precisión bruta de código, matemáticas y conocimiento, la versión base sin modificar (`top_k=8`) supera a esta v2 entre 4.5 y 8.0 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen4) con enrutamiento `top_k = 16`, MTP (`blk.40`) y tabla PLE congelada; paquete multimodal `Strata-Omni` (ViT de imagen de 27 capas, V-JEPA 2 de vídeo 3D a 64 fotogramas, audio Qwen3-Omni a 16 kHz) |
| Parametros totales | 35B (según nomenclatura del modelo base `Swift-Qwen4-35B-A3B`; recuento no verificado) |
| Parametros activos | ~4.7B (etiquetado A4.7B con `top_k = 16`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: `ScaleQAD-RCO-trunk` (3.56 BPW, 14.88 GiB), `12G-Ultra-trunk` (2.98 BPW, 12.46 GiB), `IQ4_XS-trunk`, `Q3_K_M-trunk`, `IQ3_XS-trunk`; PLE externa en BF16 (38.15 GiB), Q8_0 (20.27 GiB) o IQ4_NL (10.73 GiB) |
| Idiomas soportados | Japonés (`ja`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (`llama.cpp`); LoRA opcional `Creative-LoRA-r32-v2.gguf` (31.9 MiB) |

## Arquitectura y entrenamiento

El modelo parte de `ukisai/Swift-Qwen4-35B-A3B` y aplica tres bloques de entrenamiento adicionales. Primero, un ajuste de enrutamiento a `top_k = 16` con adaptación de norma residual ("Hyper-Connection"), documentado en `arXiv:2612.13386`. Segundo, un ciclo de RLVR-GRPO online con seis pilares verificables: 120 pasos, G=4 rollouts paralelos y 80 actualizaciones de gradiente sobre tests unitarios ejecutables de Python en japonés e inglés, matemáticas simbólicas, `JA-IFEval` programático, verificación de `<tool_call>` tipado y eliminación de compuestos técnicos en chino en dos niveles. Tercero, una destilación KL pura de 500 pasos sin duplicados (`0.90 * Top-128 Teacher KL + 0.10 * CE`, 1.0 época sobre 500 secuencias únicas) en dos perfiles de cuantización, que redujo la KL de validación Top-128 de 0.28684 a 0.16369 (-42.9%) en `ScaleQAD-RCO 3.56 BPW` y de 0.39401 a 0.18599 (-52.8%) en `12G-Ultra 2.98 BPW`.

A ello se suma un re-alineamiento específico del módulo MTP (`blk.40`) con `top_k=16` (100 pasos de KL Top-64, con un 88.61% de coincidencia Top-1 en el borrador) y una matriz de importancia `imatrix` en CUDA a BF16 completo en 24 fragmentos, con cobertura de expertos del 98.4%–99.6%. La tabla PLE (`per_layer_token_embd.weight`, 20.5B valores) permanece 100% congelada en todas las etapas, lo que garantiza compatibilidad directa con los shards PLE del modelo upstream. El paquete multimodal `Strata-Omni` (`SVE1`) añade codificadores de imagen, vídeo y audio.

## Capacidades

- Generación de texto en japonés e inglés con modo agente.
- Razonamiento multimodal "any-to-any": imagen (ViT de 27 capas), vídeo 3D de 64 fotogramas (V-JEPA 2) y audio de 16 kHz (voz y música, Qwen3-Omni).
- Soporte de tool calling con verificación de `<tool_call>` tipado incluida en el entrenamiento RLVR.
- Ejecución de código Python y razonamiento matemático simbólico, reforzados mediante tests unitarios ejecutables y matemáticas simbólicas verificables.
- Seguimiento de instrucciones con formato estricto (`JA-IFEval` programático).
- Decodificación especulativa mediante MTP (`blk.40`) re-alineado, con un 88.61% de coincidencia Top-1 en el borrador.
- Modo creativo opcional mediante `Creative-LoRA-r32-v2.gguf`, desactivado por defecto e intercambiable en caliente (~10 ms) con `POST /lora-adapters`; el autor reporta 4/4 de no rechazo en romance para adultos y 4/4 de rechazo en daño severo.
- Capacidad de reducción de fuga de compuestos técnicos en chino dentro de respuestas en japonés (de 1.6% a 0.4%/0.0% en MGSM-JA).

## Casos de uso

- Atención al cliente en japonés: el modelo gestiona conversaciones multi-turno con detección de intención y tool calling verificado, lo que permite conectar con sistemas de ticketing o CRM mediante `<tool_call>` tipado y reducir respuestas fuera de idioma gracias al entrenamiento anti-fuga de compuestos en chino.
- Asistente multimodal de soporte técnico: con el paquete `Strata-Omni` puede recibir una captura de pantalla o un vídeo corto de 64 fotogramas del fallo y un clip de audio del usuario describiendo el problema, y devolver un diagnóstico en japonés o inglés.
- Generación y revisión de código en pipelines de CI/CD: el modelo ejecuta HumanEval con un 87.80% de `pass@1` en el perfil `ScaleQAD-RCO-trunk`, suficiente para tareas de autocompletado, generación de tests y revisión asistida integradas como servicio local con `llama-server`.
- Razonamiento matemático en japonés: MGSM-JA con un 80.00% de coincidencia exacta en el perfil de 3.56 BPW, útil para tutores educativos o calculadoras explicadas que deben responder en japonés sin mezclar terminología china.
- Agentes autónomos de múltiples pasos: el entrenamiento RLVR sobre verificación de tool calls y el módulo MTP habilitan bucles de planificación-ejecución con decodificación especulativa, adecuados para automatización de tareas administrativas o extracción estructurada de documentos.
- Despliegue en hardware con VRAM limitada: los perfiles de 12.46 GiB (`12G-Ultra-trunk`) y 14.88 GiB (`ScaleQAD-RCO-trunk`) permiten servir el modelo en una única GPU de 24 GB o incluso de 16 GB, enlazando la PLE en BF16 desde SSD NVMe sin coste de VRAM.
- Transcripción y análisis de audio en japonés: el codificador de audio Qwen3-Omni a 16 kHz permite subtitulado, resumen de reuniones y clasificación de contenido musical dentro del mismo pipeline "any-to-any".
- Personalización creativa con LoRA desacoplable: el `Creative-LoRA-r32-v2.gguf` de 31.9 MiB se activa y desactiva en caliente, útil para entornos donde se alterna entre modo asistencial conservador y modo creativo sin recargar el modelo.

## Benchmarks y rendimiento

Evaluación oficial del autor con el arnés `llama-server -np 4 --spec-type draft-mtp --spec-draft-n-max 2`, `temperature=0.0` y PLE `IQ4_NL` compartida. Los 766 prompts de evaluación (HumanEval-164, MBPP y sondas en vivo) fueron excluidos del entrenamiento RLVR-GRPO y ScaleQAD.

| Benchmark | Split / subconjunto | Métrica | Upstream `ukisai/Swift-Qwen4-35B-A3B` (`GSQ-RCO-IQ3_S`, 15.47 GiB, `top_k=8`) | `ScaleQAD-RCO-trunk` v2 (14.88 GiB, `top_k=16`) | `12G-Ultra-trunk` v2 (12.46 GiB, `top_k=16`) |
|---|---|---|---|---|---|
| HumanEval | Completo (164/164) | `pass@1` (`python3 -I`) | 95.12% (156/164) | 87.80% (144/164) | 83.54% (137/164) |
| GSM8K | Subconjunto (200/1319) | Exact Match (0-shot) | 98.00% (196/200) | 93.50% (187/200) | 93.50% (187/200) |
| JMMLU | Subconjunto (200, 10 materias × 20) | Accuracy 0-shot (JA) | 92.00% (184/200, ZH 1.0%) | 87.00% (174/200, ZH 1.0%) | 83.50% (167/200, ZH 2.5%) |
| MGSM-JA | Completo (250/250) | Exact Match (JA Math) | 88.00% (220/250, ZH 1.6%) | 80.00% (200/250, ZH 0.4%) | 75.60% (189/250, ZH 0.0%) |
| IFEval | Subconjunto (100/541) | Prompt / Inst. Strict | 80.0% / 85.91% | 73.0% / 77.85% | 69.0% / 75.84% |

No se han publicado resultados de benchmarks frente a `Qwen/Qwen4-35B-A3B` sin modificar; el autor indica explícitamente que esa comparación no se ha ejecutado.

## Requisitos de hardware

- VRAM estimada para inferencia: el tronco ocupa 14.88 GiB (`ScaleQAD-RCO-trunk`) o 12.46 GiB (`12G-Ultra-trunk`) en disco; con PLE externa enlazada desde SSD, la VRAM adicional por la PLE es 0.
- Alternativa sin PLE externa: la PLE `IQ4_NL` incluida en el repositorio suma 10.73 GiB; la `Q8_0` suma 20.27 GiB y la BF16 suma 38.15 GiB (esta última pensada para `mmap` desde NVMe).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño de pesos, el tronco de 12.46 GiB encaja en GPUs de 16 GB y 24 GB; el de 14.88 GiB requiere al menos 16 GB y deja margen en 24 GB. Para configuraciones con PLE en VRAM se necesitan GPUs de 48–80 GB (A100, H100) o múltiples GPUs.
- Cabe en GPU de consumo: sí, en el rango de 16 GB (por ejemplo, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090/5090) usando los perfiles `-trunk` con PLE en SSD.
- Opciones de despliegue: `llama.cpp` y `llama-server` (soporte de `--ple`, `--load-mode mmap`, `--lazy-mode on`, `-ot` para offload, `--spec-type draft-mtp` para decodificación especulativa y `POST /lora-adapters` para el LoRA creativo). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles; el autor solo reporta el entorno de evaluación (`-np 4`, MTP con `spec-draft-n-max 2`) sin cifras de tokens por segundo.
- Nota de compatibilidad: `llama.cpp --ple` lee directamente archivos `.gguf_file` sin renombrar; para `Strata` puede ser necesario renombrar `.gguf_file` a `.gguf`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (HumanEval / MGSM-JA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pually1720/Swift-Qwen4-Omni-35B-A4.7B-JP-GGUF` (v2, `ScaleQAD-RCO-trunk`) | 35B totales, ~4.7B activos (`top_k=16`) | no disponible | 87.80% / 80.00% | Apache 2.0 | GGUF en Hugging Face |
| `ukisai/Swift-Qwen4-35B-A3B` (`GSQ-RCO-IQ3_S`, upstream) | 35B totales, ~3B activos (`top_k=8`) | no disponible | 95.12% / 88.00% | Apache 2.0 | GGUF en Hugging Face |
| `ukisai/Swift-Qwen4-35B-A3B-GGUF` (base sin RLVR/ScaleQAD v2) | 35B totales, ~3B activos | no disponible | no disponible por separado | Apache 2.0 | GGUF en Hugging Face |
| `Qwen/Qwen4-35B-A3B` (vanilla) | 35B totales, ~3B activos | no disponible | no comparado por el autor | no disponible en la información | Hugging Face |

La comparativa directa con `Qwen/Qwen4-35B-A3B` no se ha ejecutado según el propio autor. Frente al upstream `ukisai/Swift-Qwen4-35B-A3B`, la v2 pierde entre 4.5 y 8.0 puntos en código, matemáticas, conocimiento e IFEval, pero gana en integración multimodal `Strata-Omni`, en reducción de fuga de compuestos en chino (1.6% → 0.4%/0.0% en MGSM-JA) y en el LoRA creativo intercambiable en caliente.

## Limitaciones y advertencias

- Regresión de precisión reconocida por el autor: la v2 rinde peor que el upstream `top_k=8` entre 4.5 y 8.0 puntos en HumanEval, GSM8K, JMMLU, MGSM-JA e IFEval; no debe asumirse mejora general respecto al modelo base.
- El recuento de parámetros está marcado como no verificado en los metadatos de Hugging Face; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- Idiomas limitados a japonés e inglés; no hay evidencia de rendimiento en castellano ni en otras lenguas.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Riesgo de alucinación no cuantificado en la información disponible; el autor solo reporta métricas de exactitud, no tasas de alucinación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La tabla PLE externa en BF16 (38.15 GiB) y Q8_0 (20.27 GiB) exige almacenamiento NVMe y configuración correcta de `mmap`; un enlace incorrecto degrada la recuperación de kanji, nombres propios y hechos.
- El LoRA creativo `Creative-LoRA-r32-v2.gguf` está desactivado por defecto; su activación modula el comportamiento de rechazo, por lo que requiere política de uso explícita en producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base `ukisai/Swift-Qwen4-35B-A3B` y de los shards PLE de `unsloth/Qwen4-35B-A3B-GGUF` enlazados externamente.
- El repositorio ocupa 159.5 GB, lo que implica una descarga y gestión de disco considerables si se incluyen todos los perfiles y la PLE.
- Los benchmarks se midieron con subconjuntos fijos (GSM8K 200/1319, JMMLU 200, IFEval 100/541) y con PLE `IQ4_NL` compartida; los resultados no son directamente extrapolables a otras configuraciones de cuantización o de PLE.
- El soporte multimodal `Strata-Omni` requiere `llama.cpp` con el paquete `SVE1`; no se documenta compatibilidad con otros motores de inferencia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/pually1720/Swift-Qwen4-Omni-35B-A4.7B-JP-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF del upstream: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- PLE BF16 (shard externo): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/engram/Qwen4-35B-A3B-engram-BF16.gguf_file
- PLE Q8_0 (shard externo): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/engram/Qwen4-35B-A3B-engram-Q8_0.gguf_file
- Artículo citado sobre enrutamiento `top_k = 16`: arXiv:2612.13386
- Repositorio de `llama.cpp`: no disponible en la información proporcionada
- Demos o blogs del autor: no disponibles en la información proporcionada
