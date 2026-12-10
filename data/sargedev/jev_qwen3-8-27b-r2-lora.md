# SargeDev/Jev_Qwen3.8-27B-r2-LoRA

## Resumen

Jev_Qwen3.8-27B-r2-LoRA es un adaptador LoRA (r=64, alpha=128) desarrollado por SargeDev sobre el modelo base huihui-ai/Huihui-Qwen3.8-27B-abliterated, una variante sin censura de la familia Qwen3 de 27.000 millones de parametros. El adaptador no busca mejorar la generacion de texto general, sino convertir al modelo base en un "juez calibrado": un clasificador de decisiones que emite juicios breves acompanados de niveles de confianza honestos y explicitos. El problema que aborda es la sobreconfianza de los LLM en preguntas genuinamente ambiguas, donde el modelo tiende a responder con certeza alta aunque la evidencia sea insuficiente.

La innovacion central es metodologica: el propio modelo selecciono sus datos de entrenamiento. Se muestrearon sus predicciones sobre 4.779 filas reservadas del corpus y se conservaron unicamente aquellas donde la calibracion fallaba (conflictos con alta confianza, banda de empate 50/50 y casos inciertos). El resultado es un adaptador de 1,3 GB que, segun el autor, reduce la sobreconfianza en preguntas 50/50 de 15/20 a 0-1/20 en su bateria de evaluacion, manteniendo el estilo de decision cotidiano del modelo base.

Es relevante porque propone un patron poco habitual: adaptadores especializados en calibracion y juicio, entrenados con QLoRA sobre hardware de consumo profesional (una NVIDIA DGX Spark con GB10, 25 horas de entrenamiento), y porque documenta un fallo reproducible al fusionar el adaptador con `merge_and_unload`, lo que obliga a servirlo mediante runtimes que apliquen los deltas LoRA en sus propios kernels.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3 de 27B |
| Parametros totales | 27B en el modelo base; adaptador LoRA r=64, alpha=128 (pesos del adaptador no disponibles en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion de servicio verificada (`--max-model-len 8192`) |
| Tipos de cuantizacion | Entrenado con QLoRA sobre base NF4 con doble cuantizacion; el adaptador se sirve en precision del runtime (bf16 verificado en vLLM) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Qwen3 con 27.000 millones de parametros, en la variante "abliterated" de huihui-ai, que elimina los mecanismos de rechazo del modelo original. El entrenamiento empleo QLoRA con rango 64 y alpha 128 sobre el modelo base cuantizado en NF4 con doble cuantizacion, funcion de perdida restringida a los tokens de completacion (completion-only loss) y el optimizador paged_adamw_8bit. Se selecciono el checkpoint 300 de 900 pasos totales, con perdida de evaluacion de 0,432 frente a 0,480 en el paso 900, para reducir el sobreajuste; una comparacion A/B con el checkpoint final mostro comportamiento identico.

La innovacion mas destacable es la seleccion de datos por parte del propio modelo. Sobre 4.779 filas reservadas del corpus jev-distill-corpus-v3, el modelo genero sus propias predicciones y se conservaron las 51.663 filas donde la calibracion estaba rota: 1.614 conflictos con alta confianza, 1.044 en la banda de empate y 169 casos inciertos, descartando las discrepancias extremas. El corpus fuente contiene 740.957 filas de decisiones tipadas (noul/choice/score) destiladas de Jev 1.13. El entrenamiento se realizo en una NVIDIA DGX Spark (GB10) durante 25 horas. El modelo fue entrenado con el modo de razonamiento desactivado, por lo que se recomienda enviar `enable_thinking: false` en el template de chat.

## Capacidades

- Clasificacion de decisiones con confianza calibrada: emite juicios breves con un nivel de certeza explicito y coherente con la evidencia disponible.
- Comportamiento de empate genuino: responde "aproximadamente un empate, 40-60%" en preguntas 50/50 en lugar de forzar una certeza alta.
- Tres tipos de salida de decision tipadas: noul, choice y score, heredadas del corpus de destilacion.
- Juicio calibrado en dominios cotidianos, preservando el estilo de decision del modelo base.
- Capacidad de generacion de texto y razonamiento heredada del modelo base Qwen3 de 27B, aunque no es el objetivo del adaptador.
- Soporte de tool calling y function calling: no documentado en la informacion disponible; depende del modelo base y del runtime.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de pensamiento: entrenado con thinking desactivado; el autor recomienda desactivarlo en el servicio.

## Casos de uso

- Arbitraje automatizado de decisiones binarias: el adaptador puede evaluar pares de opciones y devolver una eleccion con nivel de confianza, lo que permite a un sistema orquestador decidir si actua de forma autonoma o escala a un humano cuando la respuesta cae en la banda de empate.
- Enrutamiento con absteción: en pipelines de clasificacion, el modelo puede marcar casos ambiguos como inciertos en lugar de asignar una etiqueta erronea con seguridad alta, reduciendo errores silenciosos en produccion.
- Evaluacion de respuestas de otros modelos (LLM-as-a-judge): su calibracion explicita lo hace adecuado como juez en evaluaciones comparativas donde se necesita distinguir entre preferencias claras y empates reales.
- Moderacion y triaje de contenido: clasificar casos limite con una estimacion de confianza permite priorizar la revision humana sobre los casos donde el modelo declara incertidumbre.
- Sistemas de soporte a la decision con supervision humana: en entornos donde una recomendacion sobreconfiada es costosa, el modelo puede emitir un score y una banda de confianza que el operador interpreta antes de actuar.
- Investigacion sobre calibracion de LLM: el adaptador y su metodologia de seleccion de datos por el propio modelo sirven como referencia reproducible para estudiar sobreconfianza y absteción en modelos de 27B.
- Filtrado previo en pipelines de datos: dado su caracter de clasificador de texto, puede usarse para etiquetar o descartar filas de un corpus segun criterios tipados (noul/choice/score) antes de un procesamiento posterior.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados por el autor son internos, medidos contra la ronda 1 del mismo ajuste sobre la misma bateria de evaluacion:

| Metrica | Ronda 1 | Ronda 2 (este adaptador) |
|---|---|---|
| Sobreconfianza en preguntas 50/50 | 15/20 respuestas con certeza >= 90% | 0-1/20 respuestas con certeza >= 90% |
| Perdida de evaluacion (checkpoint seleccionado) | no disponible | 0,432 (paso 300) |
| Perdida de evaluacion (checkpoint final) | no disponible | 0,480 (paso 900) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 27B en bf16 requiere aproximadamente 54 GB de pesos; con cuantizacion de 8 bits baja a unos 27 GB y en 4 bits a unos 14-16 GB, mas overhead de KV cache para 8.192 tokens de contexto. El adaptador anade 1,3 GB.
- GPU recomendadas: el autor verifico el despliegue en NVIDIA DGX Spark (GB10). Para bf16 sin cuantizar se necesitan GPU de 80 GB (A100, H100) o multiples GPU; con cuantizacion de 4-8 bits puede caber en una RTX 4090 (24 GB) o RTX 5090.
- Cabe en GPU de consumo: si, con cuantizacion de 4 bits en GPUs de 24 GB o superiores, aunque el despliegue verificado es en vLLM sobre GB10.
- Opciones de despliegue: vLLM es el unico runtime verificado, con `--enable-lora --max-lora-rank 64` y `--lora-modules`. No se debe usar `merge_and_unload` de PEFT. No hay verificacion documentada para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jev_Qwen3.8-27B-r2-LoRA | 27B (base) + adaptador LoRA | 8.192 tokens (config verificada) | Juez calibrado, ingles | Apache-2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | Modelo base sin censura | no disponible | Hugging Face |
| SargeDev/Jev_Qwen3.8-27B (ronda 1) | 27B (fusionado) | no disponible | Juez calibrado, ronda anterior | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no debe fusionarse con `merge_and_unload`: segun el autor, el resultado produce salidas uniformes de 0,5/0,5 para todo, verificado como roto. Solo funciona en runtimes que apliquen los deltas LoRA en sus propios kernels, con vLLM como unico runtime verificado.
- Requiere exactamente el modelo base huihui-ai/Huihui-Qwen3.8-27B-abliterated; aplicar el adaptador a otra variante puede degradar el comportamiento.
- Entrenado y evaluado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Las metricas de calibracion son internas y provienen de una bateria de evaluacion del propio autor, sin validacion externa ni benchmarks estandar.
- El modelo base es una variante "abliterated" sin mecanismos de rechazo, lo que implica riesgo de generar contenido inapropiado o danino; no es adecuado para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion inherente al modelo base de 27B; la calibracion mejora la honestidad en la confianza declarada, pero no garantiza la veracidad de los juicios.
- El modelo fue entrenado con thinking desactivado; activar el modo de razonamiento puede alterar el comportamiento calibrado.
- Ventana de contexto limitada a 8.192 tokens en la configuracion verificada, insuficiente para documentos largos.
- Con 18 descargas y 0 likes en el momento de la consulta, la adopcion y validacion por la comunidad son practicamente nulas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/SargeDev/Jev_Qwen3.8-27B-r2-LoRA
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Ronda 1 fusionada: https://huggingface.co/SargeDev/Jev_Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
