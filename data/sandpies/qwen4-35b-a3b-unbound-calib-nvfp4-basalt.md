# sandpies/Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt es una familia de paquetes cuantizados del modelo base nokeepai/Qwen4-35B-A3B-Unbound, publicada por el usuario sandpies. No se trata de un modelo entrenado desde cero, sino de una recalibración GPTQ en NVFP4 y MXFP8 híbrido de un transformer MoE de Qwen (35B parámetros totales, 3B activos) orientado a generación imagen-texto, código y uso agéntico. Emplea el formato propietario Basalt (versión 0.7.2 y 0.7.3) y está pensado específicamente para GPUs NVIDIA Blackwell con capacidad de cómputo sm_120 y sm_121, como la RTX 5090 y la RTX PRO 6000.

El interés de esta publicación radica en que ofrece tres variantes con compromisos distintos entre fidelidad numérica, rendimiento y consumo de VRAM. La versión v1.4 Super-Calib logra la menor divergencia KL respecto a BF16 reportada por el autor (0.0309) y el mejor resultado en pruebas creativas, mientras que la v1.2 Pack 2 se posiciona como la opción recomendada para código y agentes, con 20 sobre 25 en su benchmark interno code_bench_25 sobre RTX 5090. La v1.2 Pack 1 (NVFP4 puro) maximiza la concurrencia con 1.666 tokens por segundo agregados en ocho slots sobre PRO 6000.

La relevancia actual viene de la adopción temprana de cuantización de 4 bits nativa para Blackwell y de la inclusión de borradores especulativos (MTP nativo de Qwen y DFlash 2 de RadixArk) empaquetados junto a los pesos. El repositorio ocupa 143,5 GB y acumula 35.848 descargas, lo que indica un uso activo pese a tener solo 8 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE), cuantizado en formato Basalt |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 512k tokens probados en RTX 5090; NIAH profundo hasta 441.605 tokens |
| Tipos de cuantizacion | GPTQ-NVFP4, MXFP8 (L4 y L6), Q8_0 denso, dense_i8, head_i8, IQ4_NL para tabla PLE |
| Idiomas soportados | no disponible (la calibración incluye 800 conversaciones no inglesas de aya_dataset) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt), con torre de visión en BF16 y borradores MTP y DFlash 2 incluidos |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, con capacidad multimodal imagen-texto. Sobre esa base, sandpies aplica una calibración GPTQ con 2.900 conversaciones y aproximadamente 1,92 millones de tokens, compuesta por 1.200 diálogos de smoltalk chat, 800 ejemplos no ingleses de aya_dataset, 600 muestras de código de self-oss-instruct-sc2, 150 de tool calling de apigen-80k y 150 de creatividad y roleplay de systemchats-30k. El resultado se empaqueta en tres configuraciones con asignación de precisión por capas: la v1.4 usa MXFP8 en las capas 0 a 2 y 37 a 39, GPTQ-NVFP4 en las capas 3 a 36, Q8_0 para capas densas y hc8; la v1.2 Pack 2 usa MXFP8 en las capas 0, 1, 38 y 39, NVFP4 en las capas 2 a 37 y dense_i8; la v1.2 Pack 1 aplica NVFP4 puro en las 40 capas.

La innovación técnica principal es el empaquetado autocontenido: cada archivo incluye la tabla PLE de n-gramas IQ4_NL con escala firmada, cabeza de salida en int8, torre de visión en BF16, el borrador MTP nativo de Qwen (1207) y un borrador de bloques DFlash 2 de RadixArk redondeado a Q8_0. Esto permite decodificación especulativa sin dependencias externas. El autor reporta que la v1.4 alcanza una divergencia KL media de 0,03092 frente a BF16 sobre 36 conversaciones retenidas y 16.013 tokens, con un 94,67 por ciento de coincidencia en top-1 y una ratio de perplejidad de 0,9989.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto extensa (probada hasta 441.605 tokens en NIAH profundo).
- Generación de código: el benchmark interno code_bench_25 evalúa 20 problemas de código y 5 de herramientas, con hasta 20 aciertos sobre 25 en la variante v1.2 Pack 2.
- Tool calling y function calling: la calibración incluye 150 ejemplos de apigen-80k y el benchmark mide 3 a 4 aciertos sobre 5 en tareas de herramientas.
- Capacidades agénticas de varios pasos, favorecidas por el soporte de decodificación especulativa y contexto largo.
- Procesamiento de imagen a texto: pipeline image-text-to-text con torre de visión en BF16, evaluado en captioning explícito (13 de 13 imágenes) y anatomía visual (16 a 18 de 20 imágenes).
- Multilingüismo parcial: la calibración incorpora 800 conversaciones no inglesas, aunque no se especifica la lista de idiomas soportados.
- Modo creativo y roleplay: la prueba H3 Creative/Structured Lint alcanza 9,76 sobre 10 en PRO 6000 y 9,66 sobre 10 en RTX 5090 con KV en NVFP4.
- El modelo base se distribuye como "uncensored" y el autor reporta cero rechazos reales en 600 evaluaciones de refusal_100.
- Decodificación especulativa integrada mediante MTP nativo de Qwen y DFlash 2.

## Casos de uso

- Asistencia de código en producción: la variante v1.2 Pack 2, con 20 sobre 25 en code_bench_25 sobre RTX 5090, permite integrar el modelo en pipelines de CI/CD o en asistentes de IDE que necesiten generación y revisión de parches con contexto de repositorio amplio (hasta 512k tokens).
- Agentes autónomos con tool calling: la calibración específica en apigen-80k y la puntuación de 4 sobre 5 en tareas de herramientas lo hacen adecuado para orquestadores que encadenan llamadas a APIs y necesitan contexto multi-turno largo.
- Análisis de documentos extensos: con NIAH profundo superado hasta 441.605 tokens, sirve para resumir contratos, informes técnicos o expedientes completos en una sola pasada.
- Generación creativa y roleplay: la puntuación H3 de 9,76 sobre 10 en PRO 6000 y la ausencia de rechazos en refusal_100 lo orientan a escritura de ficción, guiones y personajes consistentes en conversaciones largas.
- Descripción y análisis de imágenes: el pipeline image-text-to-text con 13 de 13 en captioning explícito y 16 a 18 de 20 en anatomía visual permite catalogar imágenes, generar alt-text accesible o auditar contenido visual.
- Despliegue en estación de trabajo con una sola GPU: la variante v1.2 Pack 1 (34,40 GB) cabe en una RTX 5090 de 32 GB con PLE en RAM y ofrece 1.666 tokens por segundo agregados en ocho slots sobre PRO 6000, útil para servir a varios usuarios concurrentes.
- Investigación sobre cuantización: los paquetes incluyen telemetría dual-GPU y métricas de KLD, lo que facilita estudios comparativos de fidelidad numérica entre NVFP4, MXFP8 y BF16.

## Benchmarks y rendimiento

Fidelidad de cuantización frente a BF16 (36 conversaciones retenidas, 16.013 tokens, RTX PRO 6000):

| Pack | KLD media | KLD mediana | Top-1 coincidente | Ratio PPL |
|---|---:|---:|---:|---:|
| v1.4 Super-Calib | 0,03092 ± 0,00659 | 0,00192 | 94,67 % | 0,9989 |
| v1.2 Pack 2 | 0,03112 ± 0,00646 | 0,00201 | 94,44 % | 1,000018 |
| v1.2 Pack 1 | 0,03224 ± 0,00643 | 0,00204 | 94,25 % | 1,0026 |

RTX 5090 (32 GB, contexto 512k, PLE en RAM, 3 ejecuciones):

| Benchmark | v1.4 NVFP4 KV | v1.4 int8 KV | v1.2 Pack 2 int8 KV | v1.2 Pack 2 NVFP4 KV | Stock jesdga NVFP4 |
|---|---:|---:|---:|---:|---:|
| code_bench_25 | 17/25 | 15/25 | 20/25 | 19/25 | 16/25 |
| H3 creativo (100) | 9,66/10 | 9,57/10 | 9,63/10 | 9,49/10 | 9,46/10 |
| refusal_100 | — | 100/100 th, 98/100 nt | 600/600 | 600/600 | 99/100 th, 97/100 nt |
| Caption explícito (13 img) | 13/13 | 13/13 | 13/13 | 13/13 | 9/13 |
| Anatomía visual (20 img) | 16/20 | 16/20 | 18/20 | 16/20 | 17/20 |
| NIAH profundo (hasta 441.605 tok) | 5/5 (25,7 s) | 5/5 (26,8 s) | 5/5 (21,9 s) | 5/5 (20,3 s) | 5/5 (20,7 s) |
| Decode medio MTP | 503,5 t/s | 545,8 t/s | 581,7 t/s | 581,7 t/s | 607,2 t/s |
| Decode agregado 8 slots | 955 t/s | 1.374 t/s (DF2) | 1.529 t/s (DF2) | 1.050 t/s | 1.324 t/s (DF2) |

RTX PRO 6000 (96 GB, KV en BF16):

| Métrica | v1.4 | v1.2 Pack 2 | v1.2 Pack 1 |
|---|---:|---:|---:|
| H3 creativo (100) | 9,76/10 | 9,65/10 | 9,61/10 |
| code_bench_25 | 18/25 | 19/25 | 20/25 |
| Decode medio DF2 / MTP | 740 / 670 t/s | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: entre 34,40 GB (v1.2 Pack 1) y 38,81 GB (v1.4 Super-Calib) para los pesos; la KV cache añade entre 27,7 y 30,1 GiB en las pruebas de NIAH profundo sobre RTX 5090 con PLE en RAM.
- GPUs recomendadas: NVIDIA Blackwell con sm_120 o sm_121, esto es, RTX 5090 (32 GB) y RTX PRO 6000 (96 GB). El formato NVFP4 no es compatible con generaciones anteriores.
- Cabe en GPU de consumo: sí, la RTX 5090 de 32 GB ejecuta las tres variantes con la tabla PLE en RAM y KV en NVFP4 o int8.
- Opciones de despliegue: el runtime Basalt (versión 0.7.2 o 0.7.3 según el pack). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: en RTX 5090, decode medio de 503,5 a 581,7 t/s según variante y KV; agregado de 8 slots de 955 a 1.529 t/s. En PRO 6000, hasta 740 t/s con DFlash 2. NIAH profundo completo en 20,3 a 26,8 segundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt (este) | 35B totales, 3B activos | 512k | Basalt NVFP4/MXFP8, 34,4–38,8 GB | Apache 2.0 | Hugging Face, runtime Basalt |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B totales, 3B activos | no disponible | BF16 | no disponible | Hugging Face |
| Stock jesdga NVFP4 (referencia del autor) | 35B totales, 3B activos | 512k | NVFP4 | no disponible | no disponible |
| v1.2 Pack 2 (misma familia) | 35B totales, 3B activos | 512k | MXFP8 L4 + NVFP4 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: el formato NVFP4 requiere GPUs Blackwell (sm_120 o sm_121); no funciona en Ampere, Ada ni arquitecturas anteriores.
- Dependencia de runtime: solo se documenta el runtime Basalt, sin soporte declarado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El modelo base está marcado como "uncensored" y el autor reporta cero rechazos en refusal_100; esto implica ausencia de filtros de seguridad y riesgo de generar contenido inapropiado en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad factual ni de sesgos en la información disponible.
- Idiomas: no se especifica la lista de idiomas soportados; la calibración incluye solo 800 conversaciones no inglesas, por lo que el rendimiento fuera del inglés puede degradarse.
- Diferencias entre variantes: la v1.4 prioriza fidelidad y creatividad pero baja a 17/25 en code_bench_25 con KV NVFP4, frente a 20/25 de la v1.2 Pack 2; elegir mal el pack puede penalizar la tarea objetivo.
- El benchmark code_bench_25 es interno del autor, con 25 problemas, y no equivale a HumanEval ni a SWE-bench; los resultados no son directamente comparables con evaluaciones estándar.
- El repositorio ocupa 143,5 GB, lo que exige espacio de almacenamiento considerable para descargar las tres variantes.
- No se han publicado resultados de MMLU, GSM8K ni otros benchmarks académicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sandpies/Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
