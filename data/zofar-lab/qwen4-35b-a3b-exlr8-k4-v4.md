# ZOFAR-LAB/Qwen4-35B-A3B-EXLR8-K4-V4

## Resumen

Qwen4-35B-A3B-EXLR8-K4-V4 es una cuantización de 4 bits (4,00 bpw) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por ZOFAR-LAB. Utiliza el formato propietario `pmcgx` K4 con "trellis quantization" y la librería de inferencia `exlr8`, y está calibrada con un 37,4% de trazas largas multi-turno de agentes y tool-calling. El objetivo declarado es maximizar el throughput de decodificación en hardware de gama alta con memoria unificada, en concreto una NVIDIA DGX Spark (GB10).

El modelo base es un MoE multimodal con 35.000 millones de parámetros totales y 3.000 millones activos por token, con capacidad de visión y contexto de hasta 1 millón de tokens según las mediciones del autor. La cuantización reduce los pesos en GPU a 20,38 GiB (texto) y 21,23 GiB (con visión), lo que permite servirlo en GPUs de 32 GiB o más con un pool de KV cache en FP8 de aproximadamente 80,8 GiB en la DGX Spark.

La relevancia de esta ficha radica en que combina cuantización agresiva, decodificación especulativa sin pérdida (DFlash2) y un pipeline de calibración orientado a cargas agénticas, logrando entre 181 y 253 tok/s en código y matemáticas respectivamente, con una tasa de aceptación de especulación de 4,9 a 7,2 tokens. Es un ejemplo de optimización extrema para un hardware concreto más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (base Qwen4-35B-A3B), cuantización trellis K4 `pmcgx` |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | 1M tokens (12 slots, pool KV FP8 ~80,8 GiB) |
| Tipos de cuantizacion | K4 a 4,00 bpw (`pmcgx`); el repo upstream ofrece K2, K3, K4, K4.5 |
| Idiomas soportados | No disponible (la model card mide prosa técnica en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | `exlr8` (`pmcgx` K4); 244 archivos, 59,59 GiB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, con torre de visión para entrada image-text-to-text. Esta versión no reentrena el modelo: aplica una cuantización post-entrenamiento de tipo trellis con 4,00 bits por peso en formato `pmcgx` K4. La calibración Hessiana se compone en un 37,4% de trazas largas multi-turno de agentes y tool-calling (Open-SWE-Traces, GATC y Nemotron), lo que sesga la preservación de precisión hacia cargas agénticas y de código.

El autor reporta que los 122.880 expertos enrutados en K4 pasan verificación `xxhash64` con cero fallos y un error de round-trip de 3,7e-7 a 6,6e-7. No se re-cuantiza el `lm_head` a INT4: se mantiene en FP8 por bloques de 64. La receta de despliegue se apoya en TensorFold y DFlash2 (decodificación especulativa con modelo borrador), con verificación sin pérdida: 192/192 coincidencias exactas en greedy, 96/96 en muestreo con seed fijo y 100% de coincidencia exacta en visión. No se detalla el número de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO en esta ficha.

## Capacidades

- Generación de texto en inglés y chino, con prosa técnica medida en ambos idiomas.
- Razonamiento matemático (GSM8K) con modo thinking (etiquetas think).
- Generación de código Python y tests unitarios, con alta tasa de aceptación especulativa.
- Comprensión de imágenes (pipeline image-text-to-text, entrada PNG; mediciones con imágenes de 256×256).
- Soporte de tool calling y function calling (la calibración incluye trazas de agentes y tool-calling).
- Razonamiento multi-paso y cargas agénticas de tipo SWE (calibrado con Open-SWE-Traces).
- Contexto largo de hasta 1M tokens con prefix-cache multi-turno y multimodal (99,56%–99,73% de acierto reportado).
- Decodificación especulativa sin pérdida con DFlash2 (modelo borrador externo).

## Casos de uso

- Generación de código en producción: el modelo alcanza 181,5–183,1 tok/s en Python con tests unitarios y aceptación de especulación de ~5 tokens, adecuado para pipelines de CI/CD que necesiten generar y validar código con baja latencia.
- Asistentes de agentes y tool-calling: calibrado con un 37,4% de trazas agénticas y con soporte de function calling, encaja en orquestadores que encadenan llamadas a herramientas en conversaciones multi-turno largas.
- Razonamiento matemático interactivo: 233–253 tok/s en GSM8K con modo thinking permite servir tutores o verificadores matemáticos con respuesta casi en tiempo real.
- Análisis de documentos e imágenes: la torre de visión y el contexto de 1M tokens permiten procesar capturas, diagramas o páginas escaneadas junto con texto largo en una sola sesión.
- Servicio de chat técnico multilingüe (inglés/chino): throughput de 104–141 tok/s en prosa técnica con prefix-cache que reduce el prefill a ~0,05 s en turnos repetidos.
- Despliegue en hardware de memoria unificada: con 20,38 GiB de pesos en GPU cabe en una DGX Spark o en GPUs de 32 GiB, habilitando inferencia local de un MoE de 35B sin clúster.
- Procesamiento por lotes de alta concurrencia: 517 tok/s agregados a concurrencia 12 en la DGX Spark, útil para backends de generación masiva con KV cache FP8.

## Benchmarks y rendimiento

Datos medidos por el autor en 1× NVIDIA DGX Spark (GB10, TP=1, reloj limitado a 2200 MHz, KV FP8, con visión):

| Carga (cached=0, T=0.0) | Sin especulación (K=0) | Con DFlash2 | Longitud de aceptación |
|---|---:|---:|---:|
| Python + tests unitarios | 62,1 tok/s | 181,5–183,1 tok/s | 4,90–5,03 |
| GSM8K (etiquetas think) | 62,1 tok/s | 233,1–253,4 tok/s | 6,87–7,16 |
| Prosa técnica EN / ZH | 62,1 tok/s | 104,0 / 109,7–141,5 tok/s | 2,42–3,67 |
| Visión PNG 256×256 (corta / larga) | 62,1 tok/s | 215,5 / 144,6–158,6 tok/s | 3,75–5,75 |

Otros datos reportados: 517,0 tok/s agregados a concurrencia 12; prefill en frío de 4.047–4.184 tok/s; decodificación muestreada (T=1.0, top_p=0.95, top_k=20) de 85,0–198,4 tok/s según carga. No se publican resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 20,38 GiB para texto y 21,23 GiB con visión en GPU; 38,15 GiB de PLE se transmiten desde RAM de host o NVMe; disco de 59,59 GiB.
- GPU recomendadas: NVIDIA DGX Spark (GB10, 128 GiB de memoria unificada) es el objetivo medido; cualquier GPU con 32 GiB o más puede alojar los pesos.
- Cabe en GPU de consumo: sí, en GPUs de 32 GiB o más (p. ej. RTX 5090 de 32 GiB); no cabe en GPUs de 16–24 GiB, para las que el autor recomienda la variante upstream K2/K3.
- Opciones de despliegue: librería `exlr8` y el loader Rust `kindlingai/gr8`; la receta TensorFold + DFlash2 del repositorio UniRound-Tec. No se menciona soporte de vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 16,07 ms por ronda en decodificación sin especulación; 24,3–29,5 ms por ronda con DFlash2 según carga; prefill de 0,044–0,053 s con prefix-cache.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXLR8-K4-V4 (esta ficha) | 35B totales / 3B activos | 1M | 181–253 tok/s (código/mates) en GB10 | Apache 2.0 | Hugging Face, 79 descargas |
| kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4 | 35B totales / 3B activos | No disponible | 88,7–91,8 tok/s en GB10 con `--mtp 2` | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks frente a otros MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento reportado está medido exclusivamente en 1× DGX Spark (GB10) con receta TensorFold + DFlash2; en otras GPUs el throughput puede diferir sustancialmente.
- La cuantización a 4,00 bpw puede degradar la precisión frente al modelo base en tareas no cubiertas por la calibración (sesgada a agentes, tool-calling y código).
- Requiere la librería `exlr8` y el loader `gr8`; no hay soporte documentado para ecosistemas estándar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- El autor indica que el loader `gr8` solo está verificado en estados `pmcgx` y tiles K1–K5; `pmul1x` y `pmul1x-f16` están verificados solo con el loader de referencia.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de seguridad ni de sesgo en la información disponible.
- Los idiomas soportados no están declarados oficialmente; las mediciones solo cubren inglés y chino.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del formato cuantizado en producción.
- El modelo omite la cabeza MTP en BF16 (1,72 GB) respecto al upstream, lo que puede afectar a recetas que dependan de MTP nativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZOFAR-LAB/Qwen4-35B-A3B-EXLR8-K4-V4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante upstream: https://huggingface.co/kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Receta TensorFold para DGX Spark: https://github.com/UniRound-Tec/Qwen4-35B-A3B-EXLR8-K4-TensorFold-DGX-Spark
- Especificación del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
