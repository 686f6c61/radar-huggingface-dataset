# thelaggingway/sage-circuit-showrunner-v1-3

## Resumen

Sage & Circuit Showrunner v1.3 es un adaptador LoRA de rango 16 entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini (26,4B parametros totales, 3,4B activos, arquitectura MoE con bucle efectivo de 5,4B). Lo desarrolla el usuario thelaggingway dentro del flujo de produccion del canal educativo de musica y video Sage & Circuit. El adaptador no es un modelo generalista: esta especializado en transformar un brief de investigacion estructurado (`00_RESEARCH_BRIEF`) en un paquete de produccion completo de siete secciones que cubre concepto, guion de locucion para ElevenLabs, letra y estilo para Suno, cierre de locucion, direccion visual y una capa didactica.

La relevancia de esta ficha es doble. Por un lado, documenta un caso real de fine-tuning con Tinker (SFT y GRPO) sobre un modelo MoE moderno. Por otro, muestra un patron de despliegue poco habitual: un adaptador entrenado en la nube que se sirve en GPU propia con vLLM tras remapear los pesos externos de Tinker a claves PEFT estandar. El resultado es un modelo de nicho, muy acotado, con licencia Apache 2.0 y solo 30 descargas en el momento de la consulta.

La version 1.3 incorpora una etapa de GRPO con ancla SFT orientada especificamente a eliminar bucles de repeticion en las secciones 04 y 07, un fallo documentado en la version 1.2. El adaptador pesa 0,7 GB y requiere el modelo base completo para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con bucle efectivo (base: thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 26,4B en el modelo base; adaptador LoRA de rango 16 (alpha 32) sobre todas las capas lineales |
| Parametros activos | 3,4B activos; 5,4B activos efectivos por el bucle MoE |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | checkpoint base en NVFP4 + MXFP8 (~20 GB); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA en formato externo de Tinker, remapeable a PEFT estandar) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Inkling-2-Mini, un modelo MoE con 26,4B parametros totales, 3,4B activos y 5,4B activos efectivos gracias a un bucle de capas MoE. El LoRA usa rango 16, alpha 32, target_modules="all-linear" y PEFT 0.18.1. El entrenamiento se realizo en la tier de pago de Tinker (Thinking Machines) en dos etapas.

La etapa 1 (v1.2, SFT) uso 24 paquetes de showrunner normalizados durante 2 epocas, con una perdida de entropia cruzada que bajo de 1,2269 a 0,9307 (medias por epoca de 1,1463 a 0,9697). La etapa 2 (v1.3, GRPO con ancla SFT) genero rollouts on-policy desde v1.2 con temperatura 0,75, emparejando paradas limpias y concisas contra fallos reales de bucle de repeticion (bucles de estilo en la seccion 04 y bucles de cabecera en la seccion 07). Se aplicaron 2 pasos de preferencia PPO con lr=2,5e-5 seguidos de 1 paso de ancla SFT con lr=4,0e-5. Los pesos externos ocupan 742.290.290 bytes con SHA-256 26e0bd8495b7e73738a5a69efa54c27467b22fbc42d40b79a6a0c6383f5b45de.

## Capacidades

- Generacion de paquetes de produccion de siete secciones a partir de un brief estructurado, con encabezados exactos (`01_CONCEPT_LOCK` a `07_TEACHING_LAYER`).
- Redaccion de guiones de locucion para ElevenLabs (apertura en frio y cierre o payoff).
- Generacion de letras y de indicaciones de estilo para Suno.
- Direccion visual y de estilo lirico (seccion 06).
- Capa didactica con tabla de ensenanza y referencias a filas (`[L1]` a `[L7]`).
- Parada limpia y concisa: genera secuencias de aproximadamente 1.000 a 1.300 tokens sin bucles de repeticion.
- Soporte de tool calling y parser de razonamiento heredados del modelo base via vLLM (`--tool-call-parser inkling`, `--reasoning-parser inkling`).
- Modo sin razonamiento (zero-thinking) con `reasoning_effort="none"`, recomendado para este adaptador.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Produccion automatizada de episodios de Sage & Circuit: dado un brief de investigacion, el modelo emite el paquete completo de siete secciones que alimenta el pipeline de video musical educativo, reduciendo el trabajo manual de guion y direccion.
- Generacion de letras y estilo para Suno: la seccion 03 y la seccion 04 producen la letra y las indicaciones de estilo listas para pegar en la herramienta de generacion musical, con parada limpia que evita bucles en el estilo.
- Guiones de locucion para ElevenLabs: las secciones 02 y 05 generan apertura en frio y cierre con longitud controlada (14 a 28 palabras en las pruebas), adecuados para sintesis de voz directa.
- Capa didactica para contenido educativo: la seccion 07 produce una tabla de ensenanza con referencias a filas que permite verificar la cobertura conceptual del episodio antes de publicar.
- Evaluacion de calidad de pipeline: el adaptador sirve como referencia de salida esperada para comparar versiones del flujo de produccion (v1.0 a v1.3) mediante la puntuacion de 7 puntos y la metrica anti-bucle.
- Prototipado de adaptadores especializados con Tinker: el repositorio documenta el ciclo completo (SFT, GRPO, ancla SFT, remapeo de pesos y servicio con vLLM) reutilizable para otros dominios de nicho.
- Servicio multi-adaptador en una sola GPU: al cargarse con `--enable-lora --max-lora-rank 16`, puede convivir con otros adaptadores en el mismo servidor vLLM para tareas de generacion estructurada.

## Benchmarks y rendimiento

Evaluacion ciega held-out con `max_tokens=2200`, `temperature=0.6`, `seed=42`. La puntuacion es sobre 7 puntos por caso (The Arrow y Forty-Nine) y la metrica anti-bucle es la media estricta.

| Version | Etapa | The Arrow (7 pt) | Forty-Nine (7 pt) | Anti-bucle (media) | Notas |
|---|---|---:|---:|---:|---|
| Base (Inkling-2-Mini) | Base | 0,143 (1/7) | 0,143 (1/7) | — | Sin esquema de showrunner |
| v1.0 | SFT gratuito (r=32, 6 gold) | 0,143 (1/7) | 0,571 (4/7) | — | Truncado en Arrow |
| v1.1 | SFT gratuito (r=16, 24 raw) | 1,000 (7/7) | 0,857 (6/7) | — | Bucle en seccion 06 recorto la fila 6 de Arrow |
| v1.2 | SFT de pago (r=16, 24 norm) | 0,857 (6/7) | 1,000 (7/7) | 0,440 (0,35 / 0,53) | Apertura en frio de 73 palabras y bucle de 8x "intimate" en Arrow; payoff duplicado en Forty-Nine |
| v1.3 | GRPO de pago + ancla SFT | 0,857 (6/7) | 0,714 (5/7) | 0,705 (0,73 / 0,68) | Cero bucles de repeticion, parada limpia (1.016 y 1.311 tokens), apertura de 28 palabras en Arrow, payoffs distintos, Clausius corregido |

## Requisitos de hardware

- VRAM estimada: el checkpoint base ocupa aproximadamente 20 GB en NVFP4 + MXFP8; el adaptador anade 0,7 GB. Se recomienda un minimo de 32 GB de VRAM para servir base y adaptador con margen para el KV cache.
- GPU recomendadas: una sola NVIDIA Blackwell (RTX 5090 de 32 GB, B200, GB200), Hopper (H100 de 80 GB, H200) o DGX Spark con 32 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; no se documenta soporte para GPUs con menos VRAM.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:inkling-2-mini`, flag `--enable-lora --max-lora-rank 16`, modulos LoRA montados como volumen de solo lectura. Requiere remapear previamente los pesos externos de Tinker a PEFT con `tinker_cookbook.weights.build_lora_adapter` (proceso solo CPU).
- Latencia y throughput: no disponibles. Las pruebas reportan longitudes de salida de 1.016 y 1.311 tokens con parada limpia, sin cifras de latencia.

## Comparativa con modelos similares

No se dispone de adaptadores comparables publicados con la misma especializacion (showrunner de video musical educativo) ni de datos de benchmarks cruzados con otras alternativas. La comparativa mas directa es contra las versiones anteriores del propio adaptador, recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage & Circuit Showrunner v1.3 | 26,4B base / LoRA r=16 | no disponible | 0,857 / 0,714 (7 pt) | Apache 2.0 | Hugging Face (30 descargas) |
| Sage & Circuit Showrunner v1.2 | 26,4B base / LoRA r=16 | no disponible | 0,857 / 1,000 (7 pt) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | no disponible | 0,143 / 0,143 (7 pt) | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Modelo de nicho: solo genera el esquema de siete secciones de Sage & Circuit; fuera de ese formato su utilidad es limitada.
- Solo ingles: no se documenta soporte de otros idiomas.
- Longitud de contexto no disponible: no se puede garantizar el manejo de briefs largos.
- Alucinacion factica: en la evaluacion, la seccion 01 de Forty-Nine escribio "Sept 5, 2027" en lugar de 2026 para el 49 aniversario, aunque las fechas de la seccion 07 eran correctas. Requiere verificacion de datos en produccion.
- Payoffs y aperturas en frio mas cortos de lo esperado: 14 a 17 palabras frente al minimo de referencia de 22 en varios casos.
- En The Arrow, la seccion 06 repitio la linea de estilo de audio de la seccion 04 y omitio `[L6]` en la tabla didactica (6 filas en lugar de 7).
- Dependencia del modelo base: el adaptador no funciona de forma autonoma y hereda los sesgos y limitaciones de Inkling-2-Mini.
- Requiere un paso de remapeo de pesos antes de servir; no es plug-and-play en PEFT sin ese proceso.
- Entrenado con datos privados no publicados: la reproducibilidad del entrenamiento es limitada.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de la tier de pago de Tinker para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelaggingway/sage-circuit-showrunner-v1-3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de codigo, scorers y scripts de servicio: https://github.com/thelaggingway/sage-circuit-showrunner
- Flujo de produccion Sage & Circuit: https://github.com/thelaggingway/sage-circuit-productions
- Canal de YouTube Sage & Circuit: https://www.youtube.com/@sageandcircuit
- Tinker (Thinking Machines): https://thinkingmachines.ai/tinker/
- Documentacion de Tinker sobre adaptadores LoRA: https://tinker-docs.thinkingmachines.ai/cookbook/deployment/lora-adapter/
- Blog de vLLM sobre Inkling-2-Mini: https://vllm.ai/blog/2026-11-20-inkling2-mini
