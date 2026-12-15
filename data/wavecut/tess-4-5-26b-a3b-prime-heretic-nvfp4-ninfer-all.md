# WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer.all

## Resumen

Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer.all es un artefacto de inferencia cuantizado en NVFP4 del modelo Tess-4.5-26B-A3B-Prime-heretic, publicado por WaveCut. Se trata de una versión decensored (sin filtros de seguridad) de Duckets/Tess-4.5-26B-A3B-Prime, que a su vez es un derivado de Inkling 2 Mini con un LoRA Prime de nokeep fusionado. El modelo base tiene 26,4B parámetros totales con 3,4B activos por token, lo que lo sitúa en la categoría de mezcla de expertos (MoE) de tamaño medio.

La relevancia de este artefacto radica en su empaquetado: un único archivo `.ninfer` de 17,7 GiB que contiene el modelo, la torre de visión, y dos drafters de decodificación especulativa (DSpark y DFlash2). Está diseñado exclusivamente para NInfer-all, un fork de NInfer mantenido por el autor, y no es compatible con builds upstream de NInfer ni con otros runtimes habituales como llama.cpp, vLLM u Ollama. La arquitectura subyacente es un transformer con bucles (looped transformer) y MoE, con capacidades de visión, tool calling y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con MoE (24 capas almacenadas, 48 visitas; capas 6-17 ejecutadas tres veces) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | 65.536 tokens (configurado con `--max-context 65536`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados capas 0-19), Q8_0 (atención, cabeza, tabla de tokens, expertos capas 20-23), FP32 (router, convoluciones, controladores de bucle, normas), BF16 (proyección de parches), IQ4_NL (drafter DSpark), Q8_G32 (drafter DFlash2) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v3); el repo también incluye tags gguf y nvfp4 |
| Tamano del repo | 19,0 GB (archivo único de 17,7 GiB) |
| Libreria | ninfer (requiere NInfer-all, fork de iamwavecut) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles (looped transformer) y mezcla de expertos. Las 24 capas almacenadas se ejecutan como 48 visitas, con las capas centrales 6-17 repetidas tres veces. Los expertos enrutados de las capas 0-19 conservan los valores NVFP4 del checkpoint original bit a bit; el resto de componentes siguen la receta del artefacto Tess-4.5-26B-A3B-NVFP4-NInfer.all. La torre de visión proviene de `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org (346 MB), y se incluyen dos drafters de decodificación especulativa: DSpark (373 MB, IQ4_NL con cuantización ponderada por entrada) y DFlash2 de incoai (Q8_G32, BF16 en convoluciones y codebooks).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo es una versión "heretic" (decensored), lo que implica que se ha eliminado o reducido el alineamiento de seguridad del modelo original, pero no se detalla el procedimiento. La innovación técnica destacable es el empaquetado en un único archivo NInfer v3 con decodificación especulativa integrada y soporte de visión, además del uso de cuantización NVFP4 en expertos y Q8_0 en atención.

## Capacidades

- Generación de texto y razonamiento multi-paso (tag de reasoning en el modelo base).
- Capacidades de visión: pipeline image-text-to-text con torre de visión integrada.
- Tool calling / function calling (tag explícito en el modelo).
- Soporte de agentes y razonamiento multi-paso.
- Decodificación especulativa con dos drafters integrados (DSpark y DFlash2) para acelerar la generación.
- Multilingüe: limitado a inglés según la model card.
- Modo "uncensored/decensored": sin filtros de seguridad en las respuestas.
- Contexto largo de hasta 65.536 tokens.

## Casos de uso

- Asistente de código en producción: el modelo soporta tool calling y razonamiento multi-paso, lo que permite integrarlo en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores, con la ventaja de la decodificación especulativa para reducir latencia.
- Análisis de documentos con imágenes: gracias a la torre de visión y al contexto de 65.536 tokens, puede procesar capturas de pantalla, diagramas o documentos escaneados y extraer información estructurada en conversaciones multi-turno.
- Agentes autónomos de investigación: el soporte de tool calling y razonamiento multi-paso lo hace adecuado para agentes que consultan APIs, buscan información y sintetizan resultados, aunque limitado al inglés.
- Generación de contenido sin restricciones: la naturaleza decensored del modelo permite usarlo en escenarios donde los filtros de seguridad de modelos comerciales bloquean contenido legítimo (ficción, investigación de seguridad, red teaming), siempre que se cumpla la licencia Apache-2.0.
- Prototipado rápido de aplicaciones multimodal: al estar todo empaquetado en un único archivo con visión y drafters incluidos, simplifica el despliegue en entornos de desarrollo con GPU NVIDIA.
- Evaluación de modelos MoE en investigación: el artefacto permite estudiar el comportamiento de un looped transformer con MoE y decodificación especulativa en un runtime concreto (NInfer-all), útil para benchmarking de arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una imagen (`assets/speed-memory.png`) sobre velocidad de decodificación y memoria de GPU para los pesos, pero no se proporcionan cifras numéricas en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 17,7 GiB; se requiere al menos ~20-24 GB de VRAM para cargar el modelo completo con contexto moderado, y más para contexto de 65.536 tokens.
- GPU recomendadas: NVIDIA con soporte CUDA 13.4 (o CUDA 12.9 para Tesla V100). No se especifican modelos concretos, pero el tamaño sugiere GPUs de 24 GB o más (RTX 4090, A6000, A100, H100).
- Cabe en consumer GPU: sí, en GPUs NVIDIA de 24 GB o más (RTX 4090, RTX 3090) con cuantización NVFP4, aunque el contexto largo puede requerir más memoria.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer-all, release 2026-12-05.6 o posterior) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para V100). No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada (solo se referencia la imagen de speed-memory sin cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer.all | 26,4B totales / 3,4B activos | 65.536 | Apache-2.0 | Solo NInfer-all |
| Tess-4.5-26B-A3B-NVFP4-NInfer.all (WaveCut) | 26,4B / 3,4B | 65.536 | Apache-2.0 | Solo NInfer-all |
| Tess-4.5-26B-A3B-Prime-heretic (WaveCut, base) | 26,4B / 3,4B | no disponible | Apache-2.0 | Formato base (safetensors/gguf según repo) |
| Duckets/Tess-4.5-26B-A3B-Prime | 26,4B / 3,4B | no disponible | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento para comparar con alternativas de otros autores. La diferencia clave entre este artefacto y el resto es el empaquetado NInfer v3 con visión y drafters integrados, y la dependencia exclusiva de NInfer-all.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: el archivo no funciona con NInfer upstream ni con otros runtimes; requiere el fork de iamwavecut y una release concreta (2026-12-05.6 o posterior).
- Modelo decensored: al ser una versión "heretic", no tiene filtros de seguridad, lo que puede generar contenido inapropiado o peligroso sin advertencia; requiere supervisión en producción.
- Solo inglés: la model card declara únicamente el idioma inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no se han publicado benchmarks que cuantifiquen la fiabilidad; como todo modelo generativo, puede inventar información.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los componentes de terceros (torre de visión de ggml-org, drafter DFlash2 de incoai) pueden tener sus propias condiciones; no se detallan en la información disponible.
- Sin datos de entrenamiento: se desconoce el dataset, el número de tokens y si hubo RLHF/DPO, lo que dificulta evaluar sesgos y calidad.
- Contexto largo: el soporte de 65.536 tokens puede degradar el rendimiento en memoria y latencia en GPUs de 24 GB.
- Formato propietario: el `.ninfer` no es interoperable con herramientas estándar, lo que limita la portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer.all
- Modelo base: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Modelo original: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Artefacto de referencia: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer.all
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto del autor: https://selit.ski/#contact
