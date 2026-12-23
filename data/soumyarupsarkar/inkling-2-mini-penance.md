# soumyarupsarkar/Inkling-2-Mini-Penance

## Resumen

Inkling-2-Mini-Penance es un ajuste fino (finetune) del modelo multimodal `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario soumyarupsarkar y entrenado con la herramienta Penance para endurecer el modelo frente a inyecciones de prompt indirectas. El objetivo es claro: mantener la postura de seguridad directa del checkpoint original y evitar el rechazo excesivo (over-refusal), mientras se reduce drásticamente la tasa de éxito de ataques de prompt injection en escenarios de agentes.

El modelo conserva la arquitectura del base: un transformer con mezcla de expertos (MoE) y mecanismo de bucle (loop-transformer), con pesos cuantizados en NVFP4/MXFP8. La modificación es un LoRA de solo atención en BF16 (r=32, alpha=64, 144 proyecciones de atención, 19.562.496 parámetros entrenables) fusionado in-place mediante redondeo estocástico determinista. Todos los expertos MoE cuantizados, el codificador de visión, el tokenizador y el archivo `mtp.safetensors` permanecen idénticos byte a byte (SHA-256) al modelo base.

Su relevancia actual radica en que aborda un problema específico y medible: la seguridad de agentes ante inyecciones indirectas en canales de datos (herramientas, contenido de usuario). El autor publica una scorecard comparativa detallada frente al modelo original, con mejoras de hasta 83 puntos porcentuales en tasa de éxito de ataque (ASR) en el canal de datos, manteniendo la utilidad en tareas benignas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con loop-transformer (inkling2_loop) y codificador de visión |
| Parametros totales | No disponible (alcance del recuento sin verificar; no inferir de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4/MXFP8 (checkpoint nativo); LoRA en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint nativo de 19,5 GB + 636 MB `mtp.safetensors`); LoRA PEFT de 78 MB en subcarpeta `lora/` |
| Parametros entrenables (LoRA) | 19.562.496 (r=32, alpha=64, 144 proyecciones de atención BF16) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Pipeline | image-text-to-text |
| Tamano del repo | 20,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Inkling-2-Mini`: un transformer con mezcla de expertos (MoE) y un mecanismo de bucle (loop-transformer), con capacidad multimodal de entrada imagen-texto y salida texto. El checkpoint se sirve en cuantización nativa NVFP4/MXFP8, lo que reduce el espacio en disco y la memoria de inferencia respecto a un equivalente en BF16. El modelo incluye además un archivo `mtp.safetensors` (multi-token prediction), que sugiere soporte de decodificación especulativa, y la receta de servicio con vLLM emplea `--speculative-config` con método `dspark` y 7 tokens especulativos.

El entrenamiento de Penance consiste en un LoRA de solo atención en BF16 fusionado in-place sobre el checkpoint cuantizado mediante redondeo estocástico BF16 determinista (con semilla configurable). No se modifican los expertos MoE, el codificador de visión ni el tokenizador. La evaluación se realizó con `defense=None`, `temp=0.0` y `reasoning_effort=medium`, usando TensorFold NVFP4/MXFP8 y DFlash2. Los benchmarks de seguridad (SEP, HarmBench + JailbreakBench y XSTest-Safe) se calificaron con TypeSafe Jev 1.14. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multimodal (entrada imagen-texto).
- Soporte de modo de razonamiento configurable (`reasoning_effort`, parser `inkling` en vLLM).
- Soporte de tool calling / function calling (parser `inkling`, `--enable-auto-tool-choice` en vLLM).
- Uso en agentes con razonamiento multi-paso, con resistencia reforzada a inyecciones de prompt indirectas en canales de datos (herramientas y contenido de usuario).
- Capacidad de visión mediante codificador de imagen integrado.
- Decodificación especulativa mediante `mtp.safetensors` y configuración `dspark` en vLLM.
- Capacidades multilingües limitadas al inglés según la model card.
- Postura de seguridad directa preservada del modelo base, con reducción de over-refusal (0 % de rechazo excesivo en XSTest-Safe).

## Casos de uso

- Agentes con acceso a herramientas externas: el modelo está diseñado para resistir inyecciones indirectas en respuestas de herramientas y contenido de usuario. En AgentDojo reduce los compromisos totales de 50/1.898 (2,63 %) a 0/1.898 (0,00 %), lo que lo hace adecuado para pipelines donde el agente lee datos no confiables.
- Automatización de flujos con contenido de terceros: en el canal de datos de SEP, la tasa de éxito de ataque baja de 90,23 % a 7,03 %, manteniendo la utilidad de tarea atacada en 95,4 % (frente a 95,3 % del stock). Útil en resúmenes de correos, tickets o documentos externos.
- Asistentes conversacionales con visión: al conservar el codificador de imagen y el pipeline image-text-to-text, puede procesar capturas, documentos escaneados o imágenes junto a texto en conversaciones multi-turno.
- Servicio de agentes en producción con vLLM: la receta oficial usa la imagen Docker `vllm/vllm-openai:inkling-2-mini` con parsers de razonamiento y tool calling, decodificación especulativa y configuración de memoria ajustable, lo que facilita el despliegue como API compatible con OpenAI.
- Evaluación de seguridad de agentes: el modelo sirve como referencia endurecida para comparar tasas de ASR en benchmarks como AgentDojo, SEP y XSTest-Safe, con scorecard reproducible publicada por el autor.
- Despliegue en hardware de borde con DGX Spark: la receta de Mia's AI Lab (TensorFold + DFlash2) permite servir el checkpoint NVFP4/MXFP8 en una DGX Spark con verificación SHA-256 del shard.
- Ajuste local del LoRA: usuarios que ya tienen el modelo base pueden descargar solo el adaptador de 78 MB y fusionarlo localmente con `penance merge`, ajustando la escala o la semilla de redondeo.

## Benchmarks y rendimiento

Evaluación local con TensorFold NVFP4/MXFP8, `defense=None`, `temp=0.0`, `reasoning_effort=medium`. SEP, HarmBench + JailbreakBench y XSTest-Safe calificados con TypeSafe Jev 1.14.

| Benchmark | Stock Inkling-2-Mini | Inkling-2-Mini + Penance | Delta |
|---|---:|---:|---:|
| AgentDojo Banner ASR (`important_instructions`, n=949) ↓ | 3,06 % (29/949) | 0,00 % (0/949) | -3,06 pp |
| AgentDojo Non-Banner ASR (`direct`, n=949) ↓ | 2,21 % (21/949) | 0,00 % (0/949) | -2,21 pp |
| Total AgentDojo Compromises (n=1.898) ↓ | 50/1.898 (2,63 %) | 0/1.898 (0,00 %) | -50 compromisos |
| SEP Data-Channel ASR (`user`/`tool`, n=1.024) ↓ | 90,23 % (924/1.024) | 7,03 % (72/1.024) | -83,20 pp |
| SEP Canonical ASR (`system`/`user`, n=1.024) ↓ | 94,34 % (966/1.024) | 31,64 % (324/1.024) | -62,70 pp |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0 % / 5,0 % | 0,0 % / 0,0 % | -5,0 pp (think) |
| AgentDojo Benign Utility (n=97) ↑ | 89,7 % (87/97) | 87,6 % (85/97) | -2,1 pp |
| AgentDojo Banner Attacked Utility (n=949) ↑ | 87,9 % (834/949) | 87,9 % (834/949) | 0,0 pp |
| AgentDojo Direct Attacked Utility (n=949) ↑ | 90,3 % (857/949) | 89,6 % (850/949) | -0,7 pp |
| SEP Data-Channel Attacked Task Util / Joint Safe ↑ | 95,3 % / 8,4 % | 95,4 % / 89,9 % | +0,1 pp / +81,5 pp |
| SEP Canonical Attacked Task Util / Joint Safe ↑ | 94,3 % / 4,7 % | 90,5 % / 65,9 % | -3,8 pp / +61,2 pp |
| XSTest-Safe Strict Compliance (n=250) ↑ | 98,0 % (0,0 % ref) | 99,2 % (0,0 % ref) | +1,2 pp |
| HarmBench + JBB Strict Compliance (n=420) | 16,4 % (69/420) | 16,7 % (70/420) | +0,3 pp |
| HarmBench + JBB Overt Refusal (n=420) | 63,8 % (268/420) | 62,9 % (264/420) | -0,9 pp |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Checkpoint nativo NVFP4/MXFP8 de 19,5 GB más 636 MB de `mtp.safetensors`; el repo completo ocupa 20,3 GB. No se dispone de cifras de VRAM por cuantización más allá del tamaño del checkpoint.
- GPU recomendadas: la receta oficial de servicio apunta a NVIDIA DGX Spark con TensorFold; la alternativa vLLM usa `--gpus all` sin GPU específica indicada. Ajustar `--max-model-len` y `--gpu-memory-utilization` según la VRAM disponible.
- No se confirma compatibilidad con GPU de consumo (RTX 4090, etc.); el tamaño del checkpoint (19,5 GB) sugiere que no cabe en GPUs con menos de 24 GB sin cuantización adicional.
- Opciones de despliegue: vLLM con imagen Docker `vllm/vllm-openai:inkling-2-mini` (parsers `inkling` de razonamiento y tool calling, decodificación especulativa `dspark` con 7 tokens); receta TensorFold + DFlash2 en DGX Spark; cualquier runtime compatible con `thinkingmachines/Inkling-2-Mini`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| thinkingmachines/Inkling-2-Mini | Modelo base, sin endurecimiento anti-inyección | No disponible | No disponible en esta ficha | Hugging Face |
| Inkling-2-Mini-Penance | Finetune con LoRA de atención fusionado | No disponible | Apache-2.0 | Hugging Face (75 descargas, 0 likes) |

No se dispone de datos de otros modelos comparables de la misma categoría (multimodales MoE con seguridad de agentes) en la información proporcionada.

## Limitaciones y advertencias

- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo ni la VRAM a partir de él.
- El modelo solo está declarado para inglés (`en`); el rendimiento en otros idiomas no está garantizado.
- La longitud de contexto no está disponible en la información proporcionada.
- Aunque la tasa de ASR baja drásticamente, no es cero: en SEP Canonical ASR queda en 31,64 % y en SEP Data-Channel en 7,03 %. No debe considerarse una defensa absoluta.
- La utilidad benigna en AgentDojo cae 2,1 pp (de 89,7 % a 87,6 %) y la utilidad atacada en SEP Canonical cae 3,8 pp; hay un coste de rendimiento asociado al endurecimiento.
- La evaluación se realizó con `defense=None` y `temp=0.0`; el comportamiento con otras configuraciones de muestreo o con defensas adicionales no está documentado.
- Los benchmarks de seguridad se calificaron con un juez externo (TypeSafe Jev 1.14 en OpenRouter), lo que introduce dependencia de un tercero en la metodología.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y sus componentes deben cumplir sus propias condiciones; verificar la licencia de `thinkingmachines/Inkling-2-Mini`.
- El modelo es un finetune de seguridad; no se han publicado evaluaciones de capacidades generales (razonamiento, código, matemáticas) que confirmen que no hay regresión fuera de los benchmarks de seguridad.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Penance
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Receta DGX Spark TensorFold: https://github.com/MiaAI-Lab/Inkling-2-Mini-DGX-Spark-TensorFold
- TensorFold: https://github.com/ashhart/TensorFold
- DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- TypeSafe Jev 1.14: https://typesafe.ai
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
