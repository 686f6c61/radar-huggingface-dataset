# staccs/DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF

## Resumen

Esta ficha describe una cuantizacion GGUF del modelo DeepSeek-V4.1-Flash-1017 en su variante abliterated (sin direccion de rechazo), publicada por el usuario staccs bajo el nombre `DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF`. El modelo base es `rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated`, una version modificada de un modelo de la familia DeepSeek V4.1 Flash con arquitectura Mixture of Experts (MoE), segun las etiquetas del repositorio. El paquete pesa 319,8 GB en total y contiene un unico archivo de pesos de 103,43 GB (96,3 GiB).

La relevancia de esta publicacion es fundamentalmente tecnica: introduce un esquema de cuantizacion propio denominado "lecore VQ" (vector quantization) con calibracion `vq11cal`, y documenta metricas de fidelidad frente al modelo fuente (perplejidad, KL, acuerdo top-1). No es un modelo nuevo en sentido estricto, sino un artefacto de cuantizacion experimental que requiere un servidor especifico (`ds4-server` de staccs/ds4-winhip) y shards adicionales de Engram de aproximadamente 203 GB, por lo que no funciona en llama.cpp estandar.

El contexto de uso es muy restringido: el autor indica que solo se ejecuta en Windows con GPU Radeon 8060S (gfx1151, HIP) y 128 GB de memoria unificada, con un rendimiento medido de 135-190 tok/s en prefill y 14-17 tok/s en decodificacion. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun etiquetas del repo |
| Parametros totales | 106.804.403.562 (106,8 mil millones, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa 2k y 16k como referencias) |
| Tipos de cuantizacion | lecore-vq11cal (vector quantization calibrada); lecore VQ |
| Idiomas soportados | en (ingles, segun metadatos del modelo base) |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico archivo de 103,43 GB / 96,3 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de la familia DeepSeek V4.1 Flash, con 106,8 mil millones de parametros totales segun los metadatos del Hub. La variante "abliterated" implica una modificacion de los pesos para eliminar la direccion de rechazo, un procedimiento habitual en modelos "uncensored" que altera las capas de atencion o MLP responsables de negativas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de este repositorio concreto es el esquema de cuantizacion "lecore VQ" con calibracion `vq11cal`, que emplea cuantizacion vectorial en lugar de cuantizacion escalar por bloque. El autor reporta metricas de fidelidad frente al modelo fuente sin cuantizar sobre WikiText-2: perplejidad 2,821 a 2k de contexto y 2,950 a 16k; KL medio de 0,592 y 0,591 respectivamente; acuerdo top-1 del 80,5% (2k) y 78,4% (16k). Tambien documenta metricas de "masa basura" en tokens reservados (1,91e-07 de media a 2k) y "masa de escape" fuera del top-50 del modelo fuente (0,0340 a 2k). El autor advierte que el modelo requiere shards Engram adicionales de aproximadamente 203 GB y un servidor propietario (`ds4-server`), y que no es compatible con llama.cpp estandar.

## Capacidades

- Generacion de texto en ingles, con modo de razonamiento (thinking) que el autor recomienda desactivar para uso en agentes.
- Capacidad de tool calling y function calling, segun la seccion de uso con Hermes Agent y la configuracion de `reasoning_effort: "none"` o `thinking: {"type":"disabled"}`.
- Uso en agentes multi-paso: el autor menciona turnos largos de herramientas y advierte sobre bucles deterministas con decodificacion greedy en esos escenarios.
- Variante "abliterated" (sin rechazo), orientada a respuestas sin filtros de contenido.
- No se documentan capacidades de vision, audio ni multilingues mas alla del ingles.
- Compatibilidad con API compatible con OpenAI a traves de `ds4-server` en `http://127.0.0.1:8008/v1`.

## Casos de uso

- Servicio local de generacion de texto en ingles sobre hardware de escritorio con GPU Radeon 8060S y 128 GB de memoria unificada: el autor documenta un servidor HIP nativo que expone una API compatible con OpenAI, adecuado para experimentacion en un unico equipo.
- Agentes autonomos con tool calling: el modelo soporta function calling y el autor proporciona configuracion para Hermes Agent con el modo de razonamiento desactivado, lo que encaja en flujos de agente que no requieren cadena de pensamiento explicita.
- Evaluacion de esquemas de cuantizacion vectorial: el repositorio incluye metricas detalladas (perplejidad, KL, acuerdo top-1, masa en tokens reservados) que lo convierten en un banco de pruebas para investigar cuantizacion VQ en modelos MoE de gran tamano.
- Investigacion sobre modelos "abliterated": util para estudiar el efecto de eliminar la direccion de rechazo en modelos MoE y comparar comportamiento con la version original.
- Replay y depuracion de peticiones: la variable `DS4_DUMP_REQUESTS` permite volcar cada cuerpo de peticion a disco para reproducir conversaciones, lo que sirve en entornos de analisis de fallos de agentes.
- Experimentacion con decodificacion especulativa o comparativa de muestreo: el autor documenta ajustes recomendados (temperatura 0,6, top_p 0,95, min_p 0,05) y advierte sobre "word salad" con temperatura 1,0 sin truncamiento en prompts de 14k o mas, lo que permite estudiar el impacto del muestreo en contextos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo proporciona metricas de fidelidad de la cuantizacion frente al modelo fuente:

| Metrica | 2k contexto | 16k contexto |
|---|---:|---:|
| Perplejidad (WikiText-2) | 2,821 | 2,950 |
| KL medio vs fuente | 0,592 | 0,591 |
| KL mediana vs fuente | 0,046 | 0,093 |
| Acuerdo top-1 con fuente | 80,5% | 78,4% |
| Masa basura en ids reservados (media) | 1,91e-07 | 2,46e-07 |
| Masa basura en ids reservados (max) | 8,34e-05 | 8,92e-05 |
| Masa de escape fuera del top-50 fuente | 0,0340 | 0,0315 |
| Jaccard del conjunto top-p 0,95 vs fuente | 0,683 | 0,624 |

Como referencia, el autor cita una compilacion anterior sin calibrar (`lecore-vq10sh12`) con perplejidad 3,615, KL medio 0,797, KL mediana 0,195 y acuerdo top-1 del 74,5% a 2k.

## Requisitos de hardware

- VRAM estimada para inferencia: 96,3 GiB solo de pesos en la cuantizacion `lecore-vq11cal`, mas aproximadamente 203 GB de shards Engram adicionales. El autor indica que no cabe en 24 GB ni en 36 GB, y que si cabe en 128 GB de memoria unificada (Strix Halo / Radeon 8060S).
- GPU recomendadas: el unico hardware medido y soportado es Radeon 8060S (gfx1151) con HIP SDK 7.2 y 128 GB de memoria unificada. Los loaders para ROCm, MLX y MPS (TensorFold) estan en PR abiertos y aun no han generado tokens.
- Cabe en consumer GPU: no en GPUs de consumo con 24 GB o 36 GB; si en plataformas con 128 GB de memoria unificada.
- Opciones de despliegue: `ds4-server` de `staccs/ds4-winhip` (Windows, HIP nativo). No es compatible con llama.cpp estandar. La API es compatible con OpenAI en `http://127.0.0.1:8008/v1`.
- Latencia y throughput estimados: prefill 135-190 tok/s (prompts reales de agente frente a sinteticos), decodificacion 14-17 tok/s, medidos sobre la compilacion anterior `vq10sh12` en Radeon 8060S. La carga tarda unos 6 minutos hasta la primera respuesta; la primera peticion paga aproximadamente 110 s de warm-up de kernel y grafo. Se sirve una peticion a la vez; la segunda queda en cola.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF | 106,8 mil millones (MoE) | no disponible | PPL 2,821 (2k), top-1 80,5% vs fuente | MIT | GGUF, requiere ds4-server |
| rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated | no disponible | no disponible | modelo fuente sin cuantizar | no disponible | Hugging Face |
| staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF | 106,8 mil millones (MoE) | no disponible | PPL 3,615, top-1 74,5% (2k) | no disponible | GGUF, compilacion anterior |

## Limitaciones y advertencias

- La cuantizacion es experimental: el autor marca el estado como "open bake" y advierte que el "circuito" no esta probado en los pesos de este commit.
- Requiere shards Engram adicionales de aproximadamente 203 GB y un servidor propietario (`ds4-server`); no funciona en llama.cpp estandar ni en herramientas habituales de despliegue.
- Los loaders para ROCm, MLX y MPS estan en PR abiertos y no han generado ningun token todavia.
- Riesgo de alucinacion y de degradacion en contextos largos: el autor documenta "word salad" con temperatura 1,0 sin truncamiento en prompts de 14k o mas, y bucles deterministas con decodificacion greedy en turnos largos de herramientas.
- El modelo base es "abliterated" (sin direccion de rechazo), lo que implica ausencia de filtros de seguridad y riesgos de contenido inapropiado en produccion.
- Idioma limitado al ingles segun los metadatos; no se documentan capacidades multilingues.
- La licencia MIT figura en los metadatos, pero el modelo base y los pesos derivados pueden estar sujetos a terminos adicionales no detallados en la informacion disponible.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` sin manifiesto asociado, lo que el autor senala como un estado incompleto del "circuito".
- Se sirve una sola peticion a la vez; la segunda queda en cola, lo que limita el uso en produccion concurrente.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF
- Modelo base: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated
- Compilacion anterior: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Servidor: https://huggingface.co/staccs/ds4-winhip
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor: https://fullstacc.fun
