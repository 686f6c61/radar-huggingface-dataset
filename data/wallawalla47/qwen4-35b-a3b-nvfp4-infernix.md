# wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-Infernix es un artefacto de inferencia empaquetado por el usuario wallawalla47 para el motor Infernix, un runtime C++/CUDA que ejecuta el modelo Qwen4-35B-A3B de Qwen (arquitectura MoE, 35.000 millones de parámetros totales con 3.000 millones activos) sobre una única GPU RTX 5090 de 32 GB de VRAM. El modelo base es la cuantización NVFP4 publicada por RadixArk (`RadixArk/Qwen4-35B-A3B-NVFP4`), y la conversión es bit-exacta para todos los pesos del modelo principal y del vision tower: no se modifica ningún tensor, solo se reempaqueta el formato para que el motor Infernix pueda cargarlo.

La relevancia de este artefacto radica en que demuestra que un modelo MoE multimodal de 35B con cuantización NVFP4 puede ejecutarse íntegramente en una GPU de consumo (RTX 5090) con todos los expertos enrutados residentes en VRAM, alcanzando velocidades de decodificación de 213 tok/s en modo plano y 764-918 tok/s con decodificación especulativa DFlash2. El paquete incluye además los drafters MTP y DFlash2, el vision tower, una cabeza de propuesta para `--lm-head-draft` y la tabla n-gram de embeddings por capa (PLE) empaquetada en 12 bits.

El modelo está marcado con `inference: false` en Hugging Face y requiere una versión concreta del motor Infernix (commit `d592f0fab` o posterior, sin release para Windows disponible en el momento de la publicación). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal, tipo transformer con MTP (multi-token prediction) y PLE (per-layer embeddings) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados 4-bit `q4_g64_fp16`, proyecciones densas 8-bit `q8_g32_fp16`), tabla n-gram PLE empaquetada en 12 bits, cabezas en 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix), más archivo `.ngram` para la tabla PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 35B parámetros totales y 3B activos por token. Incluye un vision tower para entrada image-text-to-text, embeddings por capa (PLE) que leen de una tabla n-gram de 160.003.584 filas, y módulos de decodificación especulativa: MTP (multi-token prediction) y DFlash2. La tabla PLE se almacena como volumen separado (`Qwen4-35B-A3B-BF16-P12.ngram`, 34,5 GB) empaquetada en 12 bits a partir de los valores BF16 originales de Qwen, y se lee en bloques aleatorios de 4 KiB desde un volumen NVMe mediante `--ngram-volume`.

La cuantización NVFP4 proviene de RadixArk y mantiene los expertos enrutados en 4 bits y las proyecciones densas en 8 bits. La conversión a formato Infernix es bit-exacta para el modelo principal y el vision tower; solo los drafters (MTP y DFlash2) se recuantizan. El artefacto incluye además un sidecar opcional de "refusal-cut" y un loop adapter (Looped Qwen4-35B-A3B, MIT, de Jason Titus). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) mediante el vision tower incluido.
- Decodificación especulativa con dos drafters: MTP (multi-token prediction, actualizado el 2026-12-07) y DFlash2 con cabeza de propuesta (`--lm-head-draft`). El modo `--spec auto` selecciona DFlash2 por ser más rápido (764-918 tok/s frente a 405-481 tok/s de MTP).
- Soporte de conversación multi-turno (tag `conversational`).
- Embebidos por capa (PLE) con tabla n-gram de 160 millones de filas para memoria de contexto extendida.
- Ejecución en CUDA sobre GPU Blackwell (RTX 5090) con todos los expertos enrutados residentes en VRAM.
- Loop adapter opcional (Looped Qwen4-35B-A3B) para inferencia iterativa.
- Sidecar de refusal-cut opcional para modificar el comportamiento de rechazo.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local multimodal en GPU de consumo: el artefacto está diseñado para ejecutar un MoE de 35B con visión sobre una RTX 5090 de 32 GB, con todos los expertos en VRAM. Es adecuado para desarrolladores que quieren probar modelos grandes sin infraestructura de datacenter.
- Generación de código y problemas matemáticos en local: el autor midió velocidades de 405-481 tok/s con MTP y 764-918 tok/s con DFlash2 en prompts de código Python y problemas de palabras, lo que permite iteración rápida en tareas de programación asistida.
- Experimentación con decodificación especulativa: el paquete incluye dos drafters (MTP y DFlash2) y una cabeza de propuesta, lo que lo convierte en una plataforma para investigar y comparar estrategias de speculative decoding en hardware Blackwell.
- Investigación en cuantización NVFP4: al ser una conversión bit-exacta de la cuantización de RadixArk, sirve para evaluar la calidad de NVFP4 frente a FP8 o BF16 en un modelo MoE multimodal con métricas de perplejidad (4,7195 en BF16 KV según el autor).
- Despliegue de asistentes conversacionales multimodales en entornos con requisitos de privacidad: al ejecutarse localmente en una sola GPU, permite procesar imágenes y texto sin enviar datos a servicios externos.
- Evaluación de motores de inferencia alternativos: el artefacto requiere Infernix (C++/CUDA) y permite comparar su rendimiento frente a vLLM, llama.cpp u otras opciones para modelos MoE cuantizados en NVFP4.
- Investigación sobre refusal-cut y loop adapters: los sidecars opcionales permiten estudiar modificaciones de comportamiento (reducción de rechazos) y mecanismos de inferencia iterativa sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona métricas de rendimiento de inferencia medidas el 2026-12-08 en una RTX 5090 con KV en INT8, greedy, 512 tokens, tres prompts cortos (problema de palabras, código Python y una cuadrática), cada uno ejecutado dos veces:

| Modo de decodificación | Velocidad (tok/s) | Tokens aceptados por ronda |
|---|---|---|
| Plano (sin draft) | 213 | no aplica |
| MTP (`--spec mtp --draft-tokens auto`) | 405-481 | 3,19-4,73 |
| DFlash2 con cabeza de propuesta | 764-918 | no disponible |

Como referencia, el artefacto alternativo `Qwen4-35B-A3B-NVFP4-Dense8-Infernix` decodificó 272 tok/s en plano (28 % más rápido) y 977-979 tok/s con draft en el problema de palabras, con perplejidad 4,7177 frente a 4,7195 de este artefacto (BF16 KV).

## Requisitos de hardware

- VRAM estimada: el artefacto principal ocupa 25.975.725.312 bytes (aproximadamente 24,2 GiB) y la tabla n-gram PLE otros 34.493.411.328 bytes (aproximadamente 32,1 GiB), que se leen desde disco NVMe en bloques de 4 KiB, no residentes en VRAM. El autor indica que cabe en una RTX 5090 de 32 GB con todos los expertos enrutados en VRAM.
- GPU recomendadas: RTX 5090 (32 GB, Blackwell) es el objetivo declarado. No se documentan otras GPU compatibles; el motor requiere CUDA y soporte NVFP4 (Blackwell).
- Almacenamiento: se recomienda NVMe para el volumen n-gram, ya que se lee en bloques aleatorios de 4 KiB.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA), compilado desde GitHub `main` en el commit `d592f0fab` o posterior. No hay release para Windows en el momento de la publicación. El loop adapter requiere el commit `7faa18ab7` o posterior.
- Latencia y throughput: 213 tok/s en plano y 764-918 tok/s con DFlash2 en RTX 5090, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Infernix (este) | 35B totales / 3B activos | no disponible | 213 tok/s plano; 764-918 tok/s con DFlash2 (RTX 5090) | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix | 35B totales / 3B activos | no disponible | 272 tok/s plano; 977-979 tok/s con draft (RTX 5090) | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B-FP8-Infernix | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, requiere Infernix |

Los cuatro artefactos son variantes del mismo modelo base Qwen4-35B-A3B empaquetadas para Infernix. La diferencia entre este artefacto y el Dense8 está en que este almacena las proyecciones densas en NVFP4 (4 bits) mientras el Dense8 las almacena en 8 bits (2,0 GB menos) y usa la tabla n-gram FP8; el autor indica que la calibración de RadixArk está ligeramente más cerca del modelo oficial de Qwen (KL 0,7-2,5 % menor en las mismas rutas) a igual velocidad de decodificación plana.

## Limitaciones y advertencias

- El autor declara explícitamente que el artefacto, la receta de conversión, el motor y la mayor parte de la model card se hicieron con IA (principalmente Claude Opus 5.5) y que es trabajo amateur, probablemente incompleto o no del todo preciso.
- Requiere una versión concreta del motor Infernix (commit `d592f0fab` o posterior) y no hay release para Windows; las builds anteriores rechazan el artefacto al arranque porque no conocen `Qwen4MoeForCausalLM`.
- El formato `.infernix` es propietario del motor Infernix; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- La tabla n-gram PLE (34,5 GB) debe residir en un volumen NVMe separado y se lee en bloques aleatorios de 4 KiB; el rendimiento depende de la latencia del almacenamiento.
- El artefacto está marcado con `inference: false` en Hugging Face, lo que indica que no se puede usar con la librería estándar de transformers.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto máxima.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad ni la estabilidad del artefacto.
- El sidecar de refusal-cut modifica el comportamiento de rechazo del modelo; su uso en producción debe evaluarse con cuidado.
- Los drafters (MTP y DFlash2) se recuantizan respecto al modelo base, aunque el autor indica que no cambian la salida de una petición individual.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Modelo base (cuantización NVFP4 de RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Artefacto alternativo Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Artefacto NVIDIA NVFP4 Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Artefacto FP8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
