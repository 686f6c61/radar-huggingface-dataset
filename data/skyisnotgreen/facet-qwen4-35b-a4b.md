# SkyIsNotGreen/Facet-Qwen4-35B-A4B

## Resumen

Facet-Qwen4-35B-A4B es una cuantizacion GGUF de tipo "importance-aware" del modelo Qwen4-35B-A3B-FP8 de Qwen, publicada por el usuario SkyIsNotGreen. No se trata de un modelo entrenado desde cero, sino de un paquete optimizado para llama.cpp que reduce drásticamente el peso del MoE original manteniendo un subconjunto ampliado de expertos activos (12 en lugar de 8, de ahí el sufijo A4B frente al A3B del modelo base). El paquete completo incluye el cuerpo del modelo, la tabla PLE de n-gramas como shard separado en host/SSD, la cabeza MTP y la torre de vision en F16 como proyector independiente.

La propuesta central es empaquetar un MoE de 35.896 millones de parámetros totales en un cuerpo de 12,85 GB (punto "small") o 15,00 GB (punto "quality"), con un paquete completo de 24,31 GB o 26,46 GB respectivamente. El modelo base activa unos 3B parámetros por token; esta cuantizacion sube a unos 4B activos (12 expertos por token, +0,503B sobre el top-8 del base). El contexto declarado alcanza 1M de tokens en dos tarjetas, con 256k en f16 sobre una sola tarjeta.

Es relevante porque demuestra que un MoE multimodal con vision, tool calling y modo de razonamiento puede desplegarse en hardware consumer (RDNA3 verificado en RX 7900 XT) sin renunciar a capacidades de contexto largo ni a la torre de vision completa. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, tabla PLE de n-gramas y cabeza MTP; vision tower de 27 bloques |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | ~4B (12 expertos por token; +0,503B sobre el top-8 del base) |
| Longitud de contexto | 256k en f16 (1 tarjeta); 512k en q8_0/q4_0; 1M en q4_0 con `-b 128 -ub 32`; 1M en q8_0 con 2 tarjetas |
| Tipos de cuantizacion | IQ2_S, IQ2_XS, IQ3_XXS (expertos); Q6_K (cuerpo); Q8_0 (experto compartido, MTP small); F16 (router, MTP quality, proyector); Q4_0_G128 (tabla PLE, tipo 147) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Loom) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 35,9B parámetros totales y activación top-8 (~3B activos). Esta cuantizacion modifica el punto de activación a top-12 (A4B, ~4B activos) y aplica cuantizacion por grupo de expertos: IQ2_S en gate/up e IQ3_XXS en down para el punto "quality"; IQ2_XS en gate/up e IQ2_S en down para el "small". El cuerpo compartido va en Q6_K, el router en F16 y el experto compartido en Q8_0.

La innovación técnica principal es el tratamiento de la tabla PLE (n-gramas) como shard separado de 10,56 GB en tipo `Q4_0_G128` (tipo 147), que reside en host/SSD y no necesita caber en VRAM. La cabeza MTP oficial se incluye en F16 (quality) o Q8_0 (small), y la torre de vision completa de 27 bloques se empaqueta como proyector F16 de 0,90 GB. El autor declara que el top-12 se eligió por rendimiento en tareas difíciles, no solo por perplejidad: el cuerpo small cae de 20/30 a 14/30 en AIME-30 al pasar a top-8. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y matemáticas (AIME-30 con extensión de 32k).
- Generación de código (HumanEval, MBPP).
- Tool calling y function calling, con salidas verificadas contra el motor Loom.
- Capacidades multimodales de vision mediante la torre de 27 bloques (Vision150).
- Modo de razonamiento con etiquetas think (heredado del base Qwen4).
- Contexto largo medido hasta 1M tokens (NIAH de 1 y 3 agujas superado a 1M).
- Decodificación especulativa mediante la cabeza MTP oficial (+49% de generación en RX 7900 XT frente a v1.0.0).

## Casos de uso

- Despliegue local en GPU consumer: el cuerpo small de 12,85 GB más tabla y proyector (24,31 GB totales) permite ejecutar un MoE multimodal en una RX 7900 XT con ROCm gfx1100, manteniendo la tabla PLE en SSD.
- Análisis de documentos largos: con 256k de contexto en f16 sobre una tarjeta y 1M en q4_0, el modelo puede procesar contratos, informes o bases de código extensas en una sola pasada sin trocear.
- Asistente de código en pipelines: soporta tool calling y HumanEval 75,61%, adecuado para integración en flujos de CI/CD que requieran generación y revisión de código con contexto de repositorio.
- Atención al cliente multilingüe (en/zh): conversaciones multi-turno con contexto largo y modo de razonamiento para resolver consultas complejas.
- Procesamiento de imágenes con texto: la torre de vision F16 (131/150 en Vision150) permite tareas de descripción, extracción de información y VQA en local.
- Razonamiento matemático asistido: AIME-30 19/30 con extensión de 32k, útil para tutores o verificadores de problemas que necesiten cadena de razonamiento explícita.
- Evaluación e investigación de cuantización: el paquete ofrece dos puntos de calidad (small/quality) sobre el mismo modelo base, útil para estudiar el impacto de la cuantización en tareas difíciles.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| PPL 200x512 | 8,6627 (quality) / 8,4371 (small) |
| HellaSwag | 80,3% |
| WinoGrande | 74,3% |
| ARC-Challenge | 95,05% |
| ARC-Easy | 96,97% |
| GSM8K (400) | 93,25% |
| IFEval (strict) | 79,3% |
| HumanEval | 75,61% |
| MBPP (200) | 50,5% |
| AIME-30 (32k ext.) | 19/30 (quality top-12); 20/30 small top-8; 14/30 small top-8 degradado |
| Vision150 | 131/150 (small) |
| NIAH 1M (1 y 3 agujas) | superado |

El autor indica que no se han ejecutado la confirmación completa de 300 ítems/32k ni RULER/LongBench; la evidencia disponible es la suite Tier A, AIME/HMMT, context-fit, NIAH, serving, MTP y Vision150. No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: cuerpo small 12,85 GB o quality 15,00 GB; la tabla PLE (10,56 GB) reside en host/SSD y no requiere VRAM; el proyector de vision ocupa 0,90 GB adicionales.
- GPU verificada: RX 7900 XT (RDNA3, ROCm gfx1100) en Linux; paquetes CPU para Linux y Windows adjuntos al release; CUDA y macOS se compilan desde el tag.
- Cabe en GPU consumer de gama alta con 16-24 GB de VRAM para el cuerpo; la tabla PLE se carga desde SSD con `--ple`.
- Opciones de despliegue: motor Loom v1.0.1 (fork de llama.cpp con soporte de tipo 147, `--ple` y MTP en fichero); llama.cpp estándar no puede cargar la tabla.
- Rendimiento: 1M de contexto en q8_0 con dos tarjetas a 2109 tok/s de prefill; MTP aporta +49% de generación en una RX 7900 XT frente a v1.0.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Facet-Qwen4-35B-A4B | 35,9B totales / ~4B activos | hasta 1M (q4_0) | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B-FP8 (base) | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | FP8 en HF |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- La cuantización IQ2/IQ3 introduce pérdida de calidad: el punto small baja a 14/30 en AIME-30 con top-8 frente a 20/30; el autor recomienda top-12 para tareas difíciles.
- La cabeza MTP es sensible a la cuantización; el punto small usa Q8_0 en lugar de F16.
- Requiere el motor Loom v1.0.1; llama.cpp estándar no carga el tipo 147 ni el alias `--ple`.
- No se han ejecutado RULER, LongBench ni la confirmación completa de 300 ítems/32k, por lo que el rendimiento en contexto largo más allá de NIAH no está validado de forma exhaustiva.
- Riesgo de alucinación inherente al modelo base; no se documentan sesgos específicos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la verificación de hardware se limita a RDNA3 con ROCm en Linux; CUDA y macOS no están verificados por el autor.
- El paquete completo (24,31-26,46 GB) requiere gestionar la tabla PLE desde SSD, lo que añade latencia de carga inicial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkyIsNotGreen/Facet-Qwen4-35B-A4B
- Repositorio del método y resultados: https://github.com/sky-is-green/Facet
- Runtime Loom v1.0.1: https://github.com/sky-is-green/loom-llama.cpp/releases/tag/loom-v1.0.1
- Repositorio Loom: https://github.com/sky-is-green/loom-llama.cpp
- Discusiones: https://huggingface.co/SkyIsNotGreen/Facet-Qwen4-35B-A4B/discussions
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
