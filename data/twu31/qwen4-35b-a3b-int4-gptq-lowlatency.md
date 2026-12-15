# Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency

## Resumen

Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency es una cuantizacion INT4 (W4A16) del modelo MoE Qwen4-35B-A3B de Qwen, orientada a agentes de voz y chat en streaming con latencia baja. El autor aplica una receta mixta: INT4 RTN con grupo 32 para los expertos enrutados, INT4 GPTQ con grupo 128 para los expertos compartidos y las proyecciones de atencion (Gated DeltaNet QKV/Z y Qwen Sparse Attention Q/K/V/O), INT8 para la cabeza de salida (`lm_head`), pesos FP8 para la tabla n-gram y la capa MTP en BF16.

El checkpoint almacena 44,66 GB de pesos en formato `compressed-tensors`, compatible con Marlin, vLLM y SGLang. La propuesta del autor es extender INT4 a 220 proyecciones adicionales respecto a builds previos (Tech2wild y palmfuture) manteniendo calidad: restaurar 30 proyecciones de salida de Gated DeltaNet a BF16 mejoro la coincidencia top-1 con el FP8 oficial en 0,69 puntos porcentuales. Incluye un drafter MTP-3 opcional que reduce el tiempo mediano de turnos de 256 tokens entre un 33,6% y un 35,7% en vLLM.

Es relevante porque demuestra que es posible servir un MoE de 35B parametros totales en una sola GPU consumer/prosumer con latencia de voz (97,7 ms hasta el primer token y 6,03 ms/token en una RTX 6000 Ada) sin sacrificar demasiada fidelidad respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con Gated DeltaNet y Qwen Sparse Attention (Qwen4 MoE) |
| Parametros totales | 35B (segun nombre del modelo; no verificado) |
| Parametros activos | 3B (segun nombre A3B; no verificado) |
| Longitud de contexto | 4.608 tokens en la configuracion de ejemplo; contexto nativo del base no disponible |
| Tipos de cuantizacion | INT4 RTN G32 (expertos enrutados), INT4 GPTQ G128 (expertos compartidos, GDN QKV/Z, QSA Q/K/V/O), INT8 (`lm_head`), FP8 (tabla n-gram), BF16 (capa MTP) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (Marlin compatible) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE que combina Gated DeltaNet (mecanismo de estado lineal) con Qwen Sparse Attention, una arquitectura hibrida disenada para eficiencia en decodificacion. Cada capa MoE selecciona ocho expertos enrutados por token, y ademas ejecuta expertos compartidos, proyecciones de atencion y cabeza de vocabulario en cada paso de decodificacion, lo que motiva la cuantizacion agresiva de esas partes.

Esta ficha no contiene informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). La contribucion de este checkpoint es exclusivamente de cuantizacion: el autor aplica GPTQ con grupo 128 en las proyecciones que mas impactan la calidad, mantiene BF16 en la capa MTP y en 30 proyecciones de salida de Gated DeltaNet, y ofrece una revision L38 QAD que reduce la NLL de 2,3061 a 2,2879 nats/token en 8.315 posiciones sin penalizar la latencia (dentro del 0,4%). Tambien incluye decodificacion especulativa mediante un drafter MTP-3 opcional.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Modo thinking opcional (controlado con `enable_thinking` en el chat template).
- Optimizado para agentes de voz y chat en streaming de baja latencia.
- Decodificacion especulativa con drafter MTP-3 opcional para respuestas largas.
- Inferencia acelerada con Marlin, vLLM y SGLang.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Agentes de voz en tiempo real: con 97,7 ms hasta el primer token y 6,03 ms/token en RTX 6000 Ada, el modelo es adecuado para pipelines de ASR + LLM + TTS donde la latencia percibida es critica.
- Chat en streaming de un solo usuario: la configuracion de ejemplo (`--max-num-seqs 1`, `--stream-interval 1`) esta pensada para servir conversaciones interactivas con baja latencia por token.
- Asistentes conversacionales en ingles y chino: el modelo cubre los dos idiomas del base con calidad cercana al FP8 oficial.
- Despliegue en una sola GPU prosumer: 44,66 GB de pesos caben en una RTX 6000 Ada de 48 GB, permitiendo servir un MoE de 35B sin multi-GPU.
- Respuestas largas con decodificacion especulativa: activando el drafter MTP-3 se reduce el tiempo de turnos de 256 tokens entre un 33,6% y un 35,7%, util para generacion de resumenes o guiones.
- Evaluacion de calidad de cuantizacion: la revision L38 QAD y las metricas de coincidencia top-1 frente a FP8 permiten comparar recetas de cuantizacion en pipelines de investigacion.
- Backend de bajo coste para prototipos: la licencia Apache 2.0 y la compatibilidad con vLLM/SGLang facilitan prototipado y despliegue en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas de latencia y calidad relativa:

| Metrica | Valor | Entorno |
|---|---|---|
| Prompt de 1.536 tokens + respuesta fija de 64 tokens | 479 ms | vLLM, RTX 6000 Ada 48 GB |
| Time to first token (TTFT) | 97,7 ms | vLLM, RTX 6000 Ada |
| Decode por token | 6,03 ms/token | vLLM, RTX 6000 Ada |
| Reduccion de tiempo de turno vs. build INT4 de Tech2wild | 21-28% (vLLM), 19-26% (SGLang) | Cuatro cargas emparejadas |
| Mejora de coincidencia top-1 vs. FP8 oficial | +0,69 pp | Al restaurar 30 proyecciones GDN a BF16 |
| Reduccion de tiempo mediano en turnos de 256 tokens con MTP-3 | 33,6-35,7% | vLLM HTTP, single-stream, RTX 6000 Ada |
| NLL de la revision L38 QAD | 2,2879 vs. 2,3061 nats/token | 8.315 posiciones |

## Requisitos de hardware

- VRAM estimada para inferencia: 44,66 GB de pesos en INT4/INT8/FP8/BF16 mixto; con cache KV y overhead de runtime, se recomienda una GPU de 48 GB o superior.
- GPU recomendadas: RTX 6000 Ada 48 GB (entorno de pruebas del autor), A6000 48 GB, L40S 48 GB, A100 80 GB, H100 80 GB.
- Cabe en consumer GPU: no en RTX 4090 (24 GB); si en GPUs de 48 GB como RTX 6000 Ada o A6000.
- Opciones de despliegue: vLLM (build especifica `vllm-0.35.0rc1.dev354+g8a2b2f0de` con CUDA 13.2 y `compressed-tensors==0.20.1`) y SGLang (build `b69214f35e86050e9e7663fefb0836c2b630b323` del Qwen4 Cookbook).
- Latencia y throughput estimados: 97,7 ms TTFT y 6,03 ms/token en RTX 6000 Ada con vLLM y una sola secuencia; el autor no reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Expertos enrutados | Expertos compartidos | GDN QKV/Z | QSA Q/K/V/O | `lm_head` | Licencia |
|---|---|---|---|---|---|---|
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | INT4 RTN G32 | BF16 | BF16 | BF16 | BF16 | no disponible |
| palmfuture/Qwen4-35B-A3B-GPTQ-Int4 | INT4 GPTQ G32 | BF16 | BF16 | BF16 | BF16 | no disponible |
| Twu31 LowLatency (este) | INT4 RTN G32 | INT4 GPTQ | INT4 GPTQ | INT4 GPTQ | INT8 | Apache 2.0 |

La comparativa se limita a la receta de cuantizacion porque el autor no publica comparativas de benchmarks de calidad frente a estos checkpoints. Como referencia, el modelo base sin cuantizar es Qwen/Qwen4-35B-A3B, tambien con licencia Apache 2.0.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evaluacion para castellano ni otros idiomas.
- La cuantizacion INT4 introduce perdida de calidad respecto al FP8 oficial; el autor reporta una coincidencia top-1 inferior y solo cuantifica la mejora al restaurar proyecciones GDN a BF16.
- La NLL del checkpoint (2,3061 nats/token en la revision por defecto) es una medida interna del autor, no un benchmark estandar.
- La configuracion de ejemplo limita el contexto a 4.608 tokens y una sola secuencia (`--max-num-seqs 1`), lo que restringe el uso en escenarios de alta concurrencia.
- Requiere versiones muy especificas de vLLM, PyTorch, transformers y `compressed-tensors`, ademas de CUDA 13.2 y `--trust-remote-code`; la portabilidad a otros stacks no esta garantizada.
- El drafter MTP-3 esta desactivado por defecto para favorecer un TTFT menor; activarlo mejora respuestas largas pero no el primer token.
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no ha sido verificado por el autor de la ficha.
- No se documentan capacidades de tool calling, agentes multi-paso ni vision, por lo que no debe asumirse su disponibilidad.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c06f0c19d9411aba77f8d5948f69ae825c7161cb/LICENSE
- Checkpoint Tech2wild: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE/tree/85b7335c4cafaec7bdf5a5c56f86fc90219ca013
- Checkpoint palmfuture: https://huggingface.co/palmfuture/Qwen4-35B-A3B-GPTQ-Int4/tree/3da0bf0b92c931c3df4ca48393a4268bf240e9e0
- Revision L38 QAD: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/g32-l38-qad
- Revision original G128: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/g128-original
- Pesos MTP-3: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/fb4ebc73fb4572d1a1791405dd50d29c43596c05
- Guia de instalacion de vLLM: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/#install-specific-revisions
