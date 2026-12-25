# poisonxa/PXA-Qwen4-35B-A3B-PXQS

## Resumen

PXA-Qwen4-35B-A3B-PXQS es una cuantizacion en formato PXQS, desarrollada por PXA Labs (usuario poisonxa), del modelo base Qwen/Qwen4-35B-A3B del equipo Qwen. PXQS es un formato de cuantizacion propio de PXA que se distribuye en archivos GGUF divididos en tres partes e incluye, dentro del propio archivo, la parte de drafting (decodificacion especulativa) extraida de un archivo MTP de Unsloth, sin necesidad de descargar archivos adicionales.

El modelo conserva la arquitectura MoE del original (tags moe y mtp) con un total de 56.376.690.560 parametros segun los metadatos del Hub, aunque no se dispone de datos sobre parametros activos, contexto ni idiomas. Su relevancia practica radica en que permite ejecutar el modelo en tarjetas de 11, 12 o 16 GB (GTX 1080 Ti, RTX 3080 Ti 12 GB, Tesla P100, Tesla V100) mediante archivos de 10,00 GB y 12,95 GB, con metricas de fidelidad y velocidad medidas por el propio autor.

La licencia es Apache-2.0 tanto para el modelo base como para la cuantizacion, y el repositorio ocupa 46,0 GB en el Hub. El modelo esta etiquetado como conversational y endpoints_compatible, y requiere PXA 6.0 o superior para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags del repo; sin detalle de arquitectura en la model card) |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventanas de 16.384, 32.768 y 8.192 tokens mencionadas en pruebas del autor, no como contexto maximo oficial) |
| Tipos de cuantizacion | PXQS (dos archivos: 10,00 GB y 12,95 GB); existe ademas el archivo previo qwen4-35b-a3b-pxqn-knap16.gguf de 13,0 GB en formato PXQN |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tres partes por archivo) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen/Qwen4-35B-A3B, un modelo MoE con Multi-Token Prediction (MTP), segun los tags `moe` y `mtp`. No se proporcionan detalles sobre el numero de capas, dimensiones ocultas, funcion de activacion ni numero de expertos activos. La cuantizacion fue realizada por el equipo de PXA Labs en su formato PXQS, que reemplaza el formato PXQN anterior para el mismo modelo.

Los pesos no han sido reentrenados: solo cambia el formato de almacenamiento, segun indica la model card. La parte de drafting incluida dentro de cada archivo proviene de `mtp-Qwen4-35B-A3B-Q8_0.gguf` del repositorio de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`, Apache-2.0) y se emplea para acelerar la generacion mediante decodificacion especulativa. El autor reporta mediciones de fidelidad frente al original de 8 bits: divergencia KL de 0,228 para el archivo de 10,00 GB y 0,110 para el de 12,95 GB, con un 81,4 % y un 86,8 % de coincidencia en el siguiente token respecto al original, y 20 de 20 aciertos en una prueba de numeros ocultos. No se detallan los datos ni el proceso de entrenamiento del modelo base.

## Capacidades

- Conversacion multiturno (etiqueta `conversational`), con pruebas reportadas de 80 chats cortos: 78 correctos, 1 incorrecto y 1 rechazo para el archivo de 10,00 GB; 77 correctos, 0 incorrectos y 3 rechazos para el de 12,95 GB.
- Generacion de codigo, prosa, chat y preguntas (prompts usados en las mediciones de velocidad).
- Escritura con drafting integrado (parte MTP dentro del archivo) que acelera la generacion.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Razonamiento aritmetico basico en la prueba de numeros ocultos (20 de 20 aciertos en ambos archivos).
- Soporte de tool calling, agentes, vision, audio, matemáticas avanzadas o thinking mode: no disponible (no se mencionan en la informacion proporcionada).

## Casos de uso

- Investigacion de cuantizacion en tarjetas de gama media: el archivo de 10,00 GB esta disenado para tarjetas de 11 o 12 GB como la GTX 1080 Ti o la RTX 3080 Ti 12 GB, permitiendo ejecutar un modelo MoE de 56.376.690.560 parametros en hardware que no soportaria el original. La fidelidad medida (divergencia KL de 0,228 y 81,4 % de coincidencia en el siguiente token) permite comparar el impacto de la cuantizacion.
- Despliegue en servidores con Tesla P100 o V100: el archivo de 12,95 GB esta optimizado para tarjetas de 16 GB con 105 tokens/s en P100 (escritura) y 175 tokens/s en V100, lo que lo hace adecuado para entornos de servidor con estas aceleradoras.
- Generacion de codigo asistida en local: el modelo base es Qwen4-35B-A3B y la model card reporta pruebas con prompts de codigo; con 82 tokens/s en 1080 Ti o 175 en V100, es viable para asistentes de autocompletado o generacion de fragmentos de codigo en estaciones de trabajo.
- Chats conversacionales con contexto largo: el autor reporta que PXA 6.0 ejecuto el archivo de 10,00 GB en una RTX 3080 Ti con una ventana de 32.768 tokens (sin drafting) y que, en Windows con tarjeta de 11 GB, arranca con una ventana de 16.384 tokens, lo que permite conversaciones largas en hardware modesto.
- Prototipado con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere integracion en servidores compatibles con la API de PXA, util para pipelines de NLG en investigacion sin depender de GPUs de gran VRAM.
- Evaluacion comparativa de formatos de cuantizacion: el repositorio incluye el archivo PXQN anterior (`qwen4-35b-a3b-pxqn-knap16.gguf`, 13,0 GB) y las metricas de ambos formatos, lo que permite analizar la relacion calidad/tamano entre PXQS y PXQN.
- Inferencia en SSD sin memoria suficiente: con un PC limitado a 16 GB de RAM, el autor reporta que una P100 estuvo lista en 19 segundos leyendo la tabla de palabras desde una NVMe, lo que permite usar el modelo en equipos con poca RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica metricas internas de fidelidad y velocidad:

| Metrica | 10,00 GB (11-12 GB) | 12,95 GB (16 GB) | PXQN knap16 (13,0 GB) |
|---|---|---|---|
| Distancia KL al original 8-bit (menor es mejor) | 0,228 | 0,110 | 0,264 |
| Siguiente token igual al original | 81,4 % | 86,8 % | 80,4 % |
| 80 chats cortos (bien / mal / rechazo) | 78 / 1 / 1 | 77 / 0 / 3 | 79 / 1 / 0 |
| 20 numeros ocultos | 20 / 20 | 20 / 20 | 20 / 20 |

Rendimiento con PXA 6.0, drafting activado, medido en Linux (tokens/s):

| Tarjeta | Archivo | Escritura | Lectura 512 / 2.048 / 8.192 tokens |
|---|---|---|---|
| GTX 1080 Ti 11 GB | 10,00 GB | 82 | 1.064 / 1.093 / 938 |
| Tesla P100 16 GB | 12,95 GB | 105 | 1.234 / 1.581 / 1.502 |
| Tesla V100 16 GB | 12,95 GB | 175 | 4.248 / 6.820 / 6.305 |

En Windows, una tarjeta de 11 GB retiene parte del archivo de 10,00 GB en memoria del PC y arranca sin drafting con ventana de 16.384 tokens, escribiendo aproximadamente 50 tokens/s.

## Requisitos de hardware

- VRAM: 10,2 GB para el archivo de 10,00 GB (incluye drafting) y 13,2 GB para el de 12,95 GB, segun la tabla del autor.
- GPU recomendadas: GTX 1080 Ti (11 GB), RTX 3080 Ti (12 GB) para el archivo de 10,00 GB; Tesla P100 y Tesla V100 (16 GB) para el de 12,95 GB.
- Memoria del sistema: alrededor de 21 GB de RAM libre para la tabla de palabras; con menos RAM se lee desde SSD NVMe (19 segundos de arranque en un PC de 16 GB con P100).
- Opciones de despliegue: exclusivamente PXA 6.0 o superior; no se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Throughput y latencia: segun las tablas de "Benchmarks y rendimiento".
- Otros requisitos: mantener el archivo `.expert-counts.csv` en la misma carpeta del archivo GGUF para ayudar a PXA a colocar los expertos cuando la tarjeta tiene menos memoria de la que requiere el archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Fidelidad / rendimiento | Licencia |
|---|---|---|---|---|
| PXA-Qwen4-35B-A3B-PXQS 10,00 GB | 56.376.690.560 totales (activos: no disponible) | PXQS (GGUF) | KL 0,228; 81,4 % siguiente token; 82 tok/s en 1080 Ti | Apache-2.0 |
| PXA-Qwen4-35B-A3B-PXQS 12,95 GB | 56.376.690.560 totales (activos: no disponible) | PXQS (GGUF) | KL 0,110; 86,8 % siguiente token; 175 tok/s en V100 | Apache-2.0 |
| qwen4-35b-a3b-pxqn-knap16 | 56.376.690.560 totales (activos: no disponible) | PXQN (GGUF) | KL 0,264; 80,4 % siguiente token | Apache-2.0 |
| Qwen/Qwen4-35B-A3B (original) | 56.376.690.560 totales (activos: no disponible) | no disponible | referencia 8-bit | Apache-2.0 |

No se dispone de comparativa con otros formatos de cuantizacion (Q4, Q5, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere exclusivamente PXA 6.0 o superior; con versiones anteriores el programa se detiene con el error `this file uses a quant type this pxa build does not support`.
- No es compatible con llama.cpp, Ollama u otros motores GGUF conocidos, segun la model card.
- En archivos de bajo bit de este modelo puede aparecer una palabra china en respuestas en otros idiomas; PXA 6.0 incluye una regla activada por defecto que lo evita, pero la regla no funciona aun cuando dos Tesla P100 ejecutan el archivo en paralelo.
- El archivo de 12,95 GB rechazo 3 de los 80 chats cortos frente a 0 rechazos del archivo PXQN knap16.
- En Windows, con 11 GB de tarjeta, se pierde aproximadamente un 10 % de VRAM disponible, el archivo de 10,00 GB no cabe completo y arranca sin drafting; el rendimiento baja a unos 50 tokens/s.
- Riesgo de alucinacion y sesgos: no hay datos publicados en la informacion disponible.
- Idiomas soportados: no disponibles; la unica referencia es la regla contra la mezcla con chino en PXA 6.0, que se desactiva al pedir chino, japones o coreano.
- Sin resultados de benchmarks estandar, por lo que el rendimiento frente al modelo base original solo puede evaluarse mediante las metricas internas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/poisonxa/PXA-Qwen4-35B-A3B-PXQS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Unsloth con el archivo MTP: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- PXA (motor requerido, 6.0 o superior): https://github.com/poisonxa16/pxa
