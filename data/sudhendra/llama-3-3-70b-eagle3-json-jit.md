# Sudhendra/Llama-3.3-70B-EAGLE3-JSON-JIT

## Resumen

Llama-3.3-70B-EAGLE3-JSON-JIT es un modelo borrador (draft model) de decodificacion especulativa basado en EAGLE-3, disenado para acelerar la inferencia de Llama-3.3-70B-Instruct. Lo publica el usuario Sudhendra en Hugging Face como checkpoint derivado de `yuhuili/EAGLE3-LLaMA3.3-Instruct-70B`, con aproximadamente 1.576 millones de parametros y un peso de 3,2 GB en formato safetensors.

El problema que resuelve es concreto: el borrador oficial de EAGLE-3 recorta el vocabulario de Llama-3 (128.256 tokens) a 32.000 tokens basandose en corpus de chat generico, lo que provoca una tasa de OOV del 11,22% en JSON nativo sin etiquetas y del 23-25% cuando un harness de agentes envuelve las llamadas a herramientas en etiquetas XML personalizadas como `<tool_call>`. Este checkpoint reasigna 160 de las 32.000 posiciones del vocabulario borrador a tokens frecuentes de JSON y tool calling con etiquetas XML, reduciendo el OOV en holdout no visto de 24,93% a 0,44% (una mejora de 56,7x) y elevando el throughput de 79,6 a 177,7 tok/s en SGLang con el modelo objetivo en FP8.

Es relevante ahora porque la decodificacion especulativa se ha convertido en la palanca principal para reducir coste por token en despliegues de modelos de 70B, y los borradores genericos penalizan precisamente los flujos de agentes y tool calling que dominan las cargas de trabajo actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (draft model para decodificacion especulativa sobre Llama-3.3-70B) |
| Parametros totales | 1.576.194.560 (~1,58B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo Llama-3.3-70B, 128k tokens) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 segun el ejemplo de despliegue) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`) |

## Arquitectura y entrenamiento

El checkpoint sigue la arquitectura estandar de EAGLE-3 para Llama (`LlamaForCausalLMEagle3`), un borrador ligero que predice multiples tokens futuros a partir del estado oculto del modelo objetivo. Sobre el borrador oficial `yuhuili/EAGLE3-LLaMA3.3-Instruct-70B`, el autor remapea 160 de las 32.000 posiciones frias del vocabulario borrador (0,5%) en los buffers `d2t` y `t2d` existentes, sustituyendolas por tokens de alta frecuencia de JSON y tool calling con etiquetas XML, inicializados desde la `lm_head` congelada del modelo de 70B.

El ajuste consiste en 3 epocas de adaptacion TTT con KL desplegado (unrolled KL), sobre 1.200 trazas on-policy mas un 15% de replay de Alpaca y un ancla KL de 0,1 contra el borrador base, ejecutado en una unica NVIDIA H200. Segun la model card, los cuatro tokens de wrapper principales (`_call`, `tool`, `>{"`, `}}</`) concentran el 91,95% (2.398 de 2.608) de los tokens OOV recuperados en el formato XML-tagged.

## Capacidades

- No es un modelo generativo autonomo: actua como borrador especulativo para acelerar la decodificacion de Llama-3.3-70B-Instruct (FP8 o BF16).
- Especializado en completions cortas de JSON y tool calling envueltas en etiquetas XML (`<tool_call>{...}</tool_call>`), con ~31-33 tokens de salida por llamada.
- Compatible con SGLang sin parches del motor (`--speculative-algorithm EAGLE3`).
- Reduce el OOV del borrador en holdout no visto de 24,93% a 0,44% en llamadas a funciones BFCL v3 con formato XML.
- Mantiene paridad de distribucion: KL simetrica top-5 de 0,00535 frente al 70B FP8 (linea base oficial: 0,00468).
- Retiene capacidad OOD en chat general: 101,1% de la longitud de aceptacion del EAGLE-3 oficial en MT-Bench no visto (`tau = 3,02` frente a `2,98`).
- No soporta tool calling ni agentes por si mismo; esa capacidad reside en el modelo objetivo, y este checkpoint solo acelera su generacion.

## Casos de uso

- Servidores de agentes con tool calling en produccion: desplegado junto a Llama-3.3-70B-Instruct-FP8 en SGLang, reduce el coste por millon de tokens de salida de 17,42 USD (EAGLE-3 oficial) a 7,80 USD con `K=7`, un 55% menos, en cargas de llamadas a funciones cortas.
- Pipelines de function calling con etiquetas XML personalizadas: si el harness envuelve las llamadas en `<tool_call>`, este borrador evita la penalizacion de OOV del 23-25% que hace al EAGLE-3 oficial mas lento que el lookup N-gram de SGLang.
- Asistentes conversacionales con esquemas JSON estrictos: la reduccion de OOV en JSON nativo (de 11,22% a 8,34%) mejora la aceptacion de tokens en respuestas estructuradas, aunque el autor recomienda adaptar sobre trazas propias si no se usan etiquetas.
- Reduccion de latencia interactiva en APIs de 70B: con `K=7` en H200 se alcanzan 177,7 tok/s y un TPOT p50 de 3,60 ms, frente a 19,66 ms del 70B FP8 sin especulacion, lo que habilita respuestas casi en tiempo real.
- Optimizacion de coste en inferencia cloud: el speedup de 5,34x en TPOT frente al 70B FP8 reduce el coste por millon de tokens de 28,85 a 7,80 USD en el escenario medido.
- Evaluacion y benchmarking de decodificacion especulativa: sirve como referencia reproducible (scripts en `github.com/Sudhendra/gpudyno`) para medir el impacto del recorte de vocabulario en borradores EAGLE-3.

## Benchmarks y rendimiento

Evaluado en 1x NVIDIA H200 SXM (4,226 TB/s), sobre 40 prompts no vistos de tool calling XML-tagged (`c=1`, ~31-33 tokens de salida, 0 solapamiento de esquemas con entrenamiento, H200 a 4,99 USD/h):

| Arm | Throughput | p50 TPOT | Mean Accept Length (tau) | Holdout OOV | vs Official Best-K | Cost / 1M Output Tok |
|---|---:|---:|---:|---:|---:|---:|
| Stock 70B FP8 | 48,0 tok/s | 19,66 ms | 1,00 | - | - | 28,85 USD |
| Official EAGLE-3 (K=5, best-K) | 79,6 tok/s | 10,66 ms | 2,21 | 24,93% | baseline | 17,42 USD |
| SGLang N-gram Lookup | 99,6 tok/s | 8,53 ms | 3,65 | - | +25,1% | 13,92 USD |
| Este modelo (K=5) | 154,5 tok/s | 4,48 ms | 4,39 | 0,44% | +94,1% | 8,97 USD |
| Este modelo (K=7) | 177,7 tok/s | 3,60 ms | 5,37 | 0,44% | +123,3% | 7,80 USD |

- Speedup emparejado de TPOT frente a Stock 70B FP8 (`K=7`): 5,34x (IC bootstrap 95% [5,12x, 5,49x]).
- Speedup frente a lookup N-gram de SGLang (`K=7`): +78,5%.
- Auditoria de OOV en 400 llamadas simples de BFCL v3: XML-tagged JSON 23,25% (oficial) frente a 7,00% (este modelo); JSON nativo sin etiquetas 11,22% frente a 8,34%.
- Retencion OOD en MT-Bench general no visto (40 prompts, `K=5`): 101,1% de la longitud de aceptacion del EAGLE-3 oficial (117,9 frente a 119,5 tok/s).

## Requisitos de hardware

- VRAM estimada para el borrador: ~3,2 GB en bfloat16 (tamano del repo), adicionales a los ~70 GB del modelo objetivo de 70B en BF16 o ~35-40 GB en FP8.
- GPU recomendadas: el benchmark se ejecuta en 1x NVIDIA H200 SXM; no se han publicado mediciones en A100, H100 ni GPUs de consumo.
- GPU de consumo: no disponible; un modelo objetivo de 70B no cabe en RTX 4090 (24 GB) ni en consumer GPU de gama alta sin cuantizacion agresiva, y el borrador anade ~3,2 GB.
- Opciones de despliegue: SGLang con `--speculative-algorithm EAGLE3`, `--speculative-num-steps 7`, `--speculative-eagle-topk 1`, `--speculative-num-draft-tokens 8` y `--dtype bfloat16`. El autor indica que vLLM en servicio en vivo no se ha benchmarkeado todavia.
- Latencia y throughput: 177,7 tok/s y TPOT p50 de 3,60 ms con `K=7` en H200 con el objetivo en FP8; 154,5 tok/s y 4,48 ms con `K=5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.3-70B-EAGLE3-JSON-JIT (este) | ~1,58B (borrador) | no disponible | 177,7 tok/s, tau 5,37, OOV 0,44% (K=7) | Apache 2.0 | Hugging Face, 36 descargas |
| yuhuili/EAGLE3-LLaMA3.3-Instruct-70B (oficial) | no disponible | no disponible | 79,6 tok/s, tau 2,21, OOV 24,93% (K=5) | no disponible | Hugging Face |
| SGLang N-gram Lookup | sin parametros (heuristica CPU) | no disponible | 99,6 tok/s, tau 3,65 | Apache 2.0 (SGLang) | integrado en SGLang |
| Sudhendra/Llama-3.3-70B-EAGLE3-Coding-JIT | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Especifico del modelo objetivo: solo funciona con Llama-3.3-70B-Instruct (FP8 o BF16), no con otras familias.
- Formato y longitud: entrenado y evaluado en llamadas a herramientas XML-tagged cortas (~31-33 tokens). En JSON nativo sin etiquetas el OOV es 8,34% frente al 11,22% del oficial; si el harness no usa etiquetas `<tool_call>`, el autor recomienda adaptar directamente sobre trazas propias.
- Para generacion de codigo larga (~200-240 tokens) y alta concurrencia (`c=1..32`), la model card remite a `Sudhendra/Llama-3.3-70B-EAGLE3-Coding-JIT`.
- Verificado en SGLang; el servicio en vivo con vLLM no se ha benchmarkeado todavia.
- Riesgo de alucinacion y sesgos: no aplica directamente al ser un borrador; la fidelidad de la salida depende del modelo objetivo y de la tasa de aceptacion. La KL simetrica top-5 de 0,00535 (frente a 0,00468 del oficial) indica una ligerisima desviacion de distribucion respecto al 70B FP8.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `yuhuili/EAGLE3-LLaMA3.3-Instruct-70B` tiene licencia no disponible en la informacion proporcionada, por lo que conviene verificar sus terminos antes de produccion.
- El checkpoint es muy reciente (creado el 2026-12-14, 36 descargas, 0 likes): no hay validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Sudhendra/Llama-3.3-70B-EAGLE3-JSON-JIT
- Modelo base: https://huggingface.co/yuhuili/EAGLE3-LLaMA3.3-Instruct-70B
- Modelo objetivo: https://huggingface.co/RedHatAI/Llama-3.3-70B-Instruct-FP8-dynamic
- Checkpoint hermano de coding: https://huggingface.co/Sudhendra/Llama-3.3-70B-EAGLE3-Coding-JIT
- Repositorio de entrenamiento y reproduccion: https://github.com/Sudhendra/gpudyno
