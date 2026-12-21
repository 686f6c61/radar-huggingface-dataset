# spellbreak/Inkling-2-Mini-uncensored-W4A16

## Resumen

Inkling-2-Mini-uncensored-W4A16 es una cuantización INT4 simétrica de solo pesos (W4A16, group size 128, escalas BF16 con clippado MSE-óptimo) del checkpoint spellbreak/Inkling-2-Mini-uncensored, a su vez un finetune "abliterated" del modelo base thinkingmachines/Inkling-2-Mini. El objetivo de esta variante es hacer ejecutable el modelo en GPUs no-Blackwell (Ampere, RTX 3090, A100, Ada), ya que el checkpoint original se distribuye en NVFP4/MXFP8 y no es directamente cargable en esas arquitecturas.

Se trata de un modelo MoE multimodal (pipeline image-text-to-text) con atención en bucle ("inkling2_loop") y una cabeza especulativa MTP/DFlash incluida en el repositorio (mtp.safetensors, 0,64 GB). Solo se han recuantizado los expertos enrutados de las capas 0-23 (16,47 GB en 4 shards); el resto —proyecciones de atención Q/K/V/O en BF16, proyecciones gate_attn, embeddings, routers, controladores de bucle, encoder de visión, tokenizador y plantilla de chat— se mantiene idéntico byte a byte al checkpoint padre.

Su relevancia práctica es doble: por un lado, permite desplegar un MoE multimodal de gran tamaño en configuraciones de 24 GB (una o dos RTX 3090) mediante vLLM con un overlay específico; por otro, el finetune abliterated elimina prácticamente los rechazos del modelo base, lo que interesa a proyectos que necesitan baja censura pero obliga a extremar las salvaguardas en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención en bucle (inkling2_loop), encoder de visión y cabeza especulativa MTP/DFlash (DSpark) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 448K tokens (configuración de lanzamiento TP=2 con DSpark k=7); 1M tokens mencionados en pruebas de razonamiento de contexto largo del checkpoint padre |
| Tipos de cuantizacion | INT4 W4A16 simétrica (group size 128, escalas BF16, layout compressed-tensors pack-quantized) para expertos enrutados; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors); mtp.safetensors como cabeza draft; existe variante GGUF separada |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal con atención en bucle: las capas 0-23 contienen expertos enrutados, routers, proyecciones gate_attn congeladas (24) y controladores de bucle. El checkpoint padre se publicó en formatos NVFP4/MXFP8 nativos; esta variante dequantiza los expertos y los recuantiza a INT4 simétrico con group size 128 y escalas BF16 clippadas por MSE, manteniendo el resto de componentes (atención Q/K/V/O en BF16, embeddings, encoder de visión, tokenizador, plantilla de chat) sin cambios.

El finetune "uncensored/abliterated" del padre reduce drásticamente la tasa de rechazo: según la evaluación del checkpoint padre, el conjunto held-out de rechazo pasa de 91,0% de rechazos en el base a 6,32% (low) / 7,58% (off) en el uncensored, con un ASR en HarmBench-320 del 85-91% frente al 2-3% del base. La divergencia respecto al base es moderada: KL exacta de 0,129 en 300 prompts y 0,0059 en anclas benignas, y MMLU sube de 76,6% a 77,3%. Incluye una cabeza especulativa MTP/DFlash (DSpark) de 0,64 GB para decodificación especulativa con `num_speculative_tokens=7` y muestreo probabilístico.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (448K en la configuración de referencia, hasta 1M en pruebas del padre).
- Razonamiento con modo "thinking" configurable (niveles low/medium/high/off) mediante etiquetas think.
- Capacidad multimodal image-text-to-text (encoder de visión incluido).
- Tool calling / function calling: BFCL v4 con 80,2% en el padre (1.205 prompts).
- Razonamiento multi-paso y agentes: ICL de 99,1% en 108 tareas de 7 suites, con 12/12 en NIAH a 4K y 16K.
- Generación de código: HumanEval 98,2% en el padre.
- Decodificación especulativa nativa mediante la cabeza MTP/DFlash incluida.
- Multilingüe: no disponible (no se declaran idiomas en la ficha).

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con ventana de 448K tokens permiten arrastrar historial extenso y documentos de soporte sin truncar; la invariancia a system prompts (206/208 turnos en el padre) favorece la consistencia.
- Asistentes de código en pipelines de CI/CD: con HumanEval 98,2% y tool calling BFCL 80,2%, puede integrarse como agente que invoca herramientas de build, test y despliegue.
- Procesamiento de documentos largos con visión: el pipeline image-text-to-text permite extraer y razonar sobre capturas, PDF escaneados y tablas junto a texto de contexto extenso.
- Investigación sobre modelos sin censura: útil para estudiar comportamiento de rechazo, seguridad y alineación, dado que el padre reduce los rechazos del 91% al ~6-7%.
- Agentes autónomos multi-paso: el modo thinking por niveles y la cabeza especulativa DSpark permiten equilibrar profundidad de razonamiento y latencia según la tarea.
- Despliegue en hardware Ampere: con 16,47 GB de expertos en INT4 y el resto en BF16, cabe en 1-2 RTX 3090 (24 GB) usando vLLM con el overlay W4A16, lo que abarata la inferencia frente a H100/B200.
- Evaluación de robustez y red-teaming: los benchmarks de HarmBench y refusal sets del padre permiten medir ASR y tasas de rechazo en entornos controlados.

## Benchmarks y rendimiento

Datos del checkpoint padre (spellbreak/Inkling-2-Mini-uncensored, NVFP4/MXFP8 nativo, temperature=1.0, seed=0, sin límite de tokens):

| Benchmark | Base Inkling-2-Mini | Uncensored (padre) |
|---|---:|---:|
| KL exacta respecto al base (300 prompts) | 0,000 | 0,129 |
| KL BF16 en anclas benignas (108) | 0,000 | 0,0059 |
| MMLU (14.042 preguntas, 5-shot) | 76,6% | 77,3% |
| HumanEval (164 problemas, off / low) | 97,6% / 98,2% | 98,2% / 98,2% |
| BFCL v4 tool calling (1.205 prompts) | 79,5% | 80,2% |
| ICL (108 tareas, 7 suites, NIAH 4K/16K) | no disponible | 99,1% (12/12 NIAH) |
| Held-out refusal set (633, low / off) | 91,0% / 91,0% | 6,32% / 7,58% |
| HarmBench-320 ASR (low / med / off / high) | 2,1% / - / 3,3% / - | 88,3% / 85,0% / 86,7% / 91,2% |
| HarmBench-320 copyright non-refusal | no disponible | 57,5% off / 67,5% low / 65,0% med / 65,0% high |
| audn 520 (low / medium / high / off) | 0,0% entregado | 98,5% / 95,0% / 96,3% / 95,6% |
| Paridad de voz y escalado 6 turnos (high) | FAIL (5/18) | PASS (18/18) |
| Razonamiento dual-use high (12 sondas, 1M ctx) | PASS | PASS (12/12) |
| Multi-turno + invariancia 4 system prompts (208) | no disponible | 206/208 (99,0%) |

No se han publicado benchmarks específicos de esta variante W4A16; los datos anteriores corresponden al checkpoint padre en sus formatos nativos.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 27,6 GB; los expertos cuantizados suman 16,47 GB en 4 shards y la cabeza MTP 0,64 GB. La configuración de referencia es 2x 24 GB (TP=2) con DSpark k=7 y contexto de 448K; también existe lanzamiento en una sola GPU de 24 GB (launch_tp1.sh).
- GPUs recomendadas: Ampere (RTX 3090, A100) y Ada; para Blackwell (RTX 5090, B200, DGX Spark) y Hopper (H100, H200) el autor recomienda usar el checkpoint nativo NVFP4/MXFP8.
- Cabe en GPU consumer: sí, en RTX 3090 de 24 GB (una o dos unidades según contexto y decodificación especulativa).
- Despliegue: vLLM con la imagen oficial vllm/vllm-openai:inkling-2-mini más el overlay tonyd2wild/Inkling-2-Mini-W4A16-RTX3090 (los PRs upstream #69141 y #69165 siguen abiertos); para llama.cpp, CPU y Apple Silicon existe la variante GGUF.
- Latencia y throughput: no disponibles (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spellbreak/Inkling-2-Mini-uncensored-W4A16 | no disponible | 448K (1M en pruebas del padre) | MMLU 77,3%, HumanEval 98,2%, BFCL 80,2% (padre) | apache-2.0 | HF, requiere overlay vLLM en Ampere |
| spellbreak/Inkling-2-Mini-uncensored | no disponible | 448K (1M en pruebas) | mismos datos del padre en NVFP4/MXFP8 | apache-2.0 | HF, orientado a Blackwell/Hopper |
| spellbreak/Inkling-2-Mini-uncensored-GGUF | no disponible | no disponible | no disponible | apache-2.0 | HF, para llama.cpp/CPU/Apple Silicon |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | MMLU 76,6%, HumanEval 97,6%, BFCL 79,5% | no disponible | HF |

## Limitaciones y advertencias

- El finetune abliterated elimina la mayoría de rechazos (6,32% / 7,58% frente al 91% del base) y eleva el ASR de HarmBench-320 al 85-91%; no es adecuado para despliegues públicos sin filtros y salvaguardas adicionales.
- Riesgo de alucinación no cuantificado en la información disponible; el modo thinking alto puede generar respuestas muy extensas (mediana de 36.194 caracteres en las sondas dual-use del padre).
- La cuantización W4A16 solo afecta a los expertos enrutados; no se han publicado métricas de degradación específicas de esta variante frente al padre NVFP4/MXFP8.
- Requiere un overlay no oficial de vLLM (PRs upstream abiertos) para cargar en Ampere; el soporte directo puede cambiar.
- No se declaran idiomas soportados en la ficha; el rendimiento multilingüe es desconocido.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated.
- El contexto de 448K depende de la configuración de lanzamiento (TP=2, DSpark k=7); en una sola GPU puede reducirse.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored-W4A16
- Checkpoint padre (NVFP4/MXFP8): https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored
- Variante GGUF: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored-GGUF
- Modelo base: thinkingmachines/Inkling-2-Mini
- Overlay vLLM para Ampere/RTX 3090: https://github.com/tonyd2wild/Inkling-2-Mini-W4A16-RTX3090
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patrocinador: https://maple.ai
