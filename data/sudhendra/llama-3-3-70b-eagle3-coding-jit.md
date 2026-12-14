# Sudhendra/Llama-3.3-70B-EAGLE3-Coding-JIT

## Resumen

Llama-3.3-70B-EAGLE3-Coding-JIT es un modelo borrador (draft model) para decodificacion especulativa con el algoritmo EAGLE-3, disenado especificamente para acelerar la inferencia de Llama-3.3-70B-Instruct en cargas de trabajo de programacion. Lo desarrolla el usuario Sudhendra partiendo del borrador generico yuhuili/EAGLE3-LLaMA3.3-Instruct-70B, al que se le remapean 2.048 de las 32.000 entradas del vocabulario borrador hacia tokens de codigo de alta frecuencia.

No es un modelo generativo autonomo: es un componente auxiliar de 1.576 millones de parametros que propone tokens candidatos que el modelo objetivo de 70.000 millones verifica en paralelo. Su relevancia radica en que mejora la longitud de aceptacion (tau) frente al EAGLE-3 oficial, lo que se traduce en hasta un 34% mas de throughput a concurrencia moderada y una reduccion de coste por millon de tokens de 27,61 a 8,74 USD en un H200 a maxima velocidad de un solo flujo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (draft model para decodificacion especulativa sobre Llama-3.3-70B-Instruct) |
| Parametros totales | 1.576.194.560 (~1,58 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con max_seq_len=640; no verificado en contextos largos (8k-32k) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, dtype bfloat16 en la configuracion de SGLang) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato estandar LlamaForCausalLMEagle3) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura EAGLE-3 de prediccion de borradores autoregresivos, con un cabezal de borrador que comparte el vocabulario del modelo objetivo. Respecto al borrador base yuhuili/EAGLE3-LLaMA3.3-Instruct-70B, se remapean 2.048 de las 32.000 entradas frias del vocabulario borrador en las tablas d2t y t2d hacia tokens de codigo frecuentes, inicializadas en caliente desde el lm_head congelado del modelo de 70B. Esto reduce el OOV de codigo no visto del 7,60% al 4,73%.

El entrenamiento consiste en 3 epocas de adaptacion TTT con KL desplegado (N=3.000 trazas on-policy de Magicoder-OSS-Instruct-75K, 15% de replay de Alpaca y un ancla KL de 0,1 hacia el borrador base). Se ejecuto en una unica NVIDIA H200 durante 8,5 minutos de entrenamiento del borrador tras una extraccion de caracteristicas previa. Los scripts de reproduccion y el pipeline estan publicados en github.com/Sudhendra/gpudyno.

## Capacidades

- Generacion de tokens borrador para decodificacion especulativa EAGLE-3 sobre Llama-3.3-70B-Instruct (FP8 o BF16).
- Especializacion en cargas de codigo: mayor tasa de aceptacion en prompts de programacion (tau de 3,94 a 4,18 frente a 3,17 a 3,37 del EAGLE-3 oficial).
- Integracion directa con SGLang sin parches del motor (parametros --speculative-algorithm EAGLE3 y --speculative-draft-model-path).
- Retencion fuera de dominio: mantiene el 108,3% de la longitud de aceptacion del EAGLE-3 oficial en chat general (MT-Bench, 40 prompts, K=5).
- Paridad casi sin perdida: KL simetrica top-5 de 0,00779 frente al 70B FP8 de referencia (baseline oficial 0,00925) y coincidencia greedy exacta del 70% frente al 55% del oficial.
- No dispone de capacidades generativas propias: no razona, no ejecuta tool calling ni gestiona agentes por si mismo; delega todo en el modelo objetivo.

## Casos de uso

- Servicio de autocompletado de codigo en IDE o editor: el borrador propone secuencias de tokens de codigo que el 70B verifica en paralelo, reduciendo la latencia por token de 19,72 ms p50 a 6,26 ms p50 en un H200 con un solo flujo.
- Asistentes de programacion conversacionales en produccion: al aumentar tau en prompts de codigo, el coste por millon de tokens cae de 27,61 a 8,74 USD a concurrencia 1 y de 7,64 a 2,68 USD a concurrencia 4, lo que hace viable servir un 70B a precio competitivo.
- Generacion de codigo en pipelines de CI/CD: con 1.310,7 tok/s a concurrencia 16 en H200, se pueden procesar lotes de revisiones o parches de codigo con un throughput 1,86x superior al modelo sin especulacion.
- Despliegue de chat general con Llama-3.3-70B-Instruct: el modelo mantiene el 108,3% de la aceptacion del EAGLE-3 oficial en MT-Bench, por lo que no degrada cargas mixtas de chat y codigo.
- Reduccion de costes en inferencia de un 70B en la nube: la tabla de coste por millon de tokens muestra ahorros de 1,43x a 3,16x segun concurrencia, relevante para equipos con presupuesto ajustado en H200 a 4,99 USD/hora.
- Benchmarking y evaluacion de decodificacion especulativa: el repositorio gpudyno incluye scripts de reproduccion para medir tau, TPOT y KL frente a stock FP8 y EAGLE-3 oficial en cargas de codigo y chat.

## Benchmarks y rendimiento

Resultados verificados en 1x NVIDIA H200 SXM (4,226 TB/s), holdout no visto de Magicoder, ~200 tokens de salida por peticion, K=5:

| Concurrencia | Stock 70B FP8 | EAGLE-3 oficial (K=5) | Este modelo (K=5) | vs oficial | vs stock | Coste / 1M tok (stock -> este) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| c = 1 | 50,2 tok/s | 130,9 tok/s (tau=3,36) | 158,7 tok/s (tau=3,96) | +21,2% | 3,16x | 27,61 -> 8,74 USD |
| c = 4 | 181,5 tok/s | 386,5 tok/s (tau=3,27) | 517,8 tok/s (tau=4,18) | +34,0% | 2,85x | 7,64 -> 2,68 USD |
| c = 8 | 347,8 tok/s | 643,7 tok/s (tau=3,17) | 846,2 tok/s (tau=4,03) | +31,5% | 2,43x | 3,99 -> 1,64 USD |
| c = 16 | 703,9 tok/s | 1.026,4 tok/s (tau=3,37) | 1.310,7 tok/s (tau=4,09) | +27,7% | 1,86x | 1,97 -> 1,06 USD |
| c = 32 | 1.256,0 tok/s | 1.448,9 tok/s (tau=3,36) | 1.795,0 tok/s (tau=3,94) | +23,9% | 1,43x | 1,10 -> 0,77 USD |

Flujo unico, 40 prompts de holdout (~240 tokens de salida, sin solapamiento de grupos):

| Configuracion | Throughput | tau | TPOT p50 |
| :--- | ---: | ---: | ---: |
| Stock 70B FP8 | 50,3 tok/s | 1,00 | 19,72 ms |
| SGLang N-gram Lookup | 62,8 tok/s | 1,60 | no disponible |
| EAGLE-3 oficial (K=5) | 131,4 tok/s | 3,34 | no disponible |
| EAGLE-3 oficial (mejor K=7) | 137,7 tok/s | 3,56 | no disponible |
| Este modelo (K=5) | 153,8 tok/s | 3,93 | 6,26 ms |

Metricas de paridad y retencion fuera de dominio:

| Metrica | Este modelo | EAGLE-3 oficial |
| :--- | ---: | ---: |
| KL simetrica top-5 vs stock 70B FP8 (20 prompts, 3.200 tokens) | 0,00779 | 0,00925 |
| Coincidencia greedy exacta | 70% | 55% |
| MT-Bench OOD (40 prompts, K=5): tau | 3,23 | 2,98 |
| MT-Bench OOD: throughput | 125,9 tok/s | 119,5 tok/s |
| MT-Bench OOD: retencion | 108,3% | 100% |

## Requisitos de hardware

- VRAM del borrador: 1,58 B de parametros, aproximadamente 3,2 GB en bfloat16 (tamano del repo 3,2 GB). Se suma a la VRAM del modelo objetivo de 70B, que en FP8 ocupa del orden de 70 GB y en BF16 unos 140 GB.
- GPU recomendadas: NVIDIA H200 SXM es la plataforma verificada; cualquier GPU con capacidad para el 70B objetivo (H100, H200, A100 80GB en FP8) puede ejecutar el borrador, ya que su huella de memoria es minima.
- GPU consumer: no cabe el modelo objetivo de 70B en una consumer GPU de forma completa en precision nativa; el borrador por si solo no es utilizable sin el 70B. En configuraciones multi-GPU o con cuantizacion agresiva del objetivo no verificado.
- Despliegue: SGLang con --speculative-algorithm EAGLE3, --speculative-draft-model-path, --speculative-num-steps 5, --speculative-eagle-topk 1, --speculative-num-draft-tokens 6, --dtype bfloat16. vLLM no esta verificado en servicio en vivo. llama.cpp y Ollama no estan soportados para EAGLE-3.
- Latencia y throughput: 6,26 ms de TPOT p50 a flujo unico en H200; 153,8 tok/s en flujo unico y hasta 1.795 tok/s a concurrencia 32 con K=5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tau / tok/s en H200, c=1) | Licencia | Disponibilidad |
| :--- | ---: | :--- | :--- | :--- | :--- |
| Llama-3.3-70B-EAGLE3-Coding-JIT (este) | ~1,58 B | entrenado a 640 | tau 3,93 / 153,8 tok/s | apache-2.0 | Hugging Face (0 descargas, repo reciente) |
| yuhuili/EAGLE3-LLaMA3.3-Instruct-70B (oficial) | no disponible | no disponible | tau 3,34 / 131,4 tok/s (K=5) | no disponible | Hugging Face, borrador de referencia |
| SGLang N-gram Lookup | 0 (sin pesos) | no aplica | tau 1,60 / 62,8 tok/s | no disponible | incluido en SGLang |
| Sin especulacion (stock 70B FP8) | 70 B | no aplica | tau 1,00 / 50,3 tok/s | no disponible | RedHatAI/Llama-3.3-70B-Instruct-FP8-dynamic |

## Limitaciones y advertencias

- Especifico del objetivo: solo funciona con Llama-3.3-70B-Instruct (FP8 o BF16); no es compatible con otras familias de modelos.
- Contexto limitado en entrenamiento: se entreno con max_seq_len=640; la edicion de repositorios con contextos de 8k a 32k no se ha evaluado, por lo que la tasa de aceptacion en esos escenarios es desconocida.
- No es un modelo autonomo: no genera respuestas finales ni razona; su utilidad depende al 100% del modelo objetivo y del motor SGLang.
- Verificacion parcial: los resultados se obtuvieron en SGLang; el servicio en vivo con vLLM no esta probado.
- Repositorio nuevo: 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de la comunidad.
- Riesgo de alucinacion: no aplica directamente al borrador, pero la verificacion del 70B no garantiza la correccion del texto generado; la decodificacion especulativa es sin perdida (paridad KL 0,00779) respecto al objetivo, no mejora su calidad.
- Licencia apache-2.0 del borrador; el uso comercial esta permitido, pero el modelo base yuhuili/EAGLE3-LLaMA3.3-Instruct-70B tiene su propia licencia no detallada en la informacion disponible y conviene revisarla antes de produccion.
- Idiomas soportados no documentados; el rendimiento multilingue del borrador no se ha medido.

## Enlaces

- Hugging Face: https://huggingface.co/Sudhendra/Llama-3.3-70B-EAGLE3-Coding-JIT
- Modelo base (borrador EAGLE-3 oficial): https://huggingface.co/yuhuili/EAGLE3-LLaMA3.3-Instruct-70B
- Repositorio de entrenamiento y reproduccion: https://github.com/Sudhendra/gpudyno
- Modelo objetivo de referencia: https://huggingface.co/RedHatAI/Llama-3.3-70B-Instruct-FP8-dynamic
- Dataset de entrenamiento citado: Magicoder-OSS-Instruct-75K (no se proporciona enlace directo en la informacion disponible)
