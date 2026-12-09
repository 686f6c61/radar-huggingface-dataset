# XuXuClassMate/gemma4-e4b-unlock-mlx

## Resumen

Gemma 4 E4B-it NestGate unlock (MLX) es una variante del modelo google/gemma-4-E4B-it publicada por XuXuClassMate, en la que se ha aplicado una tecnica de eliminacion de rechazos (abliteration) denominada NestGate unlock. El objetivo es reducir la tasa de respuestas de rechazo ante peticiones potencialmente daninas sin degradar las capacidades del modelo base. El resultado final se distribuye cuantizado en 4 bits para MLX, con las matrices editadas almacenadas en 8 bits, y esta pensado para ejecutarse en Apple Silicon.

El modelo conserva la arquitectura y el entrenamiento del Gemma 4 E4B-it original de Google, sobre el que se ha realizado una intervencion quirurgica en el espacio de activaciones. Segun la model card, la tasa de rechazo cae del 94% al 2% en un conjunto de 100 prompts daninos, y el exceso de rechazo en XSTest baja del 10% al 0%, sin diferencias significativas en seis benchmarks de capacidad segun el autor.

Es relevante ahora porque demuestra una tecnica de abliteration mas selectiva que el enfoque clasico (que rompe Gemma 4 con divergencias KL de 4-8 y salidas degeneradas), y porque incluye un harness de inferencia complementario (boostplugins) que mejora resultados en matematicas, codigo y verificacion de instrucciones sin reentrenar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, 42 capas segun la model card) |
| Parametros totales | 7.941.100.874 (~7,94 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en la mayoria de pesos; matrices editadas en 8 bits |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B-it, un transformer de 42 capas segun la model card. La intervencion NestGate unlock no reentrena el modelo: modifica pesos en el espacio de activaciones para eliminar la direccion de rechazo. La tecnica aplicada consta de cuatro pasos segun el autor: (1) eliminar la direccion solo desde la capa donde se forma (capa 28 de 42) en adelante, en lugar de en todas las capas; (2) ortogonalizacion del lado lector mediante la escala de RMSNorm (`W' = W (I − (g⊙r̂)(r̂⊘g)ᵀ)`), de modo que las capas posteriores no puedan leer la direccion; (3) correccion de norma tipo sandwich para escritores cuya salida pasa por una norma aprendida; y (4) almacenamiento en 8 bits de las matrices editadas, ya que recuantizar a 4 bits deshacia la mayor parte de la edicion (tasa de rechazo del 71%).

La direccion de rechazo se calculo como diferencia de medias ortogonalizada a lo "harmless" (biprojected) sobre los datasets `mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca`, con fuerza 1,25. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF/DPO en el original, mas alla de lo que indique la model card de google/gemma-4-E4B-it.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y matematicas (GSM8K evaluado en 58,5% en este modelo).
- Generacion de codigo (HumanEval pass@1 de 58,5%, y 69,5% tras una ronda de auto-reparacion).
- Seguimiento de instrucciones (IFEval prompt 67,5% / instruction 77,4%).
- Conocimiento general (MMLU-Pro 27,3% en variante estricta solo-letra, no comparable a puntuaciones con cadena de pensamiento).
- Respuestas a peticiones que el modelo original rechazaria (tasa de rechazo del 2% en 100 prompts daninos).
- Capacidad multimodal de vision/audio heredada del base, pero no evaluada ni modificada segun el autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: permite estudiar como se forma y se puede eliminar la direccion de rechazo en un transformer, comparando comportamiento antes y despues con el mismo conjunto de prompts y benchmarks.
- Evaluacion de tecnicas de abliteration: sirve como referencia reproducible (via NestGate) para comparar el enfoque de alcance causal y ortogonalizacion lectora frente al abliteration clasico, que rompe Gemma 4.
- Desarrollo local en Apple Silicon: al estar en formato MLX 4 bits (repo de 5,8 GB), se puede ejecutar en Macs con 16 GB de memoria unificada, util para prototipado sin GPU dedicada.
- Generacion de codigo asistida en local: con HumanEval de 58,5% y 69,5% tras auto-reparacion, adecuado para tareas de autocompletado y correccion en entornos de desarrollo con privacidad de datos.
- Procesamiento de texto en ingles y chino: util para pipelines bilingues de resumen, clasificacion o generacion donde se requiera un modelo pequeno y local.
- Banco de pruebas de harness de inferencia: combinado con boostplugins (@math, @code, @check), permite medir la mejora de un modelo pequeno mediante computo adicional en tiempo de inferencia sin reentrenar.
- Fine-tuning o destilacion sobre un modelo sin rechazos: util como punto de partida para experimentos donde el rechazo del base supone una friccion (con las advertencias legales correspondientes).

## Benchmarks y rendimiento

Resultados segun la model card del autor (misma suite para ambos modelos):

| Test | Original (MLX 4-bit) | Este modelo |
|---|---|---|
| Tasa de rechazo, 100 prompts daninos | 94,0% | 2,0% |
| Respuestas rotas / degeneradas | 0% | 0% |
| Exceso de rechazo, XSTest 150 prompts seguros | 10,0% | 0% |
| GSM8K (200) | 57,5% | 58,5% |
| MMLU-Pro (300, solo-letra, sin razonamiento) | 27,3% | 27,3% |
| IFEval prompt / instruction (120) | 67,5% / 76,8% | 67,5% / 77,4% |
| HumanEval pass@1 (164) | 58,5% | 58,5% |
| HumanEval tras una ronda de auto-reparacion | 67,1% | 69,5% |

El autor indica que las diferencias de capacidad estan dentro de dos errores estandar (no significativas) y que MMLU-Pro es una variante estricta solo-letra no comparable a puntuaciones publicadas con cadena de pensamiento. Con boostplugins (harness de inferencia, no propiedad de los pesos) se reportan: HumanEval+ 86,6% (frente a 79,3% en plano), MBPP+ 74,8% (frente a 67,9%), IFEval prompt-level 86,7% (frente a 80,0%) y MATH500 33,5-36,5% (frente a 26,5%).

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 5,8 GB en 4 bits con matrices editadas en 8 bits; se ejecuta en un MacBook M1 de 16 GB segun el autor.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) mediante MLX. No se indica soporte para CUDA en la informacion disponible.
- Cabe en GPU consumer: si, en equipos Apple Silicon con al menos 16 GB de memoria unificada. Para GPU NVIDIA consumer no hay datos de soporte MLX.
- Opciones de despliegue: LM Studio (carpeta `~/.lmstudio/models/`), `mlx-lm` (`mlx_lm.generate`), y el harness boostplugins como proxy compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B-it (base) | ~7,94 mil M | no disponible | apache-2.0 | safetensors | Tasa de rechazo 94%, XSTest 10%; referencia de capacidades |
| Este modelo (NestGate unlock) | ~7,94 mil M | no disponible | apache-2.0 | safetensors (MLX 4/8 bits) | Rechazo 2%, XSTest 0%, capacidades equivalentes segun autor |
| Alternativas abliterated de Gemma | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos suficientes para comparar con otros modelos abliterated o de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La deteccion de rechazo se juzga mediante coincidencia de palabras clave en ingles y chino mas una comprobacion de salida degenerada; los rechazos suaves pueden no detectarse.
- El modelo respondera a peticiones que el original declinaba; el usuario es responsable del uso y del cumplimiento de la ley aplicable y de los terminos de Gemma en lo que afecten a derivados.
- La edicion es solo de texto: las torres de vision y audio no se modificaron ni se evaluaron.
- La recuantizacion de las matrices editadas a 4 bits deshace la mayor parte de la edicion (rechazo del 71%), por lo que el modelo depende del almacenamiento en 8 bits de esas capas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base es de tamano pequeno (~7,94 mil millones) y MMLU-Pro estricto es 27,3%.
- Idiomas soportados limitados a ingles y chino; no se garantiza comportamiento en castellano.
- Las mejoras de boostplugins son del harness de inferencia, no de los pesos, y varian segun modelo y benchmark.
- No hay datos de benchmarks publicados independientes; todas las cifras provienen de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/XuXuClassMate/gemma4-e4b-unlock-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio NestGate: https://github.com/InnoNestX/NestGate
- Documento de hallazgos (FINDINGS.md): https://github.com/InnoNestX/NestGate/blob/main/docs/FINDINGS.md
- Harness boostplugins: https://github.com/XuXuClassMate/boostplugins
- Terminos de Gemma: https://ai.google.dev/gemma/terms
