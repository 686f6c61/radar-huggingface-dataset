# SargeDev/DFlash2-Looped

## Resumen

DFlash2 Looped es un drafter de decodificacion especulativa (speculative decoding) desarrollado por SargeDev, obtenido mediante fine-tuning del checkpoint `RadixArk/Qwen4-35B-A3B-Dflash2`. No es un modelo de lenguaje generalista, sino un modelo auxiliar de pequeno tamano (395,2 millones de parametros) disenado especificamente para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B en su variante "looped" con T=3 (tres pasadas de bucle). Su proposito es predecir varios tokens por paso para que el modelo grande solo tenga que verificarlos, reduciendo el coste computacional por token generado.

La relevancia de este checkpoint radica en que el drafter original de RadixArk fue destilado contra las activaciones auxiliares del modelo Qwen4 estandar, mientras que el modelo objetivo looped presenta una distribucion de estados ocultos distinta en las capas de tap [19, 23, 27, 31, 35]. El fine-tuning corrige esa discrepancia: la longitud media de aceptacion sube de ~1,83 a 2,82 tokens por paso, y la decodificacion en vivo alcanza 47 tok/s con 7 tokens de borrador.

El modelo se distribuye en formato safetensors con licencia Apache 2.0 y un unico archivo de 0,8 GB. Esta pensado para servirse junto al modelo looped `SargeDev/Qwen4-35B-A3B-Looped-3X-Heretic` mediante vLLM con el plugin de taps de Qwen4 DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter para decodificacion especulativa (DFlash2), basado en Qwen4 MoE |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (entrenado con filas FP8); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa DFlash2 construido sobre la pila de texto de Qwen4 con registro `qwen4_moe` en AutoConfig. Su funcion es generar propuestas de tokens que el modelo objetivo looped verifica en paralelo. El checkpoint original fue destilado por RadixArk contra los taps auxiliares de las capas [19, 23, 27, 31, 35] del Qwen4-35B-A3B estandar; SargeDev lo reajusto contra la variante looped T=3, cuyos estados ocultos en esas capas son las salidas del bucle y por tanto siguen una distribucion diferente.

El entrenamiento utilizo 882 filas en FP8 procedentes del corpus reservado (held-out) del modelo merged-3X, con el pipeline de speculators de NVIDIA (convert → prepare-data → train). Se aplico un wrapper de compatibilidad para el registro `qwen4_moe` y una correccion de identidad en la norma del verificador: la pila de texto de Qwen4 no tiene `model.norm.weight`, y forzar la identidad evita una trampa de divergencia con KL≈14,75. El SHA-256 del archivo `model.safetensors` es `ce7d8ec7395bae490626d03ce689fe6d9bca97f9cc8a1ff31ded9b1b0c563b45`.

## Capacidades

- Generacion de tokens borrador para decodificacion especulativa sobre el modelo objetivo looped Qwen4-35B-A3B (T=3).
- Prediccion multi-token: con 7 tokens de borrador configurados, la longitud media de aceptacion es 2,82.
- Aceptacion por posicion de 0,664 / 0,567 / 0,496 para las posiciones 1 a 3.
- Integracion con vLLM mediante el plugin de taps de Qwen4 DFlash2 (`modeling_looped_qwen4_moe`).
- No es un modelo conversacional ni genera texto de forma autonoma; no se documentan capacidades de tool calling, agentes, vision ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia del modelo looped en produccion: sirviendolo con vLLM y `--speculative-config '{"method":"dflash","model":"/models/<looped-3x>/dflash2","num_speculative_tokens":7}'`, se obtienen 47 tok/s en decodificacion en vivo frente al baseline del drafter original.
- Reduccion de coste por token en despliegues de Qwen4-35B-A3B looped: al elevar la aceptacion media de 1,83 a 2,82, se reducen las pasadas del modelo grande por token emitido, lo que baja el coste de GPU por peticion.
- Servicio de chat de baja latencia sobre el modelo looped: el incremento de throughput permite sostener mas peticiones concurrentes con la misma infraestructura.
- Pipelines de generacion de codigo asistida donde el modelo objetivo looped ya este desplegado: el drafter acelera la emision de tokens sin cambiar el modelo de referencia ni la calidad final.
- Evaluacion comparativa de estrategias de decodificacion especulativa: sirve como punto de referencia medido (aceptacion por posicion, longitud media) frente a otros drafters sobre el mismo objetivo.
- Despliegue de investigación sobre variantes looped de Qwen4: permite estudiar el efecto del bucle T=3 en la distribucion de estados ocultos y en la aceptacion del drafter.

## Benchmarks y rendimiento

Datos publicados en la model card para el modelo objetivo looped:

| Metrica | Drafter RadixArk original | DFlash2 Looped |
|---|---|---|
| Aceptacion de validacion | no disponible | 0,370 |
| Longitud media de aceptacion | ~1,83 | 2,82 |
| Aceptacion posicion 1 | 0,48 | 0,664 |
| Aceptacion posicion 2 | 0,19 | 0,567 |
| Aceptacion posicion 3 | 0,08 | 0,496 |
| Decodificacion en vivo | baseline | 47 tok/s (7 tokens de borrador) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un drafter y no un modelo generativo autonomo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,8 GB en safetensors; en FP8 el peso ronda los 0,4 GB, por lo que la huella es minima frente al modelo objetivo.
- El requisito dominante es el del modelo objetivo Qwen4-35B-A3B looped, no el del drafter.
- GPU recomendadas: las mismas que exija el modelo objetivo (A100, H100, etc.); el drafter cabe en cualquier GPU consumer con holgura.
- Cabe en GPU consumer: si, el drafter por si solo ocupa menos de 1 GB.
- Opciones de despliegue: vLLM con el plugin de taps de Qwen4 DFlash2 y `num_speculative_tokens: 7`; no se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47 tok/s en decodificacion en vivo sobre el objetivo looped, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| DFlash2 Looped (este) | 395,2 M | no disponible | Apache 2.0 | Drafter para Qwen4 looped T=3 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Drafter para Qwen4 estandar |
| Drafters de decodificacion especulativa genericos | variable | variable | variable | Prediccion multi-token generica |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada para una comparacion cuantitativa completa.

## Limitaciones y advertencias

- El modelo esta ajustado especificamente a la distribucion del objetivo looped T=3; usarlo sobre el Qwen4 estandar o sobre otra variante degrada la aceptacion. En ese caso debe usarse el checkpoint original de RadixArk.
- Requiere el plugin looped (`modeling_looped_qwen4_moe`) y el parche de taps de vLLM de Qwen4 DFlash2; sin ellos no funciona.
- No es un modelo generativo autonomo: no debe emplearse para tareas de texto, codigo o razonamiento por si solo.
- No se documentan sesgos, idiomas soportados ni evaluaciones de alucinacion, ya que su salida es verificada por el modelo objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del objetivo looped antes de desplegar en produccion.
- Los datos de rendimiento (47 tok/s, aceptacion 0,370) provienen de la model card del autor y no de una evaluacion independiente.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SargeDev/DFlash2-Looped
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo looped: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X-Heretic
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
