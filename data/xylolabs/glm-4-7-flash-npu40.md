# Xylolabs/GLM-4.7-Flash-NPU40

## Resumen

GLM-4.7-Flash-NPU40 es un paquete de pesos cuantizados y compilados por Xylolabs Inc. a partir del decodificador de texto del modelo zai-org/GLM-4.7-Flash (revisión `7dd20894a642a0aa287e9827cb1a1f7f91386b67`, de 29 de diciembre de 2026). No es un modelo entrenado desde cero: es una distribución optimizada para ejecutar el modelo base sobre tarjetas NPU PCIe, generada con el compilador propietario xylo-npu-compiler y cargable mediante xylo-npu-runtime v0.16.0 o superior.

El modelo base pertenece a la familia GLM y emplea una arquitectura MoE del tipo `glm4_moe_lite`, con soporte para inglés y chino y orientado a generación de texto. El paquete NPU40 reduce el peso a 16,12 GB aplicando cuantización de 4 bits a los expertos, 6 bits a la atención y manteniendo las activaciones en 16 bits, lo que permite desplegar un MoE de forma viable en hardware NPU en lugar de GPU.

Su relevancia radica en que abre una vía alternativa de inferencia para modelos MoE grandes sobre aceleradores NPU PCIe, con un formato de empaquetado propio (`.n40pack`) y un runtime específico. Al tratarse de un artefacto compilado y propietario, su uso está sujeto a la licencia Xylolabs Proprietary License 1.0, aunque el modelo original subyacente permanece bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia `glm4_moe_lite`), decodificador de texto de GLM-4.7-Flash |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en expertos, 6 bits en atencion, activaciones en 16 bits |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Xylolabs Proprietary License 1.0 (archivos compilados); MIT (modelo original) |
| Formato de pesos | `.n40pack` (paquete compilado para NPU; tamano 16,12 GB) |

## Arquitectura y entrenamiento

El artefacto contiene el decodificador de texto de GLM-4.7-Flash, un modelo MoE etiquetado como `glm4_moe_lite`. Xylolabs no ha entrenado el modelo: ha tomado los pesos de la revisión indicada del repositorio zai-org/GLM-4.7-Flash y los ha compilado con xylo-npu-compiler para una tarjeta NPU PCIe. El proceso aplica cuantizacion mixta: expertos en 4 bits, capas de atención en 6 bits y activaciones en 16 bits, empaquetando el resultado en un único archivo `glm-4.7-flash-npu40.n40pack` de 16,12 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base utilizó RLHF, DPO u otras técnicas de alineamiento. Tampoco se detallan innovaciones técnicas del modelo base más allá de su naturaleza MoE. La carga de los pesos requiere xylo-npu-runtime v0.16.0 o posterior.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y generación de código propias del modelo base GLM-4.7-Flash (no detalladas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada; el paquete contiene únicamente el decodificador de texto.

## Casos de uso

- Inferencia de texto en infraestructura NPU PCIe: el paquete está compilado específicamente para tarjetas NPU con el runtime de Xylolabs, por lo que su caso principal es servir generación de texto en entornos donde ya se dispone de este hardware.
- Despliegue de un MoE cuantizado en 16,12 GB: permite ejecutar un modelo de mezcla de expertos con huella de memoria reducida gracias a la cuantización de 4 bits en expertos y 6 bits en atención.
- Aplicaciones bilingües inglés-chino: generación de texto, resúmenes o traducción entre ambos idiomas, que son los dos únicos idiomas declarados.
- Evaluación comparativa de cuantización: útil para medir la degradación de calidad de un MoE al pasar a 4/6 bits frente al modelo original en precisión completa.
- Integración en pipelines de generación de texto: el pipeline declarado es `text-generation`, por lo que encaja en servicios de completado de texto.
- Experimentación con el stack xylo-npu: desarrolladores que quieran validar xylo-npu-compiler y xylo-npu-runtime v0.16.0 o superior sobre el modelo GLM-4.7-Flash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: tarjeta NPU PCIe compatible con el formato `n40pack` y el runtime xylo-npu-runtime v0.16.0 o superior.
- Huella de pesos: 16,12 GB en disco para el archivo `glm-4.7-flash-npu40.n40pack`; se requiere memoria del dispositivo NPU suficiente para cargarlo, cantidad no especificada.
- GPU: no aplica; el paquete está compilado para NPU, no para CUDA ni ROCm.
- Consumer GPU: no disponible; no se indica compatibilidad con GPUs de consumo.
- Opciones de despliegue: xylo-npu-runtime (v0.16.0 o posterior); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-NPU40 | no disponible (MoE `glm4_moe_lite`) | no disponible | `.n40pack` (16,12 GB) | Xylolabs Proprietary 1.0 | Hugging Face, requiere NPU y runtime Xylolabs |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | pesos originales | MIT | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de parámetros y contexto que permitan comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia propietaria: los archivos compilados están bajo Xylolabs Proprietary License 1.0, con restricciones de uso comercial no detalladas; el modelo original es MIT.
- Dependencia de hardware y runtime: solo funciona con tarjetas NPU compatibles y xylo-npu-runtime v0.16.0 o superior; no es portable a GPUs estándar.
- Solo decodificador de texto: el paquete no incluye otras modalidades del modelo base.
- Idiomas limitados a inglés y chino.
- Cuantización agresiva (4 bits en expertos, 6 bits en atención): puede introducir degradación de calidad frente al modelo original, sin benchmarks publicados que lo cuantifiquen.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; heredados del modelo base.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de usuarios muy reducido.
- Longitud de contexto y parámetros no documentados en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-NPU40
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash/tree/7dd20894a642a0aa287e9827cb1a1f7f91386b67
- Compilador: https://github.com/XylolabsInc/xylo-npu-compiler
- Runtime: https://github.com/XylolabsInc/xylo-npu-runtime
- Repositorio de referencia de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
