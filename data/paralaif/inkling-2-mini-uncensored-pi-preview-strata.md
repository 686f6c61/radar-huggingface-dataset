# paralaif/Inkling-2-Mini-Uncensored-pi-preview-Strata

## Resumen

Inkling-2-Mini-Uncensored-pi-preview-Strata es un checkpoint derivado de Inkling-2-Mini que combina dos linajes: una version "uncensored" (abliterated) del modelo base y un adaptador LoRA entrenado con aprendizaje por refuerzo (TRL AsyncGRPO) para que el modelo funcione como el motor detras del agente de programacion pi con nivel de razonamiento `none`. El resultado se ha fusionado y empaquetado en el formato propietario `.strata` v1.1 (variante SQ-15, pensada para tarjetas de 16 GB), que solo puede cargar el motor Strata.

El modelo es multimodal (pipeline `image-text-to-text`), con 24 capas y un modulo de vision oficial de 0,64 GB incluido sin cambios. El archivo principal pesa 14,35 GB, lo que corresponde a una cuantizacion mixta: matrices de atencion en BF16 y en `Q8_ROW` (int8 con una escala f32 por fila), mas expertos y un drafter DSpark para decodificacion especulativa. Segun el autor del adaptador, mantiene la precision del modelo base con un 27% menos de llamadas a herramientas en Terminal-Bench 2.1 y un 39% menos en SWE-bench Pro, y un 37% y 47% menos de tokens generados, respectivamente.

Su relevancia es acotada pero clara: es un ejemplo de empaquetado de adaptadores de agente en un formato de inferencia concreto, con verificacion criptografica de la fusion (hashes SHA-256 por seccion y modo `--selfcheck --verify-hash`). No es un modelo para usar con vLLM, llama.cpp, Ollama ni transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y drafter DSpark para decodificacion especulativa; 24 capas; modulo de vision separado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 98.304 tokens (`--max-context 98304`, probado por el autor) |
| Tipos de cuantizacion | Mixta: BF16 y `Q8_ROW` (int8 con escala f32 por fila, absmax/127); empaquetado SQ-15 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v1.1 (propietario del motor Strata); no safetensors ni GGUF |
| Tamano del repositorio | 15,0 GB (archivo principal 14,35 GB + vision 0,64 GB) |
| Pipeline | image-text-to-text |
| Modelos base | harness-hub/Inkling-2-Mini-pi-adapted-preview y RX5950XT/Inkling-2-Mini-Uncensored-Strata (relacion: merge) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura transformer con mezcla de expertos y un drafter DSpark, que actua como modelo auxiliar para decodificacion especulativa. El adaptador anadido es un PEFT LoRA con rango r = 32 y alpha = 64 aplicado exclusivamente a las proyecciones de atencion `wq_du`, `wk_dv`, `wv_dv` y `wo_ud` de las 24 capas, es decir, 96 matrices en total. No se ha modificado ningun otro componente: expertos, drafter, embeddings y modulo de vision permanecen identicos al archivo de origen.

El adaptador se entreno con aprendizaje por refuerzo usando TRL AsyncGRPO para que el modelo opere como backend del agente pi con esfuerzo de razonamiento `none`. La fusion se realizo de forma cuidadosa: para las matrices BF16 se aplico `bf16(W + ΔW)` con redondeo al par mas cercano; para las matrices `Q8_ROW`, como el cambio del LoRA representa aproximadamente el 0,15% del peso (por debajo de un paso de int8), se recuperaron los pesos de precision completa desde thinkingmachines/Inkling-2-Mini y OpenUncensored/Inkling-2-Mini-Uncensored (commit `4e5f06d7`) mediante peticiones HTTP por rangos, se sumo `2 · B·A` y se recuantizo una sola vez con el mismo codificador. La verificacion previa confirmo que las 40 matrices `Q8_ROW` de origen se re-codificaban byte a byte de forma identica. Tras la fusion, el cambio completo del LoRA esta presente en las matrices de 8 bits (ganancia ≈ 1,0) y alrededor del 70% en las BF16, la perdida habitual de cualquier fusion en bf16. El SHA-256 de la seccion 1 de la cabecera se actualizo y la comprobacion `--selfcheck --verify-hash` del motor pasa.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat oficial (`chat_template.jinja`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`) mediante el modulo de vision oficial Inkling-2-Mini-Vision.
- Razonamiento con niveles de esfuerzo configurables (`none`, `low`, `high`); este checkpoint esta optimizado para `none`.
- Uso de herramientas y llamadas a funciones dentro de bucles de agente, con reduccion medida del numero de llamadas y de tokens generados frente al modelo base.
- Ejecucion como backend de agentes de programacion (integracion probada con pi mediante la API Chat Completions).
- Capacidades de codigo y tareas de ingenieria de software evaluadas en Terminal-Bench 2.1 y SWE-bench Pro.
- Modelo "uncensored" (abliterated): se han eliminado los mecanismos de rechazo del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion autonomo en local: el adaptador esta entrenado especificamente para el agente pi con esfuerzo `none`, de modo que se puede apuntar un proveedor a `http://127.0.0.1:8081/v1` con `api: openai-completions` y dejar que el modelo resuelva tareas de terminal y edicion de codigo con menos llamadas a herramientas y menos tokens por tarea.
- Automatizacion de tareas de terminal y shell: con 98.304 tokens de contexto y entrenamiento en Terminal-Bench 2.1, el modelo puede mantener el estado de una sesion larga de comandos y ficheros sin perder el hilo.
- Resolucion de incidencias sobre repositorios (SWE-bench Pro): el modelo puede recibir un issue, explorar el codigo, aplicar un parche y verificar el resultado, con un 39% menos de llamadas a herramientas que el modelo base en las tareas que ambos resuelven.
- Asistente de desarrollo con entrada visual: gracias al modulo de vision, puede analizar capturas de pantalla de errores, diagramas de arquitectura o interfaces para generar codigo o diagnosticar fallos.
- Despliegue en estacion de trabajo con GPU de 16 GB: el empaquetado SQ-15 esta pensado para tarjetas de 16 GB con memoria del sistema como apoyo para expertos (probado en RTX 5060 Ti 16 GB + 62 GB de RAM), lo que permite un agente de codigo local sin depender de la nube.
- Generacion de contenido sin filtros de rechazo: al ser un modelo abliterated, es adecuado para investigacion sobre seguridad, red teaming o generacion de texto creativo sin restricciones de contenido, siempre dentro del marco legal aplicable.
- Evaluacion de tecnicas de fusion de LoRA: el repositorio incluye `tools/merge_lora_strata.py` y hashes verificables, por lo que sirve como referencia reproducible para fusionar adaptadores en formatos cuantizados de 8 bits sin perder el cambio.

## Benchmarks y rendimiento

No se han publicado resultados absolutos de benchmarks en la informacion disponible. El autor del adaptador solo reporta comparativas relativas frente al modelo base en las tareas que ambos resuelven:

| Metrica | Reduccion frente al modelo base |
|---|---|
| Llamadas a herramientas en Terminal-Bench 2.1 | 27% |
| Llamadas a herramientas en SWE-bench Pro | 39% |
| Tokens generados en Terminal-Bench 2.1 | 37% |
| Tokens generados en SWE-bench Pro | 47% |
| Precision | Igual que el modelo base (segun el autor del adaptador) |

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa 14,35 GB y el modulo de vision 0,64 GB; el empaquetado SQ-15 esta disenado para tarjetas de 16 GB, con los expertos pudiendo residir en memoria del sistema.
- Configuracion probada por el autor: RTX 5060 Ti de 16 GB con 62 GB de RAM del sistema, Strata 0.2.22 (motor Inkling 0.1.69) sobre Linux y `--max-context 98304`.
- GPU recomendadas: no hay datos para A100, H100 ni otras GPU de centro de datos; el unico entorno validado es una GPU consumer de 16 GB.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores con RAM del sistema suficiente para alojar expertos.
- Opciones de despliegue: exclusivamente el motor Strata, version 0.2.20 o posterior (las versiones anteriores del motor Inkling tienen un fallo conocido de lectura de prompt cuando los expertos estan en memoria del sistema). No es compatible con vLLM, llama.cpp, Ollama ni transformers.
- Latencia y throughput: no disponibles. La reduccion del 37-47% en tokens generados frente al modelo base implica un ahorro proporcional de tiempo en tareas de agente, pero no se publican cifras absolutas.
- Nota de configuracion: el nivel de razonamiento por defecto de Strata para Inkling es `low`; para usar este checkpoint segun su entrenamiento hay que fijar `reasoning_effort: none` por peticion o en la configuracion del servidor (en pi, nivel de pensamiento desactivado). La API Responses no esta soportada; usar Chat Completions.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-pi-preview-Strata (este) | no disponible (MoE, 24 capas) | 98.304 | `.strata` SQ-15 | Apache 2.0 | Adaptador de agente para esfuerzo `none` fusionado sobre la version uncensored |
| Inkling-2-Mini-Uncensored-pi-Strata | no disponible (MoE, 24 capas) | no disponible | `.strata` | Apache 2.0 | Repositorio hermano con el adaptador para esfuerzo `high` |
| RX5950XT/Inkling-2-Mini-Uncensored-Strata | no disponible (MoE, 24 capas) | no disponible | `.strata` SQ-15 | no disponible | Modelo base uncensored sin adaptador de agente |
| harness-hub/Inkling-2-Mini-pi-adapted-preview | no disponible (MoE, 24 capas) | no disponible | adaptador PEFT LoRA | no disponible | Adaptador pi para esfuerzo `none` sin fusionar ni uncensoring |
| thinkingmachines/Inkling-2-Mini | no disponible (MoE, 24 capas) | no disponible | no disponible | no disponible | Modelo base original, sin adaptador ni uncensoring |

## Limitaciones y advertencias

- Formato propietario: el archivo `.strata` v1.1 solo lo carga el motor Strata; no se puede usar con vLLM, llama.cpp, Ollama ni transformers.
- Nivel de razonamiento acoplado: el adaptador se entreno con esfuerzo `none`. Usarlo con el valor por defecto de Strata (`low`) o con otro nivel puede degradar el comportamiento para el que fue optimizado.
- Compatibilidad de API: el adaptador no se entreno con la API Responses; solo se ha probado con Chat Completions. En la configuracion de pi se recomienda `supportsDeveloperRole: false`, `supportsReasoningEffort: true` y `maxTokensField: "max_tokens"`.
- Version minima del motor: Strata 0.2.20 o posterior; las versiones anteriores tienen un fallo conocido de lectura de prompt con expertos en memoria del sistema.
- Riesgo de alucinacion: no hay evaluaciones de fiabilidad publicadas; al ser un modelo abliterated, la eliminacion de mecanismos de rechazo puede aumentar la generacion de contenido incorrecto o inseguro sin aviso.
- Sesgos: no disponibles en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados.
- Uso comercial: la licencia Apache 2.0 lo permite, pero los modelos base intermedios (RX5950XT y harness-hub) no declaran licencia en la informacion disponible, por lo que conviene verificar la cadena de licencias antes de un despliegue comercial.
- Perdida de fusion: en las matrices BF16 solo sobrevive aproximadamente el 70% del cambio del LoRA, la perdida habitual de una fusion en bf16.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad.
- El modulo de vision es el oficial sin cambios; no se ha entrenado ni ajustado para este adaptador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/paralaif/Inkling-2-Mini-Uncensored-pi-preview-Strata
- Repositorio hermano (adaptador para esfuerzo `high`): https://huggingface.co/paralaif/Inkling-2-Mini-Uncensored-pi-Strata
- Modelo base uncensored: https://huggingface.co/RX5950XT/Inkling-2-Mini-Uncensored-Strata
- Adaptador pi sin fusionar: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version uncensored de referencia: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Motor Strata: https://github.com/Niko1221/Strata
- Agente pi: https://github.com/earendil-works/pi
