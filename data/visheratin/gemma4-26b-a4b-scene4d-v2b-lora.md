# visheratin/gemma4-26b-a4b-scene4d-v2b-lora

## Resumen

El modelo `gemma4-26b-a4b-scene4d-v2b-lora` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el desarrollador visheratin sobre el modelo base multimodal `google/gemma-4-26B-A4B-it`. Se trata de la primera etapa de un pipeline de entrenamiento en dos fases orientado a tareas de comprensión y generación de escenas 4D (Scene4D), desarrollado en el marco de la competición White Circle Halo (`ft-gemma` track) y entrenado con la herramienta White Circle Halo 1.3.0. El adaptador congela la torre de visión del modelo base y ajusta únicamente componentes de lenguaje mediante LoRA con rango 64 y alpha 128 durante 3 épocas sobre el dataset `visheratin/halo-scene4d-v2`.

El modelo resuelve el problema de especializar un modelo multimodal de propósito general en la interpretación y descripción de escenas tridimensionales y su evolución temporal (4D), un dominio con vocabulario y estructura de salida muy específicos que el modelo base no cubre de forma nativa. Al ser un adaptador PEFT, no es un modelo autónomo: requiere cargarse junto con el modelo base `google/gemma-4-26B-A4B-it` o fusionarse con él antes del despliegue.

Es relevante ahora porque forma parte de un flujo de trabajo reproducible y abierto (licencia Apache 2.0, pesos en safetensors, integración con vLLM y la CLI de Halo) que documenta una receta completa de especialización multimodal: SFT con LoRA en la etapa 1 y un modelo final SMPO en la etapa 2. El repositorio ocupa 3,9 GB y no registra descargas ni valoraciones en el momento de la consulta, lo que indica una publicación muy reciente (diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Gemma 4 (torre de visión congelada) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 26B con 4B activos según su nomenclatura) |
| Parametros activos | no disponible (el modelo base es MoE según la nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (con enlace a la licencia Gemma 4 de Google) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Épocas de entrenamiento | 3 |
| Tamaño del repositorio | 3,9 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-26B-A4B-it`, un modelo multimodal de la familia Gemma 4 cuya nomenclatura sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 26 000 millones de parámetros totales y 4000 millones activos por token. El ajuste se realiza mediante LoRA con rango 64 y alpha 128, aplicado con la torre de visión congelada, de modo que el entrenamiento modifica únicamente las proyecciones de bajo rango en las capas de lenguaje. El entrenamiento consiste en un SFT de 3 épocas sobre el dataset `visheratin/halo-scene4d-v2`, complementado por el dataset `visheratin/halo-scene4d-sft` según las etiquetas del repositorio.

La receta completa incluye una segunda etapa: el adaptador aquí descrito corresponde a la etapa 1, cuyo checkpoint fusionado se publica como `visheratin/gemma4-26b-a4b-scene4d-v2b`, y el modelo final recomendado para inferencia es `visheratin/gemma4-26b-a4b-scene4d-v2b-smpo`, entrenado con SMPO (una variante de optimización por preferencias). La herramienta White Circle Halo 1.3.0 gestiona el entrenamiento y proporciona el comando de fusión de adaptadores (`halo run merge-peft-adapters`) necesario antes de servir el modelo en vLLM. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Comprensión de imágenes y texto conjuntamente (pipeline image-text-to-text), heredada del modelo base Gemma 4.
- Generación de descripciones y análisis de escenas 4D especializadas en el dominio Scene4D, incluyendo estructura temporal de escenas.
- Conversación multi-turno con contexto visual, según la etiqueta `conversational`.
- Especialización de dominio mediante SFT sobre datasets propios de escenas 4D.
- Capacidades generales del modelo base (razonamiento, código, matemáticas, tool calling) potencialmente preservadas, aunque no verificadas en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Análisis de escenas 4D en investigación: el adaptador permite describir y estructurar escenas con evolución temporal a partir de entradas visuales, aprovechando el ajuste específico sobre el dataset halo-scene4d-v2 para tareas de anotación y comprensión de secuencias.
- Generación de descripciones estructuradas para pipelines de datos 3D/4D: se puede integrar como paso de etiquetado automático en flujos que necesiten convertir observaciones visuales en representaciones textuales consistentes con el esquema Scene4D.
- Estudio interactivo de escenas: el modelo alimenta la demo Scene4D Studio (Space de Hugging Face y aplicación Lovable), donde el usuario explora escenas y recibe descripciones generadas en tiempo real.
- Base para investigación en especialización multimodal: sirve como punto de partida reproducible (LoRA r=64, alpha=128, 3 épocas) para experimentos de SFT sobre dominios visuales concretos con la herramienta Halo.
- Evaluación de pipelines de preferencias: al existir una etapa 2 SMPO, el adaptador de etapa 1 permite comparar el efecto del SFT frente al ajuste por preferencias en la calidad de las descripciones de escenas.
- Prototipado de asistentes visuales de nicho: en entornos de investigación donde se requiera conversación sobre contenido visual especializado en inglés, el adaptador puede desplegarse fusionado con el modelo base en vLLM para pruebas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA por sí solo ocupa 3,9 GB en disco, pero la inferencia requiere cargar el modelo base `google/gemma-4-26B-A4B-it` (26B parámetros totales, 4B activos), por lo que la VRAM necesaria viene determinada por el modelo base, no por el adaptador.
- VRAM estimada para el modelo base en precisión de 16 bits: aproximadamente 52 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits rondaría 26-28 GB y en 4 bits unos 14-16 GB, estimaciones orientativas no confirmadas en la información disponible.
- GPU recomendadas: A100 80 GB o H100 para inferencia en FP16/BF16 sin cuantizar; A100 40 GB o L40S para cuantización de 8 bits; RTX 4090 (24 GB) podría alojar el modelo base cuantizado a 4 bits, sujeto a verificación.
- Opciones de despliegue: vLLM tras fusionar el adaptador con Halo (`halo run merge-peft-adapters --adapter_dir <dir> --output_dir <merged>`); también es posible cargar el adaptador PEFT directamente con la librería `peft` sobre el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| visheratin/gemma4-26b-a4b-scene4d-v2b-lora | Adaptador LoRA sobre 26B (4B activos) | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Especializado en Scene4D, inglés |
| google/gemma-4-26B-A4B-it | 26B totales, 4B activos | no disponible | Licencia Gemma 4 | Hugging Face, modelo base oficial | Modelo generalista multimodal |
| visheratin/gemma4-26b-a4b-scene4d-v2b-smpo | 26B (4B activos) | no disponible | Apache 2.0 | Hugging Face | Etapa 2 final del mismo pipeline, recomendado para inferencia |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: debe cargarse junto con `google/gemma-4-26B-A4B-it` o fusionarse antes del despliegue; usarlo de forma aislada produce errores.
- Idioma limitado al inglés según la model card; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos generativos multimodales, especialmente en descripciones de escenas con contenido visual ambiguo o fuera de la distribución del dataset de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base Gemma 4.
- Aunque la licencia del adaptador es Apache 2.0, el enlace de licencia apunta a la licencia Gemma 4 de Google, por lo que el uso comercial está sujeto a los términos de dicha licencia del modelo base.
- El repositorio registra 0 descargas y 0 valoraciones, lo que indica ausencia de validación comunitaria; conviene evaluar el modelo en el caso de uso concreto antes de producción.
- La especialización en Scene4D puede degradar el rendimiento en tareas generales del modelo base; no se han publicado evaluaciones que cuantifiquen este efecto.
- No se especifican la longitud de contexto, los tipos de cuantización soportados ni los requisitos de hardware en la documentación disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint fusionado etapa 1: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b
- Modelo final etapa 2 SMPO: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-smpo
- Dataset de entrenamiento: https://huggingface.co/datasets/visheratin/halo-scene4d-v2
- Dataset SFT: https://huggingface.co/datasets/visheratin/halo-scene4d-sft
- Herramienta White Circle Halo: https://github.com/whitecircle/halo
- Demo interactiva (Lovable): https://scene-take-story-studio.lovable.app/
- Space estático en Hugging Face: https://huggingface.co/spaces/visheratin/scene4d-studio
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
