# quant-mind/Qwen4-35B-A3B-Dflash2-Uncensored-Agent

## Resumen

Qwen4-35B-A3B-Dflash2-Uncensored-Agent es un modelo borrador (draft model) para decodificacion especulativa, publicado por el usuario quant-mind. No es un modelo generativo autonomo: se usa junto al modelo objetivo Qwen4-35B-A3B para acelerar la inferencia mediante la tecnica DFlash2, prediciendo varios tokens que el modelo grande verifica en paralelo. Concretamente, es un fine-tune del borrador original RadixArk/Qwen4-35B-A3B-Dflash2, re-destilado sobre un objetivo "uncensored" y sobre turnos de agente de codificacion.

El problema que resuelve es concreto: cuando se sustituye el objetivo original por una variante modificada por ablacion direccional (OpenUncensored/Qwen4-35B-A3B-Uncensored aplicado sobre syvai/Qwen4-35B-A3B-HyperQwen, capas 8 a 33), los estados ocultos que lee el borrador cambian y su tasa de aceptacion cae. Ademas, los turnos de agente con llamadas a herramientas y contextos largos ya eran el caso mas debil del borrador original. Este checkpoint se entrena sobre las features y respuestas del objetivo uncensored, mayoritariamente en turnos de agente.

El resultado es un reemplazo directo del checkpoint de RadixArk: mismo `config.json` byte a byte, mismas formas de tensor y mismo formato, solo cambian los pesos. La relevancia es practica: mejora la longitud de aceptacion de 2,260 a 3,336 en evaluacion offline y reduce un 15% las pasadas forward del objetivo por token generado en turnos de agente. El repositorio tiene 395.158.784 parametros y 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa DFlash2 sobre un transformer Qwen4-35B-A3B (no se detalla la arquitectura interna del borrador) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible |
| Longitud de contexto | ventana deslizante de 2.048 tokens en el borrador; los contextos de entrenamiento llegan hasta 12k tokens en el objetivo |
| Tipos de cuantizacion | no disponible (el objetivo uncensored se sirve en NVFP4 en las pruebas del autor) |
| Idiomas soportados | no disponible (los datos de entrenamiento incluyen ingles y portugues) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa que lee los estados ocultos del objetivo en capas concretas (`target_layer_ids` 19, 23, 27, 31 y 35) y predice tokens candidatos que el objetivo verifica. Mantiene una ventana deslizante de 2.048 tokens antes de cada respuesta. El formato, la configuracion y las formas de tensor son identicos a los del checkpoint RadixArk original, por lo que es un reemplazo directo donde cargue el original.

El entrenamiento uso 7.731 prompts: 6.253 contextos extraidos de sesiones de agente de codificacion (multi-turno, con esquemas de herramientas y resultados de herramientas, en ingles y portugues), 632 de codigo, 632 de instruccion general (fuentes open-perfectblend) y 214 de sondeo de rechazo (harmful_behaviors). Solo los contextos provienen de las sesiones; todas las respuestas fueron regeneradas por el objetivo uncensored a temperatura 1,0, con el esfuerzo de razonamiento de cada sesion y un maximo de 2.048 tokens nuevos. Los secretos se redactaron de los contextos antes de usarlos. Las features son los estados ocultos del objetivo en las capas de lectura del borrador, con 7.703 muestras y 15,65M tokens.

El entrenamiento se hizo con SpecForge en modo offline: 256 anclas, batch 1 con acumulacion de 4 pasos, learning rate 6e-5 con 3% de warmup, 2 epocas (3.851 pasos). El checkpoint publicado es el paso 3.250, el de mejor puntuacion en el conjunto de validacion.

## Capacidades

- Prediccion de tokens para decodificacion especulativa: genera borradores de hasta 7 tokens especulativos que el objetivo Qwen4-35B-A3B verifica.
- Aceleracion de inferencia en turnos de agente: mejora la longitud de aceptacion y reduce las pasadas forward del objetivo.
- Soporte de contextos largos en el objetivo: entrenado con contextos de sesion de hasta 12k tokens.
- Mejora especifica en llamadas a herramientas y razonamiento multi-paso dentro de sesiones de agente.
- Mantiene la calidad del borrador original en prompts generales (aceptacion practicamente identica).
- No es un modelo de chat ni generativo autonomo: no tiene embedding, cabeza de salida, tokenizer ni plantilla de chat propias; los hereda del objetivo.
- Capacidades multilingues: los datos de entrenamiento cubren ingles y portugues; no se documentan otras lenguas.

## Casos de uso

- Aceleracion de asistentes de codificacion agente: desplegado como borrador junto a Qwen4-35B-A3B, reduce las pasadas forward del objetivo un 15% por token en turnos con llamadas a herramientas, lo que abarata sesiones largas de edicion y refactorizacion.
- Servicio de agentes con contexto largo: al estar entrenado con contextos de hasta 12k tokens y esquemas de herramientas, encaja en pipelines donde el agente arrastra historial y resultados de herramientas entre turnos.
- Despliegue sobre objetivos modificados por ablacion: es el borrador adecuado cuando el objetivo es la variante uncensored, ya que el borrador original pierde aceptacion en ese escenario.
- Reduccion de coste en produccion con vLLM: se integra mediante `--speculative-config` con metodo `dflash` y 7 tokens especulativos, sin cambios en el resto del stack.
- Sustitucion directa en infraestructura existente: al compartir `config.json` y formas de tensor con RadixArk, se puede cambiar el checkpoint sin reconfigurar el servidor.
- Prototipado de pipelines de agente en hardware modesto: el autor midio las ganancias sirviendo el objetivo NVFP4 en TP2 sobre dos RTX 3090, un escenario asequible para pruebas.
- Evaluacion de tecnicas de decodificacion especulativa: sirve como caso de estudio de re-destilacion de un borrador sobre un objetivo alterado.

## Benchmarks y rendimiento

Conjunto de validacion: 312 muestras de sesiones no usadas en entrenamiento (80% turnos de agente). Evaluacion offline con `simulated_acc_len` de SpecForge (256 anclas):

| Borrador | Longitud de aceptacion | Top-1 |
|---|---|---|
| RadixArk/Qwen4-35B-A3B-Dflash2 | 2,260 | 0,402 |
| Este checkpoint | 3,336 | 0,540 |

Evaluacion en vivo con vLLM (build HyperQwen) sirviendo el objetivo uncensored NVFP4 en TP2 sobre dos RTX 3090, 7 tokens especulativos, temperatura 1,0, 1.024 tokens nuevos, una peticion a la vez:

| Prompts | Borrador | Longitud media de aceptacion | Aceptacion del borrador | tok/s |
|---|---|---|---|---|
| 96 prompts de mezcla de agente (validacion) | RadixArk | 2,604 | 0,378 | 207,2 |
| | Este checkpoint | 3,086 | 0,447 | 222,2 |
| 32 prompts generales | RadixArk | 2,872 | 0,443 | 360,8 |
| | Este checkpoint | 2,947 | 0,435 | 366,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para el borrador: 0,8 GB de pesos en safetensors; el consumo real depende del objetivo, que es quien ocupa la mayor parte de la memoria.
- VRAM para el objetivo: el autor sirvio el objetivo uncensored en NVFP4 con tensor parallelism 2 sobre dos RTX 3090 (24 GB cada una).
- GPU recomendadas: RTX 3090 en TP2 para el objetivo cuantizado; para el objetivo en precision completa se requeririan A100, H100 o configuraciones multi-GPU mayores (no documentado).
- Cabe en GPU de consumo: el borrador si; el objetivo depende de la cuantizacion y del numero de GPUs.
- Despliegue: vLLM con `--speculative-config '{"method":"dflash","model":"quant-mind/Qwen4-35B-A3B-Dflash2-Uncensored-Agent","num_speculative_tokens":7}'`; requiere el modelo objetivo para embedding, cabeza de salida, tokenizer y plantilla de chat.
- Latencia y throughput medidos: 222,2 tok/s en prompts de agente y 366,9 tok/s en prompts generales (una peticion a la vez, configuracion del autor). Las ganancias de tok/s son menores que las de aceptacion en prompts de agente porque esas peticiones son intensivas en prefill (contextos de hasta 12k tokens enviados en frio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceptacion (agente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 395.158.784 | ventana de 2.048 en el borrador | 3,086 de longitud media (en vivo) | apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | ventana de 2.048 en el borrador | 2,604 de longitud media (en vivo) | apache-2.0 (segun el original) | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no aplica (es objetivo, no borrador) | no disponible | Hugging Face |
| syvai/Qwen4-35B-A3B-HyperQwen | no disponible | no disponible | no aplica (es objetivo, no borrador) | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Qwen4-35B-A3B no puede generar texto; no incluye embedding, cabeza de salida, tokenizer ni plantilla de chat.
- Las ganancias medidas corresponden al objetivo uncensored; sobre el objetivo original se esperan resultados cercanos a los del borrador RadixArk.
- El objetivo uncensored se construyo por ablacion direccional, lo que puede degradar la calidad o la seguridad del modelo grande; este borrador hereda ese comportamiento en las respuestas que genera.
- Riesgo de alucinacion: el borrador propone tokens que el objetivo verifica, pero una aceptacion alta en dominios no vistos no esta garantizada.
- Cobertura limitada de idiomas en el entrenamiento (ingles y portugues); el rendimiento en castellano no esta documentado.
- La ventana deslizante del borrador es de 2.048 tokens; en contextos mas largos la aceptacion puede resentirse.
- Las mediciones en vivo son de una sola peticion a la vez; el throughput con concurrencia no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo objetivo y de los checkpoints intermedios de la cadena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quant-mind/Qwen4-35B-A3B-Dflash2-Uncensored-Agent
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Objetivo uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Objetivo HyperQwen: https://huggingface.co/syvai/Qwen4-35B-A3B-HyperQwen
- SpecForge (entrenador): https://github.com/sgl-project/SpecForge
