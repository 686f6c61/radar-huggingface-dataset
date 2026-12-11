# qompass/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (entrada de imagen y texto, salida de texto) de arquitectura MoE desarrollado por el equipo Qwen (Alibaba). Con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, esta disenado para ofrecer un coste de inferencia bajo manteniendo la capacidad de un modelo de mayor escala.

Este repositorio concreto, `qompass/Qwen4-35B-A3B-GGUF`, no es el modelo original sino un espejo de una holding local de cuantizaciones GGUF producidas por Unsloth a partir de `Qwen/Qwen4-35B-A3B`. Su relevancia practica es limitada: el espejo contiene un unico fichero completo (una cuantizacion Q8_0 en formato engram) y solo el primer shard del conjunto UD-Q4_K_M, por lo que este ultimo no puede cargarse tal cual.

La licencia declarada es Apache-2.0, lo que permite uso comercial sin restricciones adicionales, siempre que se respeten las condiciones de la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer multimodal image-text-to-text |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (formato engram), UD-Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con capa de mezcla de expertos (MoE) y capacidad multimodal de entrada (image-text-to-text), segun el `pipeline_tag` del repositorio. La relacion 35B totales / 3B activos implica que solo una fraccion pequena de los expertos se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF/DPO) ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada. La model card del espejo solo documenta la procedencia de las cuantizaciones (generadas por Unsloth) y la verificacion de integridad de los ficheros.

## Capacidades

- Generacion de texto y razonamiento general.
- Procesamiento de entrada multimodal imagen + texto (image-text-to-text).
- Generacion de codigo y matematicas (capacidad esperable en la familia Qwen4, aunque no confirmada en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Despliegue local de un modelo multimodal de gran escala: la cuantizacion Q8_0 (21,76 GB) permite ejecutar el modelo en una unica GPU de 24 GB o en configuraciones multi-GPU consumer, manteniendo una precision cercana a la original.
- Prototipado de pipelines vision-lenguaje: al aceptar pares imagen-texto, sirve para experimentar con descripcion de imagenes, VQA o extraccion de informacion de documentos escaneados antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones: util para medir la perdida de calidad entre Q8_0 y Q4_K_M en tareas concretas, una vez completado el conjunto de shards.
- Servicio de inferencia con llama.cpp u Ollama: el formato GGUF es directamente compatible con estos runners, lo que facilita montar un endpoint local para pruebas de integracion.
- Investigacion sobre eficiencia MoE: la relacion 35B/3B permite estudiar el equilibrio entre calidad y coste de activacion en hardware limitado.
- Base para fine-tuning o destilacion posterior: al estar en Apache-2.0, puede usarse como punto de partida para adaptaciones especificas sin fricciones legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: ~22-24 GB solo para pesos, mas overhead de contexto y cache KV; se recomienda GPU de 24 GB o superior (RTX 3090/4090, A10G, L4) o reparto en varias GPU.
- VRAM estimada para UD-Q4_K_M (una vez completo): ~24 GB de pesos segun el tamano de los shards; requiere al menos 24-32 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 o 2x RTX 3090 para uso local.
- Cabe en GPU consumer de gama alta (RTX 4090 24 GB) con la cuantizacion Q8_0, ajustando el contexto.
- Opciones de despliegue: llama.cpp, Ollama, y runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este espejo) | 35B | ~3B | no disponible | Apache-2.0 | GGUF |
| Qwen2.5-VL-32B | 32B | denso | 128K (segun version) | Apache-2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache-2.0 | safetensors, GGUF |

La comparativa se limita a familias conocidas; no se dispone de datos de rendimiento del modelo base para contrastar calidad.

## Limitaciones y advertencias

- El conjunto UD-Q4_K_M de este espejo esta incompleto: falta el shard 2, por lo que no puede cargarse sin descargar la pieza restante del repositorio upstream de Unsloth.
- El modelo nunca se ha cargado en el entorno del autor del espejo; no hay validacion de inferencia, solo verificacion de integridad byte a byte.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento multilingue del modelo base.
- La longitud de contexto no esta documentada en la informacion disponible; conviene consultar la model card original antes de disenar aplicaciones con contextos largos.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base original por si hubiera terminos adicionales.
- Al ser un espejo con 0 descargas y 0 likes, no hay senales de uso comunitario ni validacion externa.

## Enlaces

- Repositorio del espejo: https://huggingface.co/qompass/Qwen4-35B-A3B-GGUF
- Repositorio upstream de cuantizaciones: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
