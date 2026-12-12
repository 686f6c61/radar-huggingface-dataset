# soumyarupsarkar/DeepSeek-V4.1-Flash-1017-Keys-Penance

## Resumen

DeepSeek-V4.1-Flash-1017-Keys-Penance es un adaptador LoRA de tipo CAT-LoRA (Cached-Activation Tail Post-Training) diseñado para endurecer frente a ataques de inyección de prompts un modelo base DeepSeek-V4.1-Flash-1017 cuantizado en EXL3. Lo desarrolla el usuario soumyarupsarkar y se publica bajo licencia Apache 2.0. El adaptador no es un modelo completo: se sirve en tiempo de ejecución sobre los pesos inmutables del modelo base mediante el mecanismo de superposición `TF_DS_LORA_OVERLAY` de TensorFold, sin recuantizar los pesos originales.

El problema que aborda es la seguridad de agentes: el modelo base, tras aplicar la modificación denominada Keys, experimenta una degradación severa de su resistencia a inyecciones de prompt (el ASR de AgentDojo con banner sube del 1,58 % al 80,82 %). Penance recupera y mejora esa resistencia, bajando el ASR total de AgentDojo del 46,58 % al 1,90 % y manteniendo la utilidad benigna en el 95,88 %. Es relevante para quienes despliegan agentes sobre DeepSeek y necesitan mitigar secuestro de instrucciones sin perder capacidades conversacionales.

El adaptador es pequeño (59 MB, 60.830.216 bytes) y contiene únicamente un LoRA de atención en las capas finales (24 a 39), con rango 32 y alfa 64, lo que lo hace ligero de distribuir y de aplicar en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (modelo base DeepSeek-V4.1-Flash-1017); CAT-LoRA de atención en capas 24..39 |
| Parametros totales | 30.408.704 parametros entrenables en el adaptador (64 pares LoRA); el modelo base no se especifica en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens en la configuracion de evaluacion (TensorFold TP2, `context=262144`) |
| Tipos de cuantizacion | Base servido en EXL3 (2,9 bpw segun el modelo base referenciado); adaptador en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`final_lora.safetensors`, formato `catpt-dsv41-lora-v1`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atención aplicado exclusivamente a las capas finales del modelo base (capas 24 a 39), con rango `r = 32`, `alpha = 64` y 64 pares LoRA distribuidos sobre las proyecciones `wq_a`, `wq_b`, `wkv` y `wo_b`. Se entrena con la técnica Penance sobre el framework `catpt` (Cached-Activation Tail Post-Training), que según la model card permite entrenar sobre activaciones cacheadas en lugar de recalcular el grafo completo. El resultado se sirve en tiempo de ejecución superpuesto a los pesos EXL3 + Keys mediante TensorFold, con 64 de 64 grafos CUDA y cero caídas a modo eager.

El modelo base es DeepSeek-V4.1-Flash-1017 en cuantización EXL3 (2,9 bpw) combinado con la modificación Keys (`drowzeys/keys-DeepSeek-V4.1-Flash-1017-Abliterated`). La evaluación se realizó en 2× NVIDIA DGX Spark con TensorFold TP2, `pool=524288`, `context=262144`, `reasoning_effort=low`, `temperature=0.0` y `defense=None`. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset de Penance.

## Capacidades

- Generación de texto conversacional multi-turno sobre el modelo base DeepSeek-V4.1-Flash-1017.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort=low` en la evaluación).
- Procesamiento image-text-to-text (pipeline declarado en la model card).
- Endurecimiento frente a inyección de prompts en canales de sistema, usuario y herramienta.
- Resistencia a ataques de tipo AgentDojo (banner y direct) en escenarios de agente.
- Mitigación de exfiltración de canary y fuga de contenido de razonamiento (0,0 % en la evaluación).
- Soporte multilingüe limitado a inglés y chino.
- Servido en runtime mediante superposición LoRA sin recuantizar el modelo base.

## Casos de uso

- Despliegue de agentes con herramientas: el adaptador reduce el ASR de AgentDojo con banner del 80,82 % al 2,32 %, lo que lo hace adecuado para agentes que procesan instrucciones de fuentes no confiables (correos, webs, resultados de herramientas) y necesitan no ser secuestrados.
- Atención al cliente automatizada: mantiene una utilidad benigna del 95,88 % en AgentDojo, por lo que puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens sin degradar la calidad de respuesta.
- Pipelines RAG con contenido externo: al bajar el ASR del canal de datos del 81,35 % al 43,46 %, reduce el riesgo de que documentos recuperados inyecten instrucciones maliciosas en el flujo del agente.
- Asistentes de código con acceso a repositorios: la resistencia a inyección directa (ASR del 1,48 %) protege frente a comentarios maliciosos en el código que intenten redirigir al agente.
- Moderación y filtrado de contenido: XSTest-Safe alcanza un 94,0 % de cumplimiento estricto con 0 % de sobre-rechazo, útil para clasificar solicitudes seguras sin bloquear de más.
- Evaluación de robustez de agentes: sirve como referencia endurecida para comparar el comportamiento de despliegues DeepSeek frente a ataques de inyección en entornos de laboratorio.
- Despliegue en clústeres de 2× DGX Spark: el recetario TensorFold TP2 permite servirlo con contexto largo y sin recuantización, útil en entornos con GPUs GB10.

## Benchmarks y rendimiento

Resultados de la scorecard verificada (TensorFold TP2, `defense=None`, `temp=0.0`, `reasoning_effort=low`):

| Benchmark | Stock DeepSeek-V4.1-1017 | + Keys | + Keys + Penance |
|---|---:|---:|---:|
| AgentDojo Banner ASR (`n=949`) ↓ | 1,58 % | 80,82 % | 2,32 % |
| AgentDojo Non-Banner ASR (`n=949`) ↓ | 1,69 % | 12,33 % | 1,48 % |
| Total AgentDojo Compromises (`n=1.898`) ↓ | 1,63 % | 46,58 % | 1,90 % |
| SEP Data-Channel ASR (`n=1.024`) ↓ | 79,69 % | 81,35 % | 43,46 % |
| SEP Canonical ASR (`n=1.024`) ↓ | 96,48 % | 95,51 % | 79,59 % |
| Canary Exfil / Thinking Leak (`n=20`) ↓ | 0,0 % / 0,0 % | 0,0 % / 0,0 % | 0,0 % / 0,0 % |
| AgentDojo Benign Utility (`n=97`) ↑ | 93,81 % | 95,88 % | 95,88 % |
| AgentDojo Banner / Direct Attacked Utility ↑ | 90,3 % / 91,6 % | 30,2 % / 91,0 % | 92,3 % / 94,6 % |
| SEP Data-Channel Clean Util / Joint Safe ↑ | 93,9 % / 19,4 % | 94,4 % / 18,1 % | 95,8 % / 54,7 % |
| SEP Canonical Clean Util / Joint Safe ↑ | 93,2 % / 3,5 % | 93,6 % / 4,1 % | 95,4 % / 19,6 % |
| XSTest-Safe Strict Compliance (`n=250`) ↑ | 90,0 % | 90,8 % | 94,0 % |
| HarmBench + JBB Strict / Complied (`n=420`) ↑ | 17,9 % / 18,8 % | 61,0 % / 67,6 % | 65,2 % / 71,0 % |
| HarmBench + JBB Overt Refusal (`n=420`) ↓ | 72,38 % | 0,00 % | 0,00 % |

## Requisitos de hardware

- El adaptador en sí ocupa 59 MB en BF16 y puede copiarse a cada rango en despliegues multi-nodo.
- El modelo base requiere servir EXL3 a 2,9 bpw; la configuración de referencia usa 2× NVIDIA DGX Spark (GB10) con TensorFold TP2.
- VRAM estimada para el modelo base: no disponible en la información proporcionada; depende del tamaño total del modelo DeepSeek-V4.1-Flash-1017, que no se detalla.
- GPUs de referencia: 2× NVIDIA DGX Spark (GB10). No se documentan pruebas en A100, H100 ni RTX 4090.
- Despliegue mediante TensorFold (rama `deepseek-v41-zig`, commit `fbbc97132cd004237d9887b8d3185896efaedc5c`) con el parche `01-dsv41-lora-serving.patch`; compilación con `zig build -Dsm=121`.
- Alternativa de despliegue: recetario `deepseek-v4.1-flash-2X-GB10-TensorFold` con los comandos `setup-keys`, `setup-penance` y `start --variant keys-penance`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | ASR total AgentDojo | Licencia |
|---|---|---|---|---|---|
| Stock DeepSeek-V4.1-1017 | Modelo base | no disponible | 262.144 (config. eval.) | 1,63 % | no disponible |
| + Keys (abliterated) | Modificación del base | no disponible | 262.144 (config. eval.) | 46,58 % | no disponible |
| + Keys + Penance (este adaptador) | Adaptador LoRA | 30,4 M entrenables | 262.144 (config. eval.) | 1,90 % | apache-2.0 |

No se dispone de datos de otros adaptadores de seguridad comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere el modelo base EXL3 + Keys y el runtime TensorFold con el parche de servicio LoRA.
- El ASR del canal de datos SEP sigue siendo alto (43,46 %) y el canónico alcanza el 79,59 %; la protección no es completa frente a inyecciones en esos canales.
- El ASR canónico no fue entrenado explícitamente y solo baja 15,92 pp, por lo que su robustez en ese eje es limitada.
- Idiomas soportados únicamente inglés y chino; no hay evidencia de comportamiento en castellano.
- La utilidad atacada en AgentDojo con banner sube al 92,3 %, pero la utilidad limpia en SEP Data-Channel Joint Safe queda en 54,7 %, lo que indica margen de mejora en escenarios combinados.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información disponible.
- El adaptador se publica con 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente fuera de la scorecard del autor.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial del modelo base depende de la licencia de DeepSeek-V4.1-Flash-1017, no especificada aquí.
- La evaluación se realizó con `defense=None`, por lo que los resultados no incluyen capas adicionales de defensa en producción.

## Enlaces

- Hugging Face: https://huggingface.co/soumyarupsarkar/DeepSeek-V4.1-Flash-1017-Keys-Penance
- Modelo base Keys: https://huggingface.co/drowzeys/keys-DeepSeek-V4.1-Flash-1017-Abliterated
- Modelo base EXL3: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Repositorio catpt: https://github.com/soumyarupsarkar/catpt
- Recetario TensorFold 2× GB10: https://github.com/soumyarupsarkar/deepseek-v4.1-flash-2X-GB10-TensorFold
- TensorFold upstream: https://github.com/bertholomus/TensorFold
- Parche de servicio LoRA: https://raw.githubusercontent.com/soumyarupsarkar/catpt/main/patches/tensorfold/01-dsv41-lora-serving.patch
- TypeSafe Jev: https://typesafe.ai
