# peonist-ai/halogen-qwen4-35b-a3b-ht5

## Resumen

halogen-qwen4-35b-a3b-ht5 es una cuantizacion en 5 bits de Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) desarrollado por Qwen y redistribuido por el usuario peonist-ai. El checkpoint no se distribuye en safetensors ni en GGUF, sino en el formato propietario `.hgn` del motor de inferencia halogen, disenado especificamente para acelerar modelos de lenguaje en GPU AMD Strix Halo (gfx1151) mediante ROCm. El repositorio incluye, ademas del modelo principal de 23,4 GB, una tabla de lookup n-gram de 20,5 GB, dos drafters entrenados para decodificacion especulativa y la torre de vision.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de 35.000 millones de parametros totales en hardware de consumo con memoria unificada (Ryzen AI Max+ 395 con 128 GB), algo inviable con cuantizaciones de mayor precision o con motores genericos. El modelo conserva una divergencia KL de 0,035 frente al BF16 original y un 92,3 % de coincidencia en el token top-1, lo que lo situa mas cerca del modelo base que su variante de 4 bits. La licencia Apache 2.0 del modelo base se mantiene.

La ficha se ha elaborado a partir de la informacion disponible en el repositorio de Hugging Face y la model card; los datos no publicados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B), segun el identificador del modelo base |
| Parametros activos | 3.000 millones (3B), segun el identificador del modelo base |
| Longitud de contexto | no disponible (la model card menciona prompts de hasta 30.391 tokens en pruebas de prefill, pero no declara el maximo oficial) |
| Tipos de cuantizacion | 5 bits por peso en formato HT (trellis-coded); el drafter de bloques usa cuantizacion mixta 4/8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base); LICENSE-DFlash2 para el drafter de bloques |
| Formato de pesos | `.hgn` (formato propietario de halogen, incompatible con transformers, vLLM y llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de Qwen4-35B-A3B, un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. El checkpoint almacena el tronco y los expertos enrutados como pesos con codificacion trellis a 5 bits por peso (formato HT de halogen). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base, ya que la model card de esta cuantizacion no los detalla.

La innovacion tecnica principal de esta distribucion no reside en el modelo base, sino en el ecosistema de inferencia que lo acompana: una tabla de lookup n-gram que el modelo consulta en la capa 1 y que se lee desde disco mediante la cache de ficheros sin ocupar memoria residente; un drafter de bloques (DFlash2) entrenado especificamente para este modelo que actua como mecanismo de decodificacion especulativa por defecto; y un draft head opcional (drafter-v2) que se activa con la variable `HALOGEN_DRAFTER=mtp`. Ademas, el motor implementa un modo de concurrencia que decodifica entre 17 y 64 flujos en una sola pasada, y un mecanismo de prompt lookup que funciona bajo muestreo y preserva exactamente la distribucion de salida.

## Capacidades

- Generacion de texto con modo de razonamiento (thinking) y sin razonamiento, con niveles de esfuerzo configurables mediante `reasoning_effort` segun la plantilla del modelo.
- Soporte de tool calling y function calling, segun indica la model card.
- Capacidades multimodales de vision, opcionales, activables con la torre de vision incluida (`qwen4-35b-a3b-vision.hgn`, 893 MB) y la variable `HALOGEN_VISION_TOWER=1`.
- Razonamiento de multiples pasos y uso en agentes, segun los benchmarks internos mencionados sobre peticiones de chat, codigo, herramientas y agentes.
- Generacion de codigo, implicitamente soportada por las pruebas de decodificacion con prompts de programacion citadas en la model card.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa nativa mediante drafter de bloques (por defecto) o draft head MTP (opcional).
- API compatible con OpenAI en el puerto 8731, con identificador de modelo `halogen-qwen4-35b-a3b`.

## Casos de uso

- Ejecucion local de un modelo MoE de 35B en un Ryzen AI Max+ 395 con 128 GB: el modelo cabe en memoria unificada (23,4 GB de checkpoint mas cache y drafter) y el motor halogen aprovecha gfx1151 mediante ROCm, permitiendo inferencia privada sin GPU dedicada.
- Servicio de chat multi-sesion en produccion ligera: el modo de concurrencia del motor decodifica entre 17 y 64 flujos en una pasada, lo que permite atender varias conversaciones simultaneas con un solo modelo y un solo equipo.
- Asistente de programacion con tool calling: el soporte de function calling y los benchmarks internos sobre peticiones de codigo (145 tok/s en un flujo con prompts reales) lo hacen adecuado para entornos de autocompletado y generacion de codigo asistida.
- Agentes con razonamiento de multiples pasos: el modelo admite modo thinking con niveles de `reasoning_effort`, lo que permite ajustar el coste computacional segun la complejidad de la tarea.
- Analisis de imagenes en local: con la torre de vision activada, el modelo procesa imagenes junto con texto, util para tareas de descripcion, extraccion de informacion o accesibilidad.
- Prototipado de pipelines de IA en entornos sin acceso a la nube: la API OpenAI-compatible en el puerto 8731 permite sustituir llamadas a APIs externas por el modelo local sin cambiar el codigo del cliente.
- Evaluacion de cuantizaciones en investigacion: la disponibilidad de variantes 4-bit y 5-bit con metricas de divergencia KL publicadas (0,067 frente a 0,035) y coincidencia top-1 (89,4 % frente a 92,3 %) permite estudiar el impacto de la precision en tareas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye metricas de fidelidad frente al modelo BF16 original y de rendimiento del motor.

Metricas de fidelidad frente al BF16 original:

| Metrica | 4-bit | 5-bit |
|---|---|---|
| Divergencia KL (menor es mejor) | 0,067 | 0,035 |
| Coincidencia en token top-1 | 89,4 % | 92,3 % |

Rendimiento medido en una maquina Ryzen AI Max+ 395 (128 GB, ~117 W de potencia de paquete) con el motor 0.24.0, el drafter de bloques y la API HTTP:

| Escenario | Greedy (tok/s) | Muestreo (tok/s) |
|---|---|---|
| 1 flujo, decodificacion | 126 | 113 |
| 8 flujos, decodificacion (total) | 328 | 302 |
| 32 flujos, decodificacion (total) | 537 | 532 |

| Escenario | tok/s |
|---|---|
| Prefill, prompt de 12.181 tokens | 4.480 |
| Prefill, prompt de 30.391 tokens | 4.340 |

En peticiones reales registradas de chat, codigo, herramientas y agentes, un flujo alcanzo 145 tok/s en modo greedy y 137 tok/s con muestreo.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 23,4 GB para el checkpoint en 5 bits, hasta 20,5 GB de cache de ficheros para la tabla n-gram, 305 MB para el drafter de bloques, 510 MB para el draft head MTP (opcional) y 893 MB para la torre de vision (opcional); hay que anadir el pool de KV y la memoria de trabajo del servidor.
- GPU recomendadas: AMD Strix Halo (gfx1151), en particular Ryzen AI Max+ 395 con 128 GB de memoria unificada, que es el unico hardware para el que el motor esta disenado y donde se han medido las cifras de rendimiento.
- Cabe en GPU de consumo: si, en las APU Strix Halo de AMD con memoria unificada; no esta soportado en GPUs NVIDIA (RTX 4090, A100, H100) ni en llama.cpp, vLLM o transformers, segun la propia model card.
- Opciones de despliegue: halogen-flash-server (imagen `ghcr.io/peonist-ai/halogen-flash-server:0.24.2` o superior), contenedor Podman o Docker con acceso a `/dev/kfd` y `/dev/dri`, y API OpenAI-compatible en el puerto 8731.
- Latencia y throughput: prefill de 4.480 tok/s con prompt de 12.181 tokens y 4.340 tok/s con 30.391 tokens; decodificacion de 126 tok/s en un flujo greedy, hasta 537 tok/s totales con 32 flujos concurrentes.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables de la misma categoria (MoE de ~35B con cuantizacion para Strix Halo) en la informacion proporcionada. La unica comparativa disponible es interna, entre las variantes 4-bit y 5-bit del mismo modelo:

| Variante | Divergencia KL | Coincidencia top-1 | Tamano del checkpoint |
|---|---|---|---|
| halogen-qwen4-35b-a3b-ht4 | 0,067 | 89,4 % | no disponible (el repositorio 5-bit indica que ocupa ~5 GB menos) |
| halogen-qwen4-35b-a3b-ht5 | 0,035 | 92,3 % | 23,4 GB |

## Limitaciones y advertencias

- Incompatibilidad total con el ecosistema estandar: los pesos `.hgn` no cargan en transformers, vLLM ni llama.cpp, lo que impide usar estas herramientas y obliga a emplear el servidor halogen.
- Dependencia exclusiva de un hardware concreto: el motor esta disenado para AMD Strix Halo (gfx1151) con ROCm; no se documenta soporte para GPUs NVIDIA, Apple Silicon ni otras architecturas AMD.
- La tabla de lookup n-gram ocupa hasta 20,5 GB de cache de ficheros, por lo que conviene prever ese espacio en disco y en memoria si se quiere mantener el rendimiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje de la familia Qwen; no se han publicado evaluaciones de fidelidad ni tasas de alucinacion especificas para esta cuantizacion.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: la model card no declara la longitud maxima de contexto oficial del modelo; las pruebas de prefill llegan a 30.391 tokens, pero no se confirma que ese sea el limite.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Licencia: Apache 2.0 para el modelo y su cuantizacion; el drafter de bloques DFlash2 tiene su propia licencia (`LICENSE-DFlash2`) que debe revisarse por separado si se usa en produccion.
- La model card advierte de que el widget de Hugging Face esta desactivado deliberadamente porque el Hub no puede cargar pesos `.hgn`, por lo que no es posible probar el modelo desde la interfaz web.
- El rendimiento medido corresponde a una unica maquina (Ryzen AI Max+ 395, ~117 W de potencia de paquete); los valores pueden variar segun el sistema de refrigeracion, la version del motor y la previsibilidad del texto generado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht5
- Variante 4-bit: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Motor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Documentacion de configuracion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Documentacion de imagenes: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/images.md
- Modelo base: Qwen/Qwen4-35B-A3B (revision upstream `849378c8db0d4537b7`, segun la model card; enlace directo no disponible en la informacion proporcionada)
- Paper, blog o demo: no disponible
