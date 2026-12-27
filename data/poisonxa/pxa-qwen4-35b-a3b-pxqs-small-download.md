# poisonxa/PXA-Qwen4-35B-A3B-PXQS-small-download

## Resumen

PXA-Qwen4-35B-A3B-PXQS-small-download es una cuantizacion en formato GGUF, publicada por el repositorio de usuario poisonxa, del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE con etiquetas mtp, es decir, soporte de multi-token prediction) distribuida en el formato propietario PXQS. El paquete incluye cuatro variantes orientadas a tarjetas graficas de 11-12 GB, 16 GB y configuraciones de dos tarjetas de 16 GB (en 4 y 5 bits), todas con el formato "small-download": la tabla de vocabulario se reduce para recortar aproximadamente 10 GB de descarga y de memoria del PC respecto al repositorio principal PXA-Qwen4-35B-A3B-PXQS.

La relevancia practica de esta publicacion es que permite ejecutar un MoE de 35B de parametros totales en hardware de consumo y en tarjetas de datacenter antiguas (GTX 1080 Ti, RTX 3080 Ti 12 GB, Tesla P100, Tesla V100) mediante un mecanismo de descarga parcial apoyado en el motor PXA 6.0 o superior, liberado en github.com/poisonxa16/pxa. Segun la model card, los archivos para una sola tarjeta conservan identica la parte que se carga en GPU respecto al repositorio grande y solo reducen la tabla de palabras; los archivos para dos tarjetas incorporan ademas una mejora de calidad.

El modelo base declarado tiene 56.376.690.560 parametros segun los metadatos del Hub, aunque el nombre del modelo indica 35B; la discrepancia no queda aclarada en la informacion disponible. El repositorio ocupa 78,4 GB en total, frente a los 22,2-34,9 GB de descarga indicados para cada variante concreta. Fue creado el 27 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) segun las etiquetas del modelo; el detalle de capas y atencion no esta disponible |
| Parametros totales | 56.376.690.560 (metadatos del Hub; el nombre del modelo indica 35B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PXQS en 4 bits y 5 bits; variantes por tarjeta: 11-12 GB, 16 GB, dos tarjetas de 16 GB en 4 bits y 5 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (particionado en tres ficheros por variante, con sufijo 00001-of-00003) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B del equipo Qwen, segun la model card, con arquitectura MoE y soporte de multi-token prediction (etiqueta mtp). El repositorio no retrena los pesos: solo cambia el formato de almacenamiento y la cuantizacion, realizada por el equipo de PXA Labs. Cada fichero incorpora una "drafting part" (parte de redaccion) procedente de mtp-Qwen4-35B-A3B-Q8_0.gguf, del repositorio unsloth/Qwen4-35B-A3B-GGUF, con licencia Apache-2.0, que se usa para decodificacion especulativa o asistida junto con el mecanismo de descarga parcial del motor PXA.

La cuantizacion en formato PXQS separa la tabla de palabras del resto de pesos: en esta variante "small-download" la tabla mide unos 11,5 GB de la descarga y reside en memoria del PC (o se lee del SSD si no hay memoria suficiente), mientras que la parte en GPU queda identica byte a byte a la del repositorio grande en los ficheros de una tarjeta. Los ficheros para dos tarjetas incorporan una cuantizacion ligeramente distinta y mejorada: la divergencia KL respecto al original en 8 bits pasa de 0,051 a 0,043 en 4 bits y de 0,037 a 0,030 en 5 bits, a costa de unos 0,5 GB adicionales en las tarjetas. No se dan detalles sobre tokens de entrenamiento, composicion del dataset ni ajuste con RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion (la etiqueta conversational aparece en los metadatos del Hub).
- Razonamiento y codigo: no confirmado explicitamente en la model card; el repositorio hereda las capacidades del modelo base.
- Decodificacion especulativa o asistida mediante la parte de redaccion (drafting part) derivada de los pesos MTP, incluida en cada fichero.
- Ejecucion con descarga parcial de pesos desde SSD cuando la tarjeta o la memoria del PC son limitadas (mecanismo propio del motor PXA).
- Capacidades multilingues: no disponibles.
- Modo "thinking", vision, audio o tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en equipos con una GPU de 11-12 GB (GTX 1080 Ti, RTX 3080 Ti): usar el fichero de tres partes de 22,2 GB de descarga y 10,2 GB en tarjeta con PXA 6.0 o superior, leyendo el resto de pesos desde el SSD o la RAM del PC.
- Despliegue en tarjetas de datacenter de 16 GB (Tesla P100, V100): la variante de 25,1 GB de descarga y 13,2 GB en tarjeta ofrece la mejor calidad de las variantes de una tarjeta, con la tabla de palabras en memoria del PC.
- Servidores con dos Tesla P100 o V100: las variantes de dos tarjetas de 4 y 5 bits permiten ejecutar el modelo con 183 o 172 tokens por segundo respectivamente (media de textos cotidianos con decodificacion asistida, medido en PXA 6.0).
- Pruebas de calidad y evaluacion de cuantizaciones: la metrica de divergencia KL frente al original en 8 bits (0,111-0,112 en el fichero de 16 GB; 0,043-0,030 en los de dos tarjetas) permite cuantificar la perdida respecto al modelo completo antes de desplegar.
- Entornos con almacenamiento o ancho de banda limitado: la variante "small-download" reduce en unos 10 GB la descarga y la memoria del PC frente a PXA-Qwen4-35B-A3B-PXQS, manteniendo intacta la parte de GPU en los ficheros de una tarjeta.
- Experimentacion con modelos MoE grandes en laboratorio sin acceso a GPUs de 40-80 GB: el modelo base tiene 56,4 mil millones de parametros segun metadatos, por lo que estas cuantizaciones habilitan su ejecucion en hardware de gama media y consumo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares). Los unicos datos numericos de rendimiento aportados son:

| Metrica | 4 bits (dos tarjetas de 16 GB) | 5 bits (dos tarjetas de 16 GB) | 16 GB (una tarjeta) |
|---|---|---|---|
| Divergencia KL frente al original en 8 bits (menor es mejor) | 0,043 (vs. 0,051 en el repo grande) | 0,030 (vs. 0,037 en el repo grande) | 0,112 (vs. 0,111 en el repo grande) |
| Descarga | 30,8 GB | 34,9 GB | 25,1 GB |
| Uso en tarjeta | 18,8 GB | 22,9 GB | 13,2 GB |
| Velocidad (dos Tesla P100, con drafting) | ~183 tokens/s | ~172 tokens/s | no disponible |

La divergencia KL se mide sobre 20 textos escritos por personas no utilizados en la creacion de los ficheros. No se han publicado resultados de benchmarks de tareas (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (variante segun tarjeta, drafting incluido): 10,2 GB para 11-12 GB; 13,2 GB para 16 GB; 18,8 GB en 4 bits y 22,9 GB en 5 bits para dos tarjetas de 16 GB.
- GPUs indicadas por el autor: GTX 1080 Ti y RTX 3080 Ti 12 GB (variante de 11-12 GB); Tesla P100 y Tesla V100 (variante de 16 GB y variantes de dos tarjetas); dos Tesla P100 o dos Tesla V100.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB (GTX 1080 Ti, RTX 3080 Ti) y superiores con al menos 16 GB; el resto de pesos se lee del SSD o de la RAM del PC.
- Memoria del PC: la tabla de palabras ocupa 11,5 GB; si el PC tiene menos memoria, PXA la lee del SSD.
- Software: PXA 6.0 o superior (github.com/poisonxa16/pxa). Los ficheros son GGUF particionados en tres partes; hay que colocar las tres en una carpeta y cargar la que termina en 00001-of-00003.gguf.
- vLLM, llama.cpp, Ollama o TGI: no se indica compatibilidad; la model card solo menciona PXA.
- Latencia y throughput: ~183 tokens/s (4 bits) y ~172 tokens/s (5 bits) en dos Tesla P100 con decodificacion asistida; no disponible para el resto de configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| PXA-Qwen4-35B-A3B-PXQS-small-download | 56,4 mil millones (metadatos) | no disponible | KL 0,030-0,112 frente al original en 8 bits; ~172-183 tok/s en 2xP100 | Apache-2.0 | GGUF/PXQS, repo de 78,4 GB, requiere PXA 6.0+ |
| PXA-Qwen4-35B-A3B-PXQS (repo grande) | 56,4 mil millones (metadatos) | no disponible | KL 0,037-0,051 en los ficheros de dos tarjetas y 0,111 en el de 16 GB | Apache-2.0 | GGUF/PXQS, mismo autor; tabla de palabras mayor (~10 GB mas) |
| unsloth/Qwen4-35B-A3B-GGUF | derivado del mismo modelo base | no disponible | no disponible | Apache-2.0 | GGUF estandar; incluye mtp-Qwen4-35B-A3B-Q8_0.gguf usado como drafting part |
| Qwen/Qwen4-35B-A3B | 35B segun denominacion (56,4 mil millones en metadatos del derivado) | no disponible | original en 8 bits, referencia de la divergencia KL | Apache-2.0 | pesos base sin cuantizar de este derivado; disponibilidad y formatos no verificados |

## Limitaciones y advertencias

- Requiere el motor propietario PXA 6.0 o superior; no se declara compatibilidad con llama.cpp, Ollama, vLLM u otros runners GGUF, lo que limita la portabilidad y la integracion en infraestructura existente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y esta publicado en una cuenta de usuario (poisonxa) no verificada como canal oficial; la licensia Apache-2.0 se declara en la model card y en la etiqueta del Hub, pero conviene revisar el fichero NOTICE.
- Los archivos son GGUF particionados en tres partes: un montaje incorrecto (no cargar el 00001-of-00003.gguf o no tener las tres partes en la misma carpeta) impide la ejecucion.
- La cuantizacion en 4 y 5 bits introduce perdida de calidad medible (KL de 0,043 y 0,030 en dos tarjetas; 0,112 en la variante de 16 GB), aunque el autor la califica como imperceptible en la respuesta.
- La variante "small-download" reduce la tabla de palabras; el autor indica que en el fichero de 16 GB la distancia empeora ligeramente (de 0,111 a 0,112).
- Discrepancia no resuelta entre los 35B del nombre y los 56,4 mil millones de parametros de los metadatos del Hub: no se puede confirmar la cifra real de parametros ni los parametros activos.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion, contexto maximo ni resultados de benchmarks de tareas.
- La arquitectura MoE y la etiqueta mtp provienen de las etiquetas del repositorio, no de una descripcion tecnica detallada en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/poisonxa/PXA-Qwen4-35B-A3B-PXQS-small-download
- Repositorio grande del mismo autor: https://huggingface.co/poisonxa/PXA-Qwen4-35B-A3B-PXQS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth (origen de la drafting part): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor PXA: https://github.com/poisonxa16/pxa
