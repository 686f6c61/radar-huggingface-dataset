# RunningHubAI/rh-krea2-133-2500-lora

## Resumen

rh-krea2-133-2500-lora es un adaptador LoRA de edición de imágenes publicado por RunningHubAI en Hugging Face. No se trata de un modelo de lenguaje, sino de un conjunto de pesos de ajuste fino (fine-tuning) pensado para cargarse sobre el modelo base krea2 dentro del ecosistema ComfyUI y de la propia plataforma RunningHub. El repositorio contiene un único archivo safetensors de 218 MiB, lo que confirma que se trata de un delta de pesos y no de un modelo completo.

El nombre del artefacto ("Krea2-美女133-红颜祸水-2500") sugiere un estilo o temática concreta de generación de retratos femeninos, entrenado presumiblemente con un dataset de 2500 imágenes. La model card es extremadamente escasa: no documenta hiperparámetros de entrenamiento, dataset, licencia explícita ni idiomas, y remite a la plataforma RunningHub para su uso y entrenamiento.

Su relevancia es limitada fuera del ecosistema de generación de imágenes con ComfyUI: no es un modelo de propósito general, no ofrece API de texto y su licencia queda delegada al proyecto base krea2. Cualquier evaluación técnica debe hacerse en el contexto de pipelines de difusión de imágenes, no de LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; arquitectura del base no disponible |
| Parámetros totales | no disponible (pesos LoRA de 218 MiB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | no disponible; pesos en safetensors, presumiblemente fp16/bf16 |
| Idiomas soportados | no disponibles (los prompts dependen del modelo base) |
| Licencia | no disponible; la model card remite a la licencia del proyecto original krea2 |
| Formato de pesos | safetensors (archivo `Krea2-美女133-红颜祸水-2500.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base krea2 para modificar su comportamiento generativo sin reentrenar todos los pesos. El tamaño del archivo (218 MiB) es coherente con un LoRA de rango moderado aplicado a un modelo de difusión de imagen. No se especifica el rango, el alpha, las capas objetivo ni la tasa de aprendizaje empleada.

La model card no documenta el dataset de entrenamiento, el número de pasos, la resolución de las imágenes ni si se aplicaron técnicas como regularización o captioning automático. El sufijo "2500" en el nombre podría indicar el número de imágenes o pasos de entrenamiento, pero es una inferencia no confirmada. No hay información sobre RLHF, DPO ni innovaciones técnicas destacables. El modelo se entrenó, según la card, en la plataforma RunningHub y se distribuye para su uso en ComfyUI.

## Capacidades

- Edición y generación de imágenes guiada por texto (pipeline image-text-to-image), presumiblemente especializada en retratos femeninos según el nombre del artefacto.
- Integración con ComfyUI como nodo LoRA sobre el modelo base krea2.
- Ejecución en la plataforma RunningHub, tanto en su versión internacional como en la china.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingües de prompt no documentadas; dependen del modelo base.
- No dispone de modo thinking, visión general, audio ni otras capacidades propias de LLM.

## Casos de uso

- Generación de retratos femeninos estilizados en ComfyUI: cargando el LoRA sobre krea2 se obtiene un estilo concreto que el modelo base no reproduce por sí solo, útil para ilustración o contenido editorial.
- Producción de avatares y material gráfico para redes sociales: el adaptador permite mantener una estética consistente en lotes de imágenes generadas por lotes.
- Prototipado rápido de conceptos visuales: al ser un LoRA ligero (218 MiB), se puede intercambiar con otros adaptadores en un mismo pipeline de ComfyUI para comparar estilos.
- Integración en flujos de trabajo de RunningHub: la plataforma ofrece API y entrenamiento, de modo que el adaptador puede invocarse desde sus endpoints para automatizar generación de imágenes.
- Experimentación académica sobre fine-tuning de difusión: sirve como ejemplo de adaptador de bajo rango para estudiar cómo un LoRA modifica la distribución de salida de un modelo base.
- Personalización de un pipeline de edición de imagen existente: combinado con nodos de inpainting o control en ComfyUI, puede aplicarse a regiones concretas de una imagen para reestilizar rostros o figuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el LoRA aislado; depende enteramente del modelo base krea2, que no se documenta en la card. Como referencia, un LoRA de 218 MiB requiere típicamente menos de 1 GB adicional de VRAM sobre el modelo base.
- GPU recomendadas: no disponibles; el modelo base krea2 no especifica requisitos. Para modelos de difusión de imagen de tamaño medio se suelen emplear RTX 3090, RTX 4090, A100 o H100.
- Compatibilidad con GPU de consumo: probable si el modelo base cabe en una GPU consumer, pero no confirmado.
- Opciones de despliegue: ComfyUI (principal), plataforma RunningHub (internacional y china) y su API. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas de LLM y no aplican a este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-krea2-133-2500-lora | LoRA sobre krea2 | no disponible (218 MiB) | no aplica | no disponible | Hugging Face / RunningHub |
| Otros LoRA de estilo para difusión | LoRA | variable | no aplica | variable según base | Civitai, Hugging Face |
| Modelo base krea2 | Difusión de imagen | no disponible | no aplica | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas; los datos del modelo base krea2 no están documentados en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, dataset ni proceso de entrenamiento, por lo que no es posible evaluar sesgos de género, etnia o estéticos del adaptador.
- Riesgo de alucinación visual y de artefactos propios de los modelos de difusión: manos, texto en imagen y coherencia anatómica pueden fallar.
- El nombre del artefacto incluye términos en chino asociados a un estereotipo de belleza femenina ("红颜祸水"), lo que puede reflejar un sesgo estético concreto y limitar su generalización.
- Licencia no especificada: el uso comercial queda sujeto a la licencia del proyecto original krea2, que no se detalla. Es imprescindible verificar los términos antes de un uso en producción.
- Idiomas de prompt no documentados; la calidad puede degradarse con prompts en castellano si el modelo base no está entrenado para ello.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Fecha de creación y actualización en 2026, lo que puede indicar un artefacto reciente o una fecha anómala; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-krea2-133-2500-lora
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/2132338747819020289
- Página del autor: https://www.runninghub.ai/user-center/2086779936668495874
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentación de la API (inglés): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentación de la API (chino): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
