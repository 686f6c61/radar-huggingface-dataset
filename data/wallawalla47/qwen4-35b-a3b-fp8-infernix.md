# wallawalla47/Qwen4-35B-A3B-FP8-Infernix

## Resumen

Qwen4-35B-A3B-FP8-Infernix es un empaquetado del checkpoint oficial FP8 de Qwen4-35B-A3B, un modelo de lenguaje multimodal de arquitectura Mixture-of-Experts (MoE) desarrollado por Qwen, preparado por el usuario wallawalla47 para el motor de inferencia Infernix (C++/CUDA). El modelo base combina un tronco de texto con torre de visión y un cabezal MTP (multi-token prediction), y esta versión lo reorganiza para ejecutarse en una única GPU RTX 5090 de 32 GB mediante una caché de expertos en VRAM respaldada por RAM o SSD.

La conversión es bit-exacta respecto a los pesos originales de Qwen: el modelo de texto y la torre de visión se mantienen sin cambios, y solo los drafters (MTP y DFlash2) se recuantizan. El artefacto incluye además un cabezal de propuesta para `--lm-head-draft`, copias de 2 bits de los cabezales y una tabla n-gram PLE separada de 20,48 GB. La relevancia actual radica en que permite servir un MoE de 35B con expertos en FP8 sobre hardware de consumo, usando decodificación especulativa (MTP y DFlash2) para alcanzar cientos de tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con tronco de texto, torre de visión y cabezal MTP |
| Parametros totales | 35B (denominacion del modelo; desglose exacto no disponible) |
| Parametros activos | 3B (denominacion A3B; desglose exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (expertos enrutados, 30 GiB), proyecciones 8-bit `q8_g32_fp16`, expertos enrutados del drafter MTP 4-bit `q4_g64_fp16`, cabezales en 2-bit, tabla n-gram PLE en FP8 con escala BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (dos ficheros: 32.000.000.000 y 8.110.240.000 bytes), `.ngram` (20.480.462.848 bytes), `conversion.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 35B parámetros totales y 3B activos por token, equipado con torre de visión para entrada image-text-to-text. El artefacto empaqueta el checkpoint FP8 oficial de Qwen junto con el drafter MTP actualizado el 2026-12-07 (commit `aeea6b313e`), el drafter DFlash2 de RadixArk, un cabezal de propuesta para `--lm-head-draft` y copias de 2 bits de los cabezales. Los expertos enrutados en FP8 ocupan unos 30 GiB y no caben en la VRAM de la RTX 5090 junto al resto del modelo, por lo que Infernix los mantiene en RAM o SSD detrás de una caché de expertos en VRAM.

La innovación técnica principal es la decodificación especulativa combinada: MTP (multi-token prediction) y DFlash2 con cabezal de propuesta. Según las mediciones del autor en RTX 5090 con KV en INT8, greedy, 512 tokens y tres prompts cortos, `--spec mtp --draft-tokens auto` acepta entre 3,38 y 4,55 tokens por ronda y decodifica 286-351 tok/s (tras una primera ejecución a 224 tok/s que reaprende la caché de expertos), mientras que DFlash2 alcanza 433-577 tok/s y es la opción por defecto de `--spec auto`. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento multimodal image-text-to-text mediante torre de visión.
- Razonamiento y generación de código (los prompts de medición incluyen un problema verbal, código Python y una ecuación cuadrática).
- Decodificación especulativa con MTP y DFlash2, con borradores para entre uno y ocho requests simultáneos según la versión del motor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en una RTX 5090: el artefacto está diseñado para servir el MoE de 35B en 32 GB de VRAM manteniendo los expertos en RAM tras una caché en VRAM, lo que permite ejecutar un modelo de esta escala en hardware de consumo.
- Generación de código asistida: los benchmarks del autor incluyen prompts de código Python y el modelo soporta decodificación especulativa que acelera la generación de secuencias largas de código hasta 433-577 tok/s con DFlash2.
- Asistencia conversacional multimodal: la torre de visión permite procesar imágenes junto a texto en un pipeline image-text-to-text, adecuado para tareas de descripción, extracción de información o preguntas sobre imágenes.
- Servicio concurrente de baja latencia: Infernix soporta borradores para entre uno y ocho requests simultáneos, lo que permite atender varias peticiones en paralelo en una sola GPU.
- Evaluación de cuantizaciones FP8 frente a NVFP4: el autor publica alternativas NVFP4 (NVIDIA y RadixArk) con los expertos en VRAM, por lo que este artefacto sirve para comparar fidelidad FP8 bit-exacta frente a velocidad NVFP4.
- Investigación sobre decodificación especulativa: la inclusión de MTP, DFlash2 y cabezal de propuesta permite medir tasas de aceptación de tokens por ronda y throughput en distintos modos (`--spec mtp`, `--spec auto`).
- Despliegue con offload de expertos a SSD: el diseño admite mantener los expertos en SSD cuando la RAM es insuficiente, útil para entornos con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de throughput en RTX 5090 (greedy, 512 tokens, KV INT8, tres prompts cortos, cada uno ejecutado dos veces):

| Modo | Tokens aceptados por ronda | Throughput |
|---|---|---|
| `--spec mtp --draft-tokens auto` (drafter 2026-12-07) | 3,38-4,55 | 286-351 tok/s (primera ejecución: 224 tok/s) |
| `--spec auto` (DFlash2 con cabezal de propuesta) | no disponible | 433-577 tok/s |

## Requisitos de hardware

- VRAM: el artefacto está pensado para una RTX 5090 de 32 GB; los expertos enrutados en FP8 (unos 30 GiB) no caben en VRAM junto al resto del modelo y se sirven desde RAM o SSD mediante caché de expertos.
- GPU recomendadas: RTX 5090 (Blackwell, 32 GB) es el objetivo declarado; no se especifican otras GPU.
- GPU de consumo: sí, en RTX 5090; no hay datos para otras tarjetas de consumo.
- Despliegue: exclusivamente mediante el motor Infernix (C++/CUDA), desde el commit `f07ff163c` (2026-12-05) o posterior; versiones anteriores rechazan el artefacto al arranque. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 286-351 tok/s con MTP y 433-577 tok/s con DFlash2 en las condiciones medidas por el autor.
- Almacenamiento: el repositorio ocupa 100,8 GB; los dos ficheros `.infernix` suman unos 40,1 GB y la tabla `.ngram` otros 20,48 GB.
- Memoria del sistema: el autor indica que con la colocación por defecto del CLI unos 6.100 expertos quedan en RAM y 8.300 en VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Infernix (este) | 35B totales / 3B activos | no disponible | 286-351 tok/s (MTP), 433-577 tok/s (DFlash2) en RTX 5090 | Apache 2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix | 35B totales / 3B activos | no disponible | no disponible; el autor lo recomienda y sus expertos caben en VRAM | Apache 2.0 (modelo base) | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix | 35B totales / 3B activos | no disponible | no disponible; expertos en VRAM | Apache 2.0 (modelo base) | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-NVFP4-Infernix (RadixArk) | 35B totales / 3B activos | no disponible | no disponible; expertos en VRAM | Apache 2.0 (modelo base) | Hugging Face, motor Infernix |

## Limitaciones y advertencias

- El propio autor declara que el artefacto, la receta de conversión, el motor y buena parte de la model card se hicieron con IA (principalmente Claude Opus 5.5) y que es trabajo de aficionado, probablemente incompleto o no del todo exacto.
- La inferencia requiere una versión concreta del motor Infernix (commit `f07ff163c` o posterior); builds anteriores rechazan el artefacto al arranque, y algunas funcionalidades dependen de commits específicos.
- Los expertos no caben en VRAM: el rendimiento depende de la caché de expertos y de la memoria del sistema; la primera ejecución tras un cambio de caché es más lenta (224 tok/s frente a 286-351 tok/s).
- El artefacto se actualizó el 2026-12-07 con los nuevos cabezales MTP; las descargas anteriores deben repetirse para obtener el drafter actualizado (`artifact_id` `5acdac87027a475f833e65df64723959`).
- Los drafters se recuantizan (proyecciones MTP 8-bit, expertos enrutados 4-bit), por lo que no son bit-exactos, aunque el autor indica que no cambian la salida de una petición individual.
- El campo `inference: false` aparece en la model card; no hay integración con pipelines estándar de Hugging Face.
- Riesgo de alucinación, sesgos conocidos y limitaciones de idioma o contexto: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los artefactos derivados deben cumplir las condiciones de atribución de dicha licencia.
- El repositorio incluye una carpeta opcional `ablation/refusal-cut-v1-qwen4-35b-a3b/` cuyo contenido y efecto no se detallan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Commit del motor `f07ff163c`: https://github.com/Wallawalla47/Infernix/commit/f07ff163c
- Commit del motor `82581da76`: https://github.com/Wallawalla47/Infernix/commit/82581da76
- Commit del motor `93934e15b`: https://github.com/Wallawalla47/Infernix/commit/93934e15b
- Commit del motor `ae03f1ba0`: https://github.com/Wallawalla47/Infernix/commit/ae03f1ba0
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Alternativa NVFP4 recomendada: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Alternativa NVFP4: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix
- Alternativa NVFP4 de RadixArk: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Alternativa NVFP4 Dense8 de RadixArk: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
