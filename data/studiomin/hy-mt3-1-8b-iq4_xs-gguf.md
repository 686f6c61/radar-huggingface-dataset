# STUDIOMIN/Hy-MT3-1.8B-IQ4_XS-GGUF

## Resumen

Hy-MT3-1.8B-IQ4_XS-GGUF es una conversion no oficial a formato GGUF del modelo de traduccion multilingue tencent/Hy-MT3-1.8B, publicada por el usuario STUDIOMIN. Se trata de una cuantizacion IQ4_XS con matriz de importancia (imatrix) orientada a mantener la calidad de traduccion con un peso inferior a 1 GB, lo que permite ejecutar el modelo en equipos con recursos limitados mediante llama.cpp.

El modelo base, desarrollado por Tencent, cuenta con 1.791.080.448 parametros y esta especializado en traduccion entre idiomas (pipeline `translation`). La conversion conserva la licencia Apache 2.0 del original y no implica reentrenamiento alguno: unicamente se ha convertido a GGUF y cuantizado. La imatrix se calculo sobre parrafos de Wikipedia en japones, ingles, aleman, frances, espanol, italiano y coreano junto con sus traducciones a chino simplificado generadas por el modelo original.

Es relevante ahora porque ofrece una via de despliegue local de muy bajo coste (970 MB en disco) para tareas de traduccion, compatible con toda la pila de llama.cpp y con endpoints compatibles, aunque no se han publicado benchmarks que respalden la perdida de calidad frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer del base tencent/Hy-MT3-1.8B) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (embeddings de token en Q4_K) |
| Idiomas soportados | no disponible (el modelo base es multilingue segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card de esta conversion no describe la arquitectura del modelo base; unicamente indica que se trata de una cuantizacion del modelo tencent/Hy-MT3-1.8B, un modelo multilingue de traduccion de Tencent con 1.791.080.448 parametros. No se ha reentrenado nada: los pesos oficiales (revision `3e6f986e50bc409f31168973183bf653b236174d`) se convirtieron a GGUF y se cuantizaron con `llama-quantize` a IQ4_XS.

La innovacion tecnica de esta publicacion es la matriz de importancia utilizada durante la cuantizacion. Se calculo con parrafos de Wikipedia en japones, ingles, aleman, frances, espanol, italiano y coreano, junto con traducciones a chino simplificado producidas por el modelo original; el texto no se incluye en el repositorio. Ademas, los embeddings de token se almacenaron en Q4_K para no superar 1 GB; dado que en este modelo los embeddings tambien actuan como capa de salida, la model card advierte que los ficheros con embeddings de mayor precision se acercan mas al comportamiento del original.

## Capacidades

- Traduccion automatica multilingue (pipeline `translation`), incluyendo traduccion a chino simplificado optimizada via imatrix.
- Generacion de texto conversacional (tag `conversational` y endpoint compatible).
- Ejecucion local con llama.cpp sobre CPU y GPU.
- Capacidad de instrucciones conversacionales en formatos de prompt del modelo oficial (la model card remite al modelo base para formatos y parametros de muestreo).
- No disponible: modo razonamiento explicito, vision, audio, tool calling o agentes, segun la informacion proporcionada.

## Casos de uso

- Traduccion local en escritorio sin GPU dedicada: con 970 MB y cuantizacion IQ4_XS puede ejecutarse en llama.cpp sobre CPU, lo que permite traducir documentos personales sin enviar datos a servicios externos.
- Traduccion de parrafos de Wikipedia y contenido enciclopedico: la imatrix se construyo especificamente con parrafos de Wikipedia en siete idiomas, por lo que este dominio es el que mejor representa la calibracion de la cuantizacion.
- Traduccion a chino simplificado: es el idioma de destino usado en la matriz de importancia, lo que hace de esta conversion una opcion especialmente calibrada para ese sentido de traduccion.
- Despliegue en arquitecturas con endpoints compatibles (tag `endpoints_compatible`): el fichero GGUF puede servirse desde servidores compatibles con llama.cpp para ofrecer un servicio interno de traduccion de bajo coste.
- Prototipado academico y experimentacion en entornos de investigacion: el reducido tamano facilita pruebas repetidas de configuraciones de muestreo y evaluacion comparativa frente al modelo F16.
- Integracion en aplicaciones de traduccion de chat o mensajes breves: el pipeline conversacional permite traducir turnos cortos mediante las plantillas de prompt del modelo base.
- Validacion de pipelines de cuantizacion con imatrix: la receta `llama-quantize --imatrix ... IQ4_XS` documentada sirve como referencia reproducible para construir cuantizaciones calibradas de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la conversion indica explicitamente que no se proporcionan resultados de benchmark y recomienda usar los ficheros GGUF oficiales si el tamano no es un inconveniente.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero GGUF pesa 970,067,360 bytes (aproximadamente 925 MiB); con la sobrecarga de llama.cpp se estima un uso de memoria en torno a 1-1,5 GB, dependiendo de la longitud de contexto.
- GPU recomendadas: no disponible en la informacion; por tamano cabe en cualquier GPU consumer con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- CPU: viable en CPU moderna con llama.cpp dado el reducido tamano del modelo; no hay datos de latencia publicados.
- Opciones de despliegue: llama.cpp (herramienta de referencia de la conversion), Ollama y otros servidores compatibles con GGUF/endpoints; el tag `endpoints_compatible` sugiere soporte en entornos de API.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STUDIOMIN/Hy-MT3-1.8B-IQ4_XS-GGUF | 1.791.080.448 | no disponible | sin benchmarks publicados | Apache 2.0 | HF (conversion no oficial) |
| tencent/Hy-MT3-1.8B-GGUF (oficial) | 1.8B (mismo base) | no disponible | no disponible en esta informacion | Apache 2.0 | HF (oficial) |
| tencent/Hy-MT3-1.8B (pesos originales) | 1.791.080.448 | no disponible | no disponible en esta informacion | Apache 2.0 | HF (oficial) |

La model card del autor indica que, si el tamano no es un problema, los ficheros GGUF oficiales de tencent/Hy-MT3-1.8B-GGUF se acercan mas al modelo original. No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta hecha, revisada ni respaldada por Tencent; la model card lo advierte explicitamente.
- Perdida de calidad por cuantizacion: no se han publicado benchmarks, por lo que no es posible cuantificar la degradacion respecto al modelo original.
- Embeddings en Q4_K: como los embeddings tambien se usan en la capa de salida, esta opcion reduce la fidelidad frente a cuantizaciones con embeddings de mayor precision.
- Sesgo de dominio: la imatrix se calibro con parrafos de Wikipedia, por lo que la calidad puede diferir en otros dominios (texto juridico, tecnico, coloquial).
- Contexto, idiomas exactos y parametros de muestreo: no disponibles en esta ficha; se remite a la model card oficial de tencent/Hy-MT3-1.8B-GGUF.
- Riesgo de alucinacion: como en todo modelo generativo de traduccion, no se dispone de evaluacion exhaustiva de fidelidad.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los avisos de copyright (Copyright (C) 2026 Tencent).
- Uso conversacional limitado: el modelo esta orientado a traduccion; las tareas de razonamiento o generacion general no estan evaluadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/STUDIOMIN/Hy-MT3-1.8B-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- GGUF oficial: https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: LICENSE.txt en el repositorio del modelo
