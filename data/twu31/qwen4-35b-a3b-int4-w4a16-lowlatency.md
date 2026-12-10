# Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency

## Resumen

Qwen4-35B-A3B-INT4-W4A16-LowLatency es una cuantizacion INT4 del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta version, publicada por el usuario Twu31, aplica cuantizacion GPTQ y RTN con el objetivo explicito de reducir la latencia de generacion en entornos de servido interactivo, manteniendo los pesos en formato compressed-tensors compatible con vLLM y SGLang.

El checkpoint ocupa 44,66 GB y emplea una estrategia de cuantizacion mixta: los expertos compartidos, las proyecciones de atencion Qwen Sparse Attention y las proyecciones de Gated DeltaNet se cuantizan con GPTQ INT4 de grupo 128, mientras que los expertos enrutados de la MoE usan RTN INT4 de grupo 32. La cabeza de salida se mantiene en INT8 de grupo 128, las 30 proyecciones de salida de Gated DeltaNet permanecen en BF16 y la tabla n-gram utiliza los pesos oficiales FP8 de Qwen.

La relevancia de esta ficha radica en que ofrece mediciones concretas de latencia sobre una unica GPU RTX 6000 Ada de 48 GB con batch uno, incluyendo comparaciones directas contra otra cuantizacion INT4 de la comunidad. El modelo esta pensado para despliegues de texto de baja latencia, no para entrenamiento ni para ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con Qwen Sparse Attention y Gated DeltaNet |
| Parametros totales | 57.331.821.203 (segun safetensors) |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | 4.608 tokens en el perfil de servido recomendado (limitado por `--max-model-len`) |
| Tipos de cuantizacion | GPTQ INT4 grupo 128, RTN INT4 grupo 32, INT8 grupo 128 (cabeza), BF16 (proyecciones GDN), FP8 (tabla n-gram) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (compatible con Marlin) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE que combina atencion dispersa Qwen Sparse Attention con capas Gated DeltaNet, un mecanismo de estado recurrente que sustituye parte de la atencion tradicional en determinadas capas. Esta version cuantizada no modifica la topologia del modelo: conserva la estructura de expertos compartidos y expertos enrutados, pero altera la precision numerica de cada bloque de forma diferenciada. Las 30 proyecciones de salida de Gated DeltaNet se mantienen en BF16 para preservar la estabilidad del estado recurrente, mientras que las proyecciones QKV/Z de Gated DeltaNet si se cuantizan a INT4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO, ya que la model card de esta cuantizacion no lo detalla. La innovacion tecnica principal de este checkpoint es la asignacion selectiva de precision por tipo de capa, junto con la integracion de una tabla n-gram en FP8 que se mantiene en GPU. Ademas, se ofrece una revision opcional `g32-l38-qad` con cuantizacion consciente de la cuantizacion (QAD) que mejora la NLL de 2,3061 a 2,2879 nats/token sobre una evaluacion emparejada de 8.315 posiciones, con un TPOT mediano dentro del 0,4% del checkpoint por defecto.

## Capacidades

- Generacion de texto en ingles y chino con modo de pensamiento desactivable mediante `enable_thinking`.
- Razonamiento multi-turno en conversaciones, con soporte de plantilla de chat propia de Qwen.
- Servido de baja latencia optimizado para batch uno y generacion token a token.
- Compatibilidad con decodificacion especulativa MTP-3 opcional mediante un drafter de Qwen del 7 de diciembre.
- Integracion con vLLM y SGLang mediante kernels Marlin y compressed-tensors.
- Soporte de prefilling por chunks (`--enable-chunked-prefill`) y cache SSM en float32 para las capas Mamba.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistentes conversacionales interactivos: el modelo esta optimizado para servir una secuencia a la vez con 4.608 tokens de contexto, lo que encaja en chatbots de atencion al cliente donde la latencia por token (5,92-6,09 ms) es critica para la percepcion de fluidez.
- Generacion de texto en produccion sobre una unica GPU: con 44,66 GB de pesos cabe en una RTX 6000 Ada de 48 GB, permitiendo desplegar el servicio en una sola tarjeta sin tensor parallelism.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de estrategias GPTQ frente a RTN en modelos MoE con capas hibridas de atencion y estado recurrente.
- Despliegue de bajo coste en infraestructura cloud con GPU profesional: al no requerir A100 ni H100, reduce el coste por hora frente a alternativas en BF16.
- Prototipado de pipelines de razonamiento en ingles y chino: la ventana de 4.608 tokens permite cadenas de razonamiento moderadas con modo thinking activado.
- Servido con decodificacion especulativa: la revision MTP-3 opcional reduce un 33,6-35,7% el tiempo mediano de turnos de 256 tokens, adecuada para cargas con salidas largas.
- Benchmarking de kernels Marlin y compressed-tensors en vLLM: el checkpoint incluye configuracion reproducible con `--kernel-config '{"moe_backend":"marlin"}'` para validar rendimiento de kernels.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Latencia por token de salida (vLLM, MTP desactivado) | 5,92-6,09 ms | RTX 6000 Ada 48 GB, batch 1, replay calentado |
| Reduccion de tiempo de turno completo (vLLM) | 21,4-28,0% | Frente a build INT4 solo de expertos de Tech2wild |
| Reduccion de tiempo de turno completo (SGLang) | 19,2-26,1% | Frente a build INT4 solo de expertos de Tech2wild |
| Reduccion de turnos de 256 tokens (MTP-3) | 33,6-35,7% | Dos ejecuciones HTTP en vLLM |
| P95 de turno completo (chat corto, 96 tokens) | 610,1 ms a 494,3 ms | Con MTP-3 frente a sin MTP-3 |
| P95 de primer token (chat corto) | 59,8 ms a 65,2 ms | Con MTP-3 frente a sin MTP-3 |
| Acuerdo Top-1 con Qwen FP8 oficial (desarrollo) | 86,86% | 624 posiciones de asistente en 16 prompts, camino PyTorch eager offline |
| Diferencia de acuerdo Top-1 frente a Tech2wild | 3,30 puntos porcentuales por debajo | Fixture de fidelidad separado |
| NLL objetivo (revision g32-l38-qad) | 2,2879 nats/token | 8.315 posiciones emparejadas en vLLM |
| NLL objetivo (checkpoint por defecto) | 2,3061 nats/token | 8.315 posiciones emparejadas en vLLM |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 44,66 GB de pesos mas overhead de cache KV, cache SSM en float32 y tabla n-gram FP8; el perfil de servido usa `--gpu-memory-utilization 0.95` sobre 48 GB.
- GPU recomendada: una RTX 6000 Ada de 48 GB es la plataforma de referencia validada.
- No cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) ni de 16 GB, dado el tamano del checkpoint.
- Despliegue mediante vLLM 0.35.0rc1 o superior con CUDA 13.2, Python 3.12 y `compressed-tensors==0.20.1`.
- Despliegue alternativo con SGLang usando el build `b69214f35e86050e9e7663fefb0836c2b630b323` del Qwen4 Cookbook; la rueda 1.0.0 de PyPI rechazo `qwen4_moe`.
- Configuracion de baja latencia: `--max-num-seqs 1`, `--stream-interval 1`, `--cudagraph-mode FULL_DECODE_ONLY` con captura de tamano 1, `--no-enable-prefix-caching`.
- Intel XPU: el loader WNA16 actual no soporta la cabeza INT8 grupo 128 de las revisiones `main` y `g32-l38-qad`.
- Latencia y throughput: 5,92-6,09 ms por token de salida en batch uno; no se documenta throughput agregado para batch mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency | 57,3 B totales | 4.608 tokens (perfil) | GPTQ INT4 + RTN INT4 mixta | Apache 2.0 | Referencia de baja latencia, 5,92-6,09 ms/token |
| Tech2wild (build INT4 solo de expertos) | No disponible | No disponible | INT4 solo en expertos | No disponible | Base de comparacion; turnos 21,4-28,0% mas lentos en vLLM |
| Qwen4-35B-A3B (FP8 oficial) | 57,3 B totales | No disponible | FP8 | Apache 2.0 | Referencia de fidelidad; acuerdo Top-1 del 86,86% |
| Twu31 g128-original (misma familia) | 57,3 B totales | No disponible | GPTQ INT4 grupo 128 + cabeza BF16 | Apache 2.0 | Revision original con cabeza de salida BF16 |

## Limitaciones y advertencias

- El acuerdo Top-1 con el modelo FP8 oficial es del 86,86%, lo que implica una degradacion medible de fidelidad respecto al modelo sin cuantizar.
- La fidelidad es 3,30 puntos porcentuales inferior a la build INT4 de Tech2wild en el fixture de fidelidad, por lo que la ganancia de latencia tiene un coste en calidad.
- La ventana de contexto del perfil recomendado es de solo 4.608 tokens; contextos mayores requieren reconfigurar `--max-model-len`, lo que reduce el margen de VRAM disponible.
- Solo se documentan los idiomas ingles y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B, cuyo enlace de licencia se incluye en la model card.
- El modelo esta pensado para batch uno; no se documenta comportamiento con concurrencia alta ni throughput agregado.
- La tabla n-gram en FP8 y las capas Gated DeltaNet en BF16 limitan la reduccion de VRAM frente a cuantizaciones mas agresivas.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- La revision `g32-l38-qad` mejora la NLL pero su intervalo de confianza del cambio Top-1 es de -0,28 a +0,75 puntos porcentuales, por lo que la mejora no es concluyente en esa metrica.
- El soporte en Intel XPU esta bloqueado por la cabeza INT8 grupo 128 en las revisiones `main` y `g32-l38-qad`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c06f0c19d9411aba77f8d5948f69ae825c7161cb/LICENSE
- Revision g128-original: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/g128-original
- Revision g32-l38-qad: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/g32-l38-qad
- Pesos MTP-3: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/fb4ebc73fb4572d1a1791405dd50d29c43596c05
- Documentacion de instalacion de vLLM: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/#install-specific-revisions
- Informe de compatibilidad con Intel XPU: https://github.com/vllm-project/vllm/pull/71939#issuecomment-7480856126
