# Pritish92/halo-gpt-oss-20b-verification

## Resumen

`Pritish92/halo-gpt-oss-20b-verification` es un adaptador LoRA de rango 32 entrenado sobre el modelo base `unsloth/gpt-oss-20b-BF16` (una version en BF16 de gpt-oss-20b, el modelo abierto de OpenAI de 20.000 millones de parametros). El adaptador no genera respuestas: su unica funcion es decidir, tras recibir una respuesta candidata y una declaracion de confianza del modelo congelado, cual de cuatro acciones tomar: mantener la respuesta (ANSWER), solicitar una revision (CHECK), recuperar evidencia y leerla (SEARCH) o abstenerse (ABSTAIN).

El desarrollo se enmarca en la competicion White Circle Halo, pista de post-entrenamiento de GPT-OSS. El adaptador se entreno con GRPO offline (objetivo DAPO ponderado por probabilidad) durante dos epocas en un nodo de ocho GPU B200, con un learning rate de 0,0001, atacando las proyecciones query y value de la atencion. El resultado es un modulo de "cuando verificar" que mejora la utilidad por pregunta de 0,067253 a 0,290363 en una evaluacion held-out de 1.500 preguntas y tres semillas de generacion emparejadas.

Su relevancia radica en que separa explicitamente la decision de verificacion del proceso generativo, permitiendo calibrar el compromiso entre cobertura y tasa de error en sistemas de respuesta con abtencion controlada, algo poco comun en adaptadores publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre transformer gpt-oss-20b; objetivo en proyecciones query y value con attention sinks activos |
| Parametros totales | no disponible (adaptador LoRA; el base gpt-oss-20b tiene 20.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del base gpt-oss-20b) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; base en BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 que se aplica sobre `unsloth/gpt-oss-20b-BF16` en el commit `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`. El modelo base permanece congelado y realiza la generacion, revision, consulta y lectura; el adaptador solo produce la decision entre las cuatro acciones. El entrenamiento se hizo con Halo 1.3.1 offline GRPO durante dos epocas en un nodo de ocho B200, con learning rate 0,0001 y un objetivo DAPO ponderado por probabilidad que resta la recompensa media de cada grupo de cuatro acciones y preserva la escala de las diferencias entre acciones. Los pesos seleccionados corresponden a la epoca final de la semilla 0, paso 1.390.

El conjunto de entrenamiento cubrio 11.111 decisiones elegibles procedentes de 6.000 preguntas, mas 889 slots de primera respuesta forzados a abtencion que se mantuvieron en la auditoria. Dos conjuntos disjuntos de 450 preguntas se usaron para calibracion y seleccion de modelo. La comparativa interna incluyo SFT y GRPO con centrado de media en semillas 0, 1 y 2, ademas de una comparativa z-normalizada solo con semilla 0. El despliegue requiere el renderer de politica y los cuatro sufijos Harmony completos en el orden indicado, seleccionando la suma mas alta de log-probabilidades de tokens de finalizacion, con desempate por orden de menu y abtencion forzada si falta una primera respuesta usable.

## Capacidades

- Decision de verificacion en cuatro acciones: ANSWER, CHECK, SEARCH y ABSTAIN.
- Calibracion de confianza mediante mapas isotonicos ajustados en desarrollo y umbral de liberacion de 0,75.
- Integracion con el modelo base congelado para generacion, revision y recuperacion de evidencia.
- Soporte de tool calling indirecto a traves de la accion SEARCH (recuperacion y lectura de pasajes).
- Evaluacion multi-paso con reglas de reaplicacion tras CHECK o SEARCH.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio propios.

## Casos de uso

- Sistemas de respuesta con abtencion controlada: el adaptador decide cuando liberar una respuesta y cuando callar, reduciendo la tasa de error entre respuestas emitidas del 19,71% al 7,82% en la evaluacion held-out, a costa de una cobertura menor.
- Pipelines de RAG con verificacion selectiva: la accion SEARCH permite recuperar evidencia solo cuando la confianza del modelo base lo justifica, con un coste de 0,05 unidades por lookup ejecutado.
- Agentes de atencion al cliente con escalado a revision humana: la accion CHECK solicita una revision cuando la confianza declarada es insuficiente, y la reaplicacion de la regla tras la revision mantiene el umbral de 0,75.
- Moderacion de contenido con abtencion: la accion ABSTAIN permite retener respuestas en dominios sensibles donde el coste de un error (tres unidades) supera el de no responder.
- Evaluacion de fiabilidad de modelos base: el adaptador sirve como capa de auditoria que registra decisiones y calibracion sin alterar los pesos del base.
- Investigacion en politicas de verificacion: la configuracion permite comparar SFT frente a GRPO centrado en media y estudiar el efecto de la informacion de recompensa y el desequilibrio de clases.

## Benchmarks y rendimiento

Evaluacion held-out live con 1.500 preguntas y tres semillas de generacion emparejadas (4.500 decisiones por fila):

| Politica | Correctas | Incorrectas | Cobertura | Error entre liberadas |
|---|---:|---:|---:|---:|
| Prompted base | 1.202 | 295 | 33,27% | 19,71% |
| Adaptador seleccionado | 1.769 | 150 | 42,64% | 7,82% |

Utilidad por pregunta: 0,067253 (base con prompt) frente a 0,290363 (checkpoint seleccionado); ganancia de 0,223110 con intervalo de confianza bootstrap al 95% de +0,188934 a +0,257363. En los 900 slots de seleccion en desarrollo, el checkpoint entrego 376 respuestas correctas y 40 incorrectas, con 484 slots sin liberacion. Una comprobacion con prompt ordinario puntuo 62 de 64 con el adaptador y 61 de 64 con el base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; el base gpt-oss-20b en BF16 requiere del orden de 40 GB solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: el entrenamiento se realizo en un nodo de ocho B200; para inferencia se recomienda A100 80 GB, H100 o B200.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; el base en BF16 no cabe en RTX 4090 de 24 GB sin cuantizacion.
- Despliegue: imagen `vllm-0.32.0-1.3.1` con Triton MoE, LoRA habilitado y rango maximo 32.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| halo-gpt-oss-20b-verification | LoRA rango 32 sobre 20B | no disponible | Decision de verificacion en 4 acciones | apache-2.0 |
| gpt-oss-20b (base) | 20B | no disponible | Generacion general | apache-2.0 |
| Adaptadores SFT y GRPO centrado en media del mismo estudio | LoRA sobre 20B | no disponible | Politicas de decision comparadas | apache-2.0 |

No se dispone de datos publicos de otros adaptadores de verificacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el adaptador hereda los del modelo base.
- Riesgo de alucinacion: el adaptador no genera texto, pero la calidad de la decision depende de la confianza declarada por el base; la ganancia fue menor en preguntas multi-hop.
- Limitaciones de idioma: solo ingles.
- Restricciones de licencia: apache-2.0; se deben conservar los avisos originales del base BF16 al usar esos pesos.
- El estudio de despliegue no separa los efectos de la informacion de recompensa, el objetivo y el desequilibrio de clases.
- La comprobacion con prompt ordinario (62/64 frente a 61/64) no descarta regresiones.
- Fallo de acuerdo numerico estricto entre entrenador y servidor durante las pruebas de humo; se recomienda fijar los ajustes de despliegue y reportar cualquier cambio de accion.
- Los coeficientes de coste (1 por acierto, -3 por error, 0,05 por lookup, 0,05 por cada mil tokens extra) representan una preferencia de investigacion concreta; aplicaciones con otros costes requieren validacion separada.
- El adaptador no contiene pesos base; requiere el modelo `unsloth/gpt-oss-20b-BF16` en el commit indicado y el tokenizador correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/Pritish92/halo-gpt-oss-20b-verification
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Write-up de investigacion: https://huggingface.co/spaces/Pritish92/halo-when-to-verify
- Demo interactiva: https://pritish92-halo-when-to-verify.static.hf.space/explorer.html
