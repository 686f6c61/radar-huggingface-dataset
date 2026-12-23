# yassinsolim/Muse-Glimmer-1.5-Caldera

## Resumen

Muse-Glimmer-1.5-Caldera es un paquete de pesos autocontenido en formato `.basalt` del modelo Muse Glimmer 1.5 30B, preparado por el usuario yassinsolim para su uso en Caldera, el port a AMD ROCm/HIP de Basalt. El modelo base es `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, un modelo denso de 30.000 millones de parametros con torre de vision, cuantizado en NVFP4 y publicado bajo licencia Apache-2.0.

La relevancia de este paquete es de infraestructura mas que de modelado: agrupa en un unico archivo de 19,3 GB los pesos NVFP4, el tokenizer, la plantilla de chat, la torre de vision (MXFP8/NVFP4) y un drafter DFlash 2 para decodificacion especulativa, de modo que puede ejecutarse en GPUs AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x o superior. El objetivo es ofrecer una via de despliegue de un modelo de 30B con vision en hardware AMD de consumo y gama profesional, con un minimo de 24 GB de VRAM (16 GB con offload).

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta detalles de arquitectura interna, datos de entrenamiento ni resultados de benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de vision (familia Muse Glimmer 1.5); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de configuracion usa `max-context: 8192` |
| Tipos de cuantizacion | NVFP4 en pesos del modelo denso; MXFP8/NVFP4 en la torre de vision; NVFP4 en el drafter DFlash 2; KV cache configurable en `int8` |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (sujeta a la Muse Glimmer 1.5 Usage Policy) |
| Formato de pesos | `.basalt` (archivo unico autocontenido de 19,3 GB); modelo base en NVFP4 |
| Libreria / runtime | `basalt` (Caldera, port ROCm/HIP) |
| Hardware objetivo | AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x+ |
| VRAM minima | 24 GB (16 GB con offload) |

## Arquitectura y entrenamiento

El paquete distribuye un modelo denso de 30B parametros en precision NVFP4, acompanado de una torre de vision cuantizada en MXFP8/NVFP4 y de un drafter DFlash 2 tambien en NVFP4. La presencia del drafter indica soporte de decodificacion especulativa dentro del runtime Basalt/Caldera, lo que permite acelerar la generacion de tokens verificando propuestas del modelo auxiliar con el modelo principal. El archivo `.basalt` integra pesos, tokenizer, plantilla de chat, torre de vision y drafter, eliminando la necesidad de gestionar multiples artefactos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones de atencion o arquitectura interna del modelo base. La model card del paquete se limita a describir el formato, el procedimiento de compilacion de Caldera, la descarga del archivo y el arranque del servidor compatible con la API de OpenAI.

## Capacidades

- Generacion de texto en un modelo denso de 30B parametros.
- Procesamiento de imagenes mediante torre de vision integrada en el paquete.
- Decodificacion especulativa con el drafter DFlash 2 incluido, orientada a reducir latencia.
- Servidor con endpoint compatible con la API de OpenAI (`/v1/chat/completions`).
- Gestion de KV cache en `int8` para reducir el consumo de memoria en contexto largo.
- Ejecucion en GPUs AMD RDNA 2/3/3.5/4 mediante ROCm/HIP.
- Soporte de tool calling, agentes, modo de razonamiento o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un modelo de 30B con vision en GPUs AMD de consumo: el paquete permite cargar un unico archivo `.basalt` en Caldera y exponer un endpoint compatible con OpenAI, lo que facilita integrar un modelo grande en estaciones de trabajo con RDNA 3 o RDNA 4 y 24 GB de VRAM.
- Asistentes multimodales en entornos sin NVIDIA: al incluir la torre de vision en el mismo archivo, se pueden construir flujos de pregunta-respuesta sobre imagenes en infraestructura AMD, un escenario habitualmente cubierto solo por stacks CUDA.
- Prototipado de aplicaciones con API compatible con OpenAI: el servidor de Caldera expone `/v1/chat/completions`, de modo que clientes y frameworks existentes pueden apuntar a `http://127.0.0.1:8080` sin cambios de codigo.
- Evaluacion de rendimiento en hardware AMD: la herramienta `basalt-bench` incluida en el repositorio permite medir throughput y latencia del modelo en distintas GPUs RDNA antes de decidir un despliegue en produccion.
- Servicio de chat con contexto medio (8K tokens): la configuracion de ejemplo fija `max-context: 8192` con KV cache en `int8`, adecuada para conversaciones multi-turno y tareas de analisis de documentos cortos.
- Reduccion de latencia en inferencia interactiva: el drafter DFlash 2 empaquetado habilita decodificacion especulativa, util en aplicaciones donde el tiempo hasta el primer token y la velocidad por token son criticos.
- Experimentacion con cuantizacion de bajo bit en AMD: el paquete sirve como referencia para estudiar el comportamiento de pesos NVFP4 y torres de vision MXFP8 en GPUs RDNA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 24 GB para carga completa del archivo de 19,3 GB; 16 GB con offload.
- GPUs soportadas: AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x o superior.
- No hay soporte documentado para GPUs NVIDIA en este paquete; el runtime Caldera es un port ROCm/HIP de Basalt.
- Despliegue: servidor `basalt serve` con configuracion JSON (`basalt_config.json`), endpoint compatible con OpenAI en el puerto configurado (8080 en el ejemplo).
- Herramientas incluidas: `basalt-bench` para medicion de rendimiento.
- Compilacion: CMake con Ninja y flag `-DBASALT_MODELS=all`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni referencias a modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (22 de diciembre de 2026), por lo que no existe evidencia publica de validacion por la comunidad.
- La model card no documenta la arquitectura interna, el contexto maximo real del modelo base, los idiomas soportados ni el rendimiento; cualquier decision de produccion requiere evaluacion propia.
- La licencia Apache-2.0 del modelo base esta sujeta a la Muse Glimmer 1.5 Usage Policy, cuyos terminos no se detallan en la informacion disponible; conviene revisarla antes de un uso comercial.
- El paquete depende de Caldera y de ROCm 7.x+; no es portable a stacks CUDA ni a runtimes habituales como vLLM, llama.cpp u Ollama sin conversion adicional.
- El formato `.basalt` es especifico de Basalt/Caldera, lo que limita la interoperabilidad con otras herramientas.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El ejemplo de configuracion usa `max-context: 8192`, muy por debajo de lo habitual en modelos de 30B actuales; no se indica si es un limite tecnico del runtime o solo un valor de ejemplo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yassinsolim/Muse-Glimmer-1.5-Caldera
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Caldera (port ROCm/HIP): https://github.com/yassinsolim/caldera
- Basalt (runtime original): https://github.com/jesdga95/basalt
- Paquete Basalt de referencia: https://huggingface.co/jesdga/Muse-Glimmer-1.5-Basalt
