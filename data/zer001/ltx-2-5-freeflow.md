# ZER001/ltx-2.5-freeflow

## Resumen

ltx-2.5-freeflow es un repositorio de redistribución que contiene copias sin modificar de varios componentes del modelo de generación de vídeo LTX-2.5 de Lightricks. Lo publica el usuario ZER001 con el objetivo declarado de que las máquinas de FreeFlow Studio puedan cargar el modelo, amparándose en la Sección 3 del acuerdo de licencia LTX-2.x Community License Agreement. No se trata de un fine-tune ni de una cuantización: el autor indica explícitamente que los archivos no han sido alterados.

El modelo subyacente, LTX-2.5, es un modelo de difusión texto-a-vídeo de 22B parámetros en su variante destilada, distribuido en precisión bf16. El repositorio incluye el transformer de difusión, el codificador de texto (basado en Gemma 4 de 12B con proyección específica para LTX-2.5), dos VAE (uno de vídeo y otro de audio) y un modelo de upscaling latente espacial x2. La presencia de un VAE de audio sugiere capacidad de generación de audio conjunta con el vídeo.

La relevancia de este repositorio es limitada desde el punto de vista técnico, ya que no aporta modificaciones sobre el modelo original, pero resulta útil como espejo de distribución para entornos que no pueden acceder directamente al repositorio de Lightricks. Cualquier evaluación de capacidades debe remitirse al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (transformer) para generación de vídeo, variante destilada |
| Parametros totales | 22B (transformer de difusión); codificador de texto Gemma 4 de 12B adicional |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio (los pesos se distribuyen en bf16); el modelo base podría ofrecer otras variantes |
| Idiomas soportados | no disponible |
| Licencia | ltx-2.x-community-license-agreement |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El repositorio contiene el transformer de difusión de LTX-2.5 en su variante destilada de 22B parámetros, junto con un codificador de texto derivado de Gemma 4 de 12B con una proyección específica para LTX-2.5, dos VAE (vídeo y audio) y un upscaler latente espacial x2. La combinación de un VAE de audio con el de vídeo apunta a un pipeline capaz de generar vídeo y audio de forma conjunta, aunque la model card no detalla el mecanismo exacto.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras etapas de alineación. Tampoco se describen innovaciones técnicas específicas más allá de la naturaleza destilada del transformer. Todos estos detalles corresponden al modelo base Lightricks/LTX-2.5 y no se reproducen en este repositorio.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video).
- Generación de audio asociada al vídeo, inferida por la presencia del VAE de audio en el repositorio.
- Upscaling latente espacial x2 mediante el modelo dedicado incluido.
- Integración con ComfyUI, según las etiquetas del repositorio.
- Capacidades multilingües: no disponible.
- Soporte de tool calling o function calling: no disponible (no es un modelo de lenguaje conversacional).
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio de entrada: no disponible.

## Casos de uso

- Generación de clips de vídeo para prototipado creativo: el pipeline text-to-video permite producir borradores visuales a partir de descripciones textuales, útil en fases tempranas de diseño.
- Producción de vídeo con audio sincronizado: la inclusión del VAE de audio sugiere la posibilidad de generar pistas de audio junto al vídeo en una sola pasada.
- Flujos de trabajo en ComfyUI: el repositorio está etiquetado para ComfyUI, por lo que puede cargarse en grafos nodales para composición de pipelines personalizados.
- Reescalado de vídeo generado: el upscaler latente x2 permite aumentar la resolución de salidas de baja resolución sin regenerar desde cero.
- Despliegue en entornos aislados: al ser un espejo de distribución, sirve para máquinas de FreeFlow Studio u otras infraestructuras que no acceden al repositorio original de Lightricks.
- Investigación sobre modelos de difusión de vídeo: los archivos sin modificar permiten estudiar el comportamiento del modelo base con pesos verificables.
- Generación de material audiovisual para previsualización en publicidad o cine: útil para maquetas rápidas antes de producción final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 71,1 GB, lo que refleja el peso de los pesos en bf16 (transformer de 22B, codificador de texto de 12B y VAE).
- VRAM estimada para inferencia en bf16: no disponible con precisión; por el tamaño de los pesos, se requiere al menos una GPU con 80 GB (A100, H100) para cargar el conjunto completo sin cuantización.
- GPU recomendadas: A100 80 GB, H100 80 GB. No se dispone de datos para GPUs de consumo.
- ¿Cabe en GPU de consumo? No disponible; con 71,1 GB de pesos en bf16 es improbable en GPUs de 24 GB sin cuantización adicional, que este repositorio no incluye.
- Opciones de despliegue: ComfyUI (según etiquetas); no se documentan otras integraciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ltx-2.5-freeflow (este repo) | 22B (difusión) + 12B (text encoder) | no disponible | ltx-2.x-community-license-agreement | Hugging Face (espejo) |
| Lightricks/LTX-2.5 (base) | 22B (difusión) + 12B (text encoder) | no disponible | ltx-2.x-community-license-agreement | Hugging Face (original) |
| Otros modelos text-to-video | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- Este repositorio no introduce mejoras ni modificaciones: es una copia sin cambios del modelo base, por lo que hereda todas sus limitaciones.
- La licencia ltx-2.x-community-license-agreement incluye restricciones de uso, políticas de uso aceptable y obligaciones de conservar marcas de agua y metadatos de seguridad; su eliminación o alteración está prohibida.
- El uso comercial está sujeto a los términos de la Sección 4 y el Anexo A del acuerdo; es necesario revisar el texto completo antes de desplegar en producción.
- Riesgo de sesgos y alucinaciones visuales: no documentado en la información disponible, pero inherente a los modelos generativos de vídeo.
- Idiomas soportados: no disponible, lo que limita la planificación de despliegues multilingües.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria de su integridad.
- No se documentan procesos de cuantización ni formatos alternativos, lo que dificulta el despliegue en hardware limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ZER001/ltx-2.5-freeflow
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Texto de licencia: https://huggingface.co/ZER001/ltx-2.5-freeflow/blob/main/LICENSE-2_x
- Licencia en GitHub: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Política de uso aceptable: https://static.lightricks.com (referenciada en la model card)
