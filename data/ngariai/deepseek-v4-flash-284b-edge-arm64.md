# NGARiAI/DeepSeek-V4-Flash-284B-Edge-ARM64

## Resumen

DeepSeek-V4-Flash-284B-Edge-ARM64 es un repositorio de artefactos de despliegue (binarios y parches, no pesos) publicado por NGARiAI para ejecutar el checkpoint cuantizado DeepSeek-V4-Flash-0731-MaxQ-Fractal-64GB en plataformas ARM64 con aceleración CUDA, orientado a dispositivos edge como la Jetson AGX Orin de 64 GB. El modelo subyacente es un Mixture-of-Experts de 284,33 B parámetros totales con 13,17 B activos, distribuido en tres shards GGUF que suman 56,93 GiB, cuantizado con el formato propietario `q2_0` del fork `llama-modchip`.

El valor técnico del repositorio no reside en los pesos, sino en el parche del decodificador CUDA para el tipo `q2_0` y en la batería de conformidad con vectores dorados que verifica la corrección bit a bit de la decodificación. El decodificador CUDA original de `llama-modchip` leía el layout antiguo del bloque (32 pesos, 18 bytes) en lugar del nuevo (64 pesos, 30 bytes, codebook de 3 bits y ocho escalas de subbloque de 4 bits), lo que producía pesos aproximadamente nulos y métricas de rendimiento artificialmente altas que el autor retira explícitamente.

Es relevante porque documenta un caso real de fallo silencioso en kernels de cuantización y aporta mediciones reproducibles sobre hardware edge concreto: 2,06 ± 0,16 tok/s de decodificación y 37,98 tok/s de prefill con una ventana de contexto práctica de 2.048 tokens en una placa de 64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (arquitectura `deepseek4` en el fork `llama-modchip`) |
| Parametros totales | 284,33 B |
| Parametros activos | 13,17 B |
| Longitud de contexto | No disponible de forma nativa; 2.048 tokens configurados en la medición de referencia por límite de memoria (el autor sugiere 8.192 con 128 GB, sin verificar) |
| Tipos de cuantizacion | `q2_0` (bloque de 30 bytes, 64 pesos, codebook de 3 bits, ocho escalas de subbloque de 4 bits); caché KV en `q8_0` en la medición de prefill |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (pesos y parche); motor `llama-modchip` bajo Apache-2.0 |
| Formato de pesos | GGUF en tres shards (56,93 GiB); el repositorio en sí solo contiene binarios aarch64 y scripts (0,2 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4-Flash-0731, un transformer con capas de mezcla de expertos que activa 13,17 B de parámetros sobre un total de 284,33 B por token. El checkpoint distribuido aquí es una cuantización de terceros (MaxQ-Fractal, de Synchopate) en formato GGUF, con un tipo de bloque `q2_0` que redefine `block_q2_0` en sitio y reutiliza el slot de enum obsoleto `42` en `llama-modchip`. Esta cuantización reduce el peso en disco a 56,93 GiB, lo que permite, con dificultad, cargar el modelo en una placa de 64 GB.

El repositorio no documenta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esa información no está disponible en la documentación proporcionada. La innovación técnica destacable es de inferencia, no de entrenamiento: el parche `scripts/patch_dsv4_cuda_q2_0.py` porta el decodificador CUDA desde la referencia CPU y añade tres compuertas de despacho que impiden que los kernels rápidos obsoletos procesen el tipo `q2_0`. El parche es idempotente, rechaza árboles de código divergentes y se validó reproduciendo la referencia CPU en 19.200 pesos sobre 300 bloques con cero discrepancias, compilando limpio para `sm_87`. En la ruta GPU el tipo se expande a f16 por llamada, lo que es correcto pero introduce un coste de rendimiento que el autor declara explícitamente.

## Capacidades

- Generación de texto en inglés con salida coherente verificada frente al decodificador CPU.
- Razonamiento y mezcla de expertos con 13,17 B parámetros activos por token.
- Ejecución en ARM64 (aarch64) con aceleración CUDA `sm_87`, orientada a Jetson AGX Orin.
- Servidor HTTP compatible con `llama-server` del ecosistema `llama-modchip`.
- Inferencia auditable: suite de conformidad con vectores dorados e informe firmado con el hash de los vectores y la máquina de medida.
- Soporte de tool calling, function calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la documentación proporcionada.
- Capacidades multilingües: limitadas a inglés según la metadata del repositorio.

## Casos de uso

- Inferencia edge en robótica o vehículos autónomos con Jetson AGX Orin: el modelo cabe en 56,93 GiB de los 64 GB de la placa y ofrece 2,06 tok/s de decodificación, suficiente para tareas de baja frecuencia como planificación de trayectorias o resumen de telemetría por lotes.
- Auditoría de pipelines de cuantización: la suite `scripts/q2_0_conformance.py` con vectores dorados que aíslan la escala de subbloque, el plano de bit alto, el índice del codebook y los extremos sirve como puerta de conformidad en CI para cualquier cambio en el decodificador CUDA o CPU.
- Validación de kernels CUDA en producción: el parche idempotente y las compuertas de despacho son un patrón replicable para detectar decodificadores obsoletos que devuelven ceros y falsean métricas de rendimiento.
- Procesamiento por lotes offline en dispositivos sin conexión: con prefill de 37,98 tok/s sobre prompts de 1.076 tokens, el modelo es viable para resumir documentos cortos o clasificar entradas en entornos aislados.
- Reproducibilidad de benchmarks en hardware heterogéneo: el repositorio incluye `scripts/dsv4_bench.py` con gestión de Ollama y registro de flags, útil para comparar placas ARM64 bajo condiciones idénticas.
- Investigación sobre cuantización extrema: el formato `q2_0` de 3 bits con codebook y escalas de subbloque de 4 bits es un caso de estudio para medir el impacto de la compresión agresiva en modelos MoE de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (perplejidad, MMLU, HumanEval, GSM8K) en la información disponible. El autor declara explícitamente que nadie ha ejecutado una suite de precisión sobre este checkpoint.

Mediciones de rendimiento publicadas, sobre Jetson AGX Orin 64 GB (MAXN), 12 núcleos ARM, 204,8 GB/s, fecha 2026-11-15:

| Métrica | Valor | Condiciones |
|---|---|---|
| Decodificación | 2,06 ± 0,16 tok/s | `llama-bench -ngl 28 -p 0 -n 32 -t 12`, sin servidor HTTP |
| Decodificación con servidor | 2,08 tok/s | `-ngl 34` |
| Prefill, prompt de 1.076 tokens | 37,98 tok/s | `-ngl 34 -fa on -ctk q8_0 -ctv q8_0` |
| Memoria residente | 56,93 GiB | checkpoint en disco |
| Tiempo de carga | 31–90 s | 57 GiB de shards |
| Comparación con build CPU | 25× prefill, 1,5× decodificación | según el autor |

Dos cifras que circulaban (70,7 tok/s de prefill y 9,52 tok/s de decodificación) fueron retiradas por el autor: se midieron mientras el decodificador CUDA producía ceros, y la atención anulada también aplanaba el enrutado MoE, lo que explicaba la velocidad aparente.

## Requisitos de hardware

- VRAM/memoria: 56,93 GiB solo para los pesos; en una placa de 64 GB quedan aproximadamente 4 GB para contexto y caché KV, lo que fija la ventana práctica en 2.048 tokens.
- GPU recomendadas: Jetson AGX Orin 64 GB con CUDA `sm_87` es la única plataforma medida. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo con menos de 64 GB de memoria unificada o VRAM; el checkpoint completo requiere 56,93 GiB.
- Despliegue: `llama-server` y `llama-bench` del fork `llama-modchip` compilados para aarch64 con CUDA. El checkpoint no carga en `llama.cpp` estándar, `ollama`, `vLLM` ni LM Studio, porque requiere `GGML_TYPE_Q2_0 = 42` y la arquitectura `deepseek4`.
- Latencia y throughput: 2,06 tok/s de decodificación y 37,98 tok/s de prefill en la configuración medida; el autor indica que el motor es el cuello de botella, no el servidor HTTP.

## Comparativa con modelos similares

No disponible. La documentación proporcionada no incluye comparaciones con otros modelos de la misma categoría ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Calidad no medida: no existe perplejidad, suite de precisión ni puntuación de benchmark para este checkpoint; el autor lo señala como el mayor hueco de su documentación.
- Rendimiento medido en una sola máquina, con un único conjunto de flags y una única fecha; no hay datos extrapolables a otras placas.
- Contexto largo no verificado: la ventana práctica es de 2.048 tokens por límite de memoria; la sugerencia de 8.192 con 128 GB no está probada.
- Compatibilidad restringida: los pesos solo cargan en el fork `llama-modchip`; cualquier intento con `llama.cpp` estándar, `ollama`, `vLLM` o LM Studio fallará.
- Riesgo de métricas falsas: el decodificador CUDA sin parche devuelve pesos aproximadamente nulos y produce velocidades infladas; hay que aplicar el parche y ejecutar la suite de conformidad antes de confiar en cualquier número.
- Idioma: solo inglés según la metadata; no hay evaluación multilingüe.
- Licencias: pesos y parche bajo MIT, motor bajo Apache-2.0; al redistribuir binarios hay que incluir el NOTICE de Apache-2.0.
- Sesgos y alucinación: no hay información publicada sobre sesgos ni tasas de alucinación de este checkpoint.
- Coste oculto en GPU: la expansión a f16 por llamada del tipo `q2_0` es correcta pero lenta, y su impacto está medido y declarado, no optimizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NGARiAI/DeepSeek-V4-Flash-284B-Edge-ARM64
- Checkpoint de pesos (base model): https://huggingface.co/Synchopate/DeepSeek-V4-Flash-0731-MaxQ-Fractal-64GB-CPU-GGUF
- Repositorio del kernel: https://github.com/NGARiAI/ns-bos-kernel
- Motor `llama-modchip`: `synchopate/llama-modchip` (referenciado en la model card, sin URL completa en la información disponible)
- Modelo original: `deepseek-ai/DeepSeek-V4-Flash-0731` (referenciado en la model card, sin URL completa en la información disponible)
