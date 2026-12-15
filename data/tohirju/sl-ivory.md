# Tohirju/sl-ivory

## Resumen

sl-ivory es un adaptador LoRA para el modelo base google/gemma-4-E4B-it, desarrollado por el usuario Tohirju y publicado en Hugging Face bajo la licencia gemma. Su propósito declarado, según las etiquetas del repositorio, es el entrenamiento continuado (continual pretraining) en lengua tayika (tg), una lengua iraní de Asia Central, con el objetivo de mejorar la competencia del modelo base en ese idioma.

El modelo se distribuye en formato safetensors y el repositorio ocupa 19,7 GB, un tamaño que sugiere que incluye pesos del adaptador junto con otros artefactos (posiblemente checkpoints intermedios o el modelo base fusionado). El acceso es restringido: requiere aceptar las condiciones de uso en Hugging Face antes de la descarga.

La relevancia de esta ficha es limitada por la escasez de documentación pública: no se ha publicado información sobre el proceso de entrenamiento, los datos utilizados, los benchmarks ni las capacidades específicas del adaptador. Se trata de un proyecto de nicho, con 0 descargas y 0 likes en el momento de la consulta, orientado a la comunidad tayikiparlante y a la investigación en adaptación lingüística de modelos multilingües.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre google/gemma-4-E4B-it (arquitectura del modelo base: no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | tayiko (tg) |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-E4B-it |
| Tamaño del repositorio | 19,7 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) acoplado al modelo base google/gemma-4-E4B-it. Las etiquetas del repositorio indican que el entrenamiento se realizó mediante continual pretraining, una técnica que consiste en seguir preentrenando un modelo ya entrenado con datos adicionales de un dominio o idioma concreto, en este caso el tayiko. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la configuración del LoRA (rango, alpha, módulos objetivo) ni si se aplicaron fases de ajuste supervisado o preferencias.

No se ha publicado ninguna innovación técnica destacable ni detalles sobre la metodología de entrenamiento. La arquitectura subyacente del modelo base (transformer, MoE u otra) no está documentada en la información disponible.

## Capacidades

- Generación de texto en tayiko, presumiblemente mejorada respecto al modelo base gracias al continual pretraining.
- Capacidades heredadas del modelo base google/gemma-4-E4B-it, que no están detalladas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el repositorio declara únicamente tayiko (tg); no se especifica si conserva las capacidades multilingües del modelo base.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Procesamiento de texto en tayiko: el adaptador puede emplearse para tareas de generación y comprensión de texto en tayiko, un idioma con escasa representación en los modelos multilingües habituales, aprovechando el continual pretraining realizado sobre el modelo base.
- Investigación en adaptación lingüística: sirve como caso de estudio para investigadores que trabajan en la adaptación de modelos multilingües a lenguas de bajos recursos mediante LoRA y continual pretraining.
- Traducción asistida tayiko-otras lenguas: si el adaptador conserva las capacidades multilingües del modelo base, podría utilizarse en pipelines de traducción automática con el tayiko como lengua de destino o origen, aunque no hay datos que confirmen esta capacidad.
- Prototipado de asistentes conversacionales en tayiko: el modelo puede integrarse en prototipos de chatbots para comunidades tayikiparlantes, siempre que se valide su calidad mediante evaluación propia.
- Generación de contenido educativo en tayiko: elaboración de material didáctico o resúmenes en tayiko para contextos educativos de Asia Central.
- Evaluación comparativa de adaptadores LoRA: el repositorio puede utilizarse como referencia en estudios que comparen estrategias de adaptación lingüística sobre modelos Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (19,7 GB) sugiere que puede incluir pesos en precisión completa o checkpoints adicionales, pero no se especifica la configuración de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; al tratarse de un adaptador LoRA sobre Gemma, sería desplegable con frameworks compatibles con el modelo base (por ejemplo, transformers con PEFT), pero no se documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de adaptación al tayiko ni adaptadores LoRA similares sobre Gemma.

## Limitaciones y advertencias

- Documentación mínima: no hay model card detallada, por lo que se desconocen el proceso de entrenamiento, los datos utilizados y las evaluaciones realizadas.
- Riesgo de alucinación: no evaluado; al ser un adaptador de continual pretraining sobre un modelo base, hereda los riesgos del modelo base y añade la incertidumbre del ajuste.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: el único idioma declarado es el tayiko; no se especifica si el adaptador degrada las capacidades del modelo base en otros idiomas.
- Restricciones de licencia: la licencia gemma impone condiciones de uso específicas (política de uso prohibido de Google) que deben revisarse antes de cualquier uso comercial.
- Acceso restringido: el repositorio requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de descargas.
- Madurez del proyecto: con 0 descargas y 0 likes, no hay evidencia de uso en producción ni de validación por parte de la comunidad.
- Tamaño del repositorio: 19,7 GB es un tamaño considerable para un adaptador LoRA, lo que puede complicar su descarga y almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Tohirju/sl-ivory
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it (referenciado en los metadatos; no se ha verificado en la búsqueda web)
