# Stelath/tern-0.8b-coreml

## Resumen

Tern 0.8B v1.0 es un modelo de generacion de texto ajustado y convertido a Core ML por Stelath, disenado para limpiar transcripciones de dictado en ingles: elimina muletillas, aplica correcciones habladas y mantiene las preguntas en las palabras del hablante. Es el modelo mas pequeno de la familia Tern v1.0, orientado a ejecucion local en Apple Silicon y Neural Engine, y se utiliza en Glide 2.7.0, una aplicacion de dictado de codigo abierto para macOS.

Parte de Qwen/Qwen3.5-0.8B mediante fine-tuning y se distribuye en formato Core ML con un repo de 1,55-1,6 GB. Su relevancia ahora viene de que permite limpieza de dictado completamente en el dispositivo, sin red, con consumo bajo de memoria Neural Engine y la posibilidad de seguir entrenandolo con las correcciones del usuario en Macs de 8 GB.

Los datos disponibles no detallan la arquitectura interna, la composicion del dataset ni los hiperparametros de entrenamiento; la model card se centra en los resultados funcionales de la tarea de limpieza y en la comparativa dentro de la familia Tern.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.5-0.8B; fine-tune convertido a Core ML) |
| Parametros totales | 0.8B nominales (parametro de nombre; detalle exacto no disponible) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos 8-bit con cabeza de salida 16-bit (peso "8-bit, with a 16-bit output head") |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (libreria coreml); tamano de repo 1.6 GB |

Otros datos: pipeline text-generation; descargas 71; likes 0; creado 2026-12-22; actualizado 2026-12-23; modelo base Qwen/Qwen3.5-0.8B; relacion base_model_relation: finetune; region: us; pico de memoria en Neural Engine indicado: 0,54 GB; tamano de descarga 1,55 GB.

## Arquitectura y entrenamiento

No se proporciona informacion tecnica sobre la arquitectura (tipo de transformer, atencion, atencion lineal, decodificacion especulativa, etc.). El unico dato estructural es que deriva de Qwen/Qwen3.5-0.8B mediante fine-tuning y se distribuye como modelo Core ML para inferencia en Apple Silicon y Apple Neural Engine. Las etiquetas incluyen "apple-silicon", "apple-neural-engine", "macos" y "coreml".

Tampoco se detalla el dataset de entrenamiento (numero de tokens, composicion, uso de RLHF/DPO o SFT). La model card explica que la tarea objetivo es la limpieza de dictado y que Tern 0.8B es el unico de la familia que Glide puede entrenar adicionalmente con las correcciones del usuario. Se menciona que algunos ejemplos de los conjuntos de prueba guiaron el entrenamiento y la eleccion del modelo. La model card incluye etiquetas think en la metainformacion de tags ("text-generation, conversational") no del tipo razonamiento explicito; no se describe un modo de razonamiento.

## Capacidades

- Limpieza de transcripciones de dictado en ingles: eliminacion de muletillas ("um", "uh", "you know"), palabras repetidas, palabras cortadas y reinicios.
- Aplicacion de correcciones habladas del tipo "at two no sorry three" y restarts sin indicador explicito ("to Marta to Olivia").
- Conservacion de texto limpio sin cambios y respeto al texto cercano que no debe tocarse.
- Ajuste de estilo: casual, formal y estilo prompt.
- Conversion de formas habladas de numeros en casos sencillos, con peor rendimiento que los modelos mayores de la familia cuando los numeros se dicen como palabras.
- Generacion de texto / conversacional segun metadatos de pipeline, orientada a la tarea de cleanup.
- Soporte multilingue limitado a ingles declara.
- No se documentan tool calling, function calling, agentes, vision, audio ni thinking mode explicito.

## Casos de uso

- Limpieza de dictado en Glide: el modelo se integra en Glide 2.7.0 en Settings > Cleanup model. Se usa para transformar la salida del reconocedor de voz en un mensaje listo para pegar, de forma local tras la descarga.
- Apps de dictado en macOS para entornos con poca memoria: con un pico de 0,54 GB en Neural Engine y 1,55 GB de descarga, encaja en Macs de 8 GB y se puede mantener cargado entre dictados.
- Personalizacion local con correcciones del usuario: es el unico de la familia Tern que Glide puede reentrenar con las correcciones del usuario; util para adaptar el estilo y nombres propios de un equipo sin salir del dispositivo.
- Integracion en apps Swift mediante GlideKit: la API Cleaner(.small) con prepare y clean permite incorporar la limpieza a flujos de dictado propios en macOS 26 o posterior, manteniendo una instancia de cleaner entre dictaciones.
- Correccion ligera de notas transcritas en reuniones o mensajes de voz: util para eliminar muletillas y aplicar reinicios en ingles, siempre que no se dependa criticamente de numeros dichos como palabras.
- Prototipado de pipelines de voz a texto en Apple Silicon: adecuado para experimentar con inferencia Core ML ligera y evaluar latencia en Neural Engine (mediana de 144 y 152 ms en seis dictados cortos, dos ejecuciones, segun la model card).

## Benchmarks y rendimiento

La model card publica evaluaciones en un conjunto estandar de 425 casos y un conjunto de estres, comparando los tres modelos de la familia. Se presentan a continuacion tal como se publican. No se han publicado resultados de benchmarks en la informacion disponible del tipo MMLU, HumanEval o GSM8K.

Conjunto estandar (casos manejados correctamente):

| Categoria | Casos | Tern E2B Compact | Tern E2B | Tern 0.8B |
|---|---:|---:|---:|---:|
| Todos los casos estandar | 425 | 379 | 382 | 374 |
| Texto limpio intacto | 112 | 110 | 111 | 110 |
| Muletillas | 40 | 37 | 37 | 38 |
| Palabras repetidas | 25 | 25 | 25 | 23 |
| Palabras cortadas | 25 | 25 | 25 | 25 |
| Correcciones habladas | 27 | 24 | 24 | 25 |
| Reinicios sin indicador | 52 | 41 | 42 | 38 |
| Frases divididas por pausa | 10 | 10 | 10 | 9 |
| Nombres mal oidos con nombre correcto | 20 | 12 | 12 | 6 |
| Texto cercano ignorado | 25 | 23 | 23 | 25 |
| Estilo casual | 15 | 14 | 14 | 15 |
| Estilo formal | 20 | 17 | 18 | 18 |
| Estilo prompt | 20 | 7 | 7 | 8 |

Conjunto de estres (respuesta correcta o dejada tal cual):

| Categoria | Casos | Tern E2B Compact | Tern E2B | Tern 0.8B |
|---|---:|---:|---:|---:|
| Numeros dichos como palabras | 190 | 177 | 179 | 124 |
| Numeros tal como los escribe el reconocedor | 168 | 168 | 168 | 167 |
| Todo lo demas | 197 | 179 | 178 | 164 |

Respuestas que continuaron sin detenerse, sobre 555: Tern E2B Compact 0, Tern E2B 0, Tern 0.8B 7.

Rendimiento medido en un M1 Pro de 16 GB con muchas otras apps abiertas: mediana de tiempo en seis dictados cortos de 144 y 152 ms para Tern 0.8B (dos ejecuciones), 118 y 138 ms para E2B Compact, y 3,2 s para E2B (una ejecucion, por falta de memoria). El pico de memoria en Neural Engine es de 0,54 GB para 0.8B, 2,34 GB para E2B Compact y 4,57 GB para E2B.

## Requisitos de hardware

- Inferencia en Apple Silicon: modelo Core ML orientado a Apple Neural Engine; pico de memoria Neural Engine de 0,54 GB.
- Descarga y compilacion: 1,55 GB en la primera llamada a prepare, mas el tiempo de compilacion en el Mac (la model card lo describe como unos minutos).
- Mac recomendados: Macs con 8 GB de memoria para Tern 0.8B; en Macs de 16 GB la model card recomienda E2B Compact para el modelo por defecto de Glide.
- Hardware medido: un M1 Pro de 16 GB, con muchas otras apps abiertas.
- No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090), vLLM, llama.cpp, Ollama o TGI. El despliegue documentado es Core ML y GlideKit en macOS 26 o posterior.
- Latencia: mediana de 144 y 152 ms en seis dictados cortos, dos ejecuciones. Throughput no disponible.
- Integracion en Swift con el paquete GlideKit (producto Cleaner), manteniendo una instancia de cleaner entre dictados.

## Comparativa con modelos similares

| Modelo | Parametros / base | Contexto | Rendimiento en tarea de cleanup (casos estandar de 425) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tern 0.8B (este modelo) | 0.8B, fine-tune de Qwen/Qwen3.5-0.8B | No disponible | 374/425 | Apache-2.0 | Hugging Face, Core ML; Glide 2.7.0 |
| Tern E2B Compact | Gemma 4 E2B, pesos 8-bit | No disponible | 379/425 | No indicada en esta ficha (la licencia de este modelo es Apache-2.0) | Hugging Face, Core ML; Glide 2.7.0 |
| Tern E2B | Gemma 4 E2B, pesos 16-bit | No disponible | 382/425 (via adaptador MLX) | No indicada en esta ficha | Hugging Face, Core ML/MLX; Glide 2.7.0 |
| Qwen/Qwen3.5-0.8B (modelo base) | 0.8B | No disponible | No disponible (no es un modelo de cleanup) | No disponible en esta ficha | Hugging Face |

En la tarea objetivo, los modelos mayores de la familia obtienen mejores resultados en numeros dichos como palabras (177 y 179 de 190 frente a 124) y menos respuestas desbordadas (0 frente a 7). Tern 0.8B destaca en huella de memoria (0,54 GB frente a 2,34 y 4,57 GB), tamano de descarga (1,55 GB frente a 3,90 y 6,14 GB) y en ser reentrenable con correcciones del usuario.

## Limitaciones y advertencias

- Solo ingles: language: en. No hay soporte multilingue.
- Numeros dichos como palabras: rendimiento marcadamente inferior (124/190 en el conjunto de estres frente a 177-179 de los modelos mayores); ejemplo publicado: "it came to twelve dollars and forty five cents" se transforma en "it came to $12 and $45".
- Repeticiones y truncado: siete de 555 respuestas continuaron sin detenerse; se documenta un caso en el que el modelo repite hasta ser cortado.
- Nombres propios mal oidos: 6/20 cuando se proporciona el nombre correcto, muy por debajo de los modelos mayores (12/20).
- Estilo prompt: solo 8/20, el punto mas debil en el conjunto estandar.
- Sobreajuste a los conjuntos de evaluacion: algunos ejemplos de los conjuntos guiaron el entrenamiento y la eleccion del modelo; se esperan resultados inferiores en texto nuevo.
- Grupos pequenos: la model card advierte que unas pocas unidades de diferencia son ruido estadistico.
- Requiere macOS 26 o posterior y Apple Silicon con Neural Engine; la primera llamada descarga 1,55 GB y compila el modelo.
- Riesgo de alucinacion o de alterar el significado: la model card insiste en que un caso estandar solo cuenta si el problema se corrige sin perder, anadir ni cambiar el significado; en uso real conviene revisar salidas, especialmente con correcciones ambiguas.
- No se detallan sesgos conocidos ni restricciones adicionales de licencia; Apache-2.0 permite uso comercial, pero no se proporciona informacion sobre responsabilidad o condiciones adicionales del author.
- No se documenta soporte fuera de Apple Silicon ni formatos alternativos como GGUF o safetensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Stelath/tern-0.8b-coreml
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo hermano Tern E2B Compact: https://huggingface.co/Stelath/tern-e2b-compact-coreml
- Modelo hermano Tern E2B: https://huggingface.co/Stelath/tern-e2b-coreml
- Glide (repositorio de la app de dictado): https://github.com/GhentiLabs/glide/tree/v2.7.0
- Paquete GlideKit: https://github.com/GhentiLabs/glide/tree/v2.7.0/Packages/GlideKit
- Conjunto de pruebas estandar: https://github.com/GhentiLabs/glide/blob/df83f24e16c43b8ce67e396ba4631462f81180be/training/cleanup/testset.jsonl
- Conjunto de pruebas de estres: https://github.com/GhentiLabs/glide/blob/df83f24e16c43b8ce67e396ba4631462f81180be/training/cleanup/breakset.jsonl
- Paper referenciado en tag arxiv:2605.12242 (no se detalla su contenido en la informacion disponible)
- Banner: https://huggingface.co/Stelath/tern-0.8b-coreml/resolve/main/assets/banner.png
