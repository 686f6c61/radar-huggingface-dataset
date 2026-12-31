# Xylolabs/Qwen3.5-9B-NPU40

## Resumen

Qwen3.5-9B-NPU40 es una compilación del decodificador de texto de Qwen/Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) realizada por Xylolabs para tarjetas NPU PCIe, mediante su herramienta `xylo-npu-compiler`. El resultado son tres paquetes `.n40pack` con cuantización W8A16, W6A16 y W4A16 (estas dos últimas con Hadamard + GPTQ y mezcla de pesos W8), orientados a aceleradores NPU en lugar de GPU convencionales. El modelo base es un transformer híbrido de 9.000 millones de parámetros que combina Gated DeltaNet (atención lineal) con atención con gates y una FFN de dimensión intermedia 12288, con 32 capas y contexto nativo de 262.144 tokens extensible hasta 1.010.000.

La relevancia de esta ficha es doble: por un lado documenta una variante de despliegue muy específica (NPU, no CUDA) y con una licencia propietaria propia que condiciona su uso comercial; por otro, permite evaluar el modelo base Qwen3.5-9B, que según su model card original se postula como un modelo multimodal unificado con soporte de 201 idiomas y entrenamiento con RL a escala de millones de agentes. El repositorio pesa 26,2 GB y, en el momento de la consulta, registra 0 descargas y 0 likes, y el propio autor advierte de que los archivos usan un formato de contenedor anterior que `npu40-rt` solo podrá cargar tras sustituirlos por copias convertidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal) y atención con gates; decodificador de texto de Qwen3.5-9B |
| Parametros totales | 9B (modelo base); el repositorio distribuye el decodificador de texto compilado |
| Parametros activos | no disponible (no se indica que esta variante sea MoE; la FFN es densa con dimensión intermedia 12288) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | W8A16 Global8 (10,07 GB); W6A16 Hadamard+GPTQ Global8 (8,10 GB); W4A16 mixed-W8 Hadamard+GPTQ Global8 (7,98 GB) |
| Idiomas soportados | en, zh, ko y multilingüe (el modelo base declara 201 idiomas y dialectos) |
| Licencia | xylolabs-proprietary-1.0 para los archivos compilados y textos; Apache 2.0 para el modelo original Qwen/Qwen3.5-9B |
| Formato de pesos | `.n40pack` (formato propietario de Xylolabs para NPU); no se distribuyen safetensors ni GGUF en este repositorio |
| Pipeline | text-generation |
| Tamaño del repositorio | 26,2 GB |
| Creado / actualizado | 2026-12-20 / 2026-12-31 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un modelo de lenguaje causal con codificador de visión, aunque **esta variante NPU40 contiene únicamente el decodificador de texto**. La arquitectura detallada en la model card del base es: dimensión oculta 4096, 32 capas, embedding y salida de 248320 (padded), y un layout híbrido `8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`. Las capas Gated DeltaNet usan 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; las capas de atención con gates usan 16 cabezas para Q y 4 para KV con dimensión 256 y RoPE de dimensión 64. La FFN tiene dimensión intermedia 12288 y el modelo se entrenó con MTP (multi-token prediction) en varios pasos.

Según la model card del base, Qwen3.5 se entrenó con fusión temprana sobre tokens multimodales, RL escalado en entornos de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto al entrenamiento solo de texto. No se detallan en la información disponible el número exacto de tokens de preentrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO como etapas concretas. La innovación técnica destacable de esta variante concreta es la compilación a formato NPU mediante el procedimiento Hadamard+GPTQ con mezcla de pesos W8, que reduce el tamaño de 10,07 GB (W8A16) a 7,98 GB (W4A16).

## Capacidades

- Generación de texto en modo causal en inglés, chino y coreano, con cobertura multilingüe declarada de 201 idiomas y dialectos en el modelo base.
- Razonamiento y matemáticas: el modelo base se presenta con mejoras en razonamiento respecto a Qwen3 sin aumentar de generación.
- Generación de código y tareas de agentes: el modelo base de Qwen3.5 declara paridad o mejora frente a Qwen3-VL en benchmarks de coding y agentes.
- Multimodalidad (visión) en el modelo base, **no disponible en esta variante**, que distribuye solo el decodificador de texto compilado.
- Atención lineal con Gated DeltaNet, diseñada para alto rendimiento y baja latencia en inferencia de contexto largo.
- Contexto largo: 262.144 tokens nativos con extensión declarada hasta 1.010.000 tokens.
- Etiquetas think: la model card del base menciona modelos de la familia con modo thinking; no se confirma en la información disponible si esta variante NPU40 conserva ese comportamiento tras la compilación.
- Tool calling / function calling: no se menciona explícitamente en la model card disponible; no disponible.
- Capacidades de audio: no disponibles.
- Soporte de MTP (multi-token prediction) en el entrenamiento del base, que puede aprovecharse para decodificación especulativa según el runtime.

## Casos de uso

- **Atención al cliente multilingüe**: con 262.144 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno largas con historial extenso en inglés, chino o coreano, lo cual es útil para soporte en mercados asiáticos y europeos con un solo despliegue.
- **Resumen y análisis de documentos largos**: la ventana de contexto extendible hasta 1.010.000 tokens permite procesar informes, expedientes o bases de conocimiento completas sin fragmentación, reduciendo la pérdida de coherencia entre secciones.
- **Generación de código en entornos cerrados**: para pipelines de generación de código en infraestructura con NPU PCIe en lugar de GPU, las variantes W4A16 (7,98 GB) y W6A16 (8,10 GB) reducen la huella de memoria frente a W8A16 (10,07 GB), facilitando desplegar varias instancias por tarjeta.
- **Sistemas de agentes con muchas iteraciones**: el modelo base se entrenó con RL a escala de millones de agentes; combinado con el layout híbrido de Gated DeltaNet, es adecuado para bucles de razonamiento multi-paso donde la latencia por paso domina el coste.
- **Asistentes de búsqueda y respuesta aumentada**: el contexto largo permite pasar corpus de documentación entera como contexto, útil en RAG con ventanas amplias donde se quiere evitar la recuperación fina por chunks.
- **Traducción y localización de producto**: la cobertura declarada de 201 idiomas y dialectos del base, junto con una calidad ligada a en/zh/ko, permite localizar interfaces y documentación para mercados asiáticos.
- **Inferencia en hardware no NVIDIA**: caso específico de esta variante, permite desplegar un modelo de 9B en tarjetas NPU PCIe con `npu40-rt` cuando la infraestructura no dispone de GPUs CUDA.

## Benchmarks y rendimiento

La model card del repositorio incuye una imagen de resultados de benchmark del modelo base Qwen3.5-9B frente a GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking y Qwen3-30BA3B-Thinking-2507, pero la tabla en texto está truncada en la información disponible y los valores numéricos no son accesibles. No se han publicado resultados de benchmarks específicos de esta variante cuantizada NPU40 (ni precisión de W8A16, W6A16 o W4A16 en tareas concretas) en la información disponible.

## Requisitos de hardware

- **Hardware objetivo**: tarjeta NPU PCIe compatible con `xylo-npu-compiler` y runtime `npu40-rt`. No es un formato CUDA, por lo que no se puede ejecutar en A100, H100 ni RTX sin reconversión.
- **Huella de memoria por cuantización**: 10,07 GB (W8A16 Global8), 8,10 GB (W6A16 Hadamard+GPTQ Global8), 7,98 GB (W4A16 mixed-W8 Hadamard+GPTQ Global8). El repositorio completo ocupa 26,2 GB por contener las tres variantes.
- **GPU consumer**: no aplica en esta variante. Los tres tamaños indicados caben en tarjetas con ≥10 GB de memoria si se dispusiera de una versión compatible, pero no es el formato distribuido.
- **Opciones de despliegue**: `npu40-rt` sobre tarjeta NPU PCIe. No se indica soporte en vLLM, llama.cpp, Ollama ni TGI para los archivos `.n40pack`. El modelo base sí es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers según su model card.
- **Estado operativo del repositorio**: el autor advierte de que los archivos usan el layout de contenedor anterior y que `npu40-rt` solo podrá cargarlos cuando se reemplacen por copias convertidas en este mismo repositorio. En el momento de la consulta el repositorio sigue sirviendo el layout antiguo.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-NPU40 (esta ficha) | 9B | 262.144 nativos, hasta 1.010.000 | xylolabs-proprietary-1.0 para archivos compilados; Apache 2.0 para el base | `.n40pack` para NPU PCIe | Hugging Face, 0 descargas al momento de la consulta |
| Qwen/Qwen3.5-9B (base) | 9B | 262.144 nativos, hasta 1.010.000 | Apache 2.0 | Safetensors, Transformers, vLLM, SGLang, KTransformers | Público en Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B totales, 3B activos (MoE) | no disponible en la información | no disponible | no disponible | Mencionado como baseline en la model card del base |
| Qwen3-Next-80B-A3B-Thinking | 80B totales, 3B activos (MoE) | no disponible en la información | no disponible | no disponible | Mencionado como baseline en la model card del base |
| GPT-OSS-20B | 20B (aproximado según nombre) | no disponible en la información | no disponible | no disponible | Mencionado como baseline en la model card del base |

La comparativa en lenguaje natural: frente al Qwen3.5-9B original, esta variante sacrifica formato estándar y licencia permisiva a cambio de formatos reducidos (7,98–10,07 GB) y ejecución en NPU. Frente a los MoE de Qwen3 (30B-A3B y 80B-A3B), el 9B denso es mucho más pequeño, lo que reduce los requisitos de memoria, pero la información disponible no permite comparar rendimiento numérico porque la tabla de benchmarks está truncada.

## Limitaciones y advertencias

- **Licencia restrictiva**: los archivos compilados y los textos asociados están bajo Xylolabs Proprietary License 1.0, no bajo Apache 2.0. El uso comercial de los binarios `.n40pack` está sujeto a esa licencia propietaria, no a la del modelo base.
- **Solo decodificador de texto**: esta variante no incluye el codificador de visión del Qwen3.5-9B original, por lo que no puede hacer tareas de visión.
- **Estado del contenedor**: el autor advierte explícitamente de que los archivos usan un layout anterior y `npu40-rt` no puede cargarlos hasta que se sustituyan por copias convertidas. En la práctica, el repositorio en su estado actual no es utilizable con el runtime actual sin esa conversión.
- **Dependencia de hardware propietario**: ejecutar este modelo requiere una tarjeta NPU PCIe compatible y el runtime `npu40-rt`; no hay ruta documentada para GPU CUDA ni para CPU.
- **Riesgo de alucinación**: no hay datos publicados de benchmarks de esta variante cuantizada que permitan estimar el impacto de la cuantización (W4A16 con Hadamard+GPTQ) sobre la precisión; las cuantizaciones agresivas suelen degradar tareas de razonamiento y matemáticas.
- **Idiomas efectivos**: aunque el modelo base declara 201 idiomas, los idiomas etiquetados en este repositorio son en, zh, ko y multilingüe; la calidad fuera de esos ámbitos no está documentada.
- **Contexto extensible a 1.010.000 tokens**: la extensión del contexto requiere técnicas adicionales no descritas en la información disponible; a contextos muy largos la degradación de calidad no está cuantificada.
- **Tool calling y modo thinking**: no se confirma en esta variante compilada si conserva las capacidades de function calling o el modo thinking del modelo base.
- **Sesgos**: no se han publicado análisis de sesgos específicos en la información disponible.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta; conviene verificar la estabilidad de la licencia y del runtime antes de comprometerse a producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-NPU40
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión del modelo base usada: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Compilador NPU de Xylolabs: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de GPTQ/BFP de Xylolabs (mencionado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
