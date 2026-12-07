# posterior-learning/vanilla-sft-belief-qwen3.5-4b

## Resumen

vanilla-sft-belief-qwen3.5-4b es un modelo multimodal de tipo image-text-to-text obtenido al fusionar (merge) un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B. Lo publica el colectivo posterior-learning como parte de la investigacion descrita en el paper "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884), del grupo declare-lab. El modelo no es un entrenamiento desde cero: es el checkpoint resultante de un SFT "vanilla" sobre el base, con un formato de turno especifico que separa una linea de creencia (belief) y una linea de accion (action).

El interes del modelo es metodologico. Sirve como punto de partida ("vanilla SFT") de una linea de investigacion sobre agentes que razonan y actuan, donde el objetivo es que el agente actue de acuerdo con lo que cree en lugar de contradecir su propia creencia. Por eso el entrenamiento incluye la linea de belief en la funcion de perdida y enmascara el bloque de pensamiento y el token de cierre.

Tecnicamente es un transformer denso de 4.659.865.088 parametros (unos 4,66 mil millones), con capacidades de vision por el pipeline image-text-to-text heredado del base Qwen3.5-4B. La ficha se apoya casi exclusivamente en la model card y en los metadatos de Hugging Face; los datos de entrenamiento del base, idiomas y licencia no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-4B), multimodal image-text-to-text; LoRA fusionado |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo solo contiene safetensors en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16); repo de 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | SFT vanilla con LoRA (r 16, alpha 32), fusionado |
| Modulos LoRA fusionados | 200 |
| Regla de fusion | W <- W + (alpha/r) * B @ A, escala 2.0, calculo en fp32, almacenamiento en bf16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.5-4B, un transformer denso multimodal (image-text-to-text) de aproximadamente 4,66 mil millones de parametros. Sobre ese base se entrena un adaptador LoRA con rango 16 y alpha 32, que posteriormente se fusiona en los pesos del modelo. La fusion afecta a 200 modulos; el resto de tensores (538) permanecen byte-identicos al base, y el total de bytes de tensores coincide con el del modelo original (9.319.737.856 bytes). Los ficheros de configuracion, tokenizer, plantilla de chat, procesador y generacion son los del base, sin cambios.

El entrenamiento es un SFT "vanilla" con un formato de turno de dos lineas: una linea de belief y una linea de action, ambas incluidas en la funcion de perdida, mientras que el bloque de pensamiento y el token de cierre (CLOSE) se enmascaran. La configuracion citada es vanilla_sft_turn_belief_qwen35_4b_suite, con pensamientos del modelo base a temperatura 1.0, drop_cut 1, learning rate 1e-5, 50 pasos sobre 32 partidas y un pack de evidencia concreto (pack-v56-8b99722). No se especifica el numero total de tokens de entrenamiento ni la composicion del dataset. La fusion se realizo en bf16, por lo que las salidas pueden diferir ligeramente respecto a ejecutar base + adaptador por separado. No hay informacion sobre RLHF o DPO en esta variante (el paper describe RL con creencias verificables, pero este checkpoint es el punto de partida SFT).

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del base Qwen3.5-4B.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text): entrada de imagenes junto a texto.
- Razonamiento estructurado en formato de dos lineas: una linea de belief (creencia explicita) y una linea de action (accion), que es el formato para el que fue entrenado.
- Capacidad de "pensamiento" con etiquetas think, enmascaradas durante el SFT (el modelo base las genera; el ajuste no las supervisa).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo esta disenado como base para agentes (linea belief/action), pero no se documentan capacidades agenticas completas en esta variante.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): vision si (image-text-to-text); audio no disponible.

## Casos de uso

- Investigacion sobre agentes que razonan y actuan: el modelo sirve como linea base SFT para comparar con variantes entrenadas con RL de creencias verificables (RLVB), midiendo si el agente actua segun su belief declarado.
- Experimentos de fidelidad de creencia: al exponer una linea de belief explicita, permite medir la coherencia entre lo que el modelo afirma creer y la accion que ejecuta en tareas con evidencia ordenada.
- Evaluacion de pipelines multimodales: al aceptar imagen y texto, se puede usar para probar si el formato belief/action se mantiene cuando la evidencia es visual y no solo textual.
- Reproduccion de resultados del paper: el checkpoint fusionado permite reproducir las condiciones del SFT vanilla sin gestionar el adaptador LoRA por separado.
- Prototipado de asistentes con traza de decision: la separacion belief/action facilita registrar por que el modelo toma una decision, util en entornos de depuracion de agentes.
- Estudio de fusion de LoRA: el modelo documenta la regla de fusion y las comprobaciones de integridad (MERGE-REPORT.json), por lo que sirve como caso de referencia para validar tecnicas de merge en bf16.
- Generacion de datos sinteticos para entrenamiento posterior: las trazas belief/action pueden usarse como datos de partida para etapas de RL o DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; solo documenta comprobaciones de integridad de la fusion (modulos dentro del redondeo bf16, tensores identicos al base y coincidencia del total de bytes).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB para contexto corto.
- En cuantizacion de 8 bits: en torno a 5 GB de pesos; en 4 bits, en torno a 2,5-3 GB, aunque no se documentan ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue en servidor; RTX 4090 (24 GB) y RTX 3090 (24 GB) caben comodamente en bf16; GPUs de 12-16 GB (RTX 4080, 4070 Ti) pueden funcionar en bf16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bf16 y en GPUs de 8-12 GB si se cuantiza (no hay cuantizaciones oficiales publicadas).
- Opciones de despliegue: transformers (libreria declarada); al ser un modelo multimodal image-text-to-text, vLLM, TGI y llama.cpp dependen del soporte de la arquitectura Qwen3.5 en cada herramienta, que no se confirma en la informacion disponible. Ollama/llama.cpp requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| vanilla-sft-belief-qwen3.5-4b | 4,66 B | no disponible | imagen + texto | no disponible | SFT vanilla con formato belief/action, LoRA fusionado |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | imagen + texto | segun el base (no disponible aqui) | Modelo original sin ajuste de creencias |
| Variantes RLVB del paper | no disponible | no disponible | no disponible | no disponible | Entrenadas con RL de creencias verificables; comparacion cualitativa |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un artefacto de investigacion (SFT vanilla) y no esta validado para uso en produccion.
- La fusion en bf16 puede producir diferencias numericas ligeras respecto a ejecutar base + adaptador por separado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. La licencia del base Qwen3.5-4B tampoco se detalla en la informacion proporcionada, por lo que hay que consultarla directamente.
- Idiomas soportados no documentados; el comportamiento multilingue depende del base y no esta verificado.
- Longitud de contexto no documentada; no se debe asumir una ventana concreta sin comprobarla en el base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la linea de belief explicita no garantiza que la accion sea correcta, solo que sea coherente con la creencia declarada.
- Sesgos: no documentados; heredados del dataset del base, que no se describe.
- Capacidades de tool calling y agenticas no confirmadas en esta variante.
- El entrenamiento fue muy corto (50 pasos, 32 partidas), por lo que el ajuste puede ser limitado y sobreajustado al formato de evidencia concreto (pack-v56-8b99722).
- El repo es pequeno en descargas (62) y likes (2); no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/vanilla-sft-belief-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Pagina del proyecto: https://declare-lab.github.io/RLVB/
