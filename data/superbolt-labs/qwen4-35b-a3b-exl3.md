# superbolt-labs/Qwen4-35B-A3B-EXL3

## Resumen

Qwen4-35B-A3B-EXL3 es una cuantización en formato EXL3 (QTIP lattice, self-calibrated) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por superbolt-labs. El modelo base es un MoE híbrido GDN (gated delta net) más atención dispersa, con 35.000 millones de parámetros totales y 3.000 millones activos, 40 capas, contexto nativo de 1 millón de tokens y soporte de visión (pipeline image-text-to-text). Esta ficha cubre específicamente la rama EXL3, pensada para ExLlamaV3 / TabbyAPI.

La relevancia de esta publicación radica en la colección de 9 ramas cuantizadas entre 2,00 y 6,00 bpw, con una huella de VRAM activa de entre 8,63 y 24,41 GiB, lo que permite ejecutar un modelo MoE multimodal de 35B en GPUs de consumo (por ejemplo, RTX 4090 para ramas bajas y medias). La tabla de n-gramas PLE (20B parámetros) se mantiene a 8 bits en RAM de sistema o SSD, sin coste de VRAM en GPU.

La rama `main` (4.17bpw_sc_opt_mae) sirve 16,86 GiB de VRAM activa con KLD in-domain de 0,0500 y un 93,36% de Top-1% match frente a la referencia BF16, etiquetada como nivel PLATINUM por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (GDN + atención dispersa), 40 capas, con codificador de visión |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | EXL3 / EXL3-SC entre 2,00 y 6,00 bpw (9 ramas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts híbrido que combina capas GDN (gated delta net) con atención dispersa, con 40 capas, 35B parámetros totales y 3B activos por token. Incluye además una tabla de n-gramas PLE de 20B parámetros y un codificador de visión para tareas image-text-to-text. El contexto nativo es de 1M tokens.

La versión aquí publicada es una cuantización EXL3 con calibración propia (self-calibrated) mediante cuantización de lattice QTIP. Superbolt-labs aplica un proceso de calibración y protección ("X-Ray") con verificación doble de KLD frente a la referencia BF16 (63,67 GiB de VRAM activa). No se detalla en la información disponible la composición del dataset de entrenamiento, si hubo RLHF/DPO, ni el número de tokens de preentrenamiento.

En la colección se mantiene la tabla PLE en formato `ng8` (8 bits) alojada en RAM de host o SSD, con 0,0 GiB de VRAM en GPU. Cada rama tiene un tamaño de repositorio que incluye ese componente (~21 GiB).

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión multimodal image-text-to-text mediante codificador de visión.
- Razonamiento y procesamiento de contexto largo (hasta 1M tokens).
- Ejecución eficiente gracias a MoE con 3B parámetros activos.
- No se ha detallado en la información disponible si soporta tool calling/function calling, uso de agentes, ni un modo "thinking".

## Casos de uso

- Asistente multimodal de larga duración: atención al cliente o copiloto documental con conversaciones que acumulan cientos de miles de tokens, aprovechando el contexto de 1M.
- Procesamiento de documentos extensos con imágenes: análisis de informes, facturas o manuales combinando texto y figuras, gracias al pipeline image-text-to-text.
- Despliegue en una única RTX 4090 (24 GB): las ramas 3,5–4,17 bpw caben con comodidad (14,5–16,9 GiB de VRAM activa) y dejan margen para KV-cache.
- Estimación de calidad en entornos con VRAM limitada: la rama 2,00 bpw (8,63 GiB) permite ejecutar el MoE en GPUs consumer de gama media con degradación controlada (KLD 0,2781).
- Servidor de inferencia con TabbyAPI/ExLlamaV3: la colección incluye scripts de lanzamiento (`exllamav3-tabbyapi.sh`) listos para usar.
- Evaluación de calidad y calibración: las métricas de KLD y Top-1% match permiten elegir la rama según el presupuesto de calidad.

## Benchmarks y rendimiento

El autor publica métricas de calidad (KLD y PPL) frente a la referencia BF16 (VRAM activa 63,67 GiB; suelo de ruido in-domain 0,0132 KLD y WikiText-2 0,0315 KLD):

| Rama (`--revision`) | Weight BPW | Head BPW | VRAM activa | Disco (incl. ng8 PLE) | KLD in-domain (ref PPL 1,493) | Top-1% match | PPL in-domain | KLD WikiText-2 (ref PPL 7,009) | PPL WikiText-2 | Nivel |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `6.00bpw` | 6,00 | 6,0 | 24,41 GiB | ~47 GiB | 0,0185 | 95,96% | 1,481 | 0,0375 | 7,027 | PLATINUM |
| `5.00bpw` | 5,00 | 6,0 | 20,50 GiB | ~43 GiB | 0,0261 | 95,00% | 1,507 | 0,0478 | 7,005 | PLATINUM |
| `main` (`4.17bpw_sc_opt_mae`) | 4,17 | 5,0 | 16,86 GiB | ~39 GiB | 0,0500 | 93,36% | 1,547 | no disponible | no disponible | PLATINUM |
| `4.00bpw` | 4,00 | 6,0 | 16,58 GiB | ~39 GiB | 0,0436 | 93,52% | 1,533 | 0,0692 | 7,046 | PLATINUM |
| `3.65bpw` | 3,65 | 5,0 | ~14,81 GiB | ~37 GiB | no disponible | no disponible | no disponible | no disponible | no disponible | GOLD |
| `3.50bpw` | 3,50 | 5,0 | 14,48 GiB | ~37 GiB | 0,0685 | 92,05% | 1,572 | 0,0976 | 7,033 | GOLD |
| `3.00bpw` | 3,00 | 5,0 | 12,61 GiB | ~35 GiB | 0,1025 | 89,84% | 1,631 | 0,1361 | 7,080 | GOLD |
| `2.50bpw` | 2,50 | 4,0 | 10,51 GiB | ~33 GiB | 0,1694 | 86,72% | 1,748 | 0,2127 | 7,275 | SILVER |
| `2.00bpw` | 2,00 | 4,0 | 8,63 GiB | ~31 GiB | 0,2781 | 82,54% | 1,959 | 0,2895 | 7,292 | EXTREME |

No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM activa en GPU: entre 8,63 GiB (rama 2.00bpw) y 24,41 GiB (rama 6.00bpw) según la tabla del autor.
- Total en disco: incluye ~21 GiB adicionales por la tabla PLE `ng8`, alojada en RAM de host / SSD, con 0,0 GiB de VRAM en GPU.
- GPU consumer: las ramas 2,00–4,00 bpw (8,6–16,9 GiB) caben en una RTX 4090 de 24 GB. Las ramas 5,00 y 6,00 bpw (20,5 y 24,4 GiB) encajan justas o fuera del límite en GPU de 24 GB.
- GPU profesionales: A100, H100 u equivalentes de 40–80 GB permiten usar las ramas altas con margen de KV-cache.
- Motor de inferencia: ExLlamaV3 / TabbyAPI (libería `exllamav3`). La colección incluye scripts `exllamav3-tabbyapi.sh` en el repositorio `superbolt-labs/recipes`.
- Latencia y throughput: no se han publicado datos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `superbolt-labs/Qwen4-35B-A3B-EXL3` (esta ficha) | 35B / 3B | 1M | EXL3 (9 ramas, 2,0–6,0 bpw) | Apache 2.0 | VRAM activa 8,6–24,4 GiB |
| `superbolt-labs/Qwen4-35B-A3B-GGUF` | 35B / 3B | 1M | GGUF (7 niveles imatrix) | Apache 2.0 | 24,0–55,9 GiB en disco; motor llama.cpp/Ollama/LM Studio |
| `superbolt-labs/Qwen4-35B-A3B-NVFP4` | 35B / 3B | 1M | NVFP4 (4 perfiles) | Apache 2.0 | 25–28 GiB; TensorRT-LLM/vLLM en Blackwell |
| `superbolt-labs/Qwen4-35B-A3B-MXFP8` | 35B / 3B | 1M | MXFP8-W8A16 | Apache 2.0 | 76 GiB; vLLM/SGLang |
| `Qwen/Qwen4-35B-A3B` (base BF16) | 35B / 3B | 1M | safetensors BF16 | Apache 2.0 | 63,67 GiB de VRAM activa |

## Limitaciones y advertencias

- Los sesgos del modelo base Qwen4-35B-A3B no se documentan en la información disponible.
- Riesgo de alucinación inherente al modelo; no se han publicado tasas específicas.
- Idiomas soportados no disponibles en la ficha del repositorio; conviene verificar en el modelo base.
- Al ser una cuantización EXL3 de 2–4 bpw, hay pérdida medible de calidad frente a BF16 (KLD creciente a partir de 3,00 bpw; en 2,00 bpw el Top-1% match baja al 82,54%). Para tareas sensibles a precisión conviene usar ramas de 4,00 bpw o superiores.
- El repositorio completo supera los 194 GB en disco; no es necesario descargar todas las ramas. Se recomienda descargar solo la revisión deseada, pero la tabla PLE `ng8` (~21 GiB) debe estar disponible en RAM/SSD.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar también las condiciones del modelo base por si añadieran restricciones adicionales.
- La inferencia está ligada a ExLlamaV3; no es portable a vLLM o llama.cpp sin cuantizar de nuevo (existen ramas GGUF, NVFP4 y MXFP8 en la misma colección).
- Las métricas de calidad publicadas (KLD/PPL) proceden del autor y no han sido verificadas por terceros en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección de formatos Qwen4-35B-A3B: https://huggingface.co/collections/superbolt-labs/qwen4-35b-a3b-6b227bb4564af6bdbb6ea5bd
- Rama GGUF: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-GGUF
- Rama NVFP4: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4
- Rama MXFP8: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-MXFP8
- Recetas de despliegue: https://github.com/superbolt-labs/recipes/tree/main/models/qwen/qwen4-35b-a3b
- Script TabbyAPI: https://github.com/superbolt-labs/recipes/blob/main/models/qwen/qwen4-35b-a3b/exllamav3-tabbyapi.sh
