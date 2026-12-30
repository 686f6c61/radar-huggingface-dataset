# Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4

## Resumen

Kanana-2 30B-A3B Instruct 2601 NVFP4 es una versión cuantizada en NVFP4 (formato de 4 bits de punto flotante de NVIDIA) del modelo `kakaocorp/kanana-2-30b-a3b-instruct-2601`, publicado por Xylolabs el 21 de diciembre de 2026. El modelo original lo desarrolla Kakao Corp. y forma parte de la familia Kanana-2, diseñada específicamente para IA agéntica, con mejoras sustanciales en llamadas a herramientas (*tool calling*), seguimiento de instrucciones complejas y razonamiento lógico.

El modelo base emplea una arquitectura con MLA (Multi-head Latent Attention) y MoE (Mixture of Experts), lo que permite activar un subconjunto reducido de parámetros por token, con una longitud de contexto nativa de 32 768 tokens y soporte para seis idiomas: coreano, inglés, japonés, chino, tailandés y vietnamita. La cuantización NVFP4 realizada por Xylolabs reduce el repositorio a 18,0 GB, manteniendo una divergencia KL media de 0,09028 y una coincidencia *top-1* del 88,39 % respecto al modelo BF16.

Esta ficha es relevante para desarrolladores que necesitan desplegar un modelo MoE de 30B de categoría agéntica en GPUs con 32 GB de VRAM, como la NVIDIA DGX Spark, usando vLLM con el backend `modelopt_fp4`, sin renunciar a una pérdida de precisión medida y acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MLA (Multi-head Latent Attention) y MoE (Mixture of Experts); arquitectura de referencia `deepseek_v3` |
| Parametros totales | 30B (según el identificador del modelo; el recuento de parámetros no está verificado) |
| Parametros activos | 3B (denominación A3B) |
| Longitud de contexto | 32 768 tokens (32K) |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos en 4 bits, activaciones en 16 bits) mediante `modelopt_fp4`; etiquetado como `8-bit` en los tags del repo |
| Idiomas soportados | Coreano, inglés, japonés, chino, tailandés y vietnamita |
| Licencia | Kanana License (`license: other`, `license_name: kanana-license`) |
| Formato de pesos | safetensors (cuantizaciones NVFP4, 5 shards, 18,03 GB) |

## Arquitectura y entrenamiento

El modelo original Kanana-2 30B-A3B combina Multi-head Latent Attention (MLA) con un Mixture of Experts (MoE). La atención latente reduce el coste de la caché KV al comprimir las claves y valores, lo que abarata el contexto largo (32K tokens). El MoE activa aproximadamente 3B parámetros por token frente a los 30B totales, lo que permite una alta tasa de tokens por segundo con menos parámetros activos que el modelo anterior de 32,5B. La nomenclatura de arquitectura corresponde a `deepseek_v3`, el mismo tipo de bloque MoE con MLA que emplea la familia DeepSeek V3.

La versión NVFP4 es un artefacto derivado y cuantizado por Xylolabs, no un reentrenamiento. La cuantización emplea el formato NVFP4 de NVIDIA con escalas aplicadas por vLLM (`modelopt_fp4`). Según la model card, el 23 de diciembre de 2026 se reemplazaron los cinco shards de pesos: las capas que vLLM fusiona comparten una única escala y los archivos no incluyen escalas de activación, por lo que esta variante redondea únicamente los pesos (W4A16). Con activaciones también en 4 bits, la perplejidad en DGX Spark pasó de 13,2 a 14,0 en WikiText-2 y de 20,5 a 21,4 en el conjunto held-out.

El modelo base incluye variantes de razonamiento que usan etiquetas think, es decir, permiten un modo de razonamiento deliberado antes de responder. No se dispone en la información proporcionada del número de tokens de entrenamiento ni de la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional en formato instruct.
- Llamadas a herramientas (*tool calling*) y *function calling*, con énfasis declarado en el diseño agéntico del modelo.
- Razonamiento lógico y modo de razonamiento con etiquetas think en el modelo base.
- Seguimiento de instrucciones complejas, orientado a flujos agénticos multiturno.
- Capacidad multilingüe en seis idiomas: coreano, inglés, japonés, chino, tailandés y vietnamita, con un tokenizador propio que mejora un 30 % la eficiencia en coreano.
- Contexto nativo de 32 768 tokens para documentos extensos y conversaciones de muchos turnos.
- Integración con vLLM mediante el backend `modelopt_fp4` y compatibilidad con *endpoints* (tag `endpoints_compatible`).
- No se dispone de información sobre capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multiturno con contexto de hasta 32 768 tokens, cubriendo coreano, inglés, japonés, chino, tailandés y vietnamita, lo que lo hace adecuado para soporte regional en Asia oriental y sudoriental.
- Agentes con llamadas a herramientas: integrado en vLLM, puede exponerse como endpoint compatible para que un *framework* de agentes ejecute múltiples llamadas a funciones por turno, aprovechando su optimización para *tool calling*.
- Automatización de procesos con razonamiento: en tareas que requieren varios pasos (resolución de incidencias, planificación, análisis de datos), el modo de razonamiento con etiquetas think permite trazar la cadena de decisión antes de emitir la respuesta final.
- Despliegue en dispositivos de bajo consumo: los 18,0 GB de pesos y 3,4 GB de caché para un contexto de 32K caben en una GPU de 32 GB como la DGX Spark, lo que permite inferencia local en el *edge* o en servidores modestos.
- Asistentes de código internos: con 30B totales y 3B activos, el modelo puede servir como asistente de programación alojado en GPU consumer o de gama profesional con formatos de prompt de chat.
- Procesamiento de documentos largos en varios idiomas: resúmenes y extracción de información sobre documentos de hasta 32K tokens sin ventanas de contexto fragmentadas, manteniendo coherencia en el coreano, japonés y chino.
- Evaluación y prototipado de cuantización: la variante NVFP4 sirve como banco de pruebas para medir el impacto de la cuantización 4-bit sobre la calidad respecto a BF16, con métricas públicas de KL y perplejidad.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización respecto a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K no están disponibles).

| Métrica | Xylolabs NVFP4 (W4A16) |
|---|---|
| Tamaño | 18,03 GB |
| Divergencia KL WikiText-2 | 0,07783 |
| Divergencia KL Chat | 0,08465 |
| Divergencia KL Held-out | 0,10835 |
| Divergencia KL media | 0,09028 |
| Coincidencia top-1 | 88,39 % |

| Servido en vLLM (DGX Spark) | Redondeo | Perplejidad WikiText-2 | Perplejidad Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | Solo pesos | 13,2 | 20,5 |
| BF16 | - | 13,0 | 20,2 |
| NVFP4 con activaciones 4 bits | Pesos + activaciones | 14,0 | 21,4 |

Las métricas de KL y top-1 se calcularon sobre 80 ventanas de WikiText-2, 35 de chat y 39 ventanas *held-out* de 512 tokens, usando las escalas de pesos que aplica vLLM.

## Requisitos de hardware

- VRAM de pesos: 18,03 GB.
- Caché KV para 32K de contexto: 3,4 GB.
- VRAM total recomendada: 32 GB (los *buffers* de vLLM añaden memoria adicional).
- GPU recomendadas: NVIDIA DGX Spark (configuración probada) y cualquier GPU con 32 GB de memoria; el hardware NVFP4 requiere soporte de NVIDIA para el formato, y en la model card solo se menciona DGX Spark.
- En GPU con memoria propia se puede omitir `--gpu-memory-utilization 0.8`; en hardware con memoria compartida como DGX Spark se indica dejar margen de memoria a la CPU.
- Cabida en GPU consumer: no hay datos de pruebas en GPUs consumer; con 18 GB de pesos, una GPU de 24 GB no dispone de margen documentado para el contexto completo, y no se dispone de información sobre soporte de NVFP4 en esas tarjetas.
- Opciones de despliegue: vLLM (versión probada 0.35.0rc1.dev1031) con `vllm serve Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`; no se mencionan llama.cpp, Ollama ni TGI para esta cuantización.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Rendimiento cuantizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs kanana-2-30b-a3b-instruct-2601 NVFP4 | 30B | 3B | 32K | KL medio 0,09028, top-1 88,39 % | Kanana License | Hugging Face (18,0 GB) |
| kakaocorp/kanana-2-30b-a3b-instruct-2601 | 30B | 3B | 32K | BF16 (referencia) | Kanana License | Hugging Face (modelo base) |
| kanana-2 anterior (32,5B) | 32,5B | no disponible | no disponible | no disponible | no disponible | Referencia en blog de Kakao |
| DeepSeek V3 (arquitectura homónima) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Las opciones anteriores se han extraído de la información disponible; los datos de rendimiento de tareas de los modelos comparables no están disponibles.

## Limitaciones y advertencias

- Licencia Kanana License con cláusula de uso sujeto a las leyes aplicables y a las Directrices de IA Responsable de Kakao; se exige cumplimiento también a terceros que reciban los archivos. No consta autorización explícita para uso comercial; conviene revisar `LICENSE` antes de desplegar en producción.
- La cuantización introduce pérdida de precisión: divergencia KL media de 0,09028 y perplejidad WikiText-2 de 13,2 frente a 13,0 en BF16.
- Los archivos se reemplazaron el 23 de diciembre de 2026; las descargas anteriores no comparten las escalas correctas de capas fusionadas y no incluyen las escalas de activación adecuadas.
- Si se usa solo redondeo de pesos (W4A16), la variante no reproduce exactamente la calidad de un NVFP4 completo con activaciones en 4 bits (perplejidad 14,0/21,4 frente a 13,2/20,5).
- El modelo base está orientado a seis idiomas; no se dispone de información sobre el rendimiento en castellano.
- No se dispone de datos sobre sesgos, tasas de alucinación ni comportamiento fuera de dominio.
- El recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir del identificador.
- El rango de contexto máximo soportado en producción está limitado a 32 768 tokens; superarlo no está documentado.
- El modo de razonamiento con etiquetas think puede aumentar la longitud de las respuestas y la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- Benchmarks de la cuantización: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4/blob/main/accuracy-by-size.csv
- Guía de despliegue en Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-30b-a3b-instruct-2601-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección Kanana-2: https://huggingface.co/collections/kakaocorp/kanana-2
- Blog de preentrenamiento: https://tech.kakao.com/posts/807
- Blog de postentrenamiento: https://tech.kakao.com/posts/808
- Blog teaser: https://tech.kakao.com/posts/804
- Directrices de IA Responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
