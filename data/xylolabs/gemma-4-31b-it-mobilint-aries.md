# Xylolabs/gemma-4-31B-it-Mobilint-ARIES

## Resumen

`Xylolabs/gemma-4-31B-it-Mobilint-ARIES` es una build cuantizada y empaquetada del modelo `google/gemma-4-31B-it` (revision `842da3794e`) para la NPU Mobilint ARIES (MLA100). El empaquetado corre a cargo de Xylolabs Inc. (Jiyong Youn) como proyecto comunitario independiente, no afiliado ni respaldado por Mobilint. El artefacto usa el formato propietario `.mxqpack` y la libreria `mobilint`, con pesos de 4 y 6 bits y activaciones de 16 bits.

El modelo conserva unicamente la parte de texto del Gemma 4 de 31B instruct: no procesa imagenes. El repo ocupa 18,3 GB y se ejecuta en la NPU con un consumo medido de 25,0 W en decodificacion, un dato relevante para despliegues en el borde o en entornos con restricciones termicas y de energia. La relevancia practica reside en que permite ejecutar un modelo de 31B en hardware NPU dedicado en lugar de GPU, con degradacion medida frente al original en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `google/gemma-4-31B-it`); detalles internos no disponibles |
| Parametros totales | 31B (segun el nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 2048 tokens por defecto; hasta 4096 con `--max-seq-len` (consumo de 6,9 GiB de memoria host para KV cache) |
| Tipos de cuantizacion | W4/W6A16O16: pesos de 4 y 6 bits, activaciones de 16 bits (`gemma4_31b_it_w4w6a16o16_global8.mxqpack`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (Mobilint MXQ, ~18,28 GB); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La ficha del artefacto no documenta la arquitectura interna ni el proceso de entrenamiento de `google/gemma-4-31B-it`; se limita a indicar que es la variante instruct del modelo base y que esta build contiene solo el bloque de texto, sin capacidades de vision. No se detallan numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones de atencion especulativa o attention linear.

Lo que si se documenta detalladamente es el procedimiento de cuantizacion y empaquetado. El fichero `gemma4_31b_it_w4w6a16o16_global8.mxqpack` combina capas en 4 y 6 bits con activaciones en 16 bits y un factor global de 8 (`global8`), compilado para los kernels de la NPU MLA100 y cargado mediante la libreria `aries-rt`. La fidelidad frente al original en FP32 se mide por divergencia KL sobre 510 tokens de WikiText-2 (0,033), 497 tokens de conversacion (0,040) y 2577 tokens de respuestas generadas por el propio original (0,040); valores mas bajos indican mayor fidelidad. Como referencia, el GGUF Q4_K_M del modelo de 31B obtiene 0,034 / 0,018 / 0,027 en los mismos conjuntos.

## Capacidades

- Generacion de texto conversacional en modo chat (`--chat`), con respuesta directa sin fase de razonamiento previo.
- Razonamiento de un turno y respuestas cortas: en una bateria de 40 preguntas cortas acierta 40 de 40, igual que el modelo original.
- Capacidades multilingues: no documentadas en la model card.
- Vision: no soportada. La build contiene solo la parte de texto y "no toma imagenes".
- Tool calling y function calling: no documentados.
- Uso como agente multi-paso: no documentado; el unico flujo agentico descrito es el de instalacion automatizada por parte de un agente de codigo.
- Cuantizacion para NPU con precision reducida (4/6 bits) y activaciones de 16 bits, orientada a inferencia local de bajo consumo.

## Casos de uso

- Despliegue en NPU dedicada: ejecucion del modelo de 31B sobre la NPU Mobilint ARIES (MLA100) con `aries-open-driver` y `aries-rt` v0.4.1 o superior, usando 15,63 GiB de DRAM de la NPU para los 18,28 GB del paquete.
- Inferencia en entornos con limite de energia: el consumo medido de 25,0 W en decodificacion permite integrar el modelo en dispositivos, kioscos o nodos de borde donde una GPU de 300-700 W no es viable.
- Procesamiento local de texto confidencial: al correr sobre hardware propio y contener solo la parte de texto, es adecuado para tareas cuyo requisito es no sacar el texto de la instalacion.
- Prototipado de pipelines conversacionales: el modo `--chat` con contexto de 2048 tokens y extension a 4096 sirve para asistentes de un solo turno o conversaciones cortas con necesidad de poca ventana.
- Evaluacion de calidad de cuantizacion: la tabla de divergencia KL frente al original en FP32 y al GGUF Q4_K_M permite decidir si la perdida de precision es aceptable antes de pasar al despliegue.
- Automatizacion de puestas en marcha: la tarjeta incluye un prompt listo para que un agente de codigo descargue el paquete y ejecute `aries-rt`, lo que facilita la incorporacion a entornos reproducibles.
- Generacion de texto de baja latencia no critica: con 3,47 tok/s en decodificacion, encaja en tareas batch o asistivas donde el tiempo de espera es secundario.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL (WikiText-2 / chat / respuestas propias) | 0,033 / 0,040 / 0,040 (original en FP32 como referencia) |
| Top-1 (WikiText-2 / chat / respuestas propias) | 93,9% / 94,0% / 96,5% |
| Acierto en 40 preguntas cortas | 40/40 (mismo resultado que el original) |
| Velocidad de decodificacion | 3,47 tok/s |
| Time to first token | 3026 ms |
| Consumo en decodificacion | 25,0 W |
| Tamanio del paquete | 18,28 GB (repo completo 18,3 GB) |
| DRAM de la NPU ocupada | 15,63 GiB |

Las cifras de velocidad corresponden a 128 tokens generados tras un prompt de 128 tokens, y la potencia cubre unicamente la decodificacion. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: NPU Mobilint ARIES (MLA100). No hay soporte documentado para GPU, CPU o Apple Silicon.
- Memoria: 15,63 GiB de DRAM de la NPU para el modelo; 6,9 GiB adicionales de memoria host si se sube el contexto a 4096 tokens para la KV cache.
- Consumo: 25,0 W medidos en fase de decodificacion (no incluye prefill).
- No cabe en GPU consumer: no existe build para RTX 4090 u otras tarjetas; el formato `.mxqpack` es especifico de la NPU.
- Software: `aries-open-driver` y `aries-open-runtime` `v0.4.1` o posterior (`aries-rt`), mas la libreria `mobilint` para cargar el modelo.
- Opciones de despliegue: comando `aries-rt pack-llm` sobre el fichero `.mxqpack`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3026 ms hasta el primer token y 3,47 tok/s en decodificacion con prompt y generacion de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y destino | Rendimiento documentado | Licencia |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-31B-it-Mobilint-ARIES` | 31B | 2048 (hasta 4096) | `.mxqpack` para NPU MLA100 | KL 0,033 / 0,040 / 0,040; Top-1 93,9% / 94,0% / 96,5%; 3,47 tok/s; 25,0 W | Apache 2.0 |
| GGUF Q4_K_M de Gemma 4 31B | 31B | No disponible | GGUF, CPU/GPU via llama.cpp | KL 0,034 / 0,018 / 0,027 en los mismos tokens | No disponible |
| `google/gemma-4-31B-it` (original FP32) | 31B | No disponible | Safetensors, GPU | Referencia de fidelidad; 40/40 en las 40 preguntas cortas | No disponible |

No se dispone de datos de modelos de la misma categoria (NPU, 30B) para una comparacion mas amplia.

## Limitaciones y advertencias

- Solo texto: esta build no incluye vision y no acepta imagenes, pese a que el modelo base pueda ser multimodal en su version original.
- Ventana de contexto corta: 2048 tokens por defecto, con coste de 6,9 GiB de memoria host para llegar a 4096. No soporta los contextos largos habituales en asistentes multi-turno extensos.
- Rendimiento bajo en generacion: 3,47 tok/s y mas de 3 segundos hasta el primer token limitan su uso interactivo.
- Fidelidad ligeramente inferior al GGUF Q4_K_M en dos de los tres conjuntos medidos (chat y respuestas propias), aunque mejor en WikiText-2 (0,033 frente a 0,034).
- Riesgo de alucinacion: no se han publicado evaluaciones de robustez ni de tasas de alucinacion; la degradacion por cuantizacion en 4/6 bits puede aumentar el riesgo en tareas factuales.
- Idiomas soportados no documentados: no se confirma el comportamiento en espanol ni en idiomas distintos del ingles.
- Sin soporte documentado de tool calling ni de razonamiento multi-paso, lo que descarta su uso en pipelines agenticos complejos.
- Restriccion de hardware severa: el formato `.mxqpack` solo funciona en NPU MLA100 con `aries-rt` v0.4.1 o superior; no es portable a otras plataformas.
- Licencia Apache 2.0 en el artefacto, pero sin confirmacion sobre los terminos del modelo base `google/gemma-4-31B-it`; conviene verificar las condiciones de uso comercial del upstream.
- Marcas: Mobilint y ARIES son marcas registradas de Mobilint Inc.; el proyecto es comunitario y no cuenta con su respaldo.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria de la build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Revision concreta del base: https://huggingface.co/google/gemma-4-31B-it/tree/842da3794eaa0b77d5f08bae87a17459d91ff475
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: https://huggingface.co/Xylolabs/gemma-4-31B-it-Mobilint-ARIES/blob/main/BENCHMARKS.md
