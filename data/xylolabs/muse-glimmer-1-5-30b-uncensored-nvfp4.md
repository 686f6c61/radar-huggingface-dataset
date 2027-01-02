# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-NVFP4 es una cuantización en NVFP4 de 8 bits del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por Xylolabs. El modelo original es de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera respuestas conversacionales. La versión de Xylolabs añade un proceso de "abliteration" y marcado como "uncensored", orientado a reducir las restricciones de contenido del modelo base.

La ficha se publica en Hugging Face el 21 de diciembre de 2026 y se actualiza el 1 de enero de 2027, con 394 descargas y 1 like. El repositorio ocupa 21,5 GB y usa el formato de pesos safetensors con la librería transformers. El acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face. La información disponible no incluye detalles sobre arquitectura interna, número de parámetros efectivos, contexto máximo ni datos de entrenamiento, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura interna no especificada) |
| Parametros totales | no disponible (el nombre indica 30B, pero no se confirma en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de 8 bits, según tags nvfp4, fp4, 8-bit) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Tamano del repo | 21,5 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base ni sobre su proceso de entrenamiento. Los tags indican que se trata de un modelo multimodal de tipo image-text-to-text, empaquetado con transformers y pesos safetensors, y cuantizado en NVFP4 mediante modelopt. La cuantización NVFP4 forma parte de la familia de formatos FP4 de NVIDIA, pensados para reducir el uso de memoria en GPUs compatibles.

La variante publicada por Xylolabs incluye los tags "abliterated" y "uncensored", lo que indica que se ha aplicado una modificación para reducir los mecanismos de rechazo del modelo base. No se especifica el método exacto de abliteration, el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se detalla la innovación técnica del modelo base.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Procesamiento de entradas de imagen y texto (image-text-to-text) para respuestas basadas en imágenes.
- Soporte de cuantización NVFP4 para inferencia con menor huella de memoria.
- Capacidades de razonamiento y código: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): solo se confirma visión por el pipeline image-text-to-text; el resto no disponible.
- Comportamiento "uncensored" por abliteration, orientado a reducir rechazos de contenido.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede mantener conversaciones multi-turno con entradas de imagen y texto, útil para asistentes que responden preguntas sobre imágenes adjuntas.
- Análisis de documentos escaneados: al aceptar imagen y texto, puede extraer información de capturas o documentos y responder consultas sobre su contenido.
- Atención al cliente con soporte visual: integrado en un chatbot que recibe capturas de pantalla o fotos del usuario y genera respuestas contextuales.
- Prototipado de aplicaciones de visión conversacional: desarrolladores que necesitan un modelo image-text-to-text cuantizado para pruebas locales en GPUs compatibles con NVFP4.
- Investigación sobre alineación y censura: la variante abliterated permite estudiar el comportamiento del modelo sin mecanismos de rechazo, en entornos controlados.
- Despliegue con requisitos de memoria reducidos: la cuantización NVFP4 facilita la inferencia en GPUs con soporte FP4, reduciendo el tamaño de pesos respecto al modelo base.
- Generación de descripciones de imágenes en pipelines de contenido: el modelo puede producir texto a partir de imágenes para etiquetado o resúmenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 21,5 GB, pero no se confirma el tamaño de pesos ni la VRAM necesaria; el alcance del recuento de parámetros no está verificado.
- GPU recomendadas: no disponible. La cuantización NVFP4 requiere GPUs con soporte para formatos FP4 de NVIDIA; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería indicada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento para establecer una comparativa.

## Limitaciones y advertencias

- La información disponible es escasa: no se confirman parámetros totales, contexto, idiomas ni benchmarks.
- El modelo tiene acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargarlo.
- La variante "uncensored" y "abliterated" puede generar contenido que el modelo base rechazaría; debe evaluarse su idoneidad para producción y cumplimiento normativo.
- Riesgo de alucinación: no se dispone de datos específicos, pero es un riesgo inherente en modelos generativos multimodales.
- La cuantización NVFP4 puede degradar la calidad respecto al modelo base en precisión completa; no hay datos de la magnitud de la degradación.
- Licencia apache-2.0: permite uso comercial, pero deben revisarse las condiciones del modelo base y del acceso gated.
- Idiomas soportados no disponibles, lo que impide garantizar cobertura multilingüe.
- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en los tags; no se proporciona URL directa)
- Papers referenciados en los tags: arxiv:2504.13181 y arxiv:2609.19969 (no se proporcionan enlaces completos)
