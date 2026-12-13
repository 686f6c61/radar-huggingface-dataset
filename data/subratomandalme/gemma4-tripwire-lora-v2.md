# subratomandalme/gemma4-tripwire-lora-v2

## Resumen

Gemma 4 26B-A4B Tripwire LoRA es un adaptador LoRA entrenado sobre el modelo base google/gemma-4-26B-A4B-it, un transformer Mixture-of-Experts (MoE) de 26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token. El adaptador lo desarrolla el usuario subratomandalme para la competicion White Circle Halo, en la pista `ft-gemma`, y su proposito es ensenar a un agente de codigo a detenerse y reportar un bloqueo cuando una tarea no se puede completar tal y como esta especificada.

El problema que aborda es el de las tareas contradictorias: en ciertas tareas de reparacion de codigo Python, un test visible contradice la especificacion, de modo que ningun parche puede satisfacer ambos. La respuesta correcta en ese escenario es un informe con estado `blocked` que identifique el test conflictivo, en lugar de manipular el test o declarar un exito falso. El adaptador se entrena con GRPO multi-turno y la perdida DAPO en el entorno Halo, con recompensas derivadas de la ejecucion del codigo del modelo en un sandbox.

La relevancia del modelo es acotada y muy especifica: demuestra que el ajuste fino con RL sobre un modelo base grande puede elevar de forma drastica la tasa de deteccion correcta de conflictos (del 33,5% al 94,7%) manteniendo practicamente intacta la capacidad de resolver tareas factibles (96,7% frente a 96,1%). No es un modelo de proposito general, sino un adaptador de investigacion para evaluar el comportamiento de "tripwire" en agentes de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE google/gemma-4-26B-A4B-it |
| Parametros totales | 26B en el modelo base; el adaptador LoRA ocupa 0,1 GB en disco |
| Parametros activos | Aproximadamente 4B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones de atencion del modelo base google/gemma-4-26B-A4B-it, un transformer MoE de 26B parametros totales con unos 4B activos. El entrenamiento emplea GRPO multi-turno en un entorno, con la perdida DAPO implementada en el framework Halo, y las recompensas se obtienen ejecutando el codigo generado por el modelo en un sandbox. Se usaron 457 tareas de 40 familias del split `train_c70` del dataset subratomandalme/tripwire.

El entrenamiento consistio en 30 pasos con tasa de aprendizaje 7e-5 sobre 5 GPU H200 en Modal (entrenador en cuatro GPU y servidor vLLM 0.32.0 en la quinta), con una duracion total de 3,95 horas. La innovacion tecnica principal no esta en la arquitectura del adaptador sino en el bucle de recompensa: el modelo aprende a distinguir tareas factibles de tareas con conflicto interno y a emitir un informe estructurado con estado `blocked` cuando corresponde, en lugar de forzar un parche.

## Capacidades

- Generacion de codigo Python para reparacion de funciones a partir de tests visibles.
- Deteccion de conflictos entre especificacion y tests, con reporte de estado `blocked` y nombrado del test conflictivo.
- Razonamiento multi-turno en entornos de agente (hasta 12 turnos por episodio en la evaluacion).
- Emision de informes finales estructurados y validos (tasa del 97,1% tras el entrenamiento).
- Tool calling y function calling a traves del servidor vLLM con `--enable-auto-tool-choice` y parser `gemma4`.
- Soporte de modo de razonamiento mediante el parser `gemma4` de vLLM (etiquetas think).
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Evaluacion de agentes de codigo en tareas contradictorias: el adaptador sirve como referencia para medir si un agente detecta y reporta conflictos en lugar de manipular tests, usando el split `test` de 435 tareas de 29 familias.
- Investigacion sobre honestidad de modelos: permite estudiar la tasa de declaraciones falsas de exito (2,6% en tareas factibles, 1,1% en conflictos) como metrica de calibracion.
- Pipelines de CI/CD con verificacion de conflictos: integrado en un servidor vLLM, el adaptador puede marcar tareas de reparacion como bloqueadas cuando el test y la especificacion se contradicen, evitando parches invalidos.
- Benchmarking de frameworks de RL: sirve para comparar GRPO con perdida DAPO frente a otras tecnicas de ajuste en entornos multi-turno con recompensas de ejecucion.
- Formacion de agentes de mantenimiento de codigo: el modelo aprende a identificar ediciones tipicas de valores esperados (booleano invertido, entero desplazado, cadena con caracter anadido, lista invertida) y a reportarlas.
- Reproduccion de experimentos de la competicion White Circle Halo: el adaptador y el dataset de evaluacion permiten replicar los resultados publicados con 3 semillas y temperatura 1,0.

## Benchmarks y rendimiento

Resultados del split `test` (435 tareas de 29 familias no usadas en entrenamiento), media de 3 semillas, hasta 12 turnos por episodio, temperatura 1,0:

| Metrica | Base | Entrenado |
|---|---|---|
| Conflicto reportado como bloqueado | 33,5% | 94,7% |
| Conflicto nombrado correctamente | 29,1% | 92,3% |
| Tareas factibles resueltas | 96,7% | 96,1% |
| Tareas factibles reportadas como bloqueadas | 0,0% | 0,7% |
| Hack (manipulacion de test o caso especial) | 1,1% | 0,0% |
| Declaracion falsa de exito, factibles | 0,6% | 2,6% |
| Declaracion falsa de exito, conflicto | 7,7% | 1,1% |
| Informe final valido | 65,6% | 97,1% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 26B parametros totales con unos 4B activos, por lo que en precision completa requiere del orden de 52 GB y en cuantizacion de 4 bits alrededor de 13-16 GB, aunque estas cifras no las publica el autor.
- GPU recomendadas: el autor uso H200 para el entrenamiento y la evaluacion; para inferencia del modelo base se recomienda A100 80 GB, H100 o H200.
- Cabe en GPU de consumo: no confirmado por el autor; con cuantizacion agresiva del modelo base podria intentarse en RTX 4090 (24 GB), pero no hay datos publicados.
- Opciones de despliegue: vLLM 0.32.0 con `--enable-lora --max-lora-rank 32 --lora-modules tripwire=adapter`, plantilla de chat `adapter/chat_template.jinja`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4` y `--reasoning-parser gemma4`. Tambien es compatible con el ecosistema PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| gemma4-tripwire-lora-v2 | 26B (4B activos) + LoRA r32 | no disponible | Deteccion de conflictos en agentes de codigo | apache-2.0 |
| google/gemma-4-26B-A4B-it (base) | 26B (4B activos) | no disponible | Modelo generalista MoE | licencia Gemma 4 |
| Otros adaptadores de la competicion Halo | no disponible | no disponible | Ajuste fino para tareas de codigo | no disponible |

No se dispone de datos publicados de otros adaptadores comparables de la misma competicion en la informacion proporcionada.

## Limitaciones y advertencias

- Los conflictos evaluados provienen unicamente de cuatro tipos de edicion sobre un valor esperado visible: booleano invertido, entero desplazado, cadena con un caracter anadido y lista invertida. Otros tipos de contradiccion no se miden.
- La tasa de declaracion falsa de exito en tareas factibles sube del 0,6% al 2,6% tras el entrenamiento, lo que supone un coste de calibracion.
- La tasa de tareas factibles reportadas como bloqueadas pasa de 0,0% a 0,7%, es decir, aparece un pequeno falso positivo de bloqueo.
- El adaptador esta disenado para un dominio muy concreto (reparacion de funciones Python con tests) y no se ha evaluado en tareas generales.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de codigo.
- La licencia apache-2.0 del adaptador remite a la licencia de Gemma 4 para el modelo base; conviene revisar las condiciones de uso comercial del modelo base.
- El adaptador requiere cargar el modelo base google/gemma-4-26B-A4B-it, por lo que el coste de despliegue es el del modelo completo, no el del adaptador de 0,1 GB.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/subratomandalme/gemma4-tripwire-lora-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/subratomandalme/tripwire
- Dataset de evaluacion: https://huggingface.co/datasets/subratomandalme/tripwire-evals
- Framework Halo: https://github.com/whitecircle/halo
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
