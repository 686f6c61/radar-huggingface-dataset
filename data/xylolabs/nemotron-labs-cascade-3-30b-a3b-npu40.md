# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-NPU40

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-NPU40 es una compilación del decodificador de texto del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, preparada por Xylolabs para su ejecución sobre tarjetas NPU conectadas por PCIe. Se distribuye como un único paquete `.n40pack` de 17,48 GB con cuantización W4 para las capas MoE y W8A16 (Global8) para el resto, generado con la herramienta xylo-npu-compiler.

El modelo original es un Mixture-of-Experts de 30.000 millones de parámetros totales con 3.000 millones activos, post-entrenado a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y orientado a tareas de programación agéntica: ingeniería de software, uso de terminal, desarrollo front-end, ciberseguridad y creación 3D. Su relevancia radica en que ofrece capacidades de agente con un coste de inferencia bajo (solo 3B parámetros activos por token) y en que esta variante concreta habilita el despliegue en hardware NPU en lugar de GPU.

Es importante señalar que el repositorio no contiene los pesos en safetensors ni en GGUF, sino un formato propietario empaquetado, y que la licencia del artefacto compilado es Xylolabs Proprietary License 1.0, distinta de la OpenMDW-1.1 del modelo original. Además, la propia model card advierte de que el paquete usa el diseño de contenedor anterior y solo podrá cargarse con npu40-rt tras sustituirlo por copias convertidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Nemotron H, tag `nemotron_h`) |
| Parametros totales | 30B (modelo base) |
| Parametros activos | 3B (modelo base MoE A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4 para capas MoE y W8A16 (Global8) para el resto |
| Idiomas soportados | no disponible |
| Licencia | xylolabs-proprietary-1.0 (paquete compilado); OpenMDW-1.1 (modelo original NVIDIA) |
| Formato de pesos | `.n40pack` (paquete NPU de Xylolabs); no se distribuye en safetensors ni GGUF |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Fichero | `cascade3_30b_w4moe_w8a16o16_global8.n40pack` |
| Tamano | 17,48 GB |
| Revision del modelo base | `69f8b672dd1512d2c3025183798d2276ef400c52` |
| Pipeline | text-generation |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-22 |
| Ultima actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento

El modelo original es un Mixture-of-Experts de 30B parámetros totales con 3B activos por token, identificado en los tags del repositorio como `nemotron_h`. Se post-entrena a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, el mismo checkpoint base empleado por Nemotron-Cascade 2, y hereda por tanto la arquitectura y el tokenizador de la familia Nemotron 3 Nano.

El entrenamiento de Cascade-3 se apoya en dos técnicas declaradas por NVIDIA: Cascade RL y destilación on-policy multidominio (MOPD, multi-domain on-policy distillation). El corpus de entornos y tareas para programación agéntica se escaló hasta cerca de un millón de entornos, cubriendo ingeniería de software, uso de terminal, programación front-end, ciberseguridad y creación 3D. No se proporcionan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni la existencia o configuración de fases de RLHF o DPO más allá de la mención a Cascade RL.

La innovación específica de esta ficha es el empaquetado: Xylolabs compila el decodificador de texto para NPU PCIe con cuantización mixta W4 en los expertos MoE y W8A16 en el resto de matrices, lo que reduce el peso del modelo de los ~60 GB en BF16 a 17,48 GB. No se documentan en el repositorio innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento de propósito general, con especial énfasis en dominios de programación.
- Programación agéntica: resolución de incidencias de software (SWE Verified, SWE Multilingual, SWE Pro), tareas de terminal y entornos de línea de comandos.
- Desarrollo front-end y creación de contenido 3D según los dominios declarados en el entrenamiento.
- Tareas de ciberseguridad, incluidas en el conjunto de entornos de entrenamiento.
- Razonamiento de múltiples pasos orientado a agentes, con puntuaciones altas en benchmarks de terminal y SWE.
- Capacidades multilingües de programación evidenciadas por SWE Multilingual (73,1), aunque los idiomas naturales soportados no están disponibles en la información.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades de visión, audio o modo de pensamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Resolución automática de incidencias en repositorios: el modelo puede recibir un issue y el árbol del repositorio, generar un parche y validarlo contra la suite de tests. Los resultados de SWE Verified (75,7) y SWE Pro V1 (59,4) lo sitúan entre los modelos de su tamaño para esta tarea.
- Agentes de terminal y automatización de operaciones: Terminal Bench 2.1 con 85,3 y Terminal Bench 4.0 con 19,1 indican capacidad para secuencias largas de comandos, útil en pipelines de administración de sistemas y tareas de migración.
- Asistente de programación multilingüe en IDE: SWE Multilingual de 73,1 respalda su uso en equipos con stacks heterogéneos, ejecutando el modelo en NPU para liberar GPU en estaciones de trabajo.
- Automatización de revisión de código y generación de tests: al ser un modelo de 3B activos, el coste por token permite integrarlo en hooks de pre-commit o en jobs de CI sin saturar el hardware.
- Desarrollo front-end asistido: generación de componentes y corrección de errores de interfaz dentro de un bucle agéntico, aprovechando el entrenamiento específico en front-end coding.
- Despliegue en entornos con NPU PCIe: centros de datos o estaciones con aceleradores NPU en lugar de GPU NVIDIA, donde esta compilación concreta es la única vía documentada para ejecutar Cascade-3.
- Tareas de análisis en ciberseguridad: revisión de configuraciones y detección de patrones de vulnerabilidad en código, dentro del dominio declarado de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por NVIDIA para el modelo base (guion = puntuación no disponible en el informe oficial):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | 61,7 | 51,2 | — | — | 59,4 |
| SWE Pro V2 | — | — | — | — | — | 95,3 |
| SWE Pro V2 (Hard) | — | — | — | 77,9 | — | 79,2 |
| DeepSWE v1.1 | — | 42,2 | — | 48,2 | 61,8 | 55,4 |
| Terminal Bench 2.1 | 44,9 | 73,0 | 51,7 | 71,6 | 85,7 | 85,3 |
| Terminal Bench 4.0 | 0 | 3,3 | — | 5,6 | 19,9 | 19,1 |
| Terminal Bench 4.1 | 0 | — | — | — | 21,2 | 18,5 |

No hay benchmarks publicados para la variante cuantizada NPU40; los valores anteriores corresponden al modelo NVIDIA sin cuantizar y no garantizan un rendimiento idéntico tras la cuantización W4/W8A16.

## Requisitos de hardware

- VRAM/NPU: el paquete ocupa 17,48 GB, por lo que requiere al menos esa capacidad en el dispositivo NPU, más memoria para el contexto y buffers de ejecución.
- Hardware objetivo: tarjetas NPU PCIe compatibles con el runtime npu40-rt y el formato `.n40pack`. No es ejecutable en GPU NVIDIA estándar ni en CPU sin una conversión previa.
- GPU de consumo: no aplica; esta compilación no está pensada para RTX 4090 u otras GPU de consumo. Para ese escenario habría que recurrir al modelo base en safetensors o GGUF.
- Opciones de despliegue: xylo-npu-compiler para generar el paquete y npu40-rt para cargarlo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Estado de carga: la model card advierte de que el contenedor actual no puede cargarse directamente y exige sustituirlo por copias convertidas antes de usarlo con npu40-rt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (NVIDIA) | 30B / 3B | no disponible | OpenMDW-1.1 | Hugging Face, safetensors |
| Nemotron-Labs-Cascade-3-30B-A3B-NPU40 (esta ficha) | 30B / 3B | no disponible | xylolabs-proprietary-1.0 | Hugging Face, `.n40pack` |
| Qwen3.6 35B-A3B | ~35B / ~3B | no disponible | no disponible | referenciado en benchmarks |
| Muse Glimmer-30B | 30B | no disponible | no disponible | referenciado en benchmarks |
| Inkling2 Mini 26B-A5B (loop) | 26B / 5B | no disponible | no disponible | referenciado en benchmarks |
| Qwen4 35B-A3B | ~35B / ~3B | no disponible | no disponible | referenciado en benchmarks |

Frente a Qwen3.6 35B-A3B, Cascade-3 obtiene mejores resultados en SWE Multilingual (73,1 frente a 67,2), SWE Pro V1 (59,4 frente a 49,5) y Terminal Bench 2.1 (85,3 frente a 44,9), mientras que empatan prácticamente en SWE Verified. Frente a Inkling2 Mini 26B-A5B, Cascade-3 pierde en SWE Verified (75,7 frente a 79,2) y gana en Terminal Bench 2.1 (85,3 frente a 71,6). Frente a Qwen4 35B-A3B, los resultados están muy igualados en Terminal Bench 2.1 (85,3 frente a 85,7) y 4.0 (19,1 frente a 19,9).

La diferencia clave de la variante NPU40 no es de calidad sino de licencia y formato: usa pesos cuantizados en un contenedor propietario y una licencia distinta de la del modelo original.

## Limitaciones y advertencias

- Licencia propietaria: los ficheros compilados y sus textos se rigen por Xylolabs Proprietary License 1.0, no por la OpenMDW-1.1 del modelo NVIDIA. Es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial.
- Formato cerrado: no se distribuyen safetensors ni GGUF, por lo que no es posible cargar el modelo en vLLM, llama.cpp, Ollama o TGI sin reconversión.
- Problema de compatibilidad conocida: el paquete usa el diseño de contenedor anterior y npu40-rt no puede cargarlo hasta que se sustituya por copias convertidas.
- Cuantización agresiva: W4 en los expertos MoE y W8A16 en el resto puede degradar la precisión respecto al modelo BF16; no se han publicado evaluaciones de la variante cuantizada.
- Repositorio sin tracción: 0 descargas y 0 likes en la fecha de consulta, sin evidencia comunitaria de funcionamiento.
- Idiomas y contexto no documentados: la model card no especifica la lista de idiomas ni la longitud de contexto, lo que impide planificar despliegues con requisitos de ventana larga.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de calibración para este modelo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El rendimiento en los benchmarks citados corresponde al modelo sin cuantizar; no debe extrapolarse directamente a esta compilación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-NPU40
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/tree/69f8b672dd1512d2c3025183798d2276ef400c52
- Modelo base preentrenado: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Colección Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Colección Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Blog de NVIDIA: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
