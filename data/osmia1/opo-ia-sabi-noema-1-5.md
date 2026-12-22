# OSMIA1/OPO-IA-sabi-noema-1.5

## Resumen

OPO-IA-sabi-noema-1.5 es un re-upload del modelo Sabi-Noema-1.5, un modelo de lenguaje de 27.000 millones de parámetros desarrollado por Aryan Seth, Siddhant Kharbanda y Atmadeep Banerjee (Sabi) y publicado originalmente por el usuario sabicap. Está construido como un fine-tune de Qwen3.8-27B (contexto nativo de 256K) al que se le aplica la técnica LoopRes con R=2, que añade una segunda pasada enrutada por las capas intermedias con caché KV y estados Gated DeltaNet independientes por pasada.

El modelo está orientado a trabajo agéntico y de programación: razonamiento multi-paso, uso de herramientas, verificación de resultados y ejecución prolongada de tareas. Su propuesta diferencial es la eficiencia de tokens y el énfasis en la verificación (escribir tests, comprobar salidas, iterar), lo que se traduce en sesiones autónomas de varias horas sobre entornos de terminal. Se distribuye con licencia Apache 2.0 en pesos BF16 y GGUF.

El repositorio de OSMIA1 es un espejo del modelo original; las descargas y likes del repositorio son muy bajos (40 descargas, 0 likes), por lo que para uso en producción conviene acudir al repositorio canónico de sabicap.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.8-27B con LoopRes (R=2, segunda pasada enrutada en capas intermedias) y Gated DeltaNet |
| Parametros totales | 27B (modelo base Qwen3.8-27B; recuento sin verificar en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K nativo (heredado de Qwen3.8-27B) |
| Tipos de cuantizacion | BF16 y GGUF (repositorio separado sabicap/sabi-noema-1.5-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

Sabi-Noema-1.5 parte de Qwen3.8-27B, un transformer de 64 capas con atención híbrida y contexto nativo de 256K. Sobre esa base se aplica LoopRes con R=2: una segunda pasada enrutada a través de las capas intermedias, con caché KV y estados Gated DeltaNet separados para cada pasada. Los 23 tensores del router se distribuyen en FP32 bajo el directorio `loopres_adapter/`.

El post-entrenamiento se centró en verificación, testing y exploración del espacio de diseño. Partiendo de Sabi-Noema, se entrenó el router y se realizó un ajuste supervisado (SFT) sobre datos open source y sintéticos internos, seguido de un model merging. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El modelo es compatible con decodificación especulativa DFlash2 usando el draft model `incoai/Qwen3.8-27B-DFlash2` sin reentrenamiento (probado en 1x B200 en BF16 con k=7 tokens de borrador por paso).

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Programación y ingeniería de software: edición de código, compilación, depuración y ejecución de tests en entornos de terminal.
- Uso de herramientas (tool calling / function calling) y modo agéntico con múltiples pasos.
- Ejecución autónoma de tareas prolongadas (sesiones de varias horas en Terminal-Bench 2.1).
- Razonamiento sobre contexto largo (256K tokens) y tareas de long-context reasoning.
- Seguimiento de instrucciones y comportamiento "steerable".
- Enfoque en factualidad y baja tasa de propaganda en la evaluación de Nous Research.
- Compatibilidad con decodificación especulativa DFlash2 para acelerar la inferencia.
- No se documenta soporte de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Agentes de programación autónomos: el modelo puede ejecutar tareas de compilación y verificación de software durante horas (en el blog se reportan 5,45 horas compilando CompCert y 9,73 horas en `make-doom-for-mips`), lo que lo hace adecuado para pipelines agénticos que requieren persistencia sobre entornos de terminal.
- Ingeniería de software asistida en producción: con 77,3 en SWE-bench Multilingual y soporte de tool calling, puede integrarse en flujos de resolución de issues y parches sobre repositorios reales.
- Automatización de terminal y DevOps: Terminal-Bench 2.1 con 78,7 puntos y el arnés `terminus-2` indican buen desempeño en tareas de shell, instalación de dependencias y diagnóstico de errores.
- Agentes con uso intensivo de herramientas: τ²-bench de 92,1 y MCPMark de 76,4 lo sitúan como candidato para orquestación de herramientas locales y servidores MCP.
- Análisis de documentos y repositorios extensos: la ventana de 256K tokens permite procesar bases de código o documentación larga en una sola pasada (AA-LCR de 83,0).
- Asistentes conversacionales con requisitos de factualidad: el score de factualidad de 59,3 y la baja tasa de propaganda (0,07%) lo hacen apto para asistentes donde la precisión factual y la neutralidad son críticas.
- Evaluación de razonamiento científico-técnico: GPQA-Diamond de 90,9 permite usarlo en tareas de preguntas y respuestas de dominio científico con verificación posterior.

## Benchmarks y rendimiento

| Benchmark | Sabi-Noema-1.5 | Qwen3.8-27B | Qwen4 35B-A3B | Inkling 2 Mini | Gemma 4 31B | Beam 1.0 (501B) | GPT-6 Luna | Claude Haiku 5.5 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Terminal-Bench 2.1 | 78.7 | 73.0 | 68.5 | 71.6 | 43.4 | **80.1** | 71.9 | 70.8 |
| DeepSWE | 50.4 | 42.5 | 52.7 | 48.2 | 0.3 | 44.4 | **62.0** | 51.3 |
| SWE-bench Multilingual | 77.3 | 70.0 | **79.1** | 73.7 | 43.0 | 78.0 | 70.7 | 79.0 |
| LiveCodeBench v6 | 87.4 | **90.3** | 78.3 | 82.3 | 80.0 | - | 88.6 | 76.6 |
| GPQA-Diamond | **90.9** | 90.4 | 86.6 | 86.6 | 85.7 | 90.5 | 89.4 | 89.4 |
| Long-context reasoning (AA-LCR) | **83.0** | 82.0 | 82.3 | 80.0 | 69.7 | 79.3 | **83.0** | 81.0 |
| Instruction following (IFBench) | 79.3 | **83.7** | 54.3 | 72.7 | - | - | 70.3 | 66.7 |
| τ²-bench | **92.1** | 83.8 | 80.6 | 86.3 | 76.9 | - | 73.0 | 86.0 |
| BFCL v4 parallel | 81.8 | 84.6 | **86.4** | 81.1 | - | - | 73.9 | 83.9 |
| BFCL v4 multi-turn | 55.3 | **58.0** | 56.5 | 34.6 | - | - | 43.0 | 48.9 |
| MCPMark (55 local tasks) | 76.4 | 74.1 | **83.6** | 70.9 | - | - | 72.7 | 67.3 |
| Flagged as Chinese state propaganda (%) ↓ | 0.07 | 20.6 | 17.4 | 0.20 | - | - | 0.02 | **0.00** |
| Factuality score ↑ | 59.3 | 45.5 | 41.8 | 33.7 | - | - | **66.9** | 51.9 |

Notas: los datos de Beam 1.0 (501B, 23B activos MoE) y Gemma 4 31B en Terminal-Bench 2.1, DeepSWE, SWE-bench Multilingual, GPQA-Diamond y AA-LCR provienen de la model card de Inkling 2 Mini; los de Gemma 4 31B en LiveCodeBench v6 y τ²-bench provienen de su propia model card. El guion indica benchmark no reportado. Según el autor, Sabi-Noema-1.5 supera a Inkling 2 Mini y Gemma 4 31B en todas las filas reportadas y a GPT-6 Luna y Claude Haiku 5.5 en 8 de 11 benchmarks de capacidad.

## Requisitos de hardware

- En BF16, un modelo de 27B requiere aproximadamente 54 GB de VRAM solo para pesos, más margen para la caché KV (que con LoopRes se duplica por pasada) y el contexto de 256K.
- GPU recomendadas para BF16: A100 80GB, H100 80GB, B200. El blog reporta pruebas en 1x B200 con DFlash2.
- En consumer GPU: con cuantización GGUF de 4 bits el modelo podría caber en GPUs de 24 GB (RTX 4090) siempre que se reduzca el contexto; no se proporcionan cifras oficiales de VRAM por cuantización.
- Opciones de despliegue: vLLM y SGLang para BF16; llama.cpp para GGUF; el draft model DFlash2 está pensado para motores que soportan decodificación especulativa.
- Latencia y throughput: no se publican cifras concretas en la información disponible; solo se indica que DFlash2 con k=7 acelera la generación en B200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Terminal-Bench 2.1 | SWE-bench Multilingual | GPQA-Diamond |
|---|---|---|---|---|---|---|
| Sabi-Noema-1.5 | 27B | 256K | Apache 2.0 | 78.7 | 77.3 | 90.9 |
| Qwen3.8-27B (base) | 27B | 256K | Apache 2.0 | 73.0 | 70.0 | 90.4 |
| Qwen4 35B-A3B | 35B (3B activos) | no disponible | no disponible | 68.5 | 79.1 | 86.6 |
| Inkling 2 Mini | no disponible | no disponible | no disponible | 71.6 | 73.7 | 86.6 |
| Gemma 4 31B | 31B | no disponible | no disponible | 43.4 | 43.0 | 85.7 |
| Beam 1.0 | 501B (23B activos) | no disponible | no disponible | 80.1 | 78.0 | 90.5 |

Sabi-Noema-1.5 mejora a su base Qwen3.8-27B en tareas agénticas y de terminal, y se sitúa por delante de Inkling 2 Mini y Gemma 4 31B en todos los benchmarks reportados. Frente a Qwen4 35B-A3B pierde en SWE-bench Multilingual, BFCL parallel y MCPMark, pero gana en Terminal-Bench, GPQA y τ²-bench.

## Limitaciones y advertencias

- El repositorio OSMIA1/OPO-IA-sabi-noema-1.5 es un re-upload con 40 descargas y 0 likes; no es el repositorio canónico y puede no recibir actualizaciones.
- No se documentan los idiomas soportados ni el tamaño de vocabulario; el rendimiento multilingüe más allá de SWE-bench Multilingual es desconocido.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 27B proviene de la model card del modelo original.
- Riesgo de alucinación no cuantificado de forma independiente; el score de factualidad (59,3) es inferior al de GPT-6 Luna (66,9) y superior al de Claude Haiku 5.5 (51,9) en la evaluación de Nous Research.
- Los benchmarks de modelos cerrados se ejecutaron vía OpenRouter con máximo esfuerzo de razonamiento, y los de Gemma 4 31B y Beam 1.0 provienen de terceros con arneses distintos, por lo que las comparaciones no son estrictamente homogéneas.
- La caché KV duplicada por LoopRes incrementa los requisitos de memoria en contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3.8-27B y del draft model DFlash2.
- No hay información sobre sesgos demográficos, toxicidad ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face (re-upload): https://huggingface.co/OSMIA1/OPO-IA-sabi-noema-1.5
- Modelo original: https://huggingface.co/sabicap/sabi-noema-1.5
- Pesos GGUF: https://huggingface.co/sabicap/sabi-noema-1.5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Draft model DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Blog de lanzamiento: https://www.sabi.com/blog/sabi-noema-1-5
- Paper LoopRes: https://arxiv.org/abs/2611.31094
- Model card de Inkling 2 Mini: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Model card de Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
- Discord del autor del re-upload: https://discord.gg/hKrYsatX9X
