# reitsu333/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba). Esta ficha corresponde a un reempaquetado comunitario en formato Basalt v2 realizado por el usuario reitsu333, que convierte los pesos oficiales al formato GGUF cuantizado GSQ-RCO (IQ3_S, 3,50 bpw) generado por ISTA-DASLab, junto con el proyector de visión BF16, el drafter DFlash 2 y los pesos MTP oficiales de diciembre de 2026.

El modelo combina 40 capas con 256 expertos enrutados por capa (top-8) y una tabla PLE (Per-Layer Embeddings) de 160.003.584 × 128 entradas almacenada en disco o RAM, lo que permite mantener los 10.240 expertos residentes en aproximadamente 15 GiB de VRAM. El empaquetado está pensado para despliegue local en GPUs NVIDIA Blackwell (RTX 50-series, GB10/N1X) con CUDA 13.

Su relevancia radica en que ofrece inferencia multimodal (texto e imagen) de un MoE de 35B parámetros totales con solo ~3B activos en hardware de consumo, mediante cuantización agresiva IQ3_S y decodificación especulativa con drafters (DFlash 2 y MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer) con 40 capas, 256 expertos enrutados por capa (top-8), PLE (Per-Layer Embeddings), hyper-connections y MTP |
| Parametros totales | 35B (denominacion del modelo; no se detalla desglose exacto) |
| Parametros activos | ~3B (denominacion A3B; no se detalla desglose exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (3,50 bpw) con mezcla por tensor: IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M; Q8_0 para PLE y proyecciones QSA; Q2_0 para expertos MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`, contenedor propio con 19 secciones verificadas por SHA-256); derivado de GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas principales y 256 expertos enrutados por capa con activación top-8. Incluye mecanismos de hyper-connections (matrices de conexión entre capas, almacenadas en copias de 8 bits `hc8`), una tabla PLE de 160.003.584 × 128 entradas que actúa como embedding por capa y un módulo MTP (Multi-Token Prediction) con 256 expertos propios y 1207 pesos densos. La cuantización GSQ-RCO procede de ISTA-DASLab y aplica cuantización mixta por tensor sobre los pesos de expertos.

El empaquetado Basalt v2 reorganiza los pesos en secciones separadas: `experts` (12.512 MiB), `gguf` (23.591,84 MiB en variante Q8PLE o 41.902,80 MiB en BF16PLE), `dense` (1.742,23 MiB), `hc8` (359,76 MiB), `mtp/dense` (65,91 MiB), `mtp/experts` (216 MiB), `dflash2` (524,02 MiB) y `vision/mmproj` (871,44 MiB). Se aplicaron conversiones específicas: 20 tensores QSA `attn_k`/`attn_v` pasaron de BF16 a Q8_0; se eliminó `blk.40` (nextn_predict_layers) antes del empaquetado; y los pesos MTP oficiales del 7 de diciembre de 2026 se reconstruyeron directamente desde BF16 en lugar de de-cuantizar el GGUF Q4_K. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo chat nativo con plantilla de conversación `qwen4` y parámetros de muestreo oficiales.
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante proyector de visión BF16 Qwen4 (`qwen3vl_merger`) con modo `--vision dynamic`.
- Razonamiento multi-paso y capacidades de agente (soporte de tool calling no confirmado explícitamente en la información disponible).
- Decodificación especulativa mediante dos drafters: DFlash 2 (por defecto, con `target_layers = [19, 23, 27, 31, 35]`) y MTP oficial (`--drafter mtp`) con vocabulario restringido de 106.056 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking): no confirmado en la información disponible.

## Casos de uso

- Asistente multimodal local en estación de trabajo: el modelo procesa texto e imágenes con el proyector de visión BF16 y puede ejecutarse en una RTX 50-series con ~15 GiB de VRAM, manteniendo la tabla PLE en NVMe (`--ple-io direct`) o RAM (~20,3 GiB).
- Generación de descripciones y análisis de imágenes en pipelines de documentación técnica: el pipeline `image-text-to-text` permite extraer texto de capturas, diagramas o interfaces y generar explicaciones en castellano o inglés.
- Prototipado de agentes con decodificación especulativa: los drafters DFlash 2 y MTP aceleran la generación en tareas de razonamiento multi-paso, útiles en entornos de investigación con latencia reducida.
- Evaluación de cuantizaciones extremas: la variante IQ3_S (3,50 bpw) sirve para estudiar la degradación de calidad frente a BF16PLE en tareas de visión y lenguaje, comparando ambas variantes del pack.
- Despliegue en hardware Blackwell de consumo (RTX 50-series, GB10/N1X): permite ejecutar un MoE de 35B con todos los expertos residentes en VRAM, algo inviable con cuantizaciones estándar en GPUs de 16-24 GiB.
- Investigación sobre mecanismos PLE y hyper-connections: el empaquetado expone secciones separadas (`hc8`, `dense`, `experts.layout`) que facilitan el análisis de componentes internos del modelo.
- Chat multimodal con contexto largo: aunque la longitud de contexto no está documentada, el formato chat nativo y el soporte de imágenes lo hacen adecuado para conversaciones multi-turno con adjuntos visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~15,0-15,2 GiB con todos los 10.240 expertos residentes en GPU (idéntica en ambas variantes Q8PLE y BF16PLE, porque la tabla PLE permanece en SSD o RAM).
- GPU recomendadas: NVIDIA Blackwell `sm_120` (RTX 50-series) o GB10/N1X (`sm_121`) con CUDA 13. No se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 50-series con al menos 16 GiB de VRAM; no se confirma soporte en generaciones anteriores.
- Almacenamiento: 38,99 GiB (Q8PLE) o 56,87 GiB (BF16PLE) para los ficheros `.basalt`; se recomienda NVMe para `--ple-io direct`.
- RAM adicional: ~20,3 GiB si se usa `--ple-io ram` con la tabla Q8_0.
- Opciones de despliegue: runtime Basalt v2 (librería `basalt`, repositorio github.com/jesdga95/basalt); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (oficial) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors/BF16 | Hugging Face |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (IQ3_S) | Hugging Face |
| Este pack (reitsu333 Basalt IQ3_S) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Basalt v2 | Hugging Face |
| RadixArk Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El pack de reitsu333 se diferencia de los anteriores por incluir el drafter DFlash 2, los pesos MTP oficiales reconstruidos desde BF16, el proyector de visión BF16 y la separación en secciones verificables por SHA-256, a cambio de requerir hardware Blackwell y el runtime Basalt.

## Limitaciones y advertencias

- Requiere NVIDIA Blackwell (`sm_120`) o GB10/N1X (`sm_121`) con CUDA 13; no funciona en GPUs anteriores según la documentación del pack.
- La cuantización IQ3_S (3,50 bpw) con mezcla de IQ1_M a IQ3_S implica pérdida de precisión frente al modelo BF16 original; la variante BF16PLE solo preserva la tabla PLE, no los pesos de expertos.
- La tabla PLE debe residir en SSD (`--ple-io direct`) o RAM (`--ple-io ram`), lo que introduce dependencia de almacenamiento rápido y ~20,3 GiB de RAM en modo RAM.
- Existe una variante "abliterated" del mismo autor que elimina mecanismos de rechazo; no debe confundirse con este pack.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto; deben evaluarse empíricamente antes de uso en producción.
- El formato Basalt v2 es un contenedor propio del ecosistema `basalt`, no estándar; la portabilidad a otros runtimes (vLLM, llama.cpp) no está confirmada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben verificarse individualmente.
- El repositorio ocupa 102,9 GB en total; el almacenamiento necesario para descargar ambas variantes es considerable.

## Enlaces

- Hugging Face: https://huggingface.co/reitsu333/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF fuente (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pack Basalt de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Variante abliterated: https://huggingface.co/reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
