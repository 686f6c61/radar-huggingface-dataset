# Xylolabs/WoRV-0-9B-Uncensored-NVFP4

## Resumen

WoRV-0-9B-Uncensored-NVFP4 es una cuantizacion NVFP4 de 8 bits del modelo vision-language WoRV-0-9B, publicado por Xylolabs a partir del modelo base worv-ai/WoRV-0-9B. El nombre y las etiquetas indican que se trata de una variante "abliterated/uncensored", es decir, con los mecanismos de rechazo del modelo alineado original atenuados o eliminados, orientada a tareas de robotica y vision-lenguaje.

El modelo sigue la familia de arquitectura qwen3_5 y se distribuye en formato safetensors con cuantizacion NVFP4 generada con NVIDIA ModelOpt, pensada para despliegue en vLLM. El repositorio ocupa 9,4 GB. Su relevancia actual es acotada: se publica con una licencia permisiva (Apache 2.0) pero con acceso restringido mediante condiciones de Hugging Face, sin descargas ni interacciones registradas en el momento de la ficha, y sin datos publicados sobre rendimiento, idiomas o entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje de la familia qwen3_5 (detalle de capas no disponible) |
| Parametros totales | no disponible (el nombre sugiere ~9B, no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 de 8 bits (generada con NVIDIA ModelOpt); pesos safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados NVFP4, listos para vLLM) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia qwen3_5 y es un vision-language model que acepta imagen y texto como entrada (pipeline image-text-to-text). La variante publicada por Xylolabs es una cuantizacion NVFP4 de 8 bits realizada con NVIDIA ModelOpt sobre el checkpoint worv-ai/WoRV-0-9B, sin que se hayan documentado detalles de la arquitectura interna, el numero de capas ni las dimensiones de atencion.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, el uso de tecnicas de alineacion como RLHF o DPO, ni sobre el procedimiento de abliteracion aplicado para obtener la version "uncensored". Tampoco hay informacion publicada sobre innovaciones tecnicas especificas de la cuantizacion (por ejemplo, calibracion o capas excluidas).

## Capacidades

- Generacion de texto conversacional multirrobo con entrada de imagenes (image-text-to-text).
- Razonamiento visual y descripcion de imagenes, segun el pipeline declarado.
- Etiquetado como modelo de robotica: capacidades orientadas a agentes y control, aunque no se detallan tareas concretas.
- Formato optimizado para inferencia en vLLM.
- Variante uncensored/abliterated: el comportamiento de rechazo se atenua, lo que amplia el rango de solicitudes aceptadas.
- No hay informacion disponible sobre soporte de tool calling, uso de agentes multi-paso, capacidades de codigo o matematicas, audio o modo de razonamiento explicito.

## Casos de uso

- Analisis de escenas para robotica: el modelo acepta imagen y texto, lo que permite preguntas sobre el entorno a partir de capturas de camaras; el despliegue NVFP4 en vLLM reduce el coste de inferencia en servidores con GPU Blackwell.
- Asistencia visual en linea de produccion: inspeccion de imagenes con instrucciones en lenguaje natural en un pipeline automatizado, aprovechando el formato safetensors compatible con vLLM.
- Investigacion sobre desalineacion y seguridad: la variante abliterated permite estudiar el comportamiento de un VLM sin mecanismos de rechazo en condiciones controladas.
- Prototipado de agentes multimodales: uso como base para experimentar con entradas imagen-texto en entornos academicos, dado que la licencia Apache 2.0 facilita la redistribucion.
- Evaluacion de cuantizacion NVFP4: comparar el modelo cuantizado frente al checkpoint original worv-ai/WoRV-0-9B en calidad de respuesta y latencia.
- Aplicaciones donde la censura del modelo original resulta limitante y el usuario asume la responsabilidad de filtrar contenidos (por ejemplo, analisis de imagenes sensibles en contextos periciales).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 9,4 GB, por lo que los pesos en disco rondan esa cifra; la VRAM necesaria en inferencia es mayor y depende de la longitud de contexto y del lote.
- GPU recomendadas: NVFP4 esta disenado para GPUs NVIDIA con soporte de punto flotante de 4 bits (arquitecturas Blackwell). En GPUs sin ese soporte, la cuantizacion puede no ejecutarse de forma nativa.
- Encaje en GPU de consumo: no verificable con los datos disponibles; el formato NVFP4 y la dependencia de vLLM hacen improbable el uso directo en GPUs consumer sin soporte especifico.
- Opciones de despliegue: inferencia prevista en vLLM (biblioteca declarada). No hay informacion sobre llama.cpp, Ollama ni TGI, y el formato NVFP4 no es compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/WoRV-0-9B-Uncensored-NVFP4 | no disponible (~9B por nombre) | no disponible | NVFP4 (ModelOpt) | Apache 2.0 | Gated, acceso restringido |
| worv-ai/WoRV-0-9B (base) | no disponible (~9B por nombre) | no disponible | original del checkpoint | no disponible | no disponible |
| Alternativas qwen3_5 vision-language | no disponible | no disponible | varian | varian | no disponible |

No se dispone de datos de rendimiento de ninguno de los modelos comparados, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: la atenuacion de los mecanismos de rechazo implica un mayor riesgo de generar contenido sensible, ofensivo o inapropiado. No es apto para entornos de produccion orientados al publico sin filtros adicionales.
- Riesgo de alucinacion: como todo VLM, puede describir objetos o situaciones ausentes en la imagen; no hay evaluaciones publicadas de fidelidad.
- Sin datos de idiomas ni de contexto: se desconoce el multilingueisimo real y la maxima longitud de contexto soportada.
- Sin benchmarks: no hay evidencia publicada de calidad frente al modelo base ni frente a alternativas.
- Acceso restringido (gated): cualquier uso requiere aceptar condiciones en Hugging Face; conviene revisar esas condiciones antes de desplegar en produccion.
- Compatibilidad limitada: la cuantizacion NVFP4 depende de NVIDIA ModelOpt y de GPUs con soporte nativo; no es portable a llama.cpp ni a formatos GGUF.
- Licencia Apache 2.0: permite uso comercial y redistribucion con atribucion, pero la responsabilidad legal sobre el contenido generado recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/WoRV-0-9B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/worv-ai/WoRV-0-9B
- Paper referenciado en las etiquetas: https://arxiv.org/abs/2612.47164
