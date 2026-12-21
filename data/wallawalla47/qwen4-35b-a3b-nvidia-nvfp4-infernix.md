# wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix

## Resumen

Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix es un artefacto de pesos empaquetado por el usuario wallawalla47 para el motor de inferencia Infernix, un runtime en C++/CUDA de código abierto. El modelo subyacente es Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, en la cuantización NVFP4 publicada por NVIDIA mediante NVIDIA Model Optimizer el 14 de diciembre de 2026.

La particularidad de este repositorio es que no es una nueva cuantización: es un repackaging bit-exacto de los pesos NVFP4 de NVIDIA en un único fichero `.infernix` de 25,97 GB, junto con el drafter MTP de Qwen, el drafter DFlash2 de RadixArk, la torre de visión y cabezas auxiliares. El objetivo es ejecutar el modelo completo en una sola NVIDIA RTX 5090 (Blackwell, 32 GB de VRAM) con todos los expertos enrutados residentes en memoria de vídeo, algo que no es posible con el checkpoint original distribuido en múltiples shards.

Es relevante ahora porque demuestra que un MoE multimodal de 35B puede servirse en hardware de consumo con decodificación especulativa (MTP + DFlash2) y cuantización FP4 de NVIDIA, a velocidades declaradas de 235 tok/s en decodificación plana. La conversión es bit-exacta para el modelo principal y la torre de visión; solo los drafters se recuantizan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con Multi-Token Prediction (MTP) y per-layer embeddings (PLE) |
| Parametros totales | 35B (según el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B en el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA) para el modelo principal; 2-bit para las cabezas; drafters recuantizados; tabla PLE en FP8 o BF16 P12 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix), ~25,97 GB en un único fichero |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos por token, lo que permite una inferencia mucho más barata que un modelo denso del mismo tamaño. Incorpora per-layer embeddings (PLE) que consultan una tabla n-gram de 160.003.584 filas, almacenada fuera del artefacto principal como volumen separado (`--ngram-volume`). También incluye un drafter MTP (Multi-Token Prediction) propio de Qwen y se acompaña de un drafter DFlash2 de RadixArk para decodificación especulativa.

La cuantización NVFP4 fue producida por NVIDIA con NVIDIA Model Optimizer y publicada el 14 de diciembre de 2026. El repackaging de wallawalla47 es bit-exacto para todos los pesos del modelo principal y de la torre de visión; únicamente los drafters (que no alteran la salida de una petición individual) se recuantizan. La tabla PLE no se incluye en el repositorio porque coincide byte a byte con la publicada por RadixArk en FP8. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Procesamiento de imágenes mediante torre de visión incluida en el artefacto.
- Decodificación especulativa con MTP (drafter de Qwen) y DFlash2 (drafter de RadixArk), lo que acelera la generación.
- Soporte de per-layer embeddings (PLE) con tabla n-gram de 160M de filas para mejorar la representación léxica.
- Conversación multi-turno (tag `conversational`).
- Ejecución en CUDA sobre GPU Blackwell (RTX 5090).
- No se ha documentado soporte explícito de tool calling, function calling, agentes o modo thinking en la información disponible.

## Casos de uso

- Inferencia local en una RTX 5090: el artefacto está diseñado para cargar el modelo completo (todos los expertos enrutados) en 32 GB de VRAM, lo que permite servir un MoE de 35B en hardware de consumo sin offloading a CPU.
- Asistente multimodal de escritorio: al incluir la torre de visión en el mismo fichero, se puede usar para descripción de imágenes, VQA y conversación image-text-to-text en local.
- Prototipado de decodificación especulativa: el repositorio incluye dos drafters (MTP y DFlash2) y una cabeza de propuesta para `--lm-head-draft`, útil para experimentar con técnicas de speculative decoding en Blackwell.
- Evaluación de cuantización NVFP4: sirve para comparar la calidad de los expertos enrutados cuantizados por NVIDIA frente a los de RadixArk (el autor reporta KL +1,8 % respecto al modelo oficial de Qwen).
- Investigación en motores de inferencia C++/CUDA: el formato `.infernix` y el motor Infernix son un caso de estudio de runtime especializado para MoE con FP4.
- Benchmarking de throughput en hardware de consumo: con 235 tok/s en decodificación plana declarados, es un banco de pruebas para medir latencia y velocidad en RTX 5090.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta métricas internas de rendimiento y calidad:

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion plana (RTX 5090) | 235 tok/s |
| KL frente al modelo oficial de Qwen (expertos NVIDIA) | +1,8 % |
| Velocidad de la variante Dense8 (referencia) | 340 tok/s |
| Penalizacion KL de la variante Dense8 | +3-6 % |

## Requisitos de hardware

- VRAM: el artefacto ocupa ~25,97 GB; el autor indica que cabe en una RTX 5090 de 32 GB con todos los expertos enrutados residentes. La tabla n-gram PLE (20,48 GB en FP8 o 34,49 GB en BF16 P12) es un volumen separado que se recomienda colocar en NVMe y, si cabe, mantener en RAM con `--ngram-residency`.
- GPU recomendada: NVIDIA RTX 5090 (Blackwell, `sm_120a`, 32 GB). El autor indica que otras tarjetas no han sido probadas.
- Cabe en GPU de consumo: sí, en RTX 5090. No hay datos para otras consumer GPUs.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA, repositorio GitHub de Wallawalla47). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 235 tok/s en decodificación plana según el autor; la velocidad con drafting depende de cuántos borradores acepte cada prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | `.infernix` / Infernix | Bit-exacto a NVIDIA NVFP4, 235 tok/s en RTX 5090 |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix | 35B / 3B | no disponible | Apache 2.0 | `.infernix` / Infernix | Proyecciones densas en 8 bits, 2,0 GB menos, 340 tok/s, KL +3-6 % |
| nvidia/Qwen4-35B-NVFP4 (checkpoint original) | 35B / 3B | no disponible | Apache 2.0 | safetensors NVFP4 en shards | Fuente de la cuantización; no cabe en una sola GPU de 32 GB sin repackaging |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B / 3B | no disponible | Apache 2.0 | safetensors NVFP4 | Cuantización alternativa de los expertos enrutados; KL ligeramente menor que NVIDIA |

## Limitaciones y advertencias

- El autor declara explícitamente que el artefacto, la receta de conversión, el motor y la model card fueron generados con IA (principalmente Claude Opus 5.5) y que es trabajo amateur, probablemente incompleto o inexacto.
- Solo se ha probado en una RTX 5090 (Blackwell, `sm_120a`); no hay garantía de funcionamiento en otras GPU.
- El artefacto está ligado a un volumen n-gram externo (`--ngram-volume`); sin él, el modelo no funciona correctamente. El volumen FP8 recomendado ocupa 20,48 GB adicionales.
- El formato `.infernix` es propietario del motor Infernix; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación más allá de lo inherente al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el artefacto tiene solo 29 descargas y 0 likes, lo que indica una validación comunitaria mínima.
- La variante Dense8 es más rápida (340 tok/s frente a 235) a costa de un mayor error de cuantización (KL +3-6 %); la elección entre ambas es un compromiso calidad/velocidad.
- Los drafters se recuantizan y no son bit-exactos; aunque no alteran la salida de una petición individual, pueden afectar a la velocidad de aceptación de borradores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Variante Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Volumen n-gram BF16 P12: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix/blob/main/Qwen4-35B-A3B-BF16-P12.ngram
- Volumen n-gram FP8 de Qwen: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix/blob/main/Qwen4-35B-A3B-FP8-Infernix.ngram
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
