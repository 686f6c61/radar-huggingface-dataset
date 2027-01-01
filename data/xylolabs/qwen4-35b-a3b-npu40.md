# Xylolabs/Qwen4-35B-A3B-NPU40

## Resumen

Qwen4-35B-A3B-NPU40 es una distribución cuantizada y compilada del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de la familia Qwen4. Lo publica Xylolabs Inc. y no es un modelo entrenado desde cero, sino un paquete de pesos transformados para ejecutarse en tarjetas NPU conectadas por PCIe mediante su propio compilador (`xylo-npu-compiler`) y runtime (`xylo-npu-runtime` v0.16.0 o superior). El repositorio ocupa 29.6 GB e incluye dos artefactos: un paquete `n40pack` de 18.03 GB y una tabla de embeddings INT4 de 11.52 GB.

El problema que resuelve es el despliegue de un MoE de gran tamaño en hardware NPU con presupuesto de memoria reducido: los expertos se comprimen a 4 y 2 bits, la atención a 6 bits y las activaciones se mantienen en 16 bits, mientras que la tabla de embeddings se delega al host en INT4. Es relevante ahora porque permite ejecutar un modelo de la familia Qwen4 fuera de GPUs convencionales, aunque con licencia propietaria de Xylolabs y dependencia total de su toolchain.

Los idiomas soportados no están declarados en la información disponible y la cuantización extrema de expertos a 2 bits introduce un compromiso claro entre huella de memoria y calidad de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), paquete cuantizado y compilado para NPU PCIe |
| Parametros totales | 35B (según el nombre del modelo base Qwen4-35B-A3B; no desglosado en la model card) |
| Parametros activos | 3B (según el nombre del modelo base; no desglosado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos a 4 y 2 bits, atención a 6 bits, activaciones a 16 bits, tabla de embeddings host en INT4 |
| Idiomas soportados | no disponible |
| Licencia | Xylolabs Proprietary License 1.0 para los ficheros compilados; modelo original bajo Apache 2.0 |
| Formato de pesos | `n40pack` (18.03 GB) y tabla de embeddings `.bin` INT4 (11.52 GB); repo total de 29.6 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura MoE de 35B parámetros totales y 3B activos por token, según la nomenclatura del identificador. La variante publicada por Xylolabs no aporta entrenamiento propio: conserva el decodificador de texto y la tabla de embeddings del repositorio base en la revisión `849378c8db0d4537b7c6731738147378729d8920` y los reempaqueta mediante `xylo-npu-compiler` para su ejecución sobre una NPU PCIe.

La compresión aplicada es heterogénea: los expertos se almacenan en 4 bits y 2 bits, las capas de atención en 6 bits y las activaciones en 16 bits, mientras que la tabla de embeddings se exporta aparte como tabla INT4 alojada en el host. El runtime `xylo-npu-runtime` v0.16.0 o superior es el encargado de cargar ambos ficheros. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineamiento como RLHF o DPO, tampoco en la información disponible sobre la variante compilada.

## Capacidades

- Generación de texto autorregresiva en pipeline `text-generation`.
- Razonamiento y mezcla de expertos con 3B parámetros activos por token, lo que reduce el coste de inferencia frente a un modelo denso de 35B.
- Ejecución fuera de GPU: orientado a tarjetas NPU PCIe con el runtime de Xylolabs.
- Despliegue de bajo consumo de memoria mediante cuantización mixta de 2, 4 y 6 bits.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades de visión, audio o modo de pensamiento: no disponible.

## Casos de uso

- Inferencia local en servidores con NPU PCIe: el paquete `n40pack` de 18.03 GB más la tabla INT4 de 11.52 GB se cargan con `xylo-npu-runtime` v0.16.0 para servir generación de texto sin depender de GPUs CUDA, útil cuando ya se dispone de aceleradores NPU en el centro de datos.
- Prototipado de aplicaciones sobre el modelo base Qwen4-35B-A3B en entornos sin GPU: al conservar el decodificador y la tabla de embeddings del original, sirve para validar prompts y flujos de texto antes de pasar a un despliegue en hardware convencional.
- Evaluación de la calidad de la cuantización 2/4/6 bits: el modelo permite medir empíricamente cuánto degrade introduce comprimir expertos a 2 bits frente a los pesos originales en Apache 2.0, un caso habitual en equipos que estudian compresión de MoE.
- Investigación sobre compiladores de red neuronal: el repositorio expone el resultado de `xylo-npu-compiler` sobre un MoE de 35B, útil para validar cobertura de operadores y planes de memoria en NPU.
- Servicio de generación de texto de baja huella en periferia: para despliegues con presupuesto de VRAM/DRAM acotado donde el contexto no requiera ventanas muy largas (longitud de contexto no disponible).
- Evaluación comparativa de toolchains: sirve como artefacto de referencia para comparar el rendimiento del runtime de Xylolabs frente a vLLM o llama.cpp sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye mediciones de MMLU, HumanEval, GSM8K ni de latencia o throughput para esta variante cuantizada.

## Requisitos de hardware

- Tarjeta NPU PCIe compatible con `xylo-npu-compiler`; no se especifican modelos concretos de tarjeta en la información disponible.
- Memoria necesaria para el paquete NPU: 18.03 GB para `qwen4-35b-a3b-npu40.n40pack`.
- Memoria en host: 11.52 GB adicionales para la tabla de embeddings INT4 (`qwen4_ple_int4_b32.bin`).
- No es compatible con GPU de consumo (RTX 4090, etc.) ni con CUDA: el formato `n40pack` requiere `xylo-npu-runtime` v0.16.0 o superior.
- Opciones de despliegue: exclusivamente el runtime de Xylolabs; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-NPU40 | 35B totales / 3B activos (MoE, cuantizado 2-16 bits) | no disponible | Propietaria Xylolabs 1.0 (ficheros compilados); Apache 2.0 en el original | Requiere NPU PCIe y runtime Xylolabs |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Pesos estándar, ejecutable en GPU/CPU con runtimes habituales |
| Otras variantes cuantizadas del mismo base | no disponible | no disponible | no disponible | no disponible |

El modelo original en Apache 2.0 es la alternativa directa: no impone restricciones de licencia propietaria ni dependencia de hardware NPU, a cambio de requerir un entorno de ejecución más convencional. No se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La licencia de los ficheros compilados es la Xylolabs Proprietary License 1.0, no Apache 2.0: el uso comercial está sujeto a los términos de Xylolabs y debe revisarse antes de cualquier despliegue en producción.
- Dependencia dura del hardware y del software de Xylolabs: `xylo-npu-compiler` para generar el paquete y `xylo-npu-runtime` v0.16.0 o superior para cargarlo; no hay portabilidad documentada a GPU o CPU.
- La cuantización de expertos a 2 bits puede degradar notablemente la calidad respecto al modelo original en Apache 2.0; no hay benchmarks publicados que cuantifiquen el impacto.
- Riesgo de alucinación inherente a modelos de generación de texto; mayor relevancia al ser una variante cuantizada sin evaluación pública.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en ventanas largas.
- Idiomas soportados no declarados en la información disponible; no se puede asumir cobertura multilingüe.
- Trazabilidad del modelo base en la revisión `849378c8db0d4537b7c6731738147378729d8920`; si dicha revisión se retira, la referencia en el despliegue queda rota.
- El modelo se publica como base, no como modelo ajustado por instrucciones: la guía de prompts o formatos de uso no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-NPU40
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Compilador: https://github.com/XylolabsInc/xylo-npu-compiler
- Runtime: https://github.com/XylolabsInc/xylo-npu-runtime
- Repositorio de assets y GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
