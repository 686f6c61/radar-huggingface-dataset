# teapotai/teapot1large

## Resumen

teapot1large es un modelo de generacion de texto experimental desarrollado por teapotai y publicado en Hugging Face bajo licencia MIT. Se trata de un modelo conversacional con arquitectura personalizada (requiere `trust_remote_code=True` para cargarse con Transformers) y aproximadamente 776,6 millones de parametros segun los metadatos del Hub. El autor lo describe explicitamente como un trabajo en desarrollo, no como un modelo listo para produccion.

La revision por defecto del repositorio corresponde a un fine-tune SFT de finales de diciembre denominado `sft_125014268tok`, lo que sugiere un entrenamiento supervisado sobre del orden de 125 millones de tokens. El repositorio incluye ademas pesos de un retriever basado en MiniLM dentro del propio fichero `model.safetensors`, y otros checkpoints de entrenamientos mayores en ramas con nombre. La relevancia actual es limitada: con 0 descargas y 0 likes, es un proyecto incipiente util para quien quiera inspeccionar arquitecturas custom o experimentar con el codigo del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizada (custom_code, requiere trust_remote_code) |
| Parametros totales | 776.586.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura propia no estandar, etiquetada como `custom_code` en el Hub, lo que obliga a cargar codigo remoto del autor con `trust_remote_code=True` en la libreria Transformers. No se han publicado detalles sobre el tipo de atencion, la composicion de capas ni la configuracion de embeddings mas alla del recuento de parametros.

En cuanto al entrenamiento, la revision por defecto es un fine-tune supervisado (SFT) identificado como `sft_125014268tok`, con aproximadamente 125 millones de tokens de entrenamiento. El repositorio tambien contiene pesos de un retriever MiniLM integrados en `model.safetensors`, lo que apunta a un componente de recuperacion acoplado al modelo. El autor menciona que existen checkpoints adicionales en ramas con nombre y que una ejecucion de 135M (`2191bc`) no esta alojada en este repositorio. No se documenta el uso de RLHF, DPO ni datos de composicion del dataset.

## Capacidades

- Generacion de texto condicionada por prompt, a traves del pipeline `text-generation` de Transformers.
- Naturaleza conversacional segun las etiquetas del Hub (`conversational`, `text-generation`).
- Integracion de un retriever MiniLM en los pesos, presumiblemente para generacion aumentada por recuperacion (RAG), aunque el autor no detalla su funcionamiento.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Prototipado de pipelines RAG: al incluir pesos de un retriever MiniLM dentro de `model.safetensors`, el modelo puede servir de banco de pruebas para experimentar con recuperacion y generacion en un unico paquete de pesos.
- Investigacion sobre arquitecturas personalizadas: el codigo remoto del autor permite estudiar implementaciones no estandar de transformers con 776,6 M de parametros.
- Evaluacion comparativa de checkpoints: el repositorio mantiene varias ramas con checkpoints de entrenamientos mayores, lo que facilita comparar el efecto de distintos runs de SFT.
- Aprendizaje y docencia: su licencia MIT y su tamano moderado lo hacen adecuado para demostrar como cargar modelos con `trust_remote_code=True` en Transformers.
- Fine-tuning experimental de bajo coste: con 776,6 M de parametros y un SFT de ~125 M de tokens como referencia, puede ajustarse en una sola GPU para tareas conversacionales concretas.
- Pruebas de integracion en entornos de investigacion: util para validar flujos de generacion de texto con un modelo conversacional pequeno antes de migrar a un modelo estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, unos 776,6 M de parametros en fp16 ocuparian del orden de 1,5 GB de pesos, pero no se han confirmado requisitos reales por parte del autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no se detalla).
- Opciones de despliegue: carga documentada unicamente con el pipeline de Transformers pasando `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma arquitectura personalizada ni resultados que permitan una comparacion objetiva.

## Limitaciones y advertencias

- Estado experimental: el propio autor indica que el modelo esta "under development", por lo que no es apto para produccion.
- Adopcion nula: 0 descargas y 0 likes en el Hub en el momento de la consulta; no existe validacion comunitaria.
- Codigo remoto: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor al cargar el modelo y anade riesgo de seguridad.
- Parametros oficiales frente a metadatos: los 776,6 M provienen de los metadatos del Hub y no de la model card, que no aporta recuento de parametros.
- Contexto e idiomas desconocidos: no se documenta longitud de contexto ni idiomas soportados, lo que impide garantizar comportamiento multilingue o tareas de contexto largo.
- Riesgo de alucinacion: no cuantificado; en modelos pequenos y poco entrenados el riesgo es alto.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero el estado experimental del proyecto desaconseja su uso en produccion.
- Sesgos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/teapotai/teapot1large
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
