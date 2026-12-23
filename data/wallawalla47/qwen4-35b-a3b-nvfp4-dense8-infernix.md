# wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-Dense8-Infernix es una conversión empaquetada del modelo multimodal Qwen4-35B-A3B de Qwen, partiendo de la cuantización NVFP4 de RadixArk, para ejecutarse con Infernix, un motor de inferencia C++/CUDA desarrollado por wallawalla47. El objetivo del artefacto es permitir la ejecución completa de un modelo MoE de 35.000 millones de parámetros totales con todos los expertos enrutados residentes en la VRAM de una única GPU consumer de gama alta (RTX 5090, 32 GB), algo que los formatos convencionales no permiten sin descargar expertos a memoria del sistema.

La conversión mantiene bit-exactos los expertos NVFP4 y la tabla n-gram FP8 de RadixArk, y almacena en 8 bits las proyecciones densas que el checkpoint original conserva en BF16 (de ahí el sufijo "Dense8"). El artefacto integra en un único archivo el modelo de texto, el borrador MTP (multi-token prediction), el borrador DFlash2, la torre de visión, una cabeza de propuesta para `--lm-head-draft` y copias de 2 bits de las cabezas. La tabla PLE n-gram se distribuye como volumen separado en FP8.

Es relevante porque demuestra una vía práctica de servir modelos MoE multimodales de gran tamaño en hardware consumer mediante cuantización NVFP4, decodificación especulativa (DFlash2 y MTP) y un formato de pesos específico del motor. El propio autor advierte que se trata de trabajo amateur generado en gran parte con asistencia de IA y que puede contener imprecisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (clase `Qwen4MoeForCausalLM`) con torre de visión, MTP y DFlash2 |
| Parametros totales | 35.000 millones (según el nombre del modelo base) |
| Parametros activos | A3B (aproximadamente 3.000 millones activos por token, según el nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), 8 bits `q8_g32_fp16` (proyecciones densas y MTP), 4 bits `q4_g64_fp16` (expertos enrutados del MTP), FP8 (tabla n-gram PLE), 2 bits (copias de las cabezas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propio de Infernix) + volumen `.ngram` separado |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Incluye embeddings por capa (PLE) que consultan una tabla n-gram de 160.003.584 filas, almacenada en este repositorio como volumen FP8 separado de 20,48 GB y leída por el motor en bloques aleatorios de 4 KiB. El artefacto también incorpora la torre de visión del modelo, lo que lo convierte en un modelo image-text-to-text.

La conversión aplicada por el autor parte de la cuantización NVFP4 de RadixArk y preserva bit-exactos los expertos NVFP4 y la tabla n-gram FP8. Las proyecciones densas que el checkpoint mantiene en BF16 se almacenan en 8 bits. El artefacto incluye además el borrador MTP actualizado por Qwen el 7 de diciembre de 2026 (tensores BF16 sincronizados bit a bit desde Qwen/Qwen4-35B-A3B, commit `e45bb9529f`), el borrador DFlash2 de RadixArk, una cabeza de propuesta y copias de 2 bits de las cabezas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación técnica principal es la decodificación especulativa doble: DFlash2 con cabeza de propuesta y MTP. En mediciones del autor sobre RTX 5090 con KV en INT8, 512 tokens y decodificación greedy, MTP con `--draft-tokens auto` aceptó entre 3,36 y 4,96 tokens por ronda y decodificó 557-657 tok/s (frente a 409-457 tok/s con el borrador anterior), mientras que DFlash2 alcanzó 926-1.200 tok/s. La decodificación simple sin especulación se midió en 272 tok/s.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text, torre de visión incluida en el artefacto).
- Razonamiento y resolución de problemas (el autor cita pruebas con problemas verbales y ecuaciones cuadráticas).
- Generación de código (el autor cita pruebas con código Python).
- Decodificación especulativa mediante MTP y DFlash2 para acelerar la generación.
- Modo de borrador de cabeza LM (`--lm-head-draft`) mediante la cabeza de propuesta incluida.
- Adaptador de bucle opcional (Looped Qwen4-35B-A3B, de Jason Titus, licencia MIT) incluido en el repositorio.
- Sidecar opcional de "refusal-cut" para modificar el comportamiento de rechazo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE multimodal de 35B en una sola RTX 5090: el artefacto está diseñado para mantener todos los expertos enrutados en VRAM (32 GB) gracias a la cuantización NVFP4 y al formato `.infernix`, lo que permite desplegar un modelo de esta escala en hardware consumer sin descarga de expertos.
- Asistentes conversacionales con entrada de imagen: al incluir la torre de visión, el modelo puede atender consultas sobre imágenes en conversaciones multi-turno, por ejemplo análisis de capturas, documentos escaneados o fotografías técnicas.
- Generación de código asistida en local: el autor valida el modelo con prompts de código Python; su velocidad con decodificación especulativa (926-1.200 tok/s con DFlash2) lo hace apto para autocompletado y generación interactiva en estaciones de trabajo con GPU Blackwell.
- Razonamiento matemático y problemas verbales: las pruebas del autor incluyen problemas verbales y ecuaciones cuadráticas, escenarios típicos de asistencia educativa o resolución de ejercicios con verificación paso a paso.
- Experimentación en investigación sobre decodificación especulativa: el artefacto integra dos borradores (MTP y DFlash2) y una cabeza de propuesta, lo que permite comparar estrategias de drafting y medir tasas de aceptación en un mismo modelo.
- Evaluación de cuantización NVFP4 en MoE: al preservar bit-exactos los expertos de RadixArk y ofrecer una alternativa bit-exacta (Qwen4-35B-A3B-NVFP4-Infernix), sirve para estudiar el impacto de cuantizar las proyecciones densas a 8 bits (perplejidad 4,7177 frente a 4,7195 en BF16 KV).
- Personalización del comportamiento de rechazo: el sidecar opcional de refusal-cut permite ajustar las respuestas de negativa del modelo sin reentrenar, útil en entornos donde se necesita controlar qué solicitudes se rechazan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia en RTX 5090 (greedy, 512 tokens, KV en INT8):

| Metrica | Valor |
|---|---|
| Decodificación simple (sin especulación) | 272 tok/s |
| MTP con borrador nuevo (`--draft-tokens auto`) | 557-657 tok/s, 3,36-4,96 tokens aceptados por ronda |
| MTP con borrador anterior | 409-457 tok/s, 2,38-2,87 tokens aceptados por ronda |
| DFlash2 con cabeza de propuesta | 926-1.200 tok/s |
| Perplejidad (BF16 KV) | 4,7177 (frente a 4,7195 de la variante bit-exacta) |
| KL frente al modelo oficial de Qwen | 0,7-2,5 % menor que el checkpoint de NVIDIA en las mismas rutas |

## Requisitos de hardware

- VRAM estimada: el artefacto principal ocupa 24,02 GB y la tabla n-gram FP8 otros 20,48 GB; el autor indica que cabe en una RTX 5090 de 32 GB con todos los expertos enrutados en VRAM, lo que implica que la tabla n-gram se lee desde almacenamiento NVMe en bloques de 4 KiB en lugar de residir completa en VRAM.
- GPU recomendadas: RTX 5090 (32 GB) es el objetivo declarado; se requiere arquitectura Blackwell para NVFP4.
- GPU consumer: sí, en RTX 5090; no hay datos sobre otras GPU consumer.
- Almacenamiento: se recomienda un directorio NVMe para el artefacto y el volumen n-gram (el comando de descarga del autor usa `--local-dir <nvme dir>`).
- Opciones de despliegue: exclusivamente Infernix (motor C++/CUDA propio), compilado desde GitHub `main` en el commit `d592f0fab` o posterior; el adaptador de bucle requiere `7faa18ab7` o posterior. No hay release de Windows que lo ejecute. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 272 tok/s en decodificación simple, 557-657 tok/s con MTP y 926-1.200 tok/s con DFlash2, medidos en RTX 5090 con KV INT8 y 512 tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix (este) | 35B totales, ~3B activos | no disponible | 272 tok/s simple; 926-1.200 tok/s con DFlash2 (RTX 5090) | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B-NVFP4-Infernix (bit-exacto) | 35B totales, ~3B activos | no disponible | 213 tok/s simple; 835-853 tok/s con drafting | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix | 35B totales, ~3B activos | no disponible | mismo decode simple; KL 0,7-2,5 % mayor que RadixArk | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B-FP8-Infernix | 35B totales, ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, requiere Infernix |
| RadixArk/Qwen4-35B-A3B-NVFP4 (base) | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Hugging Face, formato no Infernix |

## Limitaciones y advertencias

- El autor declara explícitamente que el artefacto, la receta de conversión, el motor y la mayor parte de la model card se hicieron con IA (principalmente Claude Opus 5.5), que es trabajo amateur y que probablemente no sea completo ni totalmente preciso.
- Requiere una versión concreta del motor Infernix compilada desde GitHub `main` (commit `d592f0fab` o posterior); versiones anteriores lo rechazan al arranque porque no conocen la clase `Qwen4MoeForCausalLM`. No hay release de Windows.
- Dependencia de hardware Blackwell: NVFP4 no se ejecuta en GPU anteriores, lo que excluye la mayoría de GPU consumer y de centros de datos no Blackwell.
- La tabla n-gram PLE (20,48 GB) no está dentro del artefacto y se lee desde disco en bloques aleatorios de 4 KiB; el rendimiento depende de la velocidad y latencia del almacenamiento NVMe.
- La cuantización de las proyecciones densas a 8 bits introduce una diferencia mínima de calidad frente al checkpoint bit-exacto (perplejidad 4,7177 frente a 4,7195), aunque el autor la califica de despreciable.
- Los borradores MTP y DFlash2 son componentes de decodificación especulativa: los tokens aceptados dependen del prompt y de la configuración; las cifras de velocidad publicadas corresponden a tres prompts cortos concretos.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto; deben evaluarse antes de usar el modelo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cadena de cuantizaciones intermedias (RadixArk, Qwen) deben verificarse por separado; el repositorio no detalla las condiciones de esos artefactos intermedios.
- El sidecar de refusal-cut y el adaptador de bucle son componentes opcionales con sus propias condiciones (el adaptador es MIT, de Jason Titus) y modifican el comportamiento del modelo.
- El artefacto se actualizó el 7 de diciembre de 2026 con el nuevo borrador MTP; descargas anteriores a esa fecha deben repetirse para obtener el borrador actualizado (`artifact_id` `72a2ef967fdd4b38949b9355a78418b9`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Modelo base (cuantización NVFP4 de RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante bit-exacta: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Variante con cuantización NVFP4 de NVIDIA: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Variante FP8 con pesos oficiales de Qwen: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
