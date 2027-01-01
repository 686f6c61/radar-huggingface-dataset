# SLM-Quant/Supra2.1-Ultra-GGUF

## Resumen

Supra2.1-Ultra-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo base SupraLabs/Supra2.1-Ultra, publicado por SLM-Quant para su uso con llama.cpp. El repositorio no entrena ni modifica el modelo original: ofrece tres variantes cuantizadas (Q4_K_M, Q5_K_M y Q8_0) que permiten ejecutar el modelo en CPU y en equipos con recursos limitados, reduciendo el peso de los pesos a entre 149,2 MB y 234,6 MB.

El modelo base tiene 229.688.064 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelo de lenguaje pequeño (SLM). El repositorio está etiquetado como `conversational` y `endpoints_compatible`, lo que indica que el modelo base está orientado a diálogo y puede servirse a través de infraestructura compatible con endpoints de inferencia. La licencia es Apache 2.0.

Es relevante ahora porque las cuantizaciones GGUF de este tamaño permiten desplegar un modelo conversacional en hardware muy modesto, incluidos portátiles sin GPU dedicada, manteniendo la compatibilidad con el ecosistema llama.cpp y con herramientas derivadas como llama-cpp-python. El repositorio se publicó el 1 de enero de 2027 y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 229.688.064 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

| Archivo | Cuantizacion | Tamano | Generacion (tokens/s) | Prompt (tokens/s) |
|---|---|---|---|---|
| Supra2.1-Ultra-Q4_K_M.gguf | Q4_K_M | 149,2 MB | 34,4 | 103,0 |
| Supra2.1-Ultra-Q5_K_M.gguf | Q5_K_M | 167,5 MB | 27,2 | 87,1 |
| Supra2.1-Ultra-Q8_0.gguf | Q8_0 | 234,6 MB | 28,4 | 91,7 |

Las cifras de velocidad se midieron con `llama-bench` en CPU únicamente (Intel Xeon a 2,20 GHz, 2 hilos) y no miden la calidad de salida.

## Arquitectura y entrenamiento

La model card del repositorio de cuantizaciones no describe la arquitectura del modelo base ni su proceso de entrenamiento. No se indica si se trata de un transformer denso, un MoE, un modelo híbrido o un SSM, ni se proporcionan datos sobre tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) o innovaciones técnicas como decodificación especulativa o atención lineal. Toda esta información correspondería a la model card del modelo original en SupraLabs/Supra2.1-Ultra, que no está incluida en la información proporcionada.

Lo único que se puede afirmar con certeza es que el repositorio contiene cuantizaciones del modelo original y que algunos tensores pueden usar un tipo distinto al que indica el nombre del archivo, según se documenta en el archivo `quant_manifest.json` del repositorio.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints de inferencia, según la etiqueta `endpoints_compatible`.
- Ejecución mediante llama.cpp y llama-cpp-python, con los ejemplos de uso incluidos en la model card.
- No se documentan capacidades adicionales como tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión, audio o modo de razonamiento con etiquetas think.
- No se documentan capacidades multilingües ni el conjunto de idiomas soportados.

## Casos de uso

- Prototipado local de un asistente conversacional: el modelo puede ejecutarse con `llama-completion` o `llama-cpp-python` en un portátil sin GPU dedicada, dado que la cuantización Q4_K_M ocupa 149,2 MB y puede cargarse en memoria convencional.
- Generación de texto en dispositivos con recursos muy limitados: el tamaño reducido de las cuantizaciones permite integrar el modelo en aplicaciones de escritorio, utilidades CLI o entornos embebidos donde no cabe un modelo de miles de millones de parámetros.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece tres formatos con velocidades medidas en CPU, lo que permite medir el compromiso entre tamaño, velocidad y calidad de salida en un mismo hardware antes de elegir una cuantización para producción.
- Integración en pipelines de llama.cpp: al seguir el formato GGUF estándar, el modelo puede servirse con el servidor de llama.cpp y consumirse desde aplicaciones existentes compatibles con esa interfaz.
- Pruebas de regresión de calidad por cuantización: con un manifiesto de cuantización (`quant_manifest.json`) que documenta los tipos de tensor, es posible auditar qué tensores se desviaron del tipo nominal y correlacionarlo con diferencias de calidad percibida.
- Despliegue en entornos de desarrollo sin acceso a GPU: las cifras de llama-bench en CPU (34,4 tokens/s de generación con Q4_K_M en 2 hilos) indican un rendimiento utilizable para tareas interactivas de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único rendimiento cuantificado es el de velocidad de inferencia medido con `llama-bench` en CPU (Intel Xeon a 2,20 GHz, 2 hilos), recogido en la tabla de especificaciones técnicas. El autor advierte explícitamente de que estas cifras no miden la calidad de la salida y de que variarán en otro hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño de archivo, la cuantización Q4_K_M ocupa 149,2 MB, Q5_K_M 167,5 MB y Q8_0 234,6 MB en disco; el consumo en memoria es del mismo orden más las estructuras de contexto.
- GPU recomendadas: no disponible. El repositorio no documenta requisitos de GPU.
- Cabe en GPU de consumo: sí, por tamaño de archivo cualquier GPU de consumo moderna con al menos unos cientos de MB de VRAM libre puede alojar cualquiera de las tres cuantizaciones, aunque no se han publicado mediciones en GPU.
- Opciones de despliegue: llama.cpp (`llama-completion` con `-hf SLM-Quant/Supra2.1-Ultra-GGUF:Q4_K_M`), llama-cpp-python (`Llama.from_pretrained`), y servidores compatibles con GGUF y con endpoints.
- Latencia y throughput estimados: en CPU (Intel Xeon a 2,20 GHz, 2 hilos), 34,4 tokens/s de generación y 103,0 tokens/s de prompt con Q4_K_M; 27,2 y 87,1 con Q5_K_M; 28,4 y 91,7 con Q8_0. No hay datos en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada (ni arquitectura del modelo base, ni benchmarks, ni contexto), por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supra2.1-Ultra (base) | 229.688.064 | no disponible | Apache 2.0 | SupraLabs/Supra2.1-Ultra en Hugging Face |
| Supra2.1-Ultra-GGUF (este) | 229.688.064 | no disponible | Apache 2.0 | SLM-Quant/Supra2.1-Ultra-GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alucinación: no hay datos publicados sobre la tasa de alucinación ni sobre evaluaciones de fidelidad del modelo base; el tamaño reducido (229,7 millones de parámetros) suele asociarse a menor fiabilidad factual, pero no se ha verificado en la información disponible.
- Sesgos: no se documentan sesgos conocidos ni la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos demográficos, culturales o lingüísticos.
- Idioma: no se especifican los idiomas soportados; la licencia y el repositorio no garantizan un rendimiento adecuado en castellano.
- Contexto: no se indica la longitud máxima de contexto soportada, lo que impide planificar despliegues con conversaciones largas.
- Licencia: Apache 2.0, permisiva para uso comercial, siempre que se respeten las condiciones de atribución y aviso de licencia.
- Cuantización: algunos tensores pueden usar un tipo distinto al indicado por el nombre del archivo (documentado en `quant_manifest.json`); las métricas de velocidad publicadas son en CPU con 2 hilos y no miden calidad.
- Repositorio recién publicado: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria y de informes de uso en producción.
- Modelo base no documentado en este repositorio: cualquier decisión de producción debería consultar la model card de SupraLabs/Supra2.1-Ultra para conocer arquitectura, contexto y capacidades reales.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/SLM-Quant/Supra2.1-Ultra-GGUF
- Modelo base en Hugging Face: https://huggingface.co/SupraLabs/Supra2.1-Ultra
- Imagen de tamaño y velocidad: https://huggingface.co/SLM-Quant/Supra2.1-Ultra-GGUF/resolve/main/size_vs_speed.png
