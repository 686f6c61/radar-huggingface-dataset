# SM-dev123/Muse-Glimmer-1.5-30B-Uncensored-Genesis-W4A8

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Genesis-W4A8 es una cuantizacion W4A8 (pesos INT4, activaciones INT8) de la version sin censura de Muse Glimmer 1.5 30B, publicada por el usuario SM-dev123. El modelo base es OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, una variante "uncensored" de Muse Glimmer 1.5 30B de Meta, con torre de vision y pipeline image-text-to-text. La cuantizacion aplica una rotacion Hadamard (esquema `glimmer-h512-v1`) al residual stream antes de comprimir con GPTQ W4, con el objetivo de reducir el error de cuantizacion y acelerar la decodificacion en configuraciones multi-GPU de gama consumer.

El paquete esta pensado para ejecutarse exclusivamente con el motor Genesis-vLLM-Muse-Glimmer-1.5-30B-Dual3090, un fork de vLLM orientado a dos RTX 3090 en tensor parallelism. Los pesos almacenan el residual stream en una base rotada, de modo que vLLM estandar, transformers o llama.cpp cargaran los ficheros pero generaran texto incorrecto. El autor reporta mejoras de velocidad de 1,57x a 2,25x frente a una receta previa de vLLM en dos RTX 3090, con decodificacion especulativa mediante un modelo draft emparejado (DFlash2).

La relevancia practica es acotada: se trata de una cuantizacion experimental de un modelo de 30B con vision, publicada con 24 descargas y sin validacion independiente, cuyo interes principal es el esquema de rotacion + GPTQ W4 para servir modelos grandes en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con torre de vision (Muse Glimmer 1.5); 52 capas de decoder segun los ficheros publicados |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8: pesos GPTQ W4 simetricos (grupo 128, damping 0,01, Hessians FP32) con activaciones INT8; formato compressed-tensors `pack-quantized`; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) mas la politica de uso de Muse Glimmer de Meta |
| Formato de pesos | safetensors (un fichero por capa, `layer-00.safetensors` a `layer-51.safetensors`, mas `boundary.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored en la revision `c3dfca9`. La arquitectura subyacente es un transformer decoder de 30B con torre de vision, tal como indica el pipeline image-text-to-text. La cuantizacion introduce una rotacion Hadamard `glimmer-h512-v1` (semilla 20260924): el residual stream se rota con H512 firmado sobre 13 bloques, las ganancias de pre-norm se pliegan en q/k/v/gate y gate/up, se aplica H128 por cabeza en la entrada de `o_proj` y H256 en la entrada de `down_proj` (39 bloques por rango de tensor parallelism). El embedding y la proyeccion de vision se rotan a la misma base; las ganancias de post-norm permanecen en la base nativa y las aplica un kernel fusionado del motor. La cabeza de salida (`lm_head`) y la ganancia de norm final son las nativas y el motor las des-rota solo para las filas que necesitan logits.

El proceso GPTQ W4 se genero capa a capa con un profesor BF16 sobre 256 secuencias de 4.096 tokens de `nebius/SWE-rebench-openhands-trajectories`, renderizadas con la plantilla de chat de Glimmer. El error local por capa reportado va de 0,026 a 0,114 (media 0,073). La torre de vision no se cuantiza y permanece en BF16. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO). El modelo incluye etiquetas think y un parametro `reasoning_effort` (el autor cita `reasoning_effort: low` en sus mediciones).

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Glimmer.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision en BF16.
- Razonamiento con etiquetas think y control de esfuerzo mediante `reasoning_effort`.
- Generacion de codigo: el dataset de calibracion son trayectorias de SWE-rebench/OpenHands y el autor mide velocidad en cargas de codigo.
- Uso en flujos de agente: el autor reporta mediciones especificas para carga de tipo agente.
- Decodificacion especulativa compatible con el draft model DFlash2 del mismo autor.
- Variante "uncensored": el modelo base elimina filtros de rechazo; no se detalla el alcance exacto de la modificacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio local de un modelo de 30B con vision en dos RTX 3090: el esquema W4A8 reduce el peso en memoria y el motor Genesis aplica kernels fusionados con la rotacion, permitiendo servir el modelo en hardware consumer con tensor parallelism 2.
- Generacion de codigo asistida en un flujo de desarrollo: el autor mide 332 tok/s en carga de codigo con dos RTX 3090, lo que lo hace util para autocompletado y generacion de parches en un entorno local.
- Agentes de edicion de repositorio: la calibracion se hizo con trayectorias de SWE-rebench/OpenHands y el autor reporta 177 tok/s en carga de agente, adecuado para bucles multi-paso de edicion y ejecucion de herramientas.
- Procesamiento de capturas y diagramas tecnicos: la torre de vision en BF16 permite pasar imagenes junto al prompt para extraer texto de capturas de error, diagramas de arquitectura o interfaces.
- Generacion de prosa y documentacion tecnica: el autor reporta 156 tok/s en carga de prosa, util para redaccion local sin depender de APIs externas.
- Evaluacion de tecnicas de cuantizacion rotada: el repositorio incluye los scripts de construccion y `measurements.json` con estadisticas por capa, lo que permite reproducir el esquema desde cualquier release BF16 de Muse Glimmer 1.5 30B.
- Despliegue con decodificacion especulativa: emparejado con el draft model DFlash2 para reducir la latencia de decodificacion en entornos con dos GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica mediciones de velocidad de decodificacion en dos RTX 3090 con tensor parallelism 2, flujo unico, 700 tokens de salida, temperatura 0 y `reasoning_effort: low`:

| Carga | Receta vLLM previa (tok/s) | Genesis + estos pesos (tok/s) | Aceleracion |
|---|---:|---:|---:|
| Codigo | 208 | 332 | 1,60x |
| Prosa | 99 | 156 | 1,57x |
| Agente | 79 | 177 | 2,25x |

El autor menciona ademas una comparacion de nueve prompts con 2,18x en conjunto, publicada en el README de GitHub. La receta previa de referencia es `tonyd2wild/Muse-Glimmer-1.5-30B-vLLM-2x-RTX3090`. Estas cifras miden solo el tiempo posterior al primer token y no son comparables con benchmarks de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El tamano del repositorio es de 22,2 GB, lo que da una referencia del peso en disco de los ficheros cuantizados; la torre de vision en BF16 y el estado de KV anaden consumo adicional no cuantificado en la informacion.
- GPU recomendadas: dos RTX 3090 en tensor parallelism 2, configuracion para la que el autor publica mediciones y scripts. El nombre del repositorio de GitHub (Dual3090) confirma este objetivo.
- Cabe en GPU consumer: si, en el escenario de dos RTX 3090 descrito por el autor. No hay datos sobre una sola GPU.
- Opciones de despliegue: exclusivamente el motor Genesis-vLLM-Muse-Glimmer-1.5-30B-Dual3090. vLLM estandar, transformers y llama.cpp cargan los pesos pero generan salida incorrecta porque el residual stream esta en base rotada.
- Decodificacion especulativa: requiere el draft model SM-dev123/Muse-Glimmer-1.5-30B-Uncensored-Genesis-DFlash2.
- Latencia y throughput: 332 tok/s en codigo, 156 tok/s en prosa y 177 tok/s en agente, medidos en dos RTX 3090 con PCIe 3.0 x16 y PCIe 3.0 x4, flujo unico y 700 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SM-dev123/Muse-Glimmer-1.5-30B-Uncensored-Genesis-W4A8 | 30B | no disponible | W4A8 GPTQ rotado (compressed-tensors) | Apache 2.0 + politica de uso de Muse Glimmer | Hugging Face, 24 descargas, solo motor Genesis |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | BF16 (modelo base) | Apache 2.0 + politica de uso de Muse Glimmer | Hugging Face |
| tonyd2wild/Muse-Glimmer-1.5-30B-vLLM-2x-RTX3090 | 30B | no disponible | receta vLLM previa | no disponible | GitHub (receta de despliegue) |
| SM-dev123/Muse-Glimmer-1.5-30B-Uncensored-Genesis-DFlash2 | no disponible (modelo draft) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al ecosistema del propio modelo base, ya que la informacion proporcionada no incluye alternativas de otros autores con el mismo tamano o tarea.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos solo funcionan con el motor Genesis-vLLM-Muse-Glimmer-1.5-30B-Dual3090. Cargarlos con vLLM estandar, transformers o llama.cpp produce texto incorrecto sin aviso de error.
- Variante "uncensored": el modelo base elimina filtros de rechazo; no se documenta el alcance de la modificacion ni los riesgos asociados, lo que exige revision propia antes de uso en produccion.
- Sin benchmarks de calidad: no hay datos publicados de MMLU, HumanEval, GSM8K ni evaluaciones de vision, por lo que no se puede verificar el impacto de la cuantizacion W4A8 en la precision.
- Error de cuantizacion: el autor reporta error local por capa de 0,026 a 0,114 (media 0,073); el efecto acumulado sobre la calidad de generacion no esta medido.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones o documentos largos.
- Licencia: Apache 2.0 heredada del modelo base, pero sujeta ademas a la politica de uso de Muse Glimmer de Meta; conviene revisar `USAGE_POLICY.md` antes de uso comercial.
- Sin afiliacion: el autor declara no estar afiliado a Meta, OpenUncensored, el proyecto vLLM ni los autores de Genesis.
- Adopcion minima: 24 descargas y 0 likes en el momento de la consulta; no hay validacion independiente del esquema de rotacion ni de las cifras de velocidad.
- Recuento de parametros no verificado: el tamano de 30B proviene del nombre del modelo y la informacion de Hugging Face advierte de que el recuento no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/SM-dev123/Muse-Glimmer-1.5-30B-Uncensored-Genesis-W4A8
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Draft model: https://huggingface.co/SM-dev123/Muse-Glimmer-1.5-30B-Uncensored-Genesis-DFlash2
- Motor y scripts: https://github.com/SM-dev123/Genesis-vLLM-Muse-Glimmer-1.5-30B-Dual3090
- Receta previa de vLLM: https://github.com/tonyd2wild/Muse-Glimmer-1.5-30B-vLLM-2x-RTX3090
- Dataset de calibracion: https://huggingface.co/datasets/nebius/SWE-rebench-openhands-trajectories
- Politica de uso: USAGE_POLICY.md (referenciada en la model card del repositorio)
