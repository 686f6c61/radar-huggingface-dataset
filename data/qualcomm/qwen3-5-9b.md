# qualcomm/Qwen3.5-9B

## Resumen

Qwen3.5-9B es un modelo de lenguaje de 9.000 millones de parámetros desarrollado por Alibaba Cloud (Qwen) y redistribuido por Qualcomm en una versión optimizada para ejecución en dispositivo (on-device) sobre chipsets Snapdragon y Dragonwing. Esta ficha corresponde al repositorio `qualcomm/Qwen3.5-9B`, que no contiene los pesos originales en formato estándar, sino artefactos pre-exportados para el runtime GenieX (basado en llama.cpp) y la librería Qualcomm AI Hub Models.

El modelo emplea una arquitectura híbrida que combina atención lineal Gated DeltaNet con atención completa con compuertas cada cuarta capa, más MLPs SwiGLU. Está orientado a generación de texto multilingüe (más de 100 idiomas y dialectos) y, según las etiquetas del repositorio, también a tareas de visión-lenguaje (vlm). Su relevancia actual radica en que permite desplegar un LLM de 9B en móviles, portátiles ARM y plataformas embebidas de Qualcomm con cuantización q4_0 y contextos de hasta 4096 tokens.

La licencia declarada es Apache 2.0, heredada de la implementación original de Qwen3.5-9B. No se han publicado datos de parámetros activos, tipos de cuantización adicionales ni resultados de benchmarks académicos en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + atención completa con compuertas cada 4ª capa, MLPs SwiGLU |
| Parámetros totales | 9B (según nombre del modelo; cifra exacta no disponible) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 4096 tokens en los perfiles medidos; longitud máxima nativa no disponible |
| Tipos de cuantización | q4_0 (pre-exportado); otras no disponibles en este repositorio |
| Idiomas soportados | 100+ idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos GenieX / GGUF (q4_0); pesos PyTorch originales en el repo de Qwen |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido: la mayor parte de las capas usa Gated DeltaNet, una forma de atención lineal con estado recurrente que reduce el coste computacional y de memoria frente a la atención cuadrática completa, mientras que cada cuarta capa mantiene atención completa con compuertas para preservar capacidad de recuperación exacta sobre el contexto. Los bloques feed-forward son SwiGLU. Este diseño busca mantener calidad de razonamiento con un coste de inferencia compatible con dispositivos de bajo consumo.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineamiento. La model card de Qwen enlazada indica que Qwen3.5 mejora el razonamiento y el seguimiento de instrucciones respecto a Qwen3, y el blog de referencia se titula "Qwen3.5: Towards Native Multimodal Agents", lo que sugiere un enfoque hacia agentes multimodales nativos, pero no se aportan cifras concretas.

## Capacidades

- Generación de texto y razonamiento en más de 100 idiomas y dialectos.
- Seguimiento de instrucciones mejorado respecto a la generación Qwen3, según la model card.
- Etiquetas del repositorio que indican soporte de visión-lenguaje (vlm), aunque la pipeline declarada es text-generation.
- Capacidades de agente multimodal nativo mencionadas en el título del blog de Qwen3.5.
- Compatibilidad con el runtime GenieX (llama.cpp) para ejecución en dispositivo.
- Soporte de tool calling, function calling y modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistentes en móvil sin conexión: el modelo cabe en un Snapdragon 8 Elite Gen 5 con cuantización q4_0 y genera entre 8 y 13 tokens por segundo a 512 y 4096 tokens de contexto, lo que permite asistentes locales que no envían datos a la nube.
- Portátiles ARM con Snapdragon X Elite o X2 Elite: con 7 a 20 tokens por segundo según longitud de contexto, es viable para resúmenes de documentos, redacción asistida y chat multilingüe en local.
- Plataformas industriales y embebidas (Dragonwing IQ-9075, IQ-X7181): con 3,8 a 17,9 tokens por segundo, adecuado para interfaces de voz, clasificación de texto y generación de respuestas en dispositivos de borde.
- Atención al cliente multilingüe en dispositivo: los más de 100 idiomas soportados permiten conversaciones multi-turno en contextos de hasta 4096 tokens sin depender de servidores.
- Procesamiento de documentos en el borde: extracción y resumen de información en entornos con requisitos de privacidad, usando la ventana de 4096 tokens para fragmentos largos.
- Generación de código asistida en IDE local sobre portátil ARM: el modelo puede integrarse en extensiones que llamen al runtime GenieX sin coste de API.
- Prototipado de agentes multimodales: las etiquetas vlm y la referencia a agentes nativos permiten experimentar con flujos que combinen texto e imagen en dispositivos Qualcomm.
- Evaluación comparativa de despliegue: usar los perfiles de rendimiento publicados para decidir entre q4_0 en dispositivo y alternativas en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una tabla de rendimiento de inferencia (tokens por segundo) por chipset y longitud de contexto con cuantización q4_0 y runtime GENIEX_LLAMACPP:

| Chipset | Contexto | Rango de tokens/s (3 mediciones) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 for Galaxy Mobile | 512 | 10,83 – 12,88 |
| Snapdragon 8 Elite Gen 5 for Galaxy Mobile | 4096 | 8,35 – 12,49 |
| Snapdragon X2 Elite | 512 | 17,13 – 19,94 |
| Snapdragon X2 Elite | 4096 | 14,14 – 18,59 |
| Snapdragon X Elite | 512 | 9,26 – 17,92 |
| Snapdragon X Elite | 4096 | 7,36 – 9,57 |
| Dragonwing IQ-9075 | 512 | 4,09 – 8,64 |
| Dragonwing IQ-9075 | 4096 | 3,83 – 6,82 |
| Dragonwing IQ-X7181 | 512 | 9,26 – 17,92 |
| Dragonwing IQ-X7181 | 4096 | 7,36 – 9,57 |

## Requisitos de hardware

- VRAM/RAM estimada: con cuantización q4_0, un modelo de 9B ocupa aproximadamente 5-6 GB de memoria; la cifra exacta no está publicada en la información disponible.
- GPU recomendadas: no aplica en el sentido habitual; el repositorio está orientado a NPU/GPU integradas de Qualcomm (Snapdragon 8 Elite Gen 5, Snapdragon X Elite, Snapdragon X2 Elite, Dragonwing IQ-9075, Dragonwing IQ-X7181).
- Cabe en dispositivo móvil y portátil ARM; no se proporcionan requisitos para GPU de escritorio (A100, H100, RTX 4090).
- Opciones de despliegue: GenieX (runtime basado en llama.cpp), Qualcomm AI Hub Models para exportación personalizada, y el GGUF q4_0 enlazado desde el repositorio de Unsloth. vLLM, TGI u Ollama no se mencionan.
- Latencia y throughput: ver tabla de benchmarks; el rendimiento varía entre 3,8 y 19,9 tokens por segundo según chipset y contexto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo original Qwen3.5-9B (Alibaba Cloud) es la alternativa directa, con la misma arquitectura y licencia Apache 2.0, pero sin la optimización de exportación para Qualcomm. Otros modelos de ~9B como Gemma 2 9B o Llama 3.1 8B podrían ser comparables en tamaño, pero no se aportan datos en esta ficha para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B (Qualcomm) | 9B | hasta 4096 en perfiles medidos | Apache 2.0 | Hugging Face (artefactos GenieX/GGUF) |
| Qwen3.5-9B (Alibaba Cloud) | 9B | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos ~9B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al ser un modelo multilingüe de gran escala, es esperable que herede sesgos de sus datos de entrenamiento, pero no hay evidencia específica en esta ficha.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de fidelidad factual en la información disponible.
- Limitaciones de contexto: los perfiles medidos llegan a 4096 tokens; la longitud máxima nativa del modelo no se indica en este repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo original de Qwen por si hubiera términos adicionales.
- Caveats para producción: este repositorio no contiene pesos PyTorch estándar, sino artefactos pre-exportados para GenieX; para otros runtimes hay que exportar con Qualcomm AI Hub Models o usar el GGUF de Unsloth. El rendimiento medido es específico de chipsets Qualcomm y no es extrapolable a GPU de escritorio.
- La pipeline declarada es text-generation, aunque las etiquetas incluyen vlm; la disponibilidad real de capacidades de visión debe verificarse en el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Qwen3.5-9B
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/qwen3_5_9b
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/qwen3_5_9b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- GenieX quickstart: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- GGUF q4_0 (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/resolve/main/Qwen3.5-9B-Q4_0.gguf
- Comunidad AI Hub Slack: https://aihub.qualcomm.com/community
