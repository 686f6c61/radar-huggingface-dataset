# Signalistics/Swift-Qwen4-35B-A3B-hipfire

## Resumen

Swift-Qwen4-35B-A3B-hipfire es una compilación cuantizada del modelo ukisai/Swift-Qwen4-35B-A3B, a su vez un ajuste fino del Qwen/Qwen4-35B-A3B de Alibaba Cloud. La publica Signalistics y está empaquetada en formato propietario `MQ4-XTS-RTN-SYM` para el motor de inferencia hipfire, optimizado para GPUs AMD con arquitectura RDNA (objetivo `gfx1201`). El modelo base es un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, orientado a razonamiento, agentes y generación de código.

La particularidad de esta compilación es su diseño de memoria: el archivo principal ocupa 42,4 GB en disco, pero se reparte entre RAM del sistema y VRAM de la GPU. La tabla de embeddings PLE (21,8 GB, 128 fragmentos Q8) permanece en RAM accesible por mmap, mientras que los expertos enrutados y los pesos densos (20,6 GB) residen íntegramente en VRAM. Con ello, un contexto de 192K, visión y decodificación especulativa DFlash2 caben en una GPU de 32 GB, como la AMD Radeon AI PRO R9700.

El interés actual de esta ficha es doble: por un lado, demuestra que es viable ejecutar un MoE de 35B con contexto de 192K en hardware AMD de consumo profesional; por otro, el ajuste Swift reduce drásticamente el consumo de tokens frente al modelo original (17.088 frente a 60.853 tokens de salida en la suite de agentes), lo que abarata el coste por tarea en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención GDN y decodificación especulativa DFlash2 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | 196.608 tokens (`max_seq = 196608`, 192K) |
| Tipos de cuantizacion | `MQ4-XTS-RTN-SYM`: expertos enrutados en 4 bits simétrico RTN; atención, GDN y embeddings en Q8F16; `lm_head` en MQ6G256V2; PLE en Q8_0 (128 fragmentos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mq4-xts-rtn-sym` (trunk), `.mq4v2.hfq` (draft DFlash2), `.hfq` (sidecar de visión F16) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de Qwen con 35B parámetros totales y unos 3B activos por token, lo que permite un throughput alto con un coste computacional por token relativamente bajo. La compilación hipfire introduce varias piezas específicas: atención y capas GDN en Q8F16, expertos enrutados cuantizados a 4 bits con redondeo simétrico RTN, `lm_head` en MQ6G256V2 y una tabla PLE (probablemente embeddings posicionales o de prompt) en Q8 embebida en el archivo principal y servida desde RAM. Incorpora además una cabeza MTP nativa (multi-token prediction) con 1.133 entradas y un draft DFlash2 para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. El ajuste Swift de UkisAI se orienta explícitamente a eficiencia de razonamiento (menos tokens de salida para el mismo resultado), y la model card reporta que el modo `xhigh` de razonamiento produce más tokens pero mantiene la tasa de acierto. La cuantización se realizó con warpfront/hipfire, que soporta parches opcionales para visión multi-imagen con herramientas OpenAI.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de esfuerzo configurable (`low`, `xhigh`).
- Generación de código y edición de archivos en flujos agénticos (la suite de evaluación mide tasas de error de edición).
- Llamada a herramientas (tool calling / function calling) en formato OpenAI `tool_calls`, verificado en la model card con latencia de 0,27 s.
- Visión: sidecar F16 con 333 tensores `model.visual.*`, bit-idéntico al Qwen4-35B-A3B original; soporta visión combinada con herramientas (0,37 s verificado).
- Capacidades agénticas multi-paso con contexto largo de hasta 192K tokens.
- Decodificación especulativa DFlash2 con modo `auto`, que acelera la generación en caliente hasta 313,7 tok/s de pico.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes de código autónomos: el modelo puede leer, editar y verificar archivos en un repositorio con contexto de 192K, lo que permite mantener en memoria varios módulos y sus dependencias. La suite omp mide tasas de error de edición del 18,2%, adecuadas para pipelines con verificación posterior.
- Automatización de CI/CD con tool calling: integrado en un runner, el modelo invoca herramientas de build, test y despliegue mediante `tool_calls` con latencia inferior a 0,3 s, lo que reduce el coste por iteración.
- Asistencia técnica multi-turno: con 192K de contexto puede arrastrar historiales largos de incidencias y documentación sin truncar, manteniendo coherencia en conversaciones extensas.
- Análisis de documentos con visión: el sidecar F16 permite procesar capturas, diagramas o PDFs renderizados combinados con llamadas a herramientas, útil para extracción de datos estructurados.
- Razonamiento matemático y lógico en modo `xhigh`: la model card reporta 4/4 aciertos en una suite de matemáticas, código y lógica con 14,69 s totales y 280,3 tok/s ponderados, adecuado para tareas de verificación que requieren precisión.
- Despliegue en hardware AMD de gama profesional: al caber en una Radeon AI PRO R9700 de 32 GB con contexto completo, sirve para prototipado y producción en entornos con GPUs AMD en lugar de NVIDIA.
- Investigación sobre cuantización y decodificación especulativa: el repositorio incluye receta de build, script de diff de tensores y parches, lo que lo convierte en una referencia reproducible para estudiar MoE cuantizados en RDNA.

## Benchmarks y rendimiento

Resultados medidos en 1× AMD Radeon AI PRO R9700 (`gfx1201`, 32 GiB) sobre la suite de 12 tareas `hard` de wolfiesch/omp-lora (11 ejecutables sin Go, hipfire `beta-2e6d171c` + parches de visión/herramientas, DFlash2 `auto`):

| Metrica | Qwen4 stock (`low`) | Qwen4 + omp-v3 (`low`) | Swift-Qwen4 (`low`) | Swift-Qwen4 (`xhigh`) |
|---|---:|---:|---:|---:|
| Tareas ejecutables superadas | 11 / 11 | 10 / 11 | 11 / 11 | 11 / 11 |
| Tiempo total (12 tareas) | 476 s | 155 s | 151 s | 291 s |
| Tokens de salida totales | 60.853 | 19.418 | 17.088 | 35.294 |
| Llamadas a herramientas | 94 | 89 | 74 | 76 |
| Tasa de error de herramienta | 16,0% | 12,4% | 12,2% | 11,8% |
| Tasa de error de edición | 31,6% | 22,2% | 18,2% | 20,0% |

Adicionalmente, la model card reporta 4/4 aciertos en una suite de 4 prompts de matemáticas, código y lógica en caliente con DFlash2 (`xhigh`), 14,69 s totales y 280,3 tok/s ponderados (313,7 tok/s de pico). Las llamadas a herramientas OpenAI se verificaron con 0,27 s y visión + herramientas con 0,37 s.

## Requisitos de hardware

- VRAM: 32 GB para residencia completa con contexto de 192K, visión y DFlash2 (unos 31,3 de 31,9 GiB en una Radeon AI PRO R9700). Menos VRAM si se reduce `max_seq` o se prescinde de visión.
- RAM del sistema: 32 GB o más para alojar la tabla PLE de 21,8 GB vía mmap.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GiB, `gfx1201`). El motor hipfire está orientado a RDNA; no se documenta soporte para NVIDIA en esta compilación.
- GPU de consumo: no cabe en GPUs de 24 GB o menos con contexto completo; con contexto reducido podría intentarse, pero no se documenta.
- Opciones de despliegue: motor hipfire (warpfront/hipfire), con descarga vía `hf download` y configuración en `config/models.toml`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 280,3 tok/s ponderados y 313,7 tok/s de pico en decodificación en caliente con DFlash2; 151 s para 12 tareas agénticas en modo `low`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-hipfire | 35B totales / ~3B activos | 192K | Apache 2.0 | Hugging Face (hipfire, AMD RDNA) | Cuantizado MQ4, PLE en RAM, visión y DFlash2 |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face | Base sin ajuste Swift; consume 60.853 tokens en la suite omp frente a 17.088 |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face | Ajuste de eficiencia de razonamiento; sin cuantización hipfire |

No se dispone de datos de benchmarks de los modelos comparables fuera de la suite omp reportada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El formato `.mq4-xts-rtn-sym` es propietario de hipfire; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Requiere GPU AMD RDNA (`gfx1201`) y 32 GB de VRAM más 32 GB de RAM; no es desplegable en GPUs de consumo habituales.
- La cuantización a 4 bits de los expertos enrutados puede degradar la precisión frente al modelo en BF16; la model card no reporta comparación directa con el modelo sin cuantizar en benchmarks estándar (MMLU, HumanEval, GSM8K).
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que herede del Qwen4 base.
- Sesgos conocidos: no documentados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se deben preservar las atribuciones de UkisAI, Alibaba Cloud/Qwen, warpfront/hipfire y wolfiesch/omp-lora.
- Los parches de visión y herramientas son opcionales y requieren la versión `beta` de hipfire (`2e6d171c`); sin ellos, el sidecar de visión no se carga automáticamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Signalistics/Swift-Qwen4-35B-A3B-hipfire
- Modelo base ajustado: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor hipfire: https://github.com/warpfront/hipfire
- Draft DFlash2: https://huggingface.co/hipfire-models/qwen4-35b-a3b
- Repositorio de build y receta: https://github.com/Signalistics/swift-qwen4-35b-hipfire
- Suite de evaluación agéntica: https://github.com/wolfiesch/omp-lora
