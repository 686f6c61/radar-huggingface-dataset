# whwangovo/Vision-AutonoSearch-9B

## Resumen

Vision-AutonoSearch-9B es un checkpoint multimodal de tipo agente de búsqueda, desarrollado por el usuario whwangovo y afinado a partir de Qwen/Qwen3.5-9B. Resuelve el problema de la investigación visual autónoma: dado un estímulo visual (imagen o vídeo) y una instrucción, el modelo planifica y ejecuta llamadas a herramientas de búsqueda para resolver preguntas que no pueden contestarse solo con la imagen. Su pipeline declarado en el Hub es image-text-to-text y su licencia es Apache 2.0.

El modelo tiene 9.409.813.744 parámetros (aproximadamente 9,4 mil millones) y un tamaño de repositorio de 18,8 GB en formato safetensors. Se publica junto con un repositorio de código (Vision-AutonoSearch), tres datasets (VAI-SFT, VAI-RL y VAIBench) y un directorio `inference/` con el prompt de sistema, las definiciones de herramientas y las plantillas de usuario para VQA y para la tarea de investigación.

Es relevante ahora porque combina tres piezas que suelen faltar en los modelos multimodales abiertos: un modo de agente con tool calling, un conjunto de datos de refuerzo específico para la búsqueda visual (VAI-RL) y un benchmark propio (VAIBench) para evaluar la tarea. No obstante, el checkpoint es muy reciente y no tiene descargas ni likes registrados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna de Qwen/Qwen3.5-9B, no detallada en la informacion disponible |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo se publica en safetensors (18,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo base multimodal de la familia Qwen 3.5, y se afina para convertirlo en un agente de búsqueda visual. La model card no detalla la arquitectura interna (número de capas, atención, mecanismo de visión, decodificación especulativa, etc.), por lo que esos datos deben consultarse en la ficha del modelo base. El pipeline declarado es image-text-to-text, lo que confirma la entrada conjunta de imagen y texto y la salida de texto.

El entrenamiento se organiza en dos fases documentadas por los datasets publicados: un ajuste supervisado con VAI-SFT y una fase de refuerzo con VAI-RL. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta de los datos ni los algoritmos concretos de RL (por ejemplo, PPO o GRPO). La innovación destacable es el propio pipeline de agente: el modelo no responde directamente, sino que interacciona con un conjunto de herramientas definidas en `inference/tools.json`, guiado por un prompt de sistema (`system_prompt.txt`) y plantillas de usuario diferenciadas para VQA (`vqa_user_template.txt`) y para investigación (`vai_user_instruction.txt`).

## Capacidades

- Generación de texto multimodal a partir de imágenes (pipeline image-text-to-text).
- Investigación visual autónoma: el modelo planifica y ejecuta llamadas a herramientas de búsqueda para resolver preguntas sobre imágenes.
- Soporte de tool calling y function calling, con definiciones de herramientas proporcionadas en el repositorio `inference/`.
- Razonamiento multi-paso orientado a agentes: cadena de decisiones de búsqueda hasta llegar a una respuesta.
- Respuesta a preguntas visuales (VQA) mediante la plantilla `vqa_user_template.txt`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no se menciona en la model card; no disponible.
- Otras capacidades (audio, vídeo, generación de imagen): no disponibles.

## Casos de uso

- Verificación de hechos sobre imágenes: dado un titular o una fotografía, el modelo consulta fuentes externas mediante herramientas para comprobar si la imagen corresponde a un evento real, lo que resulta adecuado porque su entrenamiento está orientado a la búsqueda visual.
- Moderación y fact-checking en redes sociales: integrado en un pipeline que recibe una imagen publicada y devuelve una evaluación con fuentes, aprovechando la fase de RL (VAI-RL) para reducir respuestas no fundamentadas.
- Asistentes de compra basados en imagen: el usuario sube una foto de un producto y el modelo busca referencias, precios o modelos equivalentes mediante tool calling.
- Investigación periodística y archivística: localizar el origen, fecha o contexto de una fotografía histórica consultando catálogos y bases de datos externas.
- Automatización de tareas de campo (inspección, agricultura, obra): el modelo identifica un elemento en la imagen y consulta documentación técnica o normativa mediante herramientas.
- Educación y tutoría visual: un estudiante presenta una figura de un libro de texto y el agente busca explicaciones complementarias y devuelve una respuesta con referencias.
- Evaluación comparativa con VAIBench: uso del checkpoint como referencia para medir sistemas de búsqueda visual, ya que el autor publica el benchmark asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor publica el dataset VAIBench, pero la model card no incluye cifras de evaluación ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio en safetensors ocupa 18,8 GB, lo que corresponde a pesos en precisión de 16 bits (unos 18,8 GB de VRAM solo para pesos). Con cuantización de 8 bits se estiman unos 10-11 GB y con 4 bits unos 6-7 GB, aunque los tipos de cuantización no están documentados por el autor.
- GPU recomendadas: para inferencia en 16 bits, una GPU con 24 GB o más (RTX 4090, L40S, A100 40/80 GB, H100). Para cuantización de 4-8 bits, GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080).
- Cabe en GPU consumer: sí, en formato cuantizado; en 16 bits no cabe en GPUs de 12-16 GB.
- Opciones de despliegue: no disponibles en la información proporcionada; al ser un modelo multimodal con tool calling, los servidores habituales compatibles con Qwen 3.5 (vLLM, TGI) son candidatos, pero el autor no lo documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vision-AutonoSearch-9B | 9,4 mil millones | no disponible | Agente de búsqueda visual (tool calling + RL) | Apache 2.0 | Hugging Face, código en GitHub |
| Qwen/Qwen3.5-9B (base) | 9,4 mil millones | no disponible | Modelo multimodal general | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de agentes multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible con los datos disponibles es con el modelo base Qwen/Qwen3.5-9B, del que Vision-AutonoSearch-9B hereda arquitectura y tamaño, y al que añade el comportamiento de agente de búsqueda. No se dispone de datos de rendimiento para establecer una comparación cuantitativa con otras alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen/Qwen3.5-9B, hereda los sesgos del modelo base, que no se documentan en la ficha.
- Riesgo de alucinación: el modelo combina generación con búsqueda, por lo que puede inventar fuentes o interpretar incorrectamente los resultados de las herramientas; la model card no reporta tasas de error.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B, cuya licencia no se detalla en la información proporcionada.
- Dependencia de herramientas externas: el modelo requiere las definiciones de herramientas de `inference/tools.json` y un backend de búsqueda para funcionar; sin ellas el comportamiento puede degradarse.
- Madurez: el checkpoint tiene cero descargas y cero likes en el Hub y fue creado en diciembre de 2026; no hay evidencia pública de uso en producción.
- Caveat de producción: no se han publicado benchmarks ni pruebas de robustez, por lo que se recomienda evaluar con VAIBench antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whwangovo/Vision-AutonoSearch-9B
- Repositorio de código: https://github.com/whwangovo/Vision-AutonoSearch
- Dataset VAI-SFT: https://huggingface.co/datasets/whwangovo/VAI-SFT
- Dataset VAI-RL: https://huggingface.co/datasets/whwangovo/VAI-RL
- Dataset VAIBench: https://huggingface.co/datasets/whwangovo/VAIBench
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
