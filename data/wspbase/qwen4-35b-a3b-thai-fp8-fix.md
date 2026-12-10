# wspbase/qwen4-35b-a3b-thai-fp8-fix

## Resumen

`wspbase/qwen4-35b-a3b-thai-fp8-fix` es un parche de pesos de bajo rango (rank-3) que corrige la fuga de alfabetos extranjeros en la generacion de texto en tailandes del modelo `Qwen/Qwen4-35B-A3B-FP8`. Lo desarrolla el usuario wspbase a partir del trabajo original de Sarawoot Kongyoung (repositorio `9meo/Qwen4-35B-A3B-TH-FP8`), aplicando una edicion de rango 3 sobre el tensor `lm_head.weight` mediante la herramienta Wisp de Centillex Labs. El problema que resuelve es concreto: el modelo base, pese a su buen rendimiento en tailandes, tiende a filtrar caracteres de otros alfabetos (chino, latin, cirilico) en respuestas tailandesas, lo que degrada la calidad percibida en produccion.

La relevancia de esta publicacion es metodologica ademas de practica: demuestra que una correccion de comportamiento a nivel de tokenizador/salida puede empaquetarse en ~3,0 MB en lugar de los ~35 GB del modelo completo (unas 11.600 veces mas pequeno), mediante una descomposicion de rango bajo de la diferencia de pesos. El modelo subyacente es un MoE de 35.000 millones de parametros totales con 3.000 millones activos (denominacion A3B), en formato FP8, con licencia Apache 2.0 y soporte de tailandes e ingles.

La ficha describe el parche y el modelo base en conjunto, ya que el parche no es autonomo: requiere el modelo base para funcionar. No se dispone de informacion sobre arquitectura interna detallada del base mas alla de su naturaleza MoE ni de sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); el parche es una edicion de rango 3 sobre `lm_head.weight` |
| Parametros totales | 35.000 millones (modelo base, segun denominacion 35B); el parche pesa ~3,0 MB |
| Parametros activos | 3.000 millones (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El base se distribuye en FP8; el parche se aplica sobre el y produce pesos en bfloat16 reconstruidos; no se detallan otras cuantizaciones |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (parche); el base en safetensors FP8 con 33 shards |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B-FP8` es un transformer con mezcla de expertos de 35.000 millones de parametros totales y 3.000 millones activos por token, distribuido en formato FP8. El parche `wspflow` actua exclusivamente sobre un unico tensor: `lm_head.weight`, de forma `BF16 [248320, 2048]`, ubicado en el shard `model-00032-of-00033.safetensors`. Los otros 32 shards son byte-identicos al base.

La tecnica aplicada consiste en factorizar la diferencia de pesos `dW = W_editado - W_base` y comprobar que tiene estructura de rango 3 exacta, con valores singulares dominantes de 86,98, 14,28 y 10,86 frente a los siguientes de 0,09, 0,08 y 0,07. La reconstruccion `(W_base + U @ diag(S) @ Vt).to(bfloat16)` sobre los 508.559.360 elementos escalares alcanza un 87,90 % de coincidencia exacta en bf16, un 97,46 % dentro de 1 ULP de bf16 y un error L2 relativo del 0,295 % (error absoluto maximo de 9,77e-4, atribuido al redondeo bf16). No se dispone de informacion sobre los datos de entrenamiento del modelo base ni sobre si hubo RLHF o DPO; la correccion del parche no implica reentrenamiento, sino una edicion directa en el espacio de pesos.

## Capacidades

- Generacion de texto en tailandes e ingles con reduccion drastica de la fuga de alfabetos extranjeros (del 72,96 % al 0,09 % en OpenThaiEval).
- Razonamiento en modo thinking (las evaluaciones reportadas son con thinking activado).
- El modelo base es un MoE de 35B/3B, por lo que conserva las capacidades del base en tareas generales de lenguaje y conocimiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a tailandes e ingles segun la model card.
- Capacidad especial: correccion de script-leak a nivel de tokenizador/salida, aplicable como parche ligero sobre el base.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno sin que aparezcan caracteres chinos o latinos espurios en las respuestas, lo que reduce quejas y revision manual en centros de contacto tailandeses.
- Generacion de contenido editorial en tailandes: redaccion de articulos, resumenes y descripciones de producto donde la pureza del alfabeto tailandes es un requisito de calidad editorial.
- Traduccion ingles-tailandes: el parche mejora la fidelidad del script de salida, adecuado para pipelines de localizacion que exigen que el texto tailandes no contenga glifos de otros sistemas de escritura.
- Despliegue en produccion con requisitos de almacenamiento ajustados: al ser un parche de ~3,0 MB frente a los ~35 GB del base, permite versionar y distribuir la correccion sin duplicar el modelo completo, util en entornos con ancho de banda limitado o registro de artefactos.
- Investigacion en edicion de pesos: sirve como caso de estudio reproducible de weight-space programming con rango bajo, para experimentar con correcciones de comportamiento sin reentrenar.
- Chatbots educativos o de soporte tecnico en tailandes: el modo thinking y la reduccion de ruido de script mejoran la legibilidad de explicaciones largas en entornos de formacion.
- Moderacion y clasificacion de texto en tailandes: el modelo puede etiquetar o filtrar contenido con menos artefactos de script, adecuado para paneles de revision.

## Benchmarks y rendimiento

Datos reportados por el autor original (9meo) en evaluacion con vLLM:

| Metrica | Base (thinking) | Editado (thinking) |
|---|---:|---:|
| OpenThaiEval accuracy (1.150 items) | 84,46 % | 85,36 % (+0,90) |
| OpenThaiEval fuga de script extranjero | 72,96 % | 0,09 % (3 / 3.450) |
| MT-Bench-Thai fuga de script extranjero | 59,89 % | 1,10 % (6 / 546) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un MoE de 35B en FP8, se estima en el orden de decenas de GB, pero no se confirma en la informacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el parche se aplica con `wspflow` (`pip install wspflow`) y `hf_hub_download`; la evaluacion original se realizo con vLLM. No se detallan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `wspbase/qwen4-35b-a3b-thai-fp8-fix` (este) | 35B totales / 3B activos (base) | no disponible | Apache 2.0 | Parche rank-3 de ~3,0 MB sobre el base |
| `9meo/Qwen4-35B-A3B-TH-FP8` | 35B totales / 3B activos | no disponible | Apache 2.0 | Version completa editada del mismo base |
| `centillex/Qwen4-35B-A3B-TH-GGUF` | 35B totales / 3B activos | no disponible | Apache 2.0 | Version GGUF cuantizada del mismo linaje |
| `Qwen/Qwen4-35B-A3B-FP8` | 35B totales / 3B activos | no disponible | Apache 2.0 | Modelo base sin correccion de script-leak |

Las tres alternativas comparten el mismo modelo base y difieren en formato y empaquetado; no se dispone de comparativas con modelos de otros linajes.

## Limitaciones y advertencias

- El parche no es autonomo: requiere descargar y aplicar sobre `Qwen/Qwen4-35B-A3B-FP8`; no funciona como modelo independiente.
- La reconstruccion no es bit-identica: el error L2 relativo es del 0,295 % y el 12,10 % de los elementos no coincide exactamente en bf16, aunque el 97,46 % queda dentro de 1 ULP.
- La evaluacion reportada corresponde al autor original (9meo) y no a una validacion independiente de este mirror.
- Solo se corrigen fugas de script en la salida; no se abordan sesgos, alucinaciones ni limitaciones de conocimiento del base.
- Idiomas limitados a tailandes e ingles; el rendimiento en otros idiomas no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los artefactos intermedios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.
- No se dispone de informacion sobre contexto maximo, tool calling ni capacidades de agente del base.

## Enlaces

- Hugging Face (este parche): https://huggingface.co/wspbase/qwen4-35b-a3b-thai-fp8-fix
- Modelo original editado: https://huggingface.co/9meo/Qwen4-35B-A3B-TH-FP8
- Version GGUF de referencia: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Herramienta Wisp (Centillex Labs): https://github.com/centillex-labs/wisp
- Perfil del mirror: https://huggingface.co/wspbase
