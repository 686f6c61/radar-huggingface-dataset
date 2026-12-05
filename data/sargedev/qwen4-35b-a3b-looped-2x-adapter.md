# SargeDev/Qwen4-35B-A3B-Looped-2X-adapter

## Resumen

SargeDev/Qwen4-35B-A3B-Looped-2X-adapter es un adaptador LoRA de tipo "looped" (recurrente) entrenado sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de la familia Qwen4. El adaptador introduce un esquema de recurrencia controlada que reaplica las capas centrales 20 a 29 en dos pasadas ("2X"), con el objetivo de aumentar la profundidad efectiva del modelo sin incrementar el numero de parametros. El autor es SargeDev y el artefacto se publica bajo licencia Apache 2.0.

El repositorio contiene unicamente los pesos del adaptador (unos 109 MB, 0,2 GB de tamano total del repo), no el modelo completo. Se distribuye en formato `adapter.pt` y `adapter.safetensors`, con un layout especifico que incluye puertas de entrada recurrentes (`workspace_entry`), mezcladores entre pasadas (`core_steps.{i}.mixer`), LoRA sobre las capas centrales 20+i y LoRA sobre las capas de coda 30+j. El rango de LoRA es 16 y la escala 2.0.

Es relevante porque propone una via de bajo coste (109 MB de adaptador) para dotar de recurrencia a un MoE de 35B, un enfoque que en la literatura reciente se asocia a mejoras de razonamiento con menos parametros. La informacion publicada es, no obstante, muy escasa: no hay model card detallada, ni benchmarks, ni datos de entrenamiento mas alla de la linea de linaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adaptador sobre transformer MoE (Qwen4-35B-A3B) con recurrencia "looped" 2X sobre capas 20-29 |
| Parametros totales | No disponible (adaptador de 109 MB; el modelo base es de 35B) |
| Parametros activos | No disponible (el modelo base es A3B, ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en precision de entrenamiento; el base admite las cuantizaciones habituales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter.pt` y `adapter.safetensors` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos. La innovacion del adaptador es un esquema de recurrencia "looped": las capas centrales 20 a 29 se ejecutan dos veces (2X), con un mezclador entre pasadas (`core_steps.{i}.mixer`) que combina la representacion de la primera y la segunda pasada, y una puerta de entrada recurrente (`workspace_entry`) que controla la entrada al bloque recurrente. Ademas se aplica LoRA (rango 16, escala 2.0) tanto a las capas centrales como a las capas de coda (30 en adelante), de modo que el modelo aprende a explotar la profundidad efectiva adicional.

El entrenamiento se realizo sobre el corpus `SargeDev/jev-distill-corpus-v3` combinado con FineWeb-Edu. No se especifican el numero de tokens, la composicion exacta del dataset, ni si hubo RLHF/DPO. La matematica de recurrencia se toma del proyecto `alesha-pro/Looped-Qwen3.8-Flash-Next`. El despliegue requiere el plugin `vllm_looped_qwen4_moe` y la variable `VLLM_LOOPED_NUM_PASSES=2`, con `--max-lora-rank 16` y un override de arquitectura a `LoopedQwen4MoeForConditionalGeneration`.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del base Qwen4-35B-A3B, reforzadas por la recurrencia en las capas centrales.
- Codigo y matematicas: no hay evaluacion publicada especifica del adaptador; se asume paridad con el base.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Agentes y razonamiento multi-paso: el esquema looped esta disenado precisamente para tareas de razonamiento multi-paso, aunque no hay evidencia empirica publicada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion en recurrencia: el adaptador permite experimentar con profundidad efectiva variable (1X vs 2X) sobre un MoE de 35B sin reentrenar el modelo completo, gracias a sus 109 MB.
- Razonamiento multi-paso: la reaplicacion de capas centrales esta orientada a tareas de cadena de pensamiento; se usaria como variante del base en pipelines de evaluacion de razonamiento.
- Destilacion y ajuste fino: al ser un adaptador LoRA, se puede componer con otros adaptadores o servir junto al base en vLLM con `--enable-lora`.
- Despliegue economico de variantes: permite ofrecer una version "reforzada" del base sin duplicar los 35B de pesos, cargando solo el adaptador.
- Experimentos de arquitectura: util para comparar el efecto de la recurrencia en benchmarks de codigo y matematicas frente al base sin loop.
- Prototipado en entornos de investigacion: el requisito del plugin `vllm_looped_qwen4_moe` lo hace adecuado para laboratorios que ya usan vLLM y quieren probar tecnicas looped.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la del modelo base Qwen4-35B-A3B (no disponible en detalle); el adaptador anade ~109 MB.
- GPU recomendadas: no disponible; por tamano del base, se situaria en el rango de A100/H100 o multi-GPU.
- Cabe en GPU consumer: no confirmado; depende de la cuantizacion del base.
- Opciones de despliegue: vLLM con el plugin `vllm_looped_qwen4_moe` y `VLLM_LOOPED_NUM_PASSES=2`; tambien existe el modelo fusionado `SargeDev/Qwen4-35B-A3B-Looped-2X`.
- Latencia y throughput: no disponibles; la pasada 2X incrementa el coste de computo respecto al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recurrencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SargeDev/Qwen4-35B-A3B-Looped-2X-adapter | Adaptador 109 MB sobre 35B | No disponible | Si (2X, capas 20-29) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | No disponible | No | No disponible | Hugging Face |
| alesha-pro/Looped-Qwen3.8-Flash-Next | No disponible | No disponible | Si (origen de la matematica loop) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Informacion muy escasa: no hay model card detallada, benchmarks ni datos de entrenamiento publicados.
- Requiere un plugin especifico de vLLM (`vllm_looped_qwen4_moe`) y un override de arquitectura; no es un adaptador LoRA estandar.
- El esquema 2X duplica el coste de computo en las capas recurrentes, con impacto en latencia y throughput.
- Riesgo de alucinacion y sesgos: no evaluados para este adaptador; hereda los del base.
- Idiomas soportados no declarados.
- Uso comercial permitido por Apache 2.0, pero la ausencia de evaluacion hace recomendable validar antes de produccion.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-2X-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo fusionado: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-2X
- Corpus de entrenamiento: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Linaje de la matematica loop: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
