# SJTU-DAI-Sys/Qwen4-35B-A3B-DFlux

## Resumen

Qwen4-35B-A3B-DFlux es un modelo borrador (draft model) de decodificacion especulativa desarrollado por SJTU-DAI-Sys para acelerar la inferencia de Qwen/Qwen4-35B-A3B. No es un modelo generativo autonomo: se trata de un checkpoint auxiliar que propone tokens candidatos que el modelo objetivo verifica mediante rejection sampling, preservando exactamente la distribucion del modelo grande. Fue entrenado con el framework LEGOSpec, presentado en el paper arXiv:2611.33004.

La arquitectura DFlux combina un backbone hibrido SWA-GQA (4 capas de sliding-window attention seguidas de 1 capa densa de GQA con atencion completa) con convoluciones locales por bloque, un modulo R-Corrector que aplica correcciones residuales paralelas sobre los 16 candidatos principales y una supervision jerarquica que combina forward KL con la perdida D-PAL para optimizar directamente la longitud de aceptacion por bloque. El checkpoint aloja 452,8 millones de parametros y ocupa 1,8 GB en el repositorio.

Su relevancia practica radica en que la decodificacion especulativa es una de las tecnicas mas extendidas para reducir la latencia de generacion en produccion. Con un tamano de bloque de 8, este borrador alcanza longitudes de aceptacion de entre 3,01 y 6,16 tokens segun la tarea, lo que se traduce en aceleraciones significativas sobre el modelo objetivo de 35B parametros totales con 3B activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlux: backbone hibrido SWA-GQA (4 capas SWA + 1 capa GQA densa) con convolucion local por bloque, R-Corrector y supervision jerarquica |
| Parametros totales | 452.831.744 |
| Parametros activos | no disponible (el modelo borrador no es MoE; el modelo objetivo Qwen4-35B-A3B si lo es) |
| Longitud de contexto | no disponible (evaluado con entradas de 32K-64K tokens en benchmarks de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo objetivo | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 1,8 GB |
| Framework de entrenamiento | LEGOSpec |
| Tamano de bloque (evaluacion) | 8 |

## Arquitectura y entrenamiento

DFlux es una arquitectura de borrador especulativo disenada para equilibrar cobertura de candidatos y coste computacional. El backbone alterna 4 capas de sliding-window attention con 1 capa densa de group-query attention, y cada capa incorpora una convolucion agrupada local por bloque que preserva dependencias dentro del bloque tanto en contextos cortos como largos, limitando el crecimiento de la cache KV historica. Sobre la salida del backbone, el R-Corrector calcula correcciones residuales paralelas predecesor-sucesor sobre los 16 candidatos principales manteniendo los logits completos del vocabulario base, lo que garantiza que la distribucion del modelo objetivo se preserve de forma exacta bajo rejection sampling.

El entrenamiento utiliza 1,45 millones de muestras: 900K de Open-PerfectBlend, 300K de Nemotron-Post-Training-Dataset-v2, 200K de WildChat, 150K de LLaVA-Instruct-150K y 20K de EST-VQA (las dos ultimas multimodales). Las respuestas se regeneran con Qwen4-35B-A3B a temperatura 1 y esfuerzo de razonamiento alto, conservando los prompts. La optimizacion se realizo en 16 GPU NVIDIA H800 con batch global de 128, usando Adam (lr = 6e-4) y Muon (lr = 0.01). La supervision jerarquica entrena el backbone con forward KL para cobertura de candidatos y la salida final con la perdida D-PAL para optimizar directamente la longitud de aceptacion a nivel de bloque.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen4-35B-A3B; no genera texto de forma autonoma.
- Aceleracion de inferencia mediante verificacion con rejection sampling que preserva la distribucion exacta del modelo objetivo.
- Cobertura de tareas de chat, instrucciones y razonamiento (Alpaca, MT-Bench, GSM8K, MATH-500).
- Cobertura de generacion de codigo (HumanEval, MBPP, LiveCodeBench, SWE-bench).
- Cobertura de contexto largo (MD-QA, SD-QA, LongICL con entradas de 32K-64K tokens).
- Checkpoint original entrenado solo con texto, antes del fine-tuning multimodal posterior; incluye muestras multimodales en el dataset de entrenamiento y se evalua en MMBench(en).
- Requiere compartir embeddings y cabeza de salida con el modelo objetivo.

## Casos de uso

- Servicio de chat de baja latencia: desplegar el borrador junto a Qwen4-35B-A3B en SGLang para reducir el tiempo por token en conversaciones multi-turno, aprovechando longitudes de aceptacion de 3,17 en MT-Bench.
- Generacion de codigo en produccion: integrar en pipelines de autocompletado o generacion de codigo donde HumanEval alcanza una aceptacion de 4,89 tokens por bloque, reduciendo el numero de pasos de verificacion.
- Razonamiento matematico asistido: usar el borrador en tareas tipo GSM8K (aceptacion 6,16) y MATH-500 (5,53) para acelerar la generacion de cadenas de razonamiento largas.
- Analisis de documentos extensos: aprovechar la ventana evaluada de 32K-64K tokens en tareas de QA sobre documentos largos (MD-QA 3,23; SD-QA 3,38) para reducir la latencia en resumenes y extraccion de informacion.
- Agentes de codigo sobre repositorios: acelerar tareas tipo SWE-bench (aceptacion 4,00) en flujos de agente que editan codigo con contexto de repositorio amplio.
- Recuperacion aumentada con contexto largo: en pipelines RAG con muchos fragmentos inyectados, el borrador mantiene aceptacion razonable (LongICL 3,92) sin disparar el coste de verificacion.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: usar el checkpoint como referencia reproducible con LEGOSpec para medir longitudes de aceptacion en distintas cargas de trabajo.

## Benchmarks y rendimiento

Resultados de longitud de aceptacion (accept length τ) con tamano de bloque 8, longitud maxima de generacion de 1024 tokens y rejection sampling:

| Dataset | Accept length τ |
|---|---|
| Alpaca | 3,01 |
| MT-Bench | 3,17 |
| GSM8K | 6,16 |
| MATH-500 | 5,53 |
| HumanEval | 4,89 |
| MBPP | 4,63 |
| LiveCodeBench | 3,90 |
| MD-QA | 3,23 |
| SD-QA | 3,38 |
| LongICL | 3,92 |
| SWE | 4,00 |
| MMBench(en) | 3,40 |

No se han publicado en la informacion disponible resultados comparativos frente a otros borradores especulativos ni metricas de throughput absoluto.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,9 GB en bfloat16 (452,8 M parametros), mas la cache KV del backbone hibrido. Cabe holgadamente en cualquier GPU consumer.
- El requisito dominante es el modelo objetivo Qwen4-35B-A3B (35B totales, 3B activos), que condiciona la VRAM total del despliegue.
- GPU recomendadas: el entrenamiento uso 16 NVIDIA H800. Para inferencia, el par borrador + objetivo puede desplegarse en A100, H100 o H200 segun la cuantizacion del objetivo.
- Despliegue: SGLang mediante los scripts del repositorio LEGOSpec. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; la ganancia depende de la longitud de aceptacion por tarea (entre 3,01 y 6,16 tokens por bloque de 8 en los benchmarks publicados).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlux | Borrador especulativo (DFlux) | 452,8 M | no disponible | no disponible | Hugging Face (147 descargas) |
| EAGLE-3 (referencia generica) | Borrador especulativo | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Medusa (referencia generica) | Cabezas especulativas | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento frente a otros borradores especulativos para el mismo modelo objetivo.

## Limitaciones y advertencias

- No es un modelo autonomo: sin Qwen4-35B-A3B no puede generar texto; depende de sus embeddings, cabeza de salida y verificacion.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Idiomas soportados no documentados; el comportamiento multilingue depende del modelo objetivo y de los datos de entrenamiento (predominantemente en ingles).
- El checkpoint es la version texto previa al fine-tuning multimodal; las capacidades multimodales no estan garantizadas en esta version.
- La aceleracion real depende de la carga de trabajo: tareas con aceptacion baja (Alpaca 3,01, MT-Bench 3,17) ofrecen menor beneficio y pueden no compensar el coste de verificacion.
- Requiere el framework LEGOSpec y SGLang para el despliegue; no hay soporte documentado en otras pilas de inferencia.
- Riesgo de sobreajuste a la distribucion de respuestas generadas por Qwen4-35B-A3B a temperatura 1 con esfuerzo alto; el rendimiento puede degradarse con otros ajustes de muestreo.
- No se documentan sesgos especificos ni tasas de alucinacion; al preservarse la distribucion del objetivo bajo rejection sampling, los sesgos del borrador no se trasladan a la salida final, pero si afectan a la eficiencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJTU-DAI-Sys/Qwen4-35B-A3B-DFlux
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Paper LEGOSpec: https://arxiv.org/abs/2611.33004
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
- Dataset LLaVA-Instruct-150K: https://huggingface.co/datasets/liuhaotian/LLaVA-Instruct-150K
- Dataset EST-VQA: https://github.com/xinke-wang/EST-VQA
- Dataset MMBench(en): https://huggingface.co/datasets/lmms-lab-encoder/MMBench
