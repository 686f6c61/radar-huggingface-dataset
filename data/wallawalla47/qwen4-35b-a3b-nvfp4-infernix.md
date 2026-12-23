# wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-Infernix es un artefacto de inferencia empaquetado por wallawalla47 para el motor Infernix (C++/CUDA), que contiene el modelo multimodal Qwen4-35B-A3B de Qwen en la cuantización NVFP4 de RadixArk. El modelo es un transformer MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, con torre de visión y soporte de decodificación especulativa mediante los drafters MTP y DFlash2.

El artefacto está diseñado específicamente para ejecutarse en una única GPU RTX 5090 (32 GB) con todos los expertos enrutados residentes en VRAM, algo posible gracias a la cuantización NVFP4 (4 bits) y a que la tabla PLE de n-gramas (160 millones de filas) se almacena en un volumen separado en disco NVMe. La conversión es bit-exact respecto a los pesos de RadixArk, salvo los drafters, que se recuantizan porque no alteran la salida de una petición individual.

Su relevancia radica en demostrar que un modelo MoE multimodal de 35B puede servirse en hardware de consumo Blackwell con velocidades de decodificación de 200-900 tok/s según el modo de drafting, y en la publicación de un motor de inferencia propio (Infernix) con receta de conversión reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con torre de visión, MTP y DFlash2 (drafter especulativo) |
| Parámetros totales | 35B (denominación del modelo base Qwen4-35B-A3B) |
| Parámetros activos | ~3B (MoE, denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (4 bits) para el modelo principal; proyecciones densas en 8 bits en la variante Dense8; expertos enrutados q4_g64_fp16; proyecciones q8_g32_fp16 en el drafter MTP; copias 2-bit de las cabezas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix); tabla PLE en `.ngram` (BF16 empaquetado a 12 bits) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con aproximadamente 35B parámetros totales y ~3B activos por token. Incluye una torre de visión (pipeline `image-text-to-text`), embeddings por capa (PLE) que consultan una tabla de n-gramas de 160.003.584 filas, y módulos de decodificación especulativa: MTP (multi-token prediction) y DFlash2 con una cabeza de propuesta (`--lm-head-draft`).

El artefacto no entrena el modelo: es una conversión bit-exact de los pesos NVFP4 de RadixArk al formato de Infernix. La única recuantización afecta a los drafters (MTP con proyecciones q8_g32_fp16 y expertos enrutados q4_g64_fp16), que no modifican la salida de una petición aislada. La tabla PLE se publica como volumen separado en BF16 empaquetado a 12 bits (34,5 GB), leída en bloques aleatorios de 4 KiB desde NVMe. No se dispone de datos sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (torre de visión, pipeline image-text-to-text).
- Razonamiento y resolución de problemas (se mencionan pruebas con problemas verbales y ecuaciones cuadráticas).
- Generación de código (se menciona Python en las mediciones del autor).
- Decodificación especulativa con MTP y DFlash2 para acelerar la generación.
- Soporte de modo de drafting configurable (`--spec mtp`, `--spec auto`, `--lm-head-draft`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo procesa entradas de imagen y texto en una sola RTX 5090, adecuado para prototipos de asistentes que necesitan describir imágenes o responder preguntas sobre capturas sin depender de la nube.
- Generación de código asistida en estación de trabajo: con ~3B parámetros activos y decodificación especulativa de hasta 900 tok/s en DFlash2, es viable para autocompletado interactivo de Python en un entorno de desarrollo local.
- Razonamiento matemático de un solo turno: las mediciones del autor sobre problemas verbales y ecuaciones cuadráticas muestran latencias bajas (405-481 tok/s con MTP, 764-918 tok/s con DFlash2), útil para tutores o verificadores de ejercicios.
- Investigación sobre cuantización NVFP4 y decodificación especulativa: el artefacto incluye receta de conversión bit-exact y comparativas de KL entre calibraciones (RadixArk frente a NVIDIA), lo que lo convierte en material de estudio para quienes evalúan cuantizaciones en Blackwell.
- Servicio de inferencia privado con datos sensibles: al ejecutarse íntegramente en hardware local con licencia Apache 2.0, encaja en escenarios donde no se permite enviar imágenes o texto a APIs externas.
- Evaluación de motores de inferencia C++/CUDA: sirve como banco de pruebas para comparar Infernix con vLLM o llama.cpp en términos de throughput y aceptación de tokens por ronda de drafting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta mediciones de velocidad de decodificación en RTX 5090 con KV en INT8, greedy, 512 tokens, tres prompts cortos ejecutados dos veces:

| Modo de drafting | Tokens aceptados por ronda | Velocidad de decodificación |
|---|---|---|
| MTP (`--spec mtp --draft-tokens auto`) | 3,19-4,73 | 405-481 tok/s |
| DFlash2 con cabeza de propuesta | no disponible | 764-918 tok/s |
| Sin drafting (plain decode) | no aplica | 213 tok/s |

La variante Dense8 del mismo modelo reporta 272 tok/s en decodificación plana (28 % más rápida) y 977-979 tok/s con drafting en el problema verbal, con perplejidad 4,7177 frente a 4,7195 de este artefacto (KV en BF16).

## Requisitos de hardware

- VRAM estimada: el artefacto principal ocupa 25,98 GB; el autor indica que cabe en una RTX 5090 de 32 GB con todos los expertos enrutados residentes en VRAM.
- La tabla PLE de n-gramas (34,49 GB en BF16 P12) se lee desde disco NVMe, no desde VRAM; se recomienda almacenarla en una unidad NVMe.
- GPU recomendadas: RTX 5090 (Blackwell, 32 GB) es el objetivo declarado; no se mencionan A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, en RTX 5090. No se indica compatibilidad con GPU de menos VRAM.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA), compilado desde GitHub `main` en el commit `d592f0fab` o posterior; el adaptador de bucle requiere `7faa18ab7` o posterior. No hay release de Windows que lo ejecute todavía.
- Latencia y throughput: 213 tok/s en decodificación plana, 405-481 tok/s con MTP y 764-918 tok/s con DFlash2, medidos en RTX 5090 con KV INT8 y 512 tokens generados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Infernix (este) | 35B totales / ~3B activos | no disponible | 213 tok/s plano; 405-918 tok/s con drafting en RTX 5090 | Apache 2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix | 35B totales / ~3B activos | no disponible | 272 tok/s plano; 977-979 tok/s con drafting; perplejidad 4,7177 | Apache 2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix | 35B totales / ~3B activos | no disponible | mismo modo de decodificación; calibración de expertos ligeramente distinta | Apache 2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-FP8-Infernix | 35B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, motor Infernix |

## Limitaciones y advertencias

- El propio autor advierte que el artefacto, la receta de conversión, el motor y buena parte de la model card se hicieron con IA y que es trabajo de aficionado, probablemente incompleto o no del todo preciso.
- Requiere compilar Infernix desde GitHub `main` en un commit concreto; no existe release de Windows que lo ejecute y las versiones anteriores lo rechazan al arranque.
- Dependencia de disco NVMe para la tabla PLE de n-gramas (34,49 GB); sin ella el modelo no funciona.
- La cuantización NVFP4 a 4 bits introduce pérdida de precisión frente al modelo BF16 original; el autor reporta KL de 0,7-2,5 % inferior en la calibración de RadixArk frente a la de NVIDIA, pero no hay evaluación de calidad en benchmarks estándar.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible; limita el diseño de aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el motor Infernix y los drafters recuantizados deben verificarse por separado.
- El artefacto se actualizó el 2026-12-07 con nuevas cabezas MTP; descargas anteriores deben repetirse para obtener el drafter actualizado (`artifact_id` `a02b496189da4e44b921954583789f6b`).
- Incluye un sidecar opcional de "refusal-cut" y un adaptador de bucle de Jason Titus (MIT) que no forman parte del modelo base y deben revisarse antes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Modelo base (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Variante Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Variante NVIDIA NVFP4 Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Variante FP8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
