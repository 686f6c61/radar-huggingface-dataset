# openeurollm/prelude-9b-sft-v3-rl

## Resumen

OpenEuroLLM Prelude 9B v3 RL es un checkpoint de ajuste fino mediante aprendizaje por refuerzo con recompensas verificables (RLVR) del modelo openeurollm/prelude-9b-sft-v3, desarrollado por OpenEuroLLM. El objetivo es reforzar capacidades de razonamiento y seguir instrucciones en un modelo multilingue de aproximadamente 9.100 millones de parametros, con especial enfasis en el ecosistema linguistico europeo.

El modelo se distribuye en formato safetensors en precision bfloat16 y soporta un modo dual de razonamiento: modo pensamiento (etiquetas think) activado por defecto y modo sin pensamiento, controlados mediante la plantilla de chat incluida. Cuenta con una ventana de contexto nativa de 262.144 tokens, lo que lo hace adecuado para tareas de contexto largo y agentes.

Es relevante ahora porque combina un modelo base con RLVR sobre un checkpoint SFT ya fusionado, ofreciendo checkpoints intermedios trazables (g150 a g450) y una licencia Apache 2.0 permisiva para uso comercial, algo poco habitual en modelos de 9B con cobertura de mas de 30 idiomas europeos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tag qwen3) |
| Parametros totales | 9.093.567.488 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (checkpoints en BF16) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, cs, sv, da, fi, no, hu, ro, bg, hr, sk, sl, el, lt, lv, et, mt, ga, ca, eu, gl, is, uk, sr, tr, bs, mk, sq |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3, un transformer denso de aproximadamente 9.100 millones de parametros. El checkpoint publicado es el resultado de una etapa de RLVR (Reinforcement Learning with Verifiable Rewards) aplicada sobre el modelo openeurollm/prelude-9b-sft-v3 (identificado en la model card como S2-Merge-Trio-Safe), que a su vez es un SFT fusionado.

El entrenamiento RLVR se organizo en varias ejecuciones (runs) con checkpoints intermedios trazables: g150 (fin de Run 1), g300 (fin de Run 2), g350, g400 y g450 (checkpoint final seleccionado, rama main). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el algoritmo concreto de RLVR (por ejemplo, GRPO o PPO). La innovacion principal documentada es el modo dual de razonamiento (think / nothink) mediante la plantilla de chat, junto con la ventana de contexto nativa de 262.144 tokens.

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento (etiquetas think) y modo directo sin pensamiento.
- Razonamiento multi-paso y seguimiento de instrucciones reforzado mediante RLVR.
- Cobertura multilingue amplia: mas de 30 idiomas europeos, incluyendo lenguas minoritarias (ga, eu, gl, is, mt, etc.).
- Procesamiento de contexto largo de hasta 262.144 tokens.
- Capacidades de codigo y matematicas: no disponible de forma explicita en la model card, aunque el RLVR con recompensas verificables suele orientarse a tareas verificables como matematicas y codigo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible de forma explicita.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Atencion al cliente multilingue: el modelo puede gestionar conversaciones multi-turno en mas de 30 idiomas europeos con una ventana de 262.144 tokens, lo que permite mantener historial extenso y documentacion de soporte en el mismo contexto.
- Razonamiento verificado en dominios tecnicos: gracias al entrenamiento RLVR, es adecuado para tareas donde la respuesta es comprobable (calculos, extraccion estructurada, resolucion de problemas), usando el modo pensamiento para mayor precision.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir, extraer informacion y responder preguntas sobre contratos, informes o expedientes administrativos sin trocear el texto.
- Aplicaciones para administraciones publicas europeas: la cobertura de lenguas minoritarias (catalan, euskera, gallego, irlandes, maltes) y la licencia Apache 2.0 facilitan el despliegue en servicios publicos sin restricciones comerciales.
- Generacion de codigo asistida: el modo dual permite desactivar el razonamiento (nothink) para autocompletado de baja latencia y activarlo para depuracion o explicacion de codigo.
- Investigacion en NLP europeo: los checkpoints intermedios trazables (g150-g450) permiten estudiar la evolucion del rendimiento durante el RLVR y reproducir experimentos.
- Traduccion y localizacion: el soporte de decenas de idiomas europeos lo hace util para pipelines de traduccion automatica y localizacion de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18-20 GB solo para pesos, mas memoria para KV cache; con contexto de 262.144 tokens el KV cache puede ser muy elevado y requerir tecnicas de atencion eficiente o cuantizacion.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 10-12 GB; en 4 bits: aproximadamente 6-8 GB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: A100 40/80 GB, H100, L40S para contexto completo; RTX 4090 (24 GB) viable en BF16 para contextos moderados o con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF), entre otras; la model card no especifica integraciones concretas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OpenEuroLLM Prelude 9B v3 RL | 9,09 B | 262.144 | Apache 2.0 | Multilingue europeo, RLVR, modo think/nothink |
| Qwen3 8B (referencia por arquitectura) | ~8 B | 32.768-131.072 (segun variante) | Apache 2.0 | Base arquitectonica; cobertura multilingue menor en lenguas europeas minoritarias |
| Gemma 2 9B | 9,2 B | 8.192 | Gemma license | Multilingue, sin RLVR documentado en esta ficha |

Nota: los datos de Qwen3 8B y Gemma 2 9B son de referencia general y pueden variar segun la version; no se dispone de comparativas de rendimiento publicadas para este checkpoint.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre datos multilingues europeos puede heredar sesgos del corpus base.
- Riesgo de alucinacion: presente como en cualquier modelo de 9B; el modo pensamiento puede reducir errores en tareas verificables, pero no los elimina.
- Limitaciones de contexto: aunque la ventana nativa es de 262.144 tokens, el rendimiento en contextos muy largos no esta evaluado en la informacion disponible y el coste de memoria KV es elevado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un checkpoint reciente o poco validado por la comunidad; conviene evaluar en el caso de uso concreto antes de desplegar.
- El pipeline no esta especificado en los metadatos del Hub; es necesario usar la plantilla de chat incluida para el modo dual.
- No hay datos publicados de benchmarks ni de latencia/throughput en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-9b-sft-v3-rl
- Modelo base (SFT): https://huggingface.co/openeurollm/prelude-9b-sft-v3
- Rama del checkpoint final: https://huggingface.co/openeurollm/prelude-9b-sft-v3-rl/tree/g450
- Repositorio de post-entrenamiento: https://github.com/OpenEuroLLM/post-training-hub
- Seguimiento de la tarea: https://github.com/OpenEuroLLM/Taskboard/issues/467
