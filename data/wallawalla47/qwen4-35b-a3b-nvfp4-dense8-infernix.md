# wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-Dense8-Infernix es una conversión del modelo Qwen4-35B-A3B de Qwen (en la cuantización NVFP4 de RadixArk) empaquetada específicamente para Infernix, un motor de inferencia en C++/CUDA desarrollado por el autor del artefacto (wallawalla47). El modelo es un transformer MoE multimodal (image-text-to-text) de 35.000 millones de parámetros totales y 3.000 millones activos, con capacidad de decodificación especulativa mediante cabezas MTP (multi-token prediction) y un drafter DFlash2.

La relevancia de este artefacto reside en que permite ejecutar el modelo completo, con todos los expertos enrutados residentes en VRAM, en una única GPU RTX 5090 de 32 GB gracias a la cuantización NVFP4 y a una tabla n-gram PLE en FP8 almacenada como volumen separado. El repositorio incluye además el vision tower, un proposal head para `--lm-head-draft`, copias de 2 bits de las cabezas y un sidecar opcional de refusal-cut.

Se trata de trabajo hobby generado en gran parte con asistencia de IA (según advierte el propio autor), por lo que la ficha debe leerse con las cautelas habituales de un artefacto no oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForCausalLM) con MTP y drafter DFlash2 |
| Parámetros totales | 35B (denominación del modelo) |
| Parámetros activos | 3B (denominación A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 para expertos enrutados; proyecciones densas en 8 bits; tabla n-gram PLE en FP8; copias de cabezas en 2 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix); tabla n-gram en `.ngram` (FP8) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos por token, que incluye un vision tower para entrada image-text-to-text y un módulo MTP (multi-token prediction) para decodificación especulativa. Qwen republicó el módulo MTP el 2026-12-07 con cabezas de drafting mejoradas, manteniendo el resto de pesos sin cambios; este artefacto incorpora ese nuevo drafter desde RadixArk/Qwen4-35B-A3B-NVFP4 (commit `b5e5f103d0`), con proyecciones en 8 bits (`q8_g32_fp16`) y expertos enrutados en 4 bits (`q4_g64_fp16`).

La conversión "Dense8" mantiene bit-exactos los expertos NVFP4 y la tabla n-gram FP8 de RadixArk, y almacena en 8 bits las proyecciones densas que el checkpoint original conserva en BF16. El artefacto incluye también el drafter DFlash2 de RadixArk, un proposal head para `--lm-head-draft`, copias de 2 bits de las cabezas y un sidecar opcional de refusal-cut. La tabla n-gram PLE (160.003.584 filas) se distribuye como volumen separado de 20,48 GB en FP8. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento multimodal image-text-to-text mediante el vision tower incluido.
- Razonamiento y generación de código (el autor reporta pruebas con problemas de palabras, código Python y ecuaciones cuadráticas).
- Decodificación especulativa mediante MTP (`--spec mtp`) y DFlash2 con proposal head (`--spec auto`), con aceptación de 3,36-4,96 tokens por ronda en MTP y velocidades de 926-1.200 tok/s con DFlash2.
- Soporte de cuantización NVFP4 orientada a GPUs Blackwell (RTX 5090).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inferencia local en una única RTX 5090: el artefacto está diseñado para ejecutar el modelo completo con todos los expertos enrutados en VRAM (32 GB), lo que permite desplegar un MoE de 35B en hardware de consumo.
- Asistente conversacional multimodal: el vision tower incluido permite procesar imágenes junto con texto en un pipeline image-text-to-text, adecuado para tareas de descripción, VQA o extracción de información de documentos.
- Generación de código asistida: el modelo se ha probado con prompts de código Python; su velocidad de decodificación (557-657 tok/s con MTP, 926-1.200 tok/s con DFlash2 en RTX 5090) lo hace viable para autocompletado interactivo.
- Razonamiento matemático: el autor reporta pruebas con problemas de palabras y ecuaciones cuadráticas, escenarios típicos de asistencia matemática paso a paso.
- Investigación en decodificación especulativa: el artefacto incluye MTP, DFlash2 y proposal head, lo que lo convierte en un banco de pruebas para estudiar técnicas de drafting y aceptación de tokens.
- Evaluación de cuantización NVFP4: al conservar bit-exactos los expertos NVFP4 y la tabla n-gram FP8 de RadixArk, sirve para medir el impacto de cuantizar proyecciones densas a 8 bits frente a la alternativa bit-exacta (perplejidad 4,7177 frente a 4,7195 en BF16 KV).
- Despliegue con refusal-cut opcional: el sidecar permite ajustar el comportamiento de rechazo del modelo sin modificar los pesos principales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta mediciones de rendimiento de inferencia en RTX 5090 con KV en INT8, greedy, 512 tokens, tres prompts cortos:

| Métrica | Dense8 (este artefacto) | Bit-exact (NVFP4-Infernix) |
|---|---|---|
| Decodificación plana | 272 tok/s | 213 tok/s |
| Decodificación con drafting (problema de palabras) | 977-979 tok/s | 835-853 tok/s |
| Perplejidad (BF16 KV) | 4,7177 | 4,7195 |
| Aceptación MTP (nuevo drafter) | 3,36-4,96 tokens/ronda | no disponible |
| Velocidad MTP | 557-657 tok/s | no disponible |
| Velocidad DFlash2 | 926-1.200 tok/s | no disponible |

## Requisitos de hardware

- VRAM estimada: el artefacto principal ocupa 24,02 GB y la tabla n-gram PLE 20,48 GB; el autor indica que cabe en una RTX 5090 de 32 GB con todos los expertos enrutados residentes en VRAM (la tabla n-gram se gestiona como volumen separado).
- GPU recomendadas: RTX 5090 (Blackwell, 32 GB) es el objetivo declarado; la cuantización NVFP4 requiere soporte Blackwell.
- No cabe en GPUs consumer de gama inferior (24 GB o menos) sin offloading adicional.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA), compilado desde GitHub `main` en commit `d592f0fab` o posterior; no hay release de Windows que lo ejecute. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 272 tok/s en decodificación plana, 557-657 tok/s con MTP y 926-1.200 tok/s con DFlash2 en RTX 5090 (greedy, 512 tokens, INT8 KV, tres prompts cortos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix (este) | 35B totales / 3B activos | No disponible | 272 tok/s plano; 926-1.200 tok/s con DFlash2 (RTX 5090) | Apache 2.0 | Hugging Face, formato `.infernix` |
| Qwen4-35B-A3B-NVFP4-Infernix (bit-exact) | 35B / 3B | No disponible | 213 tok/s plano; 835-853 tok/s con drafting | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix | 35B / 3B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8-Infernix | 35B / 3B | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El autor advierte explícitamente que el artefacto, la receta de conversión, el motor y gran parte de la model card se generaron con IA (principalmente Claude Opus 5.5) y que es trabajo hobby, probablemente incompleto o no del todo preciso.
- Requiere una versión concreta del motor Infernix (commit `d592f0fab` o posterior; `7faa18ab7` para el loop adapter); builds antiguas rechazan el artefacto al arranque porque no reconocen `Qwen4MoeForCausalLM`. No hay release de Windows.
- Dependencia de hardware Blackwell: la cuantización NVFP4 no es portable a GPUs anteriores.
- La tabla n-gram PLE es un volumen separado de 20,48 GB que debe descargarse y gestionarse aparte.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una cuantización de Qwen4-35B-A3B, hereda los del modelo base, que no se detallan.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el artefacto es una conversión no oficial y el modelo base debe verificarse por separado.
- Los benchmarks estándar (MMLU, HumanEval, GSM8K) no están publicados; las únicas métricas son de velocidad y perplejidad en tres prompts cortos.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Modelo base (cuantización): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Alternativa bit-exact: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Alternativa NVIDIA NVFP4: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Alternativa FP8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
