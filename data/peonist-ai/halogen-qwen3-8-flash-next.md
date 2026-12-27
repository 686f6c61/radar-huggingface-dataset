# peonist-ai/halogen-qwen3.8-flash-next

## Resumen

halogen-qwen3.8-flash-next es una cuantizacion en 4 bits de Qwen/Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) de contexto largo, realizada por peonist-ai y distribuida en el formato propietario `.hgn`. No es un modelo nuevo: es un empaquetado especifico para AMD Strix Halo (gfx1151) que solo carga el motor de inferencia halogen-flash-server, escrito a medida para ese silicio con ROCm. El repositorio pesa 317,9 GB y contiene el checkpoint principal (`v2`, 62,1 GiB), una tabla de busqueda de 47,7 GiB, cabezas de borrador para decodificacion especulativa, un checkpoint opcional mas pequeno (`ht43`, 53,7 GiB), un modulo de vision opcional de 0,84 GiB y el checkpoint antiguo de la version 0.14 (`w4b`, 115,55 GiB).

La relevancia de este lanzamiento es de nicho pero practica: permite ejecutar localmente un modelo MoE grande y de contexto largo en una maquina con Ryzen AI Max/Strix Halo y 128 GB de memoria unificada, sin GPU dedicada, mediante un servidor en contenedor. La licencia Apache 2.0 del modelo base se mantiene, pero la utilidad practica queda condicionada al formato `.hgn`, incompatible con transformers, vLLM y llama.cpp (aunque el servidor si puede abrir GGUF de terceros de este mismo modelo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) del modelo base Qwen/Qwen3.8-Flash-Next; cuantizada a 4 bits en formato `.hgn` |
| Parametros totales | No disponible |
| Parametros activos | No disponible (el modelo es MoE, pero no se indican parametros activos) |
| Longitud de contexto | No disponible (etiquetado como "long-context" en los tags) |
| Tipos de cuantizacion | 4 bits por defecto (`v2`, 62,1 GiB); variante `ht43` con expertos en menos bits (~8 GiB menos en memoria, 53,7 GiB); checkpoint `w4b` de 115,55 GiB con sidecar de calidad; cabeza borrador con proyecciones densas a 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hgn` (formato propietario de halogen); el servidor puede repacking lossless de GGUF `UD-IQ4_XS` o salidas `llama-quantize` con expertos `IQ4_NL`/`IQ4_XS`/`IQ3_S`/`Q4_0` y capas densas `Q8_0` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, una arquitectura de mezcla de expertos con soporte de contexto largo y, segun el modulo de vision opcional, capacidad multimodal de lectura de imagenes. La cuantizacion a 4 bits mantiene los expertos en baja precision y las proyecciones densas de cabezas auxiliares en 8 bits. El paquete incluye una tabla de busqueda n-gram (`qwen38-flash-next-ngram.hgn`, 47,7 GiB) que acompana al checkpoint y se carga en memoria mapeada, y cabezas de borrador (`drafter-r2-ht4`, 1,39 GiB y `drafter-r2`, 1,42 GiB) para decodificacion especulativa; ademas hay una cabeza MTP de 31 tensores (1,42 GiB) para ejecutar un GGUF de terceros. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni proceso de alineamiento (RLHF/DPO); esa informacion corresponde al modelo base y no se detalla en la model card.

La innovacion tecnica principal no esta en la arquitectura sino en el motor: halogen-flash-server implementa todos los kernels para gfx1151 con ROCm, carga el checkpoint en memoria unificada, soporta decodificacion especulativa con cabeza borrador y permite repacking en RAM de GGUF externos. El servidor expone la API en el puerto 8731 y se distribuye como imagen de contenedor (`ghcr.io/peonist-ai/halogen-flash-server:0.25.0`).

## Capacidades

- Generacion de texto en pipeline text-generation, optimizada para ejecucion local en GPU de AMD.
- Razonamiento y conversacion multi-turno asociados al modelo base Qwen3.8-Flash-Next (capacidades especificas no detalladas en la model card).
- Contexto largo: el modelo esta etiquetado como "long-context"; la longitud exacta no esta disponible.
- Lectura de imagenes: modulo opcional `qwen38-flash-next-vision.hgn` (0,84 GiB), activado con `HALOGEN_VISION_TOWER=1`; sin el, el servidor rechaza imagenes y el comportamiento de texto es identico byte a byte.
- Decodificacion especulativa mediante cabezas borrador dedicadas, que acelera la generacion sin cambiar las respuestas.
- Repacking en RAM de GGUF de terceros del mismo modelo (unsloth `UD-IQ4_XS` o salidas de `llama-quantize` compatibles).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un MoE grande en Strix Halo: un investigador con un Ryzen AI Max y 128 GB de memoria unificada puede levantar el servidor con el checkpoint `v2` y experimentar con un modelo de contexto largo sin depender de la nube ni de GPU dedicada.
- Asistente de codigo local en un portatil o mini-PC con GPU integrada AMD: la latencia mejorada por la cabeza borrador y la decodificacion especulativa hace viable la generacion en entornos sin red o con datos sensibles.
- Procesamiento de documentos extensos: el etiquetado de contexto largo permite tareas de resumen y extraccion sobre textos que no caben en modelos consumer de 4-8K tokens, siempre que el caso encaje en 62 GiB residentes mas la tabla mapeada.
- Analisis de capturas de pantalla: con `HALOGEN_VISION_TOWER=1` y el modulo de vision, el servidor puede describir imagenes o extraer texto de capturas, por ejemplo en tareas de automatizacion visual.
- Comparativa de cuantizaciones para investigacion: mantener `v2`, `ht43` y `w4b` en el mismo volumen permite medir el intercambio entre memoria, velocidad y calidad en un mismo hardware (el servidor selecciona checkpoint con `HALOGEN_CHECKPOINT`).
- Despliegue de un servidor de inferencia autoalojado en contenedor: la imagen `ghcr.io/peonist-ai/halogen-flash-server` con una unica montura `-v` y descarga via `hf download` simplifica la operacion para equipos que quieren un punto de servicio propio.
- Repurposing de GGUF de terceros: cargar una cuantizacion `UD-IQ4_XS` de unsloth junto con la cabeza MTP `qwen38-flash-next-mtp.hgn` para obtener decodificacion especulativa sobre un GGUF sin necesidad del checkpoint `.hgn`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni comparaciones numericas; solo menciona cualitativamente mejoras de velocidad con la cabeza borrador (unas pocas decenas o unidades porcentuales en decode con `ht43` y un prompt algo mas lento, sin cifras exactas).

## Requisitos de hardware

- Memoria: ~62 GiB residentes para el checkpoint `v2` mas la tabla mapeada de 47,7 GiB (descarga total de unos 110 GiB para ambos); `ht43` ahorra ~8 GiB en memoria; `w4b` ocupa 115,55 GiB.
- Recomendaciones de la model card: planificar sobre una maquina con 128 GB de memoria; con los ajustes por defecto el servidor ocupa la mayor parte del host, y ejecutar contenedores de aplicacion u otro modelo al lado puede llevar a bloqueos de minutos a CPU plena sin crash ni reinicio.
- GPU compatible: AMD Strix Halo (gfx1151), Ryzen AI / Radeon integradas con ROCm; no se indica soporte para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: integrada en hardware Strix Halo con memoria unificada; no aplica a GPU discretas en el diseno de este motor.
- Despliegue: halogen-flash-server en Podman o Docker (con `--device /dev/kfd --device /dev/dri --group-add keep-groups` en Podman o `--group-add video --group-add render` en Docker, `--ipc=host` y `--ulimit memlock=-1:-1`); no es compatible con vLLM, llama.cpp ni transformers para los pesos `.hgn`, aunque el servidor puede leer GGUF externos del modelo.
- Latencia y throughput: no disponible numericamente; la model card solo indica que la cabeza borrador acelera el decode sin alterar las respuestas y que `ht43` lee prompts algo mas lento y decodifica unos pocos por ciento mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| halogen-qwen3.8-flash-next | No disponible (MoE del base Qwen3.8-Flash-Next) | No disponible (etiquetado long-context) | Apache-2.0 | `.hgn` (motor halogen) y lectura de GGUF | Especifico para AMD gfx1151; pesos no cargan en vLLM, llama.cpp ni transformers |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Safetensors del modelo base | Modelo original sin cuantizar; requiere el stack de Qwen y hardware acorde |
| Cuantizacion GGUF de Qwen3.8-Flash-Next (p. ej. unsloth `UD-IQ4_XS`) | No disponible | No disponible | Depende del repositorio | GGUF | Portable en llama.cpp y motores compatibles; halogen-flash-server puede repackearlo en RAM con la cabeza MTP |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento ni parametros numericos con alternativas.

## Limitaciones y advertencias

- Los pesos estan en formato `.hgn` y no cargan en transformers, vLLM ni llama.cpp; solo son utiles con halogen-flash-server. El widget de la tarjeta esta desactivado deliberadamente por esta razon.
- El motor es especifico de AMD Strix Halo (gfx1151) y ROCm; no se documenta soporte para otras GPU.
- Consumo de memoria muy alto: el caso por defecto ocupa la mayor parte de un host de 128 GB y puede competir con otros procesos hasta el punto de bloquear ambos durante minutos a CPU plena.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue sin verificar el modelo base.
- La cuantizacion a 4 bits y el checkpoint `ht43` (expertos en menos bits) implican perdida de calidad respecto al modelo base; no se publican evaluaciones cuantitativas de esa perdida.
- El modulo de vision es opcional y esta limitado a lectura de imagenes; si se omite, el servidor rechaza cualquier imagen.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; se heredan los del modelo base Qwen3.8-Flash-Next.
- Descarga y almacenamiento: ~110 GiB para la pareja por defecto, hasta 317,9 GB del repositorio completo.
- La licencia Apache 2.0 permite uso comercial, pero la usabilidad practica esta restringida por el formato y por el hardware objetivo.
- Repositorio con 0 descargas y 235 likes; la documentacion de la model card se trunca (el fragmento sobre Docker queda incompleto), por lo que conviene consultar el README del repositorio del servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen3.8-flash-next
- Servidor de inferencia: https://github.com/peonist-ai/halogen-flash-server
- Comunidad (Discord): https://discord.gg/bcm6QknaV6
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Imagen de contenedor: ghcr.io/peonist-ai/halogen-flash-server:0.25.0
