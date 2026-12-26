# Stelath/tern-e2b-compact-coreml

## Resumen

Tern E2B Compact v1.0 es un modelo de generacion de texto de 3,90 GB en formato Core ML, desarrollado por Stelath y pensado para la limpieza de transcripciones de dictado en ingles directamente en Macs con Apple Silicon. Convierte la salida en bruto de un reconocedor de voz en un mensaje listo para pegar: elimina muletillas, aplica correcciones habladas y conserva las preguntas con las palabras del hablante.

Es la variante cuantizada a 8 bits de Tern E2B, con los mismos pesos entrenados que el modelo completo pero almacenados en paletas de 8 bits para reducir huella de memoria y tiempo de ejecucion. Se integra en Glide, una aplicacion de dictado de codigo abierto para macOS, y una vez descargado ejecuta la limpieza de forma local en el Neural Engine.

Su relevancia actual radica en que demuestra inferencia de un modelo de aproximadamente 0,8B a 2B parametros (derivado de Gemma 4 E2B) en hardware de consumo Apple, con una latencia mediana de entre 118 y 138 ms para seis dictados cortos en un M1 Pro de 16 GB, sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B (detalles internos no disponibles) |
| Parametros totales | No disponible (modelo base Gemma 4 E2B; cifra exacta no publicada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (paletas de 8 bits, pesos cuantizados respecto al modelo base de 16 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete .mlpackage); repo de 3,9 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 8 bits de Tern E2B, que a su vez parte de Gemma 4 E2B. Los pesos se almacenan en paletas de 8 bits, lo que reduce la descarga de 6,14 GB (version a 16 bits) a 3,90 GB y el pico de memoria del Neural Engine de 4,57 GB a 2,34 GB. Se distribuye como paquete Core ML compilado para macOS 26 o posterior, con inferencia orientada al Apple Neural Engine.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el entrenamiento se oriento a tareas concretas de limpieza de dictado (eliminar muletillas, resolver correcciones habladas, conservar estilo casual o formal) y que todos los modelos de la familia se entrenaron con el mismo prompt de sistema. Los datos de evaluacion emplean conjuntos sinteticos de dictados, con 425 casos estandar y un conjunto de estres adicional de 555 casos.

## Capacidades

- Generacion de texto en ingles para limpieza de transcripciones de voz.
- Eliminacion de muletillas («um», «uh», «you know»): 37 de 40 casos correctos en el conjunto de evaluacion.
- Colapso de palabras repetidas y palabras cortadas a mitad («on the t on the table»): 25 de 25 en ambos casos.
- Resolucion de correcciones habladas («at two no sorry three»): 24 de 27.
- Resolucion de reinicios sin marca explicita («to Marta to Olivia»): 41 de 52.
- Normalizacion de numeros y cantidades habladas («twelve dollars and forty five cents» a «$12.45»): 177 de 190 en el conjunto de estres.
- Segmentacion de frases partidas por pausas: 10 de 10.
- Correccion de nombres mal reconocidos cuando se proporciona el nombre correcto: 12 de 20.
- Adaptacion de estilo (casual 14/15, formal 17/20).
- Ejecucion local en disputa con el Neural Engine; no requiere conexion tras la descarga.
- No se documentan capacidades de codigo, matematicas simbolicas, vision, audio ni tool calling.

## Casos de uso

- Limpieza de dictado en aplicaciones macOS: integrado en Glide 2.7.0 o posterior como modelo de limpieza por defecto; transforma la salida del reconocedor de voz en texto listo para pegar.
- Integracion en aplicaciones Swift propias: la libreria GlideKit expone el tipo `Cleaner` con `prepare()` y `clean()`, permitiendo encadenar la limpieza tras cualquier ASR en una app nativa.
- Herramientas de productividad para profesionales que dictan correos: elimina muletillas y corrige correcciones habladas en mensajes cortos, con latencias inferiores a 150 ms por lote de seis dictados.
- Normalizacion de datos de entrada para pipelines de transcripcion: los numeros y cantidades quedan en formato estructurado, lo que simplifica posteriores extraccion de campos.
- Prototipado offline en entornos sin acceso a la nube: el procesamiento es local una vez descargado el modelo, adecuado para entornos con requisitos de privacidad.
- Evaluacion comparativa de modelos cuantizados en Apple Silicon: sirve como referencia de rendimiento frente a Tern E2B a 16 bits y Tern 0.8B para elegir el equilibrio entre memoria y calidad.

## Benchmarks y rendimiento

Los datos publicados se refieren a conjuntos sinteticos propios de limpieza de dictado, no a benchmarks generales (MMLU, HumanEval, GSM8K, etc.), por lo que no hay comparacion directa con modelos de proposito general.

| Metrica | Casos | Tern E2B Compact | Tern E2B | Tern 0.8B |
|---|---:|---:|---:|---:|
| Todos los casos estandar | 425 | 379 | 382 | 374 |
| Texto limpio sin cambios | 112 | 110 | 111 | 110 |
| Muletillas | 40 | 37 | 37 | 38 |
| Palabras repetidas | 25 | 25 | 25 | 23 |
| Palabras cortadas | 25 | 25 | 25 | 25 |
| Correcciones habladas | 27 | 24 | 24 | 25 |
| Reinicios sin pista | 52 | 41 | 42 | 38 |
| Frases partidas por pausa | 10 | 10 | 10 | 9 |
| Nombres mal oidos con correccion | 20 | 12 | 12 | 6 |
| Texto cercano ignorado | 25 | 23 | 23 | 25 |
| Estilo casual | 15 | 14 | 14 | 15 |
| Estilo formal | 20 | 17 | 18 | 18 |
| Estilo prompt | 20 | 7 | 7 | 8 |

Conjunto de estres:

| Metrica | Casos | Tern E2B Compact | Tern E2B | Tern 0.8B |
|---|---:|---:|---:|---:|
| Numeros escritos como palabras | 190 | 177 | 179 | 124 |
| Numeros tal como los escribe el reconocedor | 168 | 168 | 168 | 167 |
| Resto | 197 | 179 | 178 | 164 |

Respuestas que no terminaron, sobre 555 casos: 0 en Compact, 0 en E2B, 7 en 0.8B. La comparacion con Tern E2B se realiza con su adaptador MLX, por lo que los ficheros Core ML pueden variar en algunos casos.

Rendimiento en hardware: en un M1 Pro de 16 GB con otras aplicaciones abiertas, la mediana de seis dictados cortos es de 118 y 138 ms en dos ejecuciones, frente a 144 y 152 ms en Tern 0.8B; Tern E2B a 16 bits no cabe en memoria en ese escenario y recurre a paginacion, con 3,2 s.

## Requisitos de hardware

- Inferencia en Apple Silicon con Neural Engine; pico de memoria del Neural Engine de 2,34 GB.
- Descarga de 3,90 GB y necesidad de unos 10 GB de espacio libre para la compilacion inicial.
- Recomendado para Macs con 16 GB de memoria; se midio en un M1 Pro de 16 GB. Para Macs de 8 GB la familia ofrece Tern 0.8B (1,55 GB de descarga, 0,54 GB sobre Neural Engine).
- Latencia mediana de 118 a 138 ms en seis dictados cortos en M1 Pro.
- Despliegue via Core ML y el paquete GlideKit (macOS 26 o posterior) o la aplicacion Glide 2.7.0. No se indican backends alternativos como vLLM, llama.cpp, Ollama o TGI.
- No se dispone de requisitos para GPUs dedicadas (A100, H100, RTX) al ser un modelo especifico de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Descarga | Pico Neural Engine | Pesos | Fine-tuned de | Casos estandar correctos (425) |
|---|---:|---:|---|---|---:|
| Tern E2B Compact | 3,90 GB | 2,34 GB | 8 bits | Gemma 4 E2B | 379 |
| Tern E2B | 6,14 GB | 4,57 GB | 16 bits | Gemma 4 E2B | 382 |
| Tern 0.8B | 1,55 GB | 0,54 GB | 8 bits con cabeza de salida a 16 bits | Qwen3.5-0.8B | 374 |

La familia comparte licencia Apache-2.0 y especificacion de tarea, aunque la licencia del modelo base Gemma 4 E2B puede imponer condiciones adicionales; no se detallan en la informacion disponible. No se han indicado modelos comparables fuera de la propia familia Tern.

## Limitaciones y advertencias

- Soporte exclusivo de ingles; el resto de idiomas no estan cubiertos.
- Rendimiento bajo en el estilo prompt (7 de 20 casos), por debajo del resto de categorias.
- Los conjuntos de evaluacion son sinteticos y algunos ejemplos guiaron el entrenamiento y la seleccion de modelo, por lo que se esperan puntuaciones menores en texto nuevo.
- Grupos pequenos: diferencias de unos pocos casos son ruido estadistico.
- Riesgo de alucinacion inherente a modelos de lenguaje; la limpieza puede alterar el significado si el dictado es ambiguo (por ejemplo, el fallo en «book a table for four for six at the Thai place»).
- Dependencia estricta de Apple Silicon y macOS 26 o posterior; no se documenta conteinerizacion ni ejecucion en GPUs o CPU no Apple.
- Licencia Apache-2.0 declarada, sujeta a las condiciones del modelo base Gemma 4 E2B que no se detallan.
- El uso esta orientado a limpieza de dictado; capacidades generales de generacion no evaluadas ni recomendadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stelath/tern-e2b-compact-coreml
- Modelo base (16 bits): https://huggingface.co/Stelath/tern-e2b-coreml
- Variante 0.8B: https://huggingface.co/Stelath/tern-0.8b-coreml
- Aplicacion Glide: https://github.com/GhentiLabs/glide/tree/v2.7.0
- Paquete GlideKit: https://github.com/GhentiLabs/glide/tree/v2.7.0/Packages/GlideKit
- Conjunto de evaluacion estandar: https://github.com/GhentiLabs/glide/blob/df83f24e16c43b8ce67e396ba4631462f81180be/training/cleanup/testset.jsonl
- Conjunto de estres: https://github.com/GhentiLabs/glide/blob/df83f24e16c43b8ce67e396ba4631462f81180be/training/cleanup/breakset.jsonl
- Paper referenciado por etiqueta (arxiv:2605.12242): https://arxiv.org/abs/2605.12242
