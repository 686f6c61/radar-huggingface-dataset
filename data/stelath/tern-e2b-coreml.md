# Stelath/tern-e2b-coreml

## Resumen

Tern E2B v1.0 es un modelo de generacion de texto especializado en la limpieza de transcripciones de dictado en ingles, desarrollado por Stelath y publicado como exportacion en formato Core ML para Apple Silicon. Parte de `google/gemma-4-E2B-it` mediante fine-tuning y su tarea concreta es convertir la salida en bruto de un reconocedor de voz en un mensaje listo para pegar: elimina muletillas, aplica correcciones habladas del tipo "no, perdon, a las tres" y conserva las preguntas con las palabras del hablante.

El modelo esta pensado para Glide, una aplicacion de dictado de codigo abierto para macOS, donde la limpieza se ejecuta en local una vez descargado el modelo, sin enviar audio ni texto a servidores externos. Con 6,14 GB de pesos y un uso pico de 4,57 GB en el Neural Engine, la version E2B es la exportacion a precision completa del modelo (16 bits) del que deriva la variante Tern E2B Compact cuantizada a 8 bits y con paletas de pesos.

Su relevancia actual radica en que demuestra un caso de uso muy acotado y medible de inferencia on-device en macos 26: el repositorio incluye un adaptador MLX de rango 8, evaluaciones publicas sobre conjuntos de casos concretos y un `Cleaner` empaquetado en Swift para integrarlo en aplicaciones nativas. La licencia Apache 2.0 y el modelo base Gemma 4 E2B lo hacen viable para uso comercial dentro del ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Google Gemma 4 E2B (arquitectura exacta: no disponible) |
| Parametros totales | No disponible (la denominacion E2B indica la familia de 2B del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Montaje Core ML: pesos en 16 bits en esta version E2B; Adobe? no disponible. La variante Compact del mismo modelo usa pesos de 8 bits con paletas; el adaptador MLX usa rango 8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`/`.mlpackage` en el repo, libreria `coreml`), mas adaptador MLX en el directorio `mlx/` |

## Arquitectura y entrenamiento

Tern E2B es un fine-tuning de `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 orientado a ejecucion en dispositivo. El fine-tuning se orienta a una unica tarea: dado un transcript de reconocimiento de voz en ingles, producir una version limpia que conserve el significado del hablante. El modelo no se ha entrenado como asistente general, sino como un reescritor con objetivos muy especificos: eliminar muletillas, aplicar correcciones habladas, resolver reinicios sin marca explicita, formatear numeros, normalizar digitos y respetar estilos (casual, formal o prompt).

No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. El autor indica que parte del conjunto de evaluacion guio el entrenamiento y la eleccion del modelo, por lo que los resultados de la model card pueden ser optimistas sobre texto nuevo. La exportacion Core ML incluye ademas un adaptador MLX de rango 8 para los dos ficheros del directorio `mlx/`, pensado para comparar frente a la precision completa o para ejecutar el modelo en Python.

## Capacidades

- Limpieza de transcripciones de dictado en ingles: eliminacion de muletillas ("um", "uh", "you know"), palabras repetidas y fragmentos cortados ("on the t on the table").
- Correcciones habladas: "the dentist is at two no sorry three" se convierte en "The dentist is at three.".
- Reescritura de reinicios sin marca: "send the keys to Marta to Olivia" pasa a "Send the keys to Olivia.".
- Normalizacion numerica: presupuestos en dolares, digitos de referencia telefonica o de recogida y numeros expresados con palabras.
- Conservacion de preguntas y del estilo del hablante, con estilos configurables mediante el prompt: casual, formal o prompt.
- Ignorar texto cercano que no forma parte del dictado.
- Ejecucion 100% local en el Neural Engine de Apple Silicon, con precio de latencia muy bajo (en la variante Compact, medianas de 118 y 138 ms para seis dictados cortos).
- Integracion nativa en Swift mediante el paquete GlideKit (`product Cleaner`) para aplicaciones macOS 26 o posteriores.
- No hay evidencia publicada de capacidades de razonamiento general, codigo, matematicas, vision ni tool calling; el modelo esta entrenado para una unica tarea.

## Casos de uso

- Aplicaciones de dictado nativas en macOS: integrar el `Cleaner` de GlideKit para que la salida del reconocedor de voz aparezca limpia en el campo de texto sin salir del Mac, manteniendo una sola instancia del cleaner viva entre dictados para aprovechar la compilacion en cache del modelo.
- Procesado de voz a texto en produccion para prototipos: el modelo permite demostrar un flujo completo de reconocimiento de voz mas limpieza local en un Mac de desarrollo antes de llevar la inferencia a servidores propios.
- Correo y mensajeria dictada: transcribir un correo rapido aprovechando el reset de muletillas y la normalizacion de cifras (por ejemplo, "it came to twelve dollars and forty five cents" a "$12.45") para que el mensaje pueda enviarse directamente.
- Cumplimiento y privacidad en empresas: empresas que no pueden enviar transcripciones a servicios en la nube pueden ejecutar el modelo en portatiles Apple Silicon de su plantilla, dado que el procesamiento ocurre integramente en el Neural Engine una vez descargados los pesos.
- Validacion y comparativa de cuantizacion antes de desplegar: el repositorio incluye tres variantes (E2B, E2B Compact y 0.8B) sobre los mismos conjuntos de prueba, lo que permite al equipo de ML medir perdida de precision al bajar a 8 bits con paletas frente al modelo de 16 bits.
- Entrenamiento sobre correcciones del usuario: la variante Tern 0.8B (1,55 GB) esta pensada para Macs de 8 GB de memoria y para entrenar sobre las correcciones personales del usuario, mientras que la E2B sirve como referencia de calidad maxima.
- Investigacion sobre modelos de limpieza de ASR: el adaptador MLX permite reproducir la evaluacion de la model card y analizar cualitativamente aciertos y fallos en cada categoria del test set sin disponer de GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos hechos a mano (en la mayoria casos correctos y sin perder informacion):

| Categoria | Casos | E2B Compact | Tern E2B | Tern 0.8B |
|---|---:|---:|---:|---:|
| Todos los casos estandar | 425 | 379 | 382 | 374 |
| Texto limpio intacto | 112 | 110 | 111 | 110 |
| Muletillas ("um", "uh", "you know") | 40 | 37 | 37 | 38 |
| Palabras repetidas | 25 | 25 | 25 | 23 |
| Palabras cortadas | 25 | 25 | 25 | 25 |
| Correcciones habladas | 27 | 24 | 24 | 25 |
| Reinicios sin marca explicita | 52 | 41 | 42 | 38 |
| Oraciones separadas por una pausa | 10 | 10 | 10 | 9 |
| Nombres mal reconocidos con el nombre correcto dado | 20 | 12 | 12 | 6 |
| Texto cercano ignorado | 25 | 23 | 23 | 25 |
| Estilo casual | 15 | 14 | 14 | 15 |
| Estilo formal | 20 | 17 | 18 | 18 |
| Estilo prompt | 20 | 7 | 7 | 8 |

| Conjunto de estres | Casos | E2B Compact | Tern E2B | Tern 0.8B |
|---|---:|---:|---:|---:|
| Numeros dichos con palabras | 190 | 177 | 179 | 124 |
| Numeros tal como los escribe el reconocedor | 168 | 168 | 168 | 167 |
| Resto de casos | 197 | 179 | 178 | 164 |

Respuestas que continuaban sin detenerse, de 555: E2B Compact 0, Tern E2B 0, Tern 0.8B 7.

Medidas de latencia y memoria en un M1 Pro de 16 GB con muchas aplicaciones abiertas (sin contar la carga):

| Modelo | Descarga | Memoria pico del Neural Engine | Mediana, seis dictados cortos, dos ejecuciones |
|---|---:|---:|---|
| Tern E2B Compact | 3,90 GB | 2,34 GB | 118 y 138 ms |
| Tern E2B | 6,14 GB | 4,57 GB | 3,2 s, sin memoria suficiente, una ejecucion |
| Tern 0.8B | 1,55 GB | 0,54 GB | 144 y 152 ms |

Advertencia del autor: el Tern E2B no cabe en memoria junto a otras aplicaciones en un Mac de 16 GB y macOS lo traslada a disco; en ese escenario recomienda E2B Compact. La columna de Tern E2B en los benchmarks proviene de su adaptador MLX, no de los ficheros Core ML, por lo que pueden diferir en unos pocos casos. Los conjuntos de evaluacion son pequenos y parte de los ejemplos guio el entrenamiento, por lo que cabe esperar puntuaciones menores sobre texto nuevo.

## Requisitos de hardware

- Tern E2B en Core ML: 6,14 GB de descarga y 4,57 GB de memoria pico del Neural Engine; en la prueba del autor no cabe en un Mac de 16 GB compartido con otras aplicaciones y provoca swapping. Requiere al menos 15 GB de espacio libre durante la compilacion inicial.
- La preparacion del modelo (descarga de 6,14 GB y compilacion en el Mac) tarda varios minutos la primera vez; en Swift se realiza con la llamada `prepare`.
- Solo Apple Silicon con Neural Engine: la model card no incluye instrucciones para GPU NVIDIA ni AMD.
- Ejecucion alternativa con MLX sobre Apple Silicon mediante los dos ficheros del directorio `mlx/`, sin dependencias de Core ML.
- Despliegue: Core ML con libreria `coreml`, `mlmodelc`/`mlmodel`, y el producto `Cleaner` del paquete GlideKit; no se publican recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card solo informa de tiempos agregados para los dictados; el Tern E2B no concluyo sus medidas completas por falta de memoria en el M1 Pro probado.
- Alternativa recomendada por el autor para Macs de 16 GB: Tern E2B Compact (3,90 GB de descarga, 2,34 GB pico, 118-138 ms para seis dictados cortos) o Tern 0.8B (1,55 GB, 0,54 GB pico, 144-152 ms) en equipos de 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Tarea | Aciertos en 425 casos | Papel |
|---|---|---:|---|---|---:|---|
| Tern E2B | 2B (familia E2B) | Core ML 16 bits + MLX | Apache 2.0 | Limpieza de dictado en ingles | 382 | Referencia de precision completa |
| Tern E2B Compact | 2B (familia E2B) | Core ML 8 bits con paletas | Apache 2.0 | Limpieza de dictado en ingles | 379 | Variante por defecto en Glide |
| Tern 0.8B | 0,8B (Qwen3.5-0.8B) | Core ML 8 bits con head de salida 16 bits | Apache 2.0 | Limpieza de dictado en ingles | 374 | Macs de 8 GB y entrenamiento personal |
| google/gemma-4-E2B-it | No disponible | No disponible | No disponible en esta ficha | Assistant general | No disponible | Modelo base del fine-tuning |

No se han encontrado en la informacion disponible otros modelos de limpieza de dictado comparables fuera de la propia familia Tern. Las metricas de la tabla corresponden a los conjuntos de la model card y a las cifras para cada configuracion de Core ML o MLX reportadas por el autor.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para ingles; no cubre castellano ni otros idiomas.
- Los conjuntos de evaluacion son pequenos (entre 10 y 52 casos por categoria) y parte de los ejemplos guio el entrenamiento, por lo que el rendimiento en texto nuevo puede ser inferior al publicado.
- Las categorias mas debiles son nombres mal reconocidos con el nombre correcto dado (12 de 20), reinicios sin marca explicita (42 de 52) y estilo prompt (7 de 20).
- La columna de benchmarks de Tern E2B corresponde al adaptador MLX y no a los ficheros Core ML, que pueden diferir en algunos casos.
- En un Mac de 16 GB con otras aplicaciones abiertas, el Tern E2B completo no cabe en memoria y provoca swap; el autor recomienda E2B Compact en ese escenario.
- La compilacion inicial en Core ML requiere varios minutos y al menos 15 GB libres; hay que mantener una unica instancia del cleaner viva para evitar repetir el proceso.
- Riesgo de alucinacion en contexto de limpieza: el modelo puede reescribir contenido del hablante, aunque los datos publicados no miden explicitamente este fallo; dado el formato de salida, hay que validar casos sensibles (cifras, referencias, nombres).
- Requiere macOS 26 o posterior para el paquete GlideKit, lo que excluye versiones anteriores del sistema.
- La licencia Apache 2.0 permite uso comercial, pero la distribucion debe cumplir con los terminos del modelo base `google/gemma-4-E2B-it`, cuya licencia no se detalla en la informacion disponible.
- El repositorio no documenta la longitud de contexto soportada, la composicion del dataset de entrenamiento ni las estrategias de entrenamiento (RLHF/DPO), lo que dificulta una auditoria tecnica completa antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stelath/tern-e2b-coreml
- Variante cuantizada: https://huggingface.co/Stelath/tern-e2b-compact-coreml
- Variante ligera: https://huggingface.co/Stelath/tern-0.8b-coreml
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de Glide: https://github.com/GhentiLabs/glide/tree/v2.7.0
- Paquete GlideKit: https://github.com/GhentiLabs/glide/tree/v2.7.0/Packages/GlideKit
- Conjunto de evaluacion estandar: https://github.com/GhentiLabs/glide/blob/df83f24e16c43b8ce67e396ba4631462f81180be/training/cleanup/testset.jsonl
- Conjunto de estres: https://github.com/GhentiLabs/glide/blob/df83f24e16c43b8ce67e396ba4631462f81180be/training/cleanup/breakset.jsonl
- Referencia arXiv citada en las etiquetas: arxiv:2605.12242 (no se proporciona URL directa en la informacion disponible)
