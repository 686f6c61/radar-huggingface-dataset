# wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix

## Resumen

Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix es un artefacto cuantizado en NVFP4 de Qwen4-35B-A3B, un modelo de lenguaje y vision de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario wallawalla47 como conversión bit-exacta del checkpoint oficial de NVIDIA (`nvidia/Qwen4-35B-NVFP4`, publicado el 2026-12-14) en el formato propietario del motor de inferencia Infernix, un motor C++/CUDA disenado para ejecutar el modelo en una unica NVIDIA RTX 5090 de 32 GB de VRAM con todos los expertos enrutados residentes en memoria de video.

El artefacto integra en un solo fichero de 25,97 GB el modelo de texto, el drafter MTP de Qwen, el drafter DFlash2 de RadixArk, la torre de vision, una cabeza de propuesta para `--lm-head-draft` y copias de 2 bits de las cabezas. La conversion es bit-exacta: cada peso del modelo principal y de la torre de vision de NVIDIA se almacena sin modificar, y solo los drafters (que no alteran la salida de una peticion individual) se recuantizan.

Es relevante para desarrolladores que quieren ejecutar un MoE multimodal de 35B con decodificacion especulativa en hardware consumer Blackwell (RTX 5090), sin necesidad de GPU de centro de datos. La tabla PLE n-gram de 160.003.584 filas no esta incluida en el repositorio: Infernix la lee de un volumen externo (FP8 o BF16 P12) que debe descargarse por separado en una unidad NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) multimodal, con per-layer embeddings (PLE) y drafter MTP |
| Parametros totales | 35.000 millones (35B, segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (3B, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato NVIDIA) para el modelo principal; cabezas en 2 bits; drafters recuantizados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix); requiere volumen n-gram externo `.ngram` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE multimodal de Qwen con 35B parametros totales y 3B activos por token, que incorpora per-layer embeddings (PLE) que leen una tabla n-gram de 160.003.584 filas. La cuantizacion NVFP4 la realiza NVIDIA Model Optimizer y se publica el 2026-12-14 en el checkpoint `nvidia/Qwen4-35B-NVFP4`. La tabla n-gram de NVIDIA esta almacenada en FP8 con una escala unica (`0.005126953125`) compartida por sus 128 shards; el autor verifico el 2026-12-15 que es byte por byte identica a la tabla FP8 de RadixArk y equivalente a la tabla BF16 de Qwen cuantizada por tensor.

Esta conversion a Infernix es bit-exacta respecto al checkpoint de NVIDIA: todos los pesos del modelo principal y de la torre de vision se almacenan sin cambios. Los unicos tensores recuantizados son los drafters (MTP y DFlash2), que no modifican la salida de una peticion aislada; el drafter MTP es el republicado por Qwen. El artefacto se empaqueta con decodificacion especulativa (drafter MTP + DFlash2) orientada a maximizar el rendimiento en una RTX 5090. No se detallan en la informacion disponible datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas (capacidades del Qwen4-35B-A3B base; no se detallan benchmarks).
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de vision va incluida en el artefacto.
- Conversacion multi-turno (tag `conversational`).
- Decodificacion especulativa con drafter MTP de Qwen y drafter DFlash2 de RadixArk.
- Cabeza de propuesta para `--lm-head-draft` (modo de borrador con cabeza LM).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local multimodal en una RTX 5090: ejecutar un MoE de 35B con vision en 32 GB de VRAM gracias al formato NVFP4 y a que todos los expertos enrutados caben residentes en la GPU.
- Asistentes conversacionales de larga duracion: usar el motor Infernix con decodificacion especulativa (MTP + DFlash2) para reducir la latencia por token en conversaciones multi-turno.
- Procesamiento de imagenes con descripcion textual: la torre de vision incluida permite tareas de image-text-to-text sin componentes adicionales.
- Comparativa de calidad de cuantizaciones: emplear este artefacto para evaluar la cuantizacion NVFP4 de NVIDIA frente a la de RadixArk mediante metrica KL sobre la misma salida de referencia.
- I+D en decodificacion especulativa: servir de base para medir la tasa de aceptacion de borradores MTP y DFlash2 con distintos prompts y comparar con el artefacto alternativo Dense8.
- Despliegue de bancos de pruebas en hardware consumer Blackwell: validar pipelines CUDA sobre `sm_120a` sin acceso a H100/A100.
- Reproducibilidad bit-exacta: verificar que la salida del motor coincide con la del checkpoint oficial de NVIDIA, util en auditorias de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta mediciones propias de rendimiento y calidad:

| Metrica | Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix | Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix |
|---|---|---|
| Velocidad decode sin borrador (tok/s) | 235 | 340 |
| KL respecto a Qwen oficial | +1,8 % (experto NVIDIA frente a RadixArk, calculo exacto) | +3-6 % adicional respecto a este artefacto |
| Tamano de pesos | 25.975.725.312 bytes | 2,0 GB menor |

## Requisitos de hardware

- VRAM estimada: 32 GB (RTX 5090), todos los expertos enrutados residentes en VRAM; el volumen n-gram (20,5 GB en FP8 o 34,5 GB en BF16 P12) se mantiene en RAM cuando cabe (`--ngram-residency`) y, si no, se lee desde NVMe.
- GPU recomendada: NVIDIA RTX 5090 (Blackwell, `sm_120a`, 32 GB). El autor indica que otras tarjetas no se han probado.
- Cabe en GPU consumer: si, en RTX 5090; no se indica compatibilidad con otras tarjetas consumer.
- Opciones de despliegue: motor Infernix (C++/CUDA, `main` en `755e91aa7`, 2026-12-15); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 235 tok/s en decode sin borrador en RTX 5090; la velocidad con borrador variable segun cuantos borradores acepte cada prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Hardware objetivo | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix | 35B MoE (3B activos) | Infernix (NVFP4 bit-exacto de NVIDIA) | RTX 5090 32 GB | Apache 2.0 | 235 tok/s decode sin borrador |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix | 35B MoE (3B activos) | Infernix (dense en 8 bits) | RTX 5090 32 GB | Apache 2.0 | 340 tok/s decode sin borrador; 3-6 % mas KL |
| nvidia/Qwen4-35B-NVFP4 | 35B MoE (3B activos) | Checkpoint NVIDIA NVFP4 | no disponible | no disponible | referencia bit-exacta de esta conversion |
| Qwen/Qwen4-35B-A3B | 35B MoE (3B activos) | safetensors BF16 oficial | no disponible | no disponible | referencia de calidad |

## Limitaciones y advertencias

- Artefacto de hobby: el propio autor advierte que esta hecho en su mayoria con IA (Claude Opus 5.5), que puede estar incompleto o ser inexacto.
- Requiere un volumen n-gram externo `.ngram` que no esta en el repositorio; el artifact esta ligado a la tabla FP8 byte-exacta de NVIDIA/RadixArk.
- Solo se ha probado en una RTX 5090 (`sm_120a`); no hay garantia en otras GPU.
- El formato `.infernix` es propietario del motor Infernix: no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- La cuantizacion NVFP4 de NVIDIA tiene un KL de +1,8 % respecto al modelo oficial de Qwen, ligeramente peor que la de RadixArk; el modelo principal es bit-exacto respecto a NVIDIA, no respecto a Qwen.
- La salida de una peticion individual no depende de los drafters, pero la velocidad con decodificacion especulativa varia con la tasa de aceptacion de borradores segun el prompt.
- Licencia Apache 2.0 sobre la conversion; los derechos del modelo base Qwen4-35B-A3B no se detallan en la informacion disponible.
- Idiomas soportados, contexto maximo, tool calling y soporte de agentes no estan documentados: validar antes de uso en produccion.
- Riesgo de alucinacion: no se documenta ninguna evaluacion; asumir el comportamiento tipico de un LLM de 35B MoE.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Qwen4-35B-A3B oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Artefacto Dense8 (volumen FP8): https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Volumen BF16 P12: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix/blob/main/Qwen4-35B-A3B-BF16-P12.ngram
- Volumen Qwen FP8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix/blob/main/Qwen4-35B-A3B-FP8-Infernix.ngram
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
