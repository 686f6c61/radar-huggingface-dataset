# saddam213/Z-Image-Turbo-NPU2

## Resumen

Z-Image-Turbo-NPU2 es una conversión del modelo de generación de imágenes Tongyi-MAI/Z-Image-Turbo, publicada por el usuario saddam213, para ejecutarse en las NPU AMD XDNA2 presentes en los procesadores Ryzen AI 300 y posteriores. No se trata de un modelo nuevo ni reentrenado: es un repackaging de los pesos originales en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador que se ejecutan en paralelo.

La conversión está pensada para el paquete .NET `TensorStack.FastFlowLM`, que expone el modelo a través de la opción `FastFlowLMOptions.ModelPath`. Esto permite ejecutar generación texto-a-imagen localmente en equipos con NPU integrada, sin depender de GPU dedicada ni de servicios en la nube, lo cual es relevante para escenarios de privacidad y despliegue en portátiles con Ryzen AI.

El repositorio ocupa 13,7 GB y contiene 9 archivos: `model.config`, los archivos de pesos y el tokenizador. Se distribuye bajo licencia Apache 2.0, heredada del modelo original, y no funciona en otros runtimes distintos de los kernels NPU previstos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion texto-a-imagen del modelo base Tongyi-MAI/Z-Image-Turbo) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos repackaged en formatos de bloque para kernels NPU AMD XDNA2) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formatos de bloque propietarios de los kernels NPU de TensorStack (no safetensors/GGUF estándar) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Tongyi-MAI/Z-Image-Turbo ni sus datos de entrenamiento (número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO). Lo que sí se indica es que Z-Image-Turbo-NPU2 es una conversión: los pesos del modelo original se han reempaquetado en los formatos de bloque que leen los kernels de la NPU AMD XDNA2, incluyendo los pesos del codificador de texto y del decodificador que se ejecutan junto al modelo principal.

La innovación técnica destacable de esta publicación no está en el modelo en sí, sino en el runtime: la conversión está diseñada específicamente para el paquete .NET `TensorStack.FastFlowLM`, que permite cargar el modelo desde una carpeta local mediante `FastFlowLMOptions.ModelPath`. No se ha publicado información sobre cuantización numérica (bits por peso), esquemas de atención ni estrategias de decodificación.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image), según la descripción de la model card.
- Ejecución en NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante el paquete .NET `TensorStack.FastFlowLM`.
- Incluye codificador de texto y decodificador en el mismo repositorio, de modo que la carpeta descargada es autosuficiente.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No se documenta soporte multilingüe explícito; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Generación de imágenes local en portátiles con Ryzen AI 300: el modelo se ejecuta en la NPU integrada mediante `TensorStack.FastFlowLM`, lo que permite crear ilustraciones o assets sin GPU dedicada ni conexión a servicios externos.
- Prototipado de pipelines de generación de imágenes en aplicaciones .NET: al exponerse como paquete .NET con una ruta de modelo configurable, se integra directamente en aplicaciones de escritorio Windows orientadas a Ryzen AI.
- Escenarios con requisitos de privacidad: al ejecutarse completamente en local sobre la NPU, las prompts y las imágenes generadas no salen del equipo, lo que es adecuado para entornos con datos sensibles.
- Evaluación de rendimiento de NPU XDNA2: el modelo sirve como carga de trabajo de referencia para medir latencia y throughput de los kernels de difusión en NPU.
- Generación de assets en flujos de diseño asistido: útil para crear variaciones rápidas de imágenes en herramientas internas que ya usan el runtime TensorStack.
- Investigación sobre conversión de modelos a NPU: el repositorio documenta el proceso de repackaging de pesos para kernels XDNA2, por lo que puede servir como referencia para convertir otros modelos de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU AMD XDNA2 integrada en procesadores Ryzen AI 300 series o posteriores (requisito explícito de la conversión).
- El repositorio ocupa 13,7 GB en disco (9 archivos, 12,7 GB de pesos según la model card); se necesita espacio libre equivalente para la carpeta del modelo.
- No se especifica VRAM ni memoria de sistema mínima; al ejecutarse en NPU, la memoria relevante es la compartida con el sistema, pero no hay cifras publicadas.
- No es compatible con GPU NVIDIA/AMD dedicadas ni con runtimes estándar como vLLM, llama.cpp, Ollama o TGI; solo funciona con los kernels NPU de `TensorStack.FastFlowLM`.
- No se publican latencias ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Tipo | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Z-Image-Turbo-NPU2 | Conversión de Z-Image-Turbo para NPU AMD XDNA2 | Solo NPU XDNA2 vía TensorStack.FastFlowLM | Apache 2.0 | Hugging Face (saddam213/Z-Image-Turbo-NPU2) |
| Tongyi-MAI/Z-Image-Turbo | Modelo original texto-a-imagen | Runtimes estándar de difusión (no especificados en la información disponible) | Apache 2.0 | Hugging Face (Tongyi-MAI/Z-Image-Turbo) |

No se dispone de información sobre otros modelos comparables de la misma categoría (difusión texto-a-imagen convertidos a NPU) en los datos proporcionados.

## Limitaciones y advertencias

- No es un modelo nuevo ni reentrenado: es una conversión de pesos del modelo original, por lo que hereda sus sesgos y limitaciones.
- Solo funciona en el runtime `TensorStack.FastFlowLM` sobre NPU AMD XDNA2; no es portable a otros runtimes ni a GPU.
- Requiere hardware específico (Ryzen AI 300 series o posteriores); no se puede ejecutar en equipos sin esa NPU.
- No se documentan tipos de cuantización ni precisión numérica, lo que dificulta estimar la fidelidad respecto al modelo original.
- No hay información sobre idiomas soportados, longitud de contexto del codificador de texto ni calidad de generación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de funcionamiento ni soporte.
- La licencia Apache 2.0 permite uso comercial, pero los derechos del modelo original pertenecen a sus autores (Tongyi-MAI); la conversión no añade garantías.
- Riesgo de alucinación visual y artefactos propio de los modelos de difusión: no se han publicado evaluaciones de calidad en esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saddam213/Z-Image-Turbo-NPU2
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
