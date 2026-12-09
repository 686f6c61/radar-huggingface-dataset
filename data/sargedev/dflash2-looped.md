# SargeDev/DFlash2-Looped

## Resumen

DFlash2 Looped es un modelo borrador (drafter) para decodificacion especulativa, afinado por SargeDev a partir del checkpoint `RadixArk/Qwen4-35B-A3B-Dflash2`. Su funcion no es generar texto de forma autonoma, sino proponer tokens candidatos que un modelo objetivo mucho mayor —una variante "looped" T=3 de Qwen4-35B-A3B— verifica en paralelo para acelerar la decodificacion. El checkpoint original de RadixArk fue destilado contra el objetivo estandar de Qwen4 en NVFP4, de modo que sus estados ocultos en las capas auxiliares [19, 23, 27, 31, 35] no coinciden con los del modelo looped; este fine-tune corrige esa discrepancia de distribucion.

El modelo pesa 395.158.784 parametros (unos 0,4B) y ocupa 0,8 GB en safetensors, una fraccion minima frente a los 35B totales del objetivo. La mejora reportada es sustancial: la longitud media de aceptacion pasa de ~1,83 a 2,82 y el decodificado en vivo alcanza 47 tok/s con 7 tokens de borrador. Es relevante porque la decodificacion especulativa es hoy la palanca practica mas extendida para reducir latencia en inferencia de modelos grandes, y un drafter mal alineado con el objetivo desperdicia esa ventaja.

La licencia es Apache 2.0 y el formato es safetensors. No es un modelo de proposito general: requiere el plugin looped de Qwen4 en vLLM con el parche de taps DFlash2 y solo tiene sentido junto al modelo objetivo para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo drafter (DFlash2) sobre base Qwen3/Qwen4 MoE; modelo de decodificacion especulativa |
| Parametros totales | 395.158.784 (~0,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado con filas FP8; pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 `ce7d8ec7395bae490626d03ce689fe6d9bca97f9cc8a1ff31ded9b1b0c563b45`) |

## Arquitectura y entrenamiento

DFlash2 es un drafter de decodificacion especulativa que se acopla a las capas auxiliares del modelo objetivo: en concreto, a los taps de las capas [19, 23, 27, 31, 35]. En el modelo looped T=3, los estados ocultos de esas capas corresponden a las salidas del bucle, una distribucion distinta de la del objetivo estandar contra el que se destilo el checkpoint original de RadixArk. El fine-tune se realizo sobre 882 filas FP8 extraidas del corpus held-out del modelo merged-3X, usando el pipeline speculators de NVIDIA (convert → prepare-data → train), con un wrapper de compatibilidad que gestiona el registro de AutoConfig `qwen4_moe` y aplica una correccion de norma del verificador (el stack de texto de Qwen4 no tiene `model.norm.weight`, por lo que forzar identidad evita una trampa con KL≈14,75).

No se detalla la composicion completa del dataset de entrenamiento ni si hubo etapas de RLHF o DPO; al tratarse de un drafter destilado, el objetivo de entrenamiento es la alineacion con las distribuciones del verificador, no la preferencia humana. La innovacion tecnica central es precisamente el ajuste a la distribucion del bucle, que eleva la aceptacion por posicion de 0,48 / 0,19 / 0,08 a 0,664 / 0,567 / 0,496 en las tres primeras posiciones.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa (hasta 7 tokens de borrador por paso segun la configuracion recomendada).
- Aceleracion de inferencia del modelo objetivo looped Qwen4-35B-A3B mediante verificacion paralela.
- Alineacion especifica con los taps de capas [19, 23, 27, 31, 35] del modelo looped T=3.
- Aceptacion por posicion calibrada: 0,664 en posicion 1, 0,567 en posicion 2 y 0,496 en posicion 3.
- No soporta tool calling, agentes, vision, audio ni modo thinking por si mismo: hereda la semantica del verificador, no la genera de forma autonoma.
- Capacidades multilingues: no disponibles como propiedad del drafter.

## Casos de uso

- Aceleracion de servidores de inferencia: desplegar el drafter junto al objetivo looped en vLLM con `--speculative-config` para elevar el throughput de decodificado hasta 47 tok/s con 7 tokens de borrador.
- Reduccion de latencia en asistentes conversacionales de contexto largo: al aumentar la longitud media de aceptacion a 2,82, cada paso de verificacion cubre mas tokens, lo que reduce el tiempo hasta el primer token util en respuestas extensas.
- Serving de alto QPS en produccion: integrar el par drafter+objetivo en un endpoint con vLLM para amortizar el coste de GPU en cargas concurrentes donde la latencia por token es critica.
- Investigacion en decodificacion especulativa: usar este checkpoint como referencia de como el fine-tuning sobre la distribucion del objetivo afecta a la aceptacion por posicion.
- Evaluacion de pipelines de destilacion de drafters: el harness speculators de NVIDIA y el wrapper de SargeDev sirven como plantilla reproducible para adaptar drafters a variantes modificadas de un modelo base.
- Despliegue de variantes "uncensored" o ajustadas: el modelo esta pensado para servir junto a `SargeDev/Qwen4-35B-A3B-Uncensored-Heretic`, por lo que encaja en stacks que requieren el objetivo looped especifico.
- Benchmarking de latencia en infraestructura propia: medir la ganancia real de aceptacion en hardware concreto antes de fijar `num_speculative_tokens`.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (aceptacion del drafter, no benchmarks de calidad tipo MMLU o HumanEval):

| Metrica | Drafter original de RadixArk | DFlash2 Looped |
|---|---|---|
| Aceptacion en validacion | no disponible | 0,370 |
| Longitud media de aceptacion | ~1,83 | 2,82 |
| Aceptacion por posicion 1 | 0,48 | 0,664 |
| Aceptacion por posicion 2 | 0,19 | 0,567 |
| Aceptacion por posicion 3 | 0,08 | 0,496 |
| Decodificado en vivo | baseline | 47 tok/s (7 tokens de borrador) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es esperable al tratarse de un drafter y no de un modelo generativo autonomo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en safetensors para el drafter; se suma a la VRAM del modelo objetivo (35B totales, ~3B activos en MoE), que domina el consumo.
- GPU recomendadas: el objetivo de 35B requiere A100 80GB, H100 o multiples GPU para servir en precision alta; el drafter en si cabe en cualquier GPU moderna.
- Cabe en GPU de consumo: el drafter si (RTX 3060 12GB en adelante); el objetivo completo no cabe en una unica GPU de consumo sin cuantizacion agresiva.
- Opciones de despliegue: vLLM con el plugin looped de Qwen4 y el parche de taps DFlash2; la configuracion recomendada es `--speculative-config '{"method":"dflash","model":"/models/<looped-3x>/dflash2","num_speculative_tokens":7}'`. No se mencionan llama.cpp, Ollama ni TGI para este drafter.
- Latencia y throughput: 47 tok/s en decodificado en vivo con 7 tokens de borrador, segun el autor; el hardware concreto de la medicion no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2 Looped (este) | ~0,4B | no disponible | Drafter para objetivo looped T=3 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Drafter para objetivo estandar NVFP4 | no disponible | Hugging Face |
| Qwen4-35B-A3B (objetivo) | 35B totales, ~3B activos | no disponible | Modelo generativo MoE | no disponible | Hugging Face |

La comparativa relevante es contra el checkpoint original de RadixArk: mismo tamano aproximado y misma funcion, pero destilado contra una distribucion distinta. Frente al objetivo estandar, el drafter looped pierde aceptacion; por eso el autor recomienda usar el original de RadixArk cuando no se disponga del plugin looped. No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona correctamente con el modelo objetivo looped T=3 para el que fue entrenado; sobre el objetivo estandar su aceptacion cae y conviene usar el checkpoint original de RadixArk.
- Requiere el plugin looped de Qwen4 en vLLM y el parche de taps DFlash2; sin ellos no es desplegable.
- No es un modelo generativo autonomo: no produce respuestas utiles por si solo ni soporta tool calling, agentes, vision o audio.
- Riesgo de alucinacion: no aplica de forma directa como modelo de texto, pero un drafter mal alineado degrada la aceptacion y, con ella, el throughput; no altera la correccion del verificador.
- Sesgos conocidos: no documentados; el modelo hereda los del objetivo en la medida en que el verificador acepta sus propuestas.
- Limitaciones de contexto e idioma: no disponibles; el drafter no define ventana de contexto propia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo objetivo y el plugin asociado pueden tener condiciones distintas que deben revisarse por separado.
- Caveat de produccion: las metricas de aceptacion y los 47 tok/s son mediciones del autor en hardware no especificado; conviene revalidarlas en la infraestructura propia antes de fijar `num_speculative_tokens` y planificar capacidad.
- El entrenamiento se hizo con solo 882 filas FP8, un volumen reducido que puede limitar la generalizacion fuera del corpus held-out empleado.

## Enlaces

- Hugging Face: https://huggingface.co/SargeDev/DFlash2-Looped
- Modelo base (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo looped: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Uncensored-Heretic
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
