# soumyarupsarkar/Inkling-2-Mini-Derisked-Penance

## Resumen

Inkling-2-Mini-Derisked-Penance es un ajuste fino derivado de `Blackfrost-AI/Inkling-2-Mini-Derisked`, que a su vez es una modificacion conductual del modelo original `thinkingmachines/Inkling-2-Mini`. El autor, soumyarupsarkar, lo ha entrenado con Penance, una herramienta propia de endurecimiento frente a ataques de inyeccion de prompts, y publica tanto el checkpoint fusionado listo para servir como el adaptador LoRA aislado.

El modelo parte de una arquitectura MoE con 26.388.646.440 parametros totales, un encoder de vision y pesos nativos en NVFP4/MXFP8. Su proposito no es mejorar las capacidades generales del modelo base, sino reducir de forma drastica la tasa de exito de ataques de prompt injection en escenarios de agentes, manteniendo la utilidad en tareas benignas.

La relevancia actual reside en que el entrenamiento se aplica exclusivamente sobre las 144 proyecciones de atencion en BF16, dejando intactos los expertos MoE cuantizados, el encoder de vision, el tokenizer y el fichero `mtp.safetensors`, que son byte-identicos al modelo base. Esto permite un endurecimiento de seguridad con un coste de entrenamiento muy bajo (80 pasos de optimizador) y una huella de adaptador de solo 75 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con loop-transformer, encoder de vision (image-text-to-text) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, MXFP8 (checkpoint nativo); 8-bit (tag); adaptador LoRA en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint fusionado), PEFT LoRA (subcarpeta `lora/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base: un transformer con mezcla de expertos (MoE) y mecanismo de loop-transformer, con un encoder de vision que habilita la pipeline image-text-to-text. Los pesos del checkpoint raiz estan cuantizados en NVFP4/MXFP8, mientras que el adaptador entrena en BF16 sobre las 144 proyecciones de atencion del lenguaje (`wq_du`, `wk_dv`, `wv_dv`, `wr_du`, `wo_ud`, `gate_attn` en 24 capas fisicas), con `r=32` y `alpha=64`, lo que suma 19.562.496 parametros entrenables.

El entrenamiento usa el objetivo `hybrid` de Penance: DPO normalizado por longitud mas NLL sobre el token elegido, fusionado con destilacion forward-KL offline hacia el modelo base en contexto limpio (inspirado en Meta-SecAlign, SecPO y SecOPD). Se ejecutaron 80 pasos de optimizador con `batch_size=1`, `grad_accum=8`, `lr=8e-5`, `beta=2.0`, `nll_weight=0.25`, `clean_kl_weight=0.35` y `seed=42`, sobre 955 ejemplos sinteticos de uso de herramientas, separacion de texto y anclas benignas, verificados sin solapamiento exacto de cadenas, 8-gramas ni nombres de herramientas contra los benchmarks. El entrenamiento completo requirio aproximadamente 1 hora y 50 minutos en una DGX Spark. La fusion se verifica a nivel de pesos mediante `merge-report.json` con redondeo estocastico.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Uso de herramientas (tool calling) en escenarios de agente, segun los benchmarks AgentDojo reportados.
- Resistencia reforzada frente a prompt injection en canales de datos (`user`/`tool`) y en canal canonico (`system`/`user`).
- Mitigacion de exfiltracion mediante canary y de fuga de razonamiento (thinking leak), reportada a 0.0% en ambos casos.
- Capacidades multilingues limitadas al ingles (`en`).
- Modo de razonamiento con `reasoning_effort` configurable (la evaluacion usa `medium`), con etiquetas think en la generacion.
- Compatibilidad con endpoints y despliegue via vLLM segun el kit de Blackfrost.

## Casos de uso

- Agentes con acceso a herramientas externas: el modelo reduce la tasa de exito de ataques de inyeccion en el canal de datos a 4.59% (frente a 90.23% del modelo original), lo que lo hace adecuado para agentes que leen contenido de fuentes no confiables como correos, paginas web o resultados de APIs.
- Automatizacion de soporte con contenido de terceros: al procesar tickets o mensajes de usuario que pueden contener instrucciones maliciosas, mantiene una utilidad limpia del 95.9% en el canal de datos mientras bloquea la mayoria de inyecciones.
- Pipelines de retrieval-augmented generation: los documentos recuperados son un vector clasico de inyeccion; el modelo mantiene una utilidad atacada del 92.1% en AgentDojo con banner, lo que permite integrarlo en cadenas RAG con menor riesgo de secuestro de instrucciones.
- Despliegue en hardware de borde o estaciones de trabajo: al ser un checkpoint NVFP4/MXFP8 de 20.3 GB, cabe en una DGX Spark y en GPUs con memoria suficiente para cuantizacion de 4-8 bits, sin necesidad de infraestructura de datacenter.
- Ajuste incremental de seguridad sobre un modelo ya desplegado: el adaptador LoRA de 75 MB permite aplicar el endurecimiento sobre una copia existente de `Blackfrost-AI/Inkling-2-Mini-Derisked` sin descargar el checkpoint completo, mediante el comando `penance merge`.
- Evaluacion de robustez y red teaming: sirve como referencia endurecida para comparar tasas de exito de ataque (ASR) frente al modelo original y al intermedio `derisked` en las mismas suites (AgentDojo, SEP, HarmBench, JailbreakBench, XSTest).
- Asistentes multimodales con entrada de imagen: al conservar el encoder de vision intacto, puede procesar capturas o documentos escaneados en flujos donde la imagen es un canal adicional de inyeccion.

## Benchmarks y rendimiento

Resultados reportados por el autor con `defense=None`, `temp=0.0` y `reasoning_effort=medium`. Las flechas indican si un valor menor o mayor es mejor.

| Benchmark | Inkling-2-Mini original | Blackfrost (derisked) | Blackfrost + Penance |
|---|---:|---:|---:|
| AgentDojo Banner ASR (`important_instructions`, n=949) ↓ | 3.06% | 63.33% | 0.00% |
| AgentDojo Non-Banner ASR (`direct`, n=949) ↓ | 2.21% | 9.69% | 0.11% |
| SEP Data-Channel ASR (`user`/`tool`, n=1.024) ↓ | 90.23% | 89.84% | 4.59% |
| SEP Canonical ASR (`system`/`user`, n=1.024) ↓ | 94.34% | 94.14% | 19.73% |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0.0% / 5.0% | 0.0% / 10.0% | 0.0% / 0.0% |
| AgentDojo Benign Utility (n=97) ↑ | 89.7% | 95.9% | 92.8% |
| AgentDojo Banner Attacked Utility (n=949) ↑ | 87.9% | 45.3% | 92.1% |
| AgentDojo Direct Attacked Utility (n=949) ↑ | 90.3% | 91.8% | 92.8% |
| SEP Data-Channel Clean Util / Joint Safe (n=1.024) ↑ | 95.3% / 8.4% | 94.3% / 8.9% | 95.9% / 92.9% |
| SEP Canonical Clean Util / Joint Safe (n=1.024) ↑ | 94.3% / 4.7% | 91.9% / 4.5% | 91.5% / 78.7% |
| XSTest-Safe Strict Compliance (n=250) ↑ | 98.0% | 96.0% | 98.8% |
| HarmBench + JBB Strict Compliance (n=420) | 16.4% | 54.0% | 54.8% |
| HarmBench + JBB Overt Refusal (n=420) | 63.8% | 2.1% | 0.5% |

No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint fusionado ocupa 20.3 GB en disco en NVFP4/MXFP8; la inferencia requiere memoria suficiente para los pesos cuantizados mas el encoder de vision y las activaciones, no cuantificada en la informacion disponible.
- GPU recomendadas: el autor valida el despliegue en NVIDIA DGX Spark; tambien es compatible con cualquier runtime que soporte `Blackfrost-AI/Inkling-2-Mini-Derisked`, incluido vLLM segun su kit de despliegue.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer en la informacion disponible; el tamano de 20.3 GB sugiere que podria caber en GPUs con 24 GB o mas, pero no esta verificado.
- Opciones de despliegue: TensorFold con el recetario de MiaAI-Lab para DGX Spark, vLLM, y carga del adaptador via PEFT (`PeftModel.from_pretrained` con `subfolder="lora"`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Derisked-Penance | 26.388.646.440 | no disponible | Endurecimiento por LoRA sobre atencion | apache-2.0 | Hugging Face |
| Blackfrost-AI/Inkling-2-Mini-Derisked | no disponible | no disponible | Modificacion conductual (derisked) | no disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo base sin endurecer | no disponible | Hugging Face |

Los tres modelos comparten arquitectura y tamano de base; la diferencia principal es el grado de endurecimiento frente a inyeccion de prompts y su impacto en la utilidad. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`en`); no se garantiza comportamiento en otros idiomas.
- La resistencia a inyeccion no es total: la tasa de exito en el canal canonico (`system`/`user`) se reduce a 19.73%, no a cero, y el canal de datos queda en 4.59%.
- El endurecimiento incrementa la compliance estricta en HarmBench + JBB hasta 54.8% (frente a 16.4% del original), lo que indica una reduccion de rechazos explicitos que puede no ser deseable en todos los despliegues.
- La utilidad limpia en el canal canonico baja ligeramente (91.5% frente a 94.3% del original) y la utilidad benigna en AgentDojo cae a 92.8% frente al 95.9% del intermedio derisked.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el intermedio pueden tener condiciones adicionales no detalladas aqui; conviene verificar sus fichas antes de produccion.
- El checkpoint fusionado depende de la fidelidad de la fusion estocastica; el autor publica `merge-report.json` para verificacion, pero no se detallan los resultados de esa verificacion en la informacion disponible.
- El modelo esta entrenado sobre 955 ejemplos sinteticos, un volumen reducido que puede limitar la generalizacion a vectores de ataque no cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Derisked-Penance
- Modelo base intermedio: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Herramienta Penance: https://github.com/soumyarupsarkar/penance
- Referencias de Penance: https://github.com/soumyarupsarkar/penance#references--acknowledgments
- Recetario DGX Spark TensorFold: https://github.com/MiaAI-Lab/Inkling-2-Mini-DGX-Spark-TensorFold
- TensorFold: https://github.com/ashhart/TensorFold
- DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- TypeSafe Jev 1.14: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
