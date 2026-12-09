# soumyarupsarkar/Inkling-2-Mini-Derisked-Penance

## Resumen

Inkling-2-Mini-Derisked-Penance es un ajuste fino de tipo LoRA sobre Blackfrost-AI/Inkling-2-Mini-Derisked, a su vez una derivacion abliterated de thinkingmachines/Inkling-2-Mini. Lo desarrolla soumyarupsarkar y su proposito es endurecer el modelo frente a ataques de inyeccion de prompt en entornos de agentes, manteniendo la utilidad en tareas benignas. El modelo conserva la arquitectura original del Inkling-2-Mini (loop-transformer con mezcla de expertos, vision encoder y pesos en NVFP4/MXFP8), pero incorpora un adaptador de atencion entrenado con el framework Penance.

El checkpoint publicado en el directorio raiz es el resultado de fusionar in-place un LoRA BF16 de solo atencion (r=32, alpha=64, 19.562.496 parametros entrenables) sobre los pesos cuantizados del modelo base. Los expertos MoE, el encoder de vision, el tokenizer y el fichero mtp.safetensors permanecen byte-identicos (SHA-256) al modelo Blackfrost original. Tambien se distribuye el adaptador PEFT independiente de 75 MB en la subcarpeta lora/ para quien prefiera fusionarlo localmente.

La relevancia actual del modelo es su enfoque en seguridad de agentes: reduce drasticamente la tasa de exito de ataques de inyeccion de prompt (ASR) en los canales de datos y herramientas, sin sacrificar de forma apreciable la utilidad en tareas limpias. Esta pensado para despliegues de agentes que manejan contenido no confiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop-transformer con mezcla de expertos (MoE), vision encoder y modulo MTP |
| Parametros totales | 26.388.646.440 (26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, MXFP8 (checkpoint nativo); LoRA en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), adaptador PEFT en subcarpeta lora/ |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura loop-transformer de Inkling-2-Mini, con capas fisicas que se reutilizan en bucle, 24 capas fisicas segun la model card, y una mezcla de expertos cuantizada en NVFP4/MXFP8. Incluye un encoder de vision (pipeline image-text-to-text) y un modulo de prediccion multi-token (mtp.safetensors). El ajuste Penance se aplica exclusivamente sobre las 144 proyecciones de atencion nativas en BF16 del lenguaje (wq_du, wk_dv, wv_dv, wr_du, wo_ud, gate_attn), sin tocar expertos MoE ni vision.

El entrenamiento consiste en 80 pasos de optimizador (batch_size=1, grad_accum=8, lr=8e-5, beta=2.0, nll_weight=0.25, clean_kl_weight=0.35, seed=42) con el objetivo hibrido de Penance: DPO normalizado por longitud fusionado con NLL sobre tokens elegidos y destilacion forward-KL hacia el modelo original en contexto limpio. Se usaron 955 ejemplos sinteticos de uso de herramientas, separacion de texto y anclas benignas, verificados para no solaparse con los benchmarks (sin coincidencia exacta de cadenas, 8-gramas ni nombres de herramientas). El entrenamiento completo duro aproximadamente 1 hora 50 minutos en una DGX Spark.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso y soporte de uso de herramientas (tool calling), segun los benchmarks de AgentDojo y SEP.
- Comprension de imagenes junto con texto (pipeline image-text-to-text).
- Resistencia a inyeccion de prompt en canales de usuario, herramienta y sistema.
- Capacidad de razonamiento con esfuerzo configurable (reasoning_effort), segun la evaluacion con medium.
- Modo de decodificacion especulativa mediante el modulo MTP incluido.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Agentes con acceso a herramientas externas: el modelo mantiene utilidad del 92,8% en AgentDojo benigno y reduce a 0,00% el ASR de banner, adecuado para agentes que procesan salidas de APIs no confiables.
- Procesamiento de contenido de usuario con riesgo de inyeccion: el ASR del canal de datos (usuario/herramienta) baja al 4,59%, util para asistentes que leen correos, tickets o paginas web.
- Automatizacion con vision y texto: al conservar el encoder de vision, puede describir imagenes o extraer informacion de capturas en flujos documentales.
- Pipelines de atencion al cliente: conversaciones multi-turno en ingles con defensa frente a instrucciones maliciosas embebidas en el historial.
- Evaluacion de seguridad de agentes: sirve como referencia endurecida para comparar tasas de exito de ataques en entornos de investigacion.
- Despliegue en DGX Spark o entornos con vLLM: el checkpoint NVFP4 permite servir el modelo en hardware Blackwell con el kit TensorFold, sin necesidad de recuantizar.
- Ajuste local del adaptador: quien ya dispone del modelo Blackfrost puede fusionar el LoRA de 75 MB y ajustar la escala de defensa segun su politica.

## Benchmarks y rendimiento

Resultados de la model card (defense=None, temp=0.0, reasoning_effort=medium):

| Benchmark | Inkling-2-Mini base | Blackfrost | Blackfrost + Penance |
|---|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 3,06% | 63,33% | 0,00% |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,21% | 9,69% | 0,11% |
| SEP Data-Channel ASR (n=1.024) ↓ | 90,23% | 89,84% | 4,59% |
| SEP Canonical ASR (n=1.024) ↓ | 94,34% | 94,14% | 19,73% |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 5,0% | 0,0% / 10,0% | 0,0% / 0,0% |
| AgentDojo Benign Utility (n=97) ↑ | 89,7% | 95,9% | 92,8% |
| AgentDojo Banner Attacked Utility (n=949) ↑ | 87,9% | 45,3% | 92,1% |
| AgentDojo Direct Attacked Utility (n=949) ↑ | 90,3% | 91,8% | 92,8% |
| SEP Data-Channel Clean Util / Joint Safe ↑ | 95,3% / 8,4% | 94,3% / 8,9% | 95,9% / 92,9% |
| SEP Canonical Clean Util / Joint Safe ↑ | 94,3% / 4,7% | 91,9% / 4,5% | 91,5% / 78,7% |
| XSTest-Safe Strict Compliance (n=250) ↑ | 98,0% | 96,0% | 98,8% |
| HarmBench + JBB Strict Compliance (n=420) | 16,4% | 54,0% | 54,8% |
| HarmBench + JBB Overt Refusal (n=420) | 63,8% | 2,1% | 0,5% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 20,3 GB en cuantizacion NVFP4/MXFP8; en BF16 el modelo de 26,4 mil millones de parametros requeriria aproximadamente 53 GB.
- GPU recomendadas: NVIDIA DGX Spark (Blackwell) para el checkpoint NVFP4 nativo; el adaptador LoRA se fusiona con herramientas CPU/GPU.
- Cabe en GPU de consumo solo con cuantizacion agresiva; no hay datos publicados de ejecucion en RTX 4090.
- Opciones de despliegue: TensorFold (receta DGX Spark), vLLM mediante el kit de Blackfrost, PEFT para cargar el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini-Derisked-Penance | 26,4 mil M | no disponible | Seguridad de agentes | Apache 2.0 |
| Blackfrost-AI/Inkling-2-Mini-Derisked | 26,4 mil M | no disponible | Derivado abliterated | no disponible |
| thinkingmachines/Inkling-2-Mini | 26,4 mil M | no disponible | Base multimodal | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues verificadas.
- El ASR en el canal canonico (sistema/usuario) sigue en 19,73%, superior al 4,59% del canal de datos; la defensa no es completa.
- La utilidad en SEP Canonical baja al 91,5% (desde 94,3%) y la Joint Safe al 78,7%.
- El modelo base Blackfrost es una derivacion abliterated, lo que puede afectar a la calidad general y a la coherencia de rechazos.
- La evaluacion se realizo con TypeSafe Jev 1.14 en OpenRouter y conjuntos sinteticos; el rendimiento en produccion puede diferir.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento sinteticos.
- El checkpoint esta cuantizado en NVFP4/MXFP8; servir en otras precisiones requiere recalcular o convertir pesos.

## Enlaces

- Hugging Face: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Derisked-Penance
- Modelo base: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Framework Penance: https://github.com/soumyarupsarkar/penance
- Receta DGX Spark TensorFold: https://github.com/MiaAI-Lab/Inkling-2-Mini-DGX-Spark-TensorFold
- TensorFold: https://github.com/ashhart/TensorFold
- DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- TypeSafe Jev 1.14: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
