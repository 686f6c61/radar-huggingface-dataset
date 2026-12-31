# Xylolabs/MiniCPM5-2B-NPU40

## Resumen

MiniCPM5-2B-NPU40 es una versión cuantizada y compilada del decodificador de texto de openbmb/MiniCPM5-2B, preparada por Xylolabs Inc. para su despliegue en tarjetas NPU PCIe mediante el compilador xylo-npu-compiler. El modelo base es un transformer denso de 2.000 millones de parámetros desarrollado por OpenBMB, pensado para ejecución local y en dispositivos con recursos limitados, y que según su model card alcanza el estado del arte en la categoría de 2B dentro del conjunto de modelos comparados.

El paquete distribuido en este repositorio contiene un único artefacto en formato propietario n40pack con cuantización W8A16 (Global8) de 2,83 GB, orientado a inferencia en NPU y no a GPU convencional. La revisión del modelo base fijada es `d51d4c66ed6602a87bb6db31e61f0517e04cac22`.

Es relevante ahora porque representa un caso poco habitual de distribución de un modelo open source en un formato cerrado y acoplado a un runtime específico (npu40-rt), con una licencia propietaria para los artefactos compilados que convive con la licencia Apache 2.0 del modelo original. Además, la propia model card advierte de que el repositorio conserva el layout de contenedor anterior, de modo que las copias convertidas deben reemplazar a los ficheros actuales antes de poder cargarlos con npu40-rt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decodificador de texto de MiniCPM5-2B) |
| Parametros totales | 2B (modelo base MiniCPM5-2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (Global8); formato empaquetado n40pack |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Xylolabs Proprietary License 1.0 para los ficheros compilados; Apache 2.0 para el modelo original |
| Formato de pesos | n40pack (`minicpm5_2b_w8a16o16_global8.n40pack`, 2,83 GB) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer denso de 2.000 millones de parámetros, segundo miembro de la serie MiniCPM5 tras MiniCPM5-1B. Según la model card, escala la misma receta de entrenamiento empleada en el modelo de 1B y está orientado a despliegue local y en dispositivos con restricciones de recursos. La model card del base reporta que el modelo es competitivo con modelos de la clase 4B y que muestra ventajas sobre modelos de tamaño comparable en programación, matemáticas, comprensión de contexto largo, uso de herramientas y tareas agénticas.

No se dispone en la información proporcionada del número de tokens de entrenamiento, de la composición del dataset, ni de si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas concretas como decodificación especulativa o atención lineal. Por parte de Xylolabs, la única transformación documentada es la cuantización a W8A16 con esquema Global8 y la compilación del decodificador de texto para NPU PCIe mediante xylo-npu-compiler; conviene señalar que los ficheros contienen únicamente el decodificador de texto del modelo base, no otros módulos.

## Capacidades

- Generación de texto en inglés, chino y otros idiomas (etiqueta multilingüe).
- Razonamiento, matemáticas y generación de código, según las ventajas declaradas en la model card del modelo base.
- Comprensión de contexto largo, según la model card del base (longitud concreta no disponible).
- Uso de herramientas (tool use) y tareas agénticas, según la model card del base.
- Inferencia en tarjeta NPU PCIe mediante el paquete n40pack y el runtime npu40-rt, una vez convertidos los contenedores al layout actual.
- Capacidades multimodales, visión o audio: no disponibles en este paquete, que solo incluye el decodificador de texto.

## Casos de uso

- Asistente local en dispositivos con NPU: el modelo está compilado específicamente para tarjetas NPU PCIe, por lo que encaja en equipos donde no hay GPU dedicada y se quiere ejecutar un LLM de 2B en local con cuantización W8A16.
- Generación de código asistida en entornos de desarrollo con hardware NPU: la model card del base declara ventajas en programación frente a modelos de tamaño similar, lo que permite autocompletado y explicación de código en estaciones de trabajo con acelerador NPU.
- Atención al cliente en inglés y chino: el soporte bilingüe inglés-chino y la etiqueta multilingüe lo hacen apto para asistentes conversacionales en mercados con ambos idiomas, siempre que el contexto disponible cubra la longitud de las conversaciones.
- Procesamiento de documentos en contexto largo: la model card del base declara comprensión de contexto largo, útil para resumen y extracción de información sobre documentos extensos, aunque la longitud exacta no está publicada.
- Automatización con uso de herramientas: las capacidades de tool use y tareas agénticas permiten construir flujos de varios pasos que invoquen APIs o funciones locales desde el propio dispositivo.
- Evaluación de pipelines de cuantización en NPU: el repositorio sirve como referencia para probar el flujo xylo-npu-compiler y el runtime npu40-rt con un modelo de 2B antes de escalar a modelos mayores.
- Prototipado de asistentes de razonamiento matemático en local: para tareas de resolución de problemas con presupuesto de cómputo reducido y sin salida a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base menciona de forma cualitativa un estado del arte en la clase 2B y resultados competitivos frente a modelos de 4B, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de otros benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM/VRAM equivalente: el artefacto pesa 2,83 GB en cuantización W8A16; el consumo de memoria en NPU no está publicado, pero el tamaño del fichero sirve como cota inferior del espacio de pesos.
- GPU recomendadas: no aplica directamente; el paquete está compilado para tarjetas NPU PCIe y requiere el runtime npu40-rt, no GPUs convencionales como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el formato n40pack no es un formato estándar (safetensors, GGUF) y no se documenta su carga en GPUs de consumo.
- Opciones de despliegue: xylo-npu-compiler para compilación y npu40-rt para carga en NPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este formato. Para despliegue en GPU sería necesario usar el modelo base openbmb/MiniCPM5-2B en su formato original.
- Latencia y throughput: no disponibles.
- Advertencia de despliegue: la model card indica que los ficheros conservan el layout de contenedor anterior y que npu40-rt solo puede cargarlos tras reemplazarlos por copias convertidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-NPU40 | 2B | No disponible | n40pack (W8A16, Global8) | Propietaria 1.0 (artefactos); Apache 2.0 (base) | Solo decodificador de texto; requiere NPU y npu40-rt |
| openbmb/MiniCPM5-2B | 2B | No disponible | No disponible en la informacion | Apache 2.0 | Modelo base sin cuantizar ni compilar |
| openbmb/MiniCPM5-1B | 1B | No disponible | No disponible en la informacion | No disponible en la informacion | Modelo anterior de la misma serie |

No se dispone de datos de rendimiento numérico para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia restrictiva: los ficheros compilados y los textos asociados están bajo Xylolabs Proprietary License 1.0, no bajo Apache 2.0; el uso comercial de estos artefactos requiere revisar los términos de dicha licencia.
- Acoplamiento a hardware: el formato n40pack solo está pensado para tarjetas NPU PCIe con el runtime npu40-rt; no es portable a GPUs ni a formatos estándar como GGUF o safetensors.
- Estado del contenedor: la model card advierte de que el layout es anterior y que npu40-rt no cargará los ficheros hasta que se sustituyan por copias convertidas; el repositorio puede no ser funcional tal cual.
- Alcance parcial: el paquete contiene únicamente el decodificador de texto, no el modelo completo con otras cabeceras o módulos.
- Sin datos de entrenamiento ni de evaluación: no se publican cifras de benchmarks, tokens de entrenamiento, composición del dataset ni método de alineación, lo que dificulta evaluar sesgos y calidad real.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM de 2B, es esperable en tareas de conocimiento factual, pero no hay mediciones publicadas.
- Longitud de contexto no publicada: no se puede planificar el uso en conversaciones o documentos largos sin verificar el límite real.
- Idiomas: el soporte declarado se centra en inglés y chino, con etiqueta multilingüe genérica; el rendimiento en castellano no está documentado.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-NPU40
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Revisión del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/d51d4c66ed6602a87bb6db31e61f0517e04cac22
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de MiniCPM: https://github.com/OpenBMB/MiniCPM
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://openbmb.cn/docs/
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Paper adicional citado en las etiquetas: arXiv:2602.09003 (sin enlace directo en la información proporcionada)
