# vogel61/Qwen4-35B-A3B-oQ5h-mtp

## Resumen

Qwen4-35B-A3B-oQ5h-mtp es una cuantización mixta del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario vogel61 mediante la herramienta oQ (oMLX v0.8.5). El resultado es un checkpoint en formato MLX (safetensors) pensado para ejecutarse en hardware Apple Silicon, con un total de 30.390.942.355 parámetros lógicos y un peso en disco de 41,8 GB. El modelo conserva la naturaleza image-text-to-text del original, por lo que acepta entradas de imagen y texto y genera texto.

La particularidad de esta versión es su esquema de cuantización de precisión mixta: no todos los tensores se cuantizan al mismo nivel. La tabla de embeddings N-gram, que concentra 20.480 millones de parámetros lógicos (el 67,39% del total), se almacena en affine 5-bit con grupo 32 a 6,00 bits efectivos por peso, mientras que determinadas capas se mantienen en BF16 o incluso en U32. El resultado es un promedio efectivo de 21,362 bits por peso excluyendo la tabla N-gram, o 11,010 bits por peso considerando el checkpoint completo.

El modelo base Qwen4-35B-A3B es un MoE de Qwen con 35B de parámetros totales y 3B activos, e incluye una cabeza MTP (multi-token prediction) que aquí se conserva cuantizada a 0,611 GB. Esta ficha documenta exclusivamente la versión cuantizada; los datos sobre el modelo original que no aparecen en la información proporcionada se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con cabeza MTP; pesos en formato MLX |
| Parámetros totales | 30.390.942.355 (lógicos, según safetensors) |
| Parámetros activos | 3B (según denominación del modelo base A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: affine 5-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, U32, N-gram affine 5-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

Desglose de almacenamiento por componente:

| Componente | Pesos lógicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 8,605B | 24,960 GB / 23,245 GiB |
| Embedding N-gram | 20,480B | 15,360 GB / 14,305 GiB |
| Visión | 0,447B | 0,893 GB / 0,832 GiB |
| Cabeza MTP | 0,859B | 0,611 GB / 0,569 GiB |
| Total | 30,391B | 41,824 GB / 38,951 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B de parámetros totales y 3B activos por token, con capacidad multimodal de entrada imagen-texto. Esta versión cuantizada no aporta información sobre el entrenamiento del original: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de este checkpoint es el esquema de cuantización de precisión mixta generado con oQ (oMLX v0.8.5). La distribución de bits es deliberadamente heterogénea: las capas sensibles se mantienen en BF16 (0,973B de pesos lógicos, 1,813 GiB) o en U32 (5,276B de pesos lógicos, 19,656 GiB, el mayor bloque de almacenamiento tras el embedding N-gram), mientras que el resto se reparte entre affine 5-bit, 6-bit y 8-bit con distintos tamaños de grupo. La tabla de embedding N-gram (20,480B de pesos lógicos) se cuantiza a affine 5-bit con grupo 32, logrando 6,00 bits efectivos por peso. El modelo conserva además la cabeza MTP del original, lo que permite decodificación multi-token especulativa.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text, heredadas del modelo base.
- Razonamiento y generación de código: capacidades propias de un MoE de la familia Qwen, aunque no se documentan resultados específicos en la información disponible.
- Decodificación multi-token prediction (MTP) gracias a la cabeza MTP conservada en el checkpoint.
- Ejecución nativa en Apple Silicon mediante la librería MLX.
- Soporte de tool calling, agentes y multi-step reasoning: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y los 41,8 GB de checkpoint permiten ejecutar el modelo en equipos con memoria unificada suficiente (por ejemplo, Mac Studio con 64 GB o más), sin GPU dedicada.
- Prototipado multimodal en local: al aceptar imagen y texto, sirve para experimentar con pipelines de descripción de imágenes, extracción de información de documentos escaneados o respuesta a preguntas sobre capturas, sin depender de APIs externas.
- Evaluación de cuantización mixta: el checkpoint es útil para investigadores que quieran medir el impacto de un esquema 5/6/8-bit mixto frente al modelo BF16 en tareas de razonamiento y generación.
- Generación de texto asistida con decodificación especulativa: la cabeza MTP permite acelerar la generación en entornos MLX, adecuado para aplicaciones interactivas de escritorio.
- Desarrollo de asistentes de código en local: un MoE con 3B activos reduce el coste por token y encaja en flujos de autocompletado o revisión de código en el propio equipo del desarrollador.
- Investigación sobre eficiencia de memoria: el desglose por componente (embedding N-gram de 14,3 GiB frente a 23,2 GiB del modelo de lenguaje) permite estudiar dónde asignar bits en modelos con tablas de embeddings de gran tamaño.
- Despliegue de demos privadas: al ejecutarse en local, facilita pruebas con datos sensibles sin enviarlos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 38,951 GiB en disco; para inferencia hay que sumar la caché KV y los buffers de activación, por lo que se recomienda un mínimo de 48 GB de memoria unificada y, con holgura, 64 GB o más.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 en sus variantes Pro, Max y Ultra) con memoria unificada suficiente; la librería MLX no está pensada para GPUs NVIDIA.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables directamente a este checkpoint en formato MLX; requerirían conversión a otro formato, no documentada en la información disponible.
- Despliegue: MLX (librería indicada en la model card) y oMLX; vLLM, llama.cpp, Ollama o TGI no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ5h-mtp (este) | 30,391B lógicos | 3B | no disponible | MLX safetensors, cuantización mixta | no disponible |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | safetensors BF16 | no disponible |
| Otras cuantizaciones del mismo base | no disponible | 3B | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de otras alternativas documentadas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización mixta introduce pérdida de precisión respecto al modelo BF16; el impacto real en calidad no está medido en la información disponible.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable directamente a GPUs NVIDIA sin conversión.
- La licencia no está declarada en la model card, por lo que no se puede confirmar el uso comercial; hay que remitirse a la licencia del modelo base Qwen4-35B-A3B.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluaciones publicadas para esta versión.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: es un artefacto reciente y sin validación comunitaria.
- El desglose de bits incluye un bloque U32 de 19,656 GiB (5,276B de pesos lógicos) que conviene revisar antes de asumir que toda la carga está en 5 bits.
- No se han publicado resultados de benchmarks que permitan comparar esta cuantización con el original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vogel61/Qwen4-35B-A3B-oQ5h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
