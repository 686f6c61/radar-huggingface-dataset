# PaoAI/DeepSeek-V4.1-Flash-1214-PaoAI-STRIX-GGUF

## Resumen
Este repositorio contiene cuantizaciones GGUF de tipo EXL3 de DeepSeek-V4.1-Flash-1214, un modelo MoE de DeepSeek con 384 expertos, memoria Engram en disco de 195 GiB y vision multimodal nativa. El paquete está desarrollado por PaoAI, una comunidad no afiliada a DeepSeek, y está optimizado específicamente para dos equipos AMD Strix Halo (gfx1151) de 128 GB conectados por USB4/Thunderbolt con tensor-parallel TP=2.

Se ofrecen dos niveles de cuantización: 2.5 bpw (Hero, 164,76 GiB en 5 shards) y 2.9 bpw (Max-Quality, 190,08 GiB en 6 shards), acompañados de sidecars compartidos como el archivo Engram Q8_0, el drafter especulativo DSpine2 y el proyector de visión mmproj en BF16. Según la model card, el tier Hero alcanza 1.371–1.504 t/s de lectura de prompt, hasta 75,7 t/s en generación y recuperación exacta de needles al 100% desde 8K hasta 256K con KV en F16, lo que lo convierte en una opción interesante para ejecutar modelos de contexto largo en hardware consumer de gama alta.

La relevancia inmediata reside en que demuestra inference de un MoE de gran escala con vision y contexto de 261.174 tokens usando únicamente dos PCs Strix Halo a 120 W sostenidos, un escenario de despliegue muy distinto a los clústeres con GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos), con memoria Engram en disco y vision multimodal |
| Parametros totales | No disponible (el recuento de parametros de la model card no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (KV en F16) |
| Tipos de cuantizacion | EXL3 2.5 bpw y 2.9 bpw; sidecar Engram Q8_0; drafter DSpine2 IQ4_NL-MXFP4; mmproj BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT (heredada del modelo base); DSpine2 bajo Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1214, un transformer MoE con 384 expertos que incorpora una memoria Engram en disco de 195 GiB (almacenada como Q8_0 y accedida mediante io_uring con QD=128 desde el NVMe de una sola de las dos máquinas) y vision multimodal nativa a través de un proyector mmproj en BF16. Esta cuantización EXL3 conserva la arquitectura del modelo base pero comprime los pesos a 2,5 o 2,9 bits por peso efectivos, distribuyendo el modelo en 5 o 6 shards que se replican en ambos equipos.

El despliegue utiliza un motor de inferencia propio, paoai-engine:2.4.0, que implementa tensor-parallel TP=2 sobre TCP/SPMD entre los dos nodos conectados por USB4/Thunderbolt, junto con decodificación especulativa sin pérdida mediante el drafter DSpine2-b8-IQ4_NL-MXFP4 (B=5, 7,16 GiB). Según la model card, la decodificación especulativa presenta 0,000000 de derivación KLD, y la tabla de benchmarks reporta aceptación de borradores del 92,9% en edición de código de 8K. No se detallan la composición del dataset ni estadísticas de entrenamiento del modelo base en la información disponible.

## Capacidades
- Generación de texto conversacional y de prosa técnica en inglés y chino.
- Razonamiento de múltiples pasos y modo de pensamiento ("think"), evaluado con un conjunto específico de 7.801 tokens.
- Generación y edición de código, con mayor tasa de aceptación especulativa en tareas de edición.
- Tool calling y llamadas a función, validado con un conjunto de 17 herramientas sobre 29,5K tokens (16/16 PASS en ambos niveles).
- Capacidades de agente con contexto largo, con recuperación exacta de needles desde 8K hasta 256K (12/12).
- Vision imagen-texto a texto mediante el proyector mmproj-BF16, con pruebas de 3/3 PASS en el tier Hero.
- Multilingüe limitado: inglés y chino únicamente.
- Decodificación especulativa paralela con el drafter DSpine2 (B=5).
- Compatibilidad con el motor paoai-engine y, según la model card, retrocompatibilidad con otros modelos (Qwen4-35B-A3B, Inkling-2-Mini, Qwen3.8-Flash-Next, Qwen3.8-27B).

## Casos de uso
- Asistente de código en producción sobre dos máquinas Strix Halo: las tasas de edición de 8K (1.371 t/s de prompt y 75,7 t/s de generación) permiten iteraciones rápidas en pipelines de desarrollo local.
- Atención al cliente con contexto largo: la ventana de 262.144 tokens y la recuperación exacta de needles permiten mantener historiales de conversación extensos sin fragmentación.
- Agentes con uso de herramientas: el soporte de tool calling (16/16 PASS con 17 herramientas) y la decodificación especulativa facilitan flujos de múltiples pasos con latencias controladas.
- Procesamiento de documentos extensos y legales en inglés o chino: la ventana de 256K permite analizar contratos o expedientes completos sin chunking agresivo.
- Análisis de imágenes con generación de texto: el proyector de visión BF16 habilita tareas de image-text-to-text (descripción, extracción de datos), aunque con rendimiento limitado (158–235 t/s de prompt).
- Investigación sobre cuantización extrema en MoE: la tabla de KLD frente a BF16 (0,092695 en 2,5 bpw y 0,064432 en 2,9 bpw) y las métricas de aceptación especulativa sirven como referencia para estudiar trade-offs de compresión.
- Despliegue soberano en local sin GPUs de datacenter: dos PCs Strix Halo a 120 W sostenidos ofrecen una alternativa a clústeres con A100/H100 para prototipos y entornos aislados.

## Benchmarks y rendimiento
Los datos provienen de la model card, medidos en paoai-engine:2.4.0 sobre 2× 128 GB Strix Halo a 120 W sostenidos, con KV en F16 y drafter DSpine2 activo.

| Tarea (tokens) | Hero 2.5 bpw (pp / tg t/s) | Max-Q 2.9 bpw (pp / tg t/s) |
|---|---:|---:|
| 8K prosa (7.760) | 1.376 / 34,0 | 1.353 / 35,4 |
| 8K código (7.768) | 1.374 / 44,0 | 1.350 / 43,7 |
| 8K edición (8.083) | 1.371 / 75,7 | 1.349 / 72,1 |
| 8K think (7.801) | 1.373 / 45,0 | 1.339 / 45,0 |
| 17 tools (29,5K) | 16/16 PASS, 71,5–73,2 tg | 16/16 PASS, 65,5–69,6 tg |
| Vision | 3/3 PASS | 2/2 PASS |
| 8K contexto (8.036) | 1.384 / 40,3 | 1.351 / 36,2 |
| 16K (16.204) | 1.482 / 38,5 | 1.459 / 39,5 |
| 32K (32.611) | 1.504 / 37,0 | 1.491 / 35,3 |
| 64K (65.334) | 1.474 / 36,6 | 1.453 / 34,3 |
| 128K (130.954) | 1.362 / 33,6 | 1.347 / 30,9 |
| 256K (261.174) | 1.180 / 37,4 | 1.166 / 30,5 |

| Métrica de fidelidad | 2.5 bpw | 2.9 bpw |
|---|---:|---:|
| KLD vs BF16 (4×4096 WT2) | 0,092695 | 0,064432 |
| Same Top-1 | 91,73% | 93,34% |
| Needles exactos 8K→256K | 12/12 | 12/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/RAM: el tier Hero 2.5 bpw requiere 164,76 GiB de pesos (5 shards) y el tier Max-Quality 2.9 bpw requiere 190,08 GiB (6 shards), distribuidos entre dos máquinas con tensor-parallel TP=2; cada máquina necesita, además, el sidecar Engram Q8_0 (194,56 GiB) solo en la Box 1, el drafter DSpine2 (7,16 GiB) en ambas y el mmproj BF16 (0,91 GiB) en la Box 1.
- Memoria libre: según la model card quedan 16,3 / 19,1 GiB libres por máquina en Hero a 256K y 4,8 / 6,7 GiB en Max-Quality.
- GPUs recomendadas: dos equipos AMD Strix Halo (gfx1151) de 128 GB conectados por USB4/Thunderbolt, con un consumo sostenido de 120 W STAPM.
- Compatibilidad consumer: está diseñado específicamente para estas APUs; no se menciona soporte para GPUs NVIDIA (A100, H100, RTX 4090) en la información disponible.
- Opciones de despliegue: llama.cpp como librería base y el motor paoai-engine:2.4.0 (contenedor ghcr.io/guevae2/paoai-engine:2.4.0), con acceso directo por io_uring QD=128 al NVMe para la tabla Engram.
- Latencia: TTFT de 5,64 s en prosa de 8K, 21,69 s en 32K, 44,33 s en 64K, 96,13 s en 128K y 3,69 min en 256K (tier Hero).
- Throughput: 1.180–1.504 t/s de prompt y 30,5–75,7 t/s de generación según tarea y nivel de cuantización.

## Comparativa con modelos similares

| Modelo | Comparación | Licencia |
|---|---|---|
| DeepSeek-V4.1-Flash-1214 (BF16) | Modelo base sin cuantizar, del que hereda arquitectura, expertos y contexto | MIT |
| Tier Max-Quality 2.9 bpw | Mayor fidelidad (KLD 0,064432, Top-1 93,34%) a cambio de 25,32 GiB adicionales y menor throughput | MIT |
| Tier Hero 2.5 bpw | Mejor rendimiento (hasta 75,7 t/s) y menos espacio (164,76 GiB), con KLD 0,092695 | MIT |

No se dispone de otros modelos comparables en la misma categoría (MoE con vision y 256K de contexto empaquetados para Strix Halo) en la información proporcionada.

## Limitaciones y advertencias
- Paquete de comunidad (PaoAI), no afiliado a DeepSeek; no hay garantías de soporte ni de mantenimiento continuo.
- Solo soporta inglés y chino; no se documentan capacidades en otros idiomas.
- El recuento de parámetros del modelo no está verificado en la model card, por lo que no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La cuantización EXL3 a 2,5/2,9 bpw implica pérdidas de fidelidad respecto a BF16 (KLD 0,092695 y 0,064432 respectivamente; Top-1 del 91,73% y 93,34%), con posible impacto en tareas sensibles a la precisión.
- El despliegue depende de hardware muy específico (2× Strix Halo gfx1151 + USB4/Thunderbolt) y de un motor propietario de la comunidad; no se documenta compatibilidad con GPUs NVIDIA ni con otros backends.
- La tabla Engram (194,56 GiB) solo reside en la Box 1, lo que crea una dependencia de esa máquina concreta para el acceso a memoria.
- Los benchmarks reportados provienen del propio autor y no están verificados de forma independiente; las pruebas estándar (MMLU, HumanEval, GSM8K) no se han publicado.
- Riesgo de alucinación no evaluado explícitamente; las pruebas de needles muestran recuperación, no corrección factual.
- El licenciamiento MIT se aplica al modelo base; el drafter DSpine2 tiene su propia licencia Apache 2.0, por lo que conviene revisar ambos documentos antes de uso comercial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/PaoAI/DeepSeek-V4.1-Flash-1214-PaoAI-STRIX-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor de inferencia (contenedor): ghcr.io/guevae2/paoai-engine:2.4.0
- Licencia del modelo: LICENSE (en el repositorio)
- Licencia del drafter DSpine2: DSPINE2_LICENSE y DSPINE2_NOTICE (en el repositorio)

No se han encontrado papers, blogs ni demos adicionales en la información disponible.
