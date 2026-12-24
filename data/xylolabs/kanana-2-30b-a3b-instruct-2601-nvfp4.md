# Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4

## Resumen

Kanana-2-30B-A3B-Instruct-2601 en cuantizacion NVFP4 es una version comprimida en 4 bits del modelo instruccional kanana-2-30b-a3b-instruct-2601 de Kakao Corp, publicada por Xylolabs. El modelo base es un Mixture of Experts (MoE) de 30.000 millones de parametros totales con solo 3.000 millones activos por token, disenado especificamente para cargas de trabajo agenticas: tool calling, seguimiento de instrucciones complejas y razonamiento logico.

La relevancia de esta version cuantizada radica en que reduce el peso del repo a 18,03 GB, lo que permite servir el modelo en una unica unidad NVIDIA DGX Spark con vLLM y una longitud maxima de 32.768 tokens. La cuantizacion W4A16 aplica pesos en FP4 (NVFP4) manteniendo activaciones en 16 bits, con una divergencia KL media de 0,09028 frente a BF16 y un 88,39% de acuerdo top-1 segun los benchmarks del autor de la cuantizacion.

El modelo hereda la arquitectura MLA (Multi-head Latent Attention) y el esquema MoE de la familia Kanana-2, con 128 expertos, 6 seleccionados por token y 2 compartidos, ademas de un tokenizador nuevo con mejoras de eficiencia superiores al 30% en coreano y soporte nativo para seis idiomas: coreano, ingles, japones, chino, tailandes y vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (Multi-head Latent Attention), tipo deepseek_v3 |
| Parametros totales | 30B (segun model card del modelo base) |
| Parametros activos | 3B (6 de 128 expertos seleccionados + 2 compartidos) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16), pesos en FP4 con escalas; sin escalas de activacion |
| Idiomas soportados | Coreano, ingles, japones, chino, tailandes y vietnamita |
| Licencia | Kanana License (heredada del modelo base; uso comercial sujeto a sus terminos) |
| Formato de pesos | safetensors (formato vLLM modelopt_fp4) |

Capas: 48 (1 densa). Vocabulario: 128.256 tokens. Tamano del repo: 18,0 GB.

## Arquitectura y entrenamiento

El modelo base kanana-2-30b-a3b-instruct-2601 emplea una arquitectura de transformer con Mixture of Experts: 128 expertos por capa, 6 seleccionados por token y 2 compartidos, distribuidos en 48 capas (una de ellas densa). La atencion usa Multi-head Latent Attention (MLA), mecanismo que comprime las proyecciones de clave y valor en espacios latentes de baja dimension, reduciendo la memoria asociada a la cache KV durante la inferencia con contexto largo. Esto permite ampliar el contexto de forma mas eficiente en comparacion con la atencion multi-cabeza estandar.

El entrenamiento del modelo base procede de un proceso de preentrenamiento y postentrenamiento publicado por Kakao Tech en enero de 2026, con una variante thinking (modo de razonamiento deliberado) y otra instruccional. No se dispone de cifras detalladas sobre el numero de tokens de entrenamiento, composicion del dataset ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion en la informacion proporcionada. El autor indica que no se utilizaron datos de usuarios de Kakao.

La cuantizacion NVFP4 de Xylolabs aplica W4A16 (pesos en 4 bits, activaciones en 16 bits) con el formato modelopt de vLLM. La actualizacion del 2026-12-23 sustituye los pesos por una version en la que las capas que vLLM fusiona comparten una unica escala y los ficheros no incluyen escalas de activacion. Segun sus mediciones, solo redondeando los pesos (sin cuantizar activaciones) la perplejidad en WikiText-2 pasa de 13,0 (BF16) a 13,2, y la de held-out de 20,2 a 20,5.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Tool calling y function calling, con soporte mejorado respecto a Kanana anterior.
- Seguimiento de instrucciones complejas y razonamiento logico paso a paso.
- Uso en agentes y razonamiento multi-paso.
- Multiples turnos con contexto largo (hasta 32.768 tokens).
- Capacidades multilingues nativas en coreano, ingles, japones, chino, tailandes y vietnamita.
- Tokenizador rediseñado, con mejor eficiencia en coreano (superior al 30%).
- Variantes asociadas de la misma familia con modo de pensamiento deliberado (modelo thinking) y base sin instruccion.
- Cuantizacion NVFP4 pensada para despliegue en vLLM con `modelopt_fp4`.

## Casos de uso

- Atencion al cliente automatizada en seis idiomas: el modelo procesa conversaciones multi-turno con hasta 32.768 tokens de contexto y responde de forma coherente en coreano, ingles, japones, chino, tailandes y vietnamita, adecuado para un mismo asistente regional.
- Orquestacion de agentes con tool calling: integrado en pipelines agenticos donde el modelo decide que funcion invocar (busqueda, bases de datos, APIs) y encadena llamadas en varios pasos.
- Asistentes de programacion y consultas tecnicas: aunque no se reportan benchmarks de codigo, el MoE de 3B activos reduce el coste por token, util para bucles de decoracion de codigo asistidos por agente donde la herramienta externa hace de linter o compilador.
- Procesamiento de documentos largos: clasificacion, resumen y extraccion de informacion en informes extensos gracias a la ventana de 32.768 tokens, con MLA para cache KV compacta.
- Despliegue en infraestructura limitada (DGX Spark o una sola GPU): los 18,03 GB de pesos NVFP4 permiten servir el modelo en una unica maquina con vLLM 0.35.0rc1 y `--quantization modelopt_fp4`, ideal para entornos de pruebas o demos.
- Sistemas de traduccion asistida y localizacion para idiomas asiaticos: el nuevo tokenizador y el entrenamiento en los seis idiomas lo hacen adecuado para traductores que cubren combinaciones como coreano-japones o chino-vietnamita.
- Evaluacion comparativa de tecnicas de cuantizacion en investigacion: el repo incluye BENCHMARKS.md, accuracy-by-size.csv y graficas de divergencia KL que permiten medir el impacto de NVFP4 frente a BF16.

## Benchmarks y rendimiento

Segun las mediciones del autor de la cuantizacion (Xylolabs), comparando la version NVFP4 con el modelo BF16 sobre 80 ventanas de WikiText-2, 35 conversacionales y 39 held-out de 512 tokens:

| Modelo | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,03 GB | 0,07783 | 0,08465 | 0,10835 | 0,09028 | 88,39% | 7/7 (BF16 7/7) |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Modelo servido | Redondeo | WikiText-2 perplejidad | Held-out perplejidad |
|---|---|---:|---:|
| Xylolabs NVFP4, DGX Spark | solo pesos | 13,2 | 20,5 |
| BF16, DGX Spark | - | 13,0 | 20,2 |

La version con activaciones tambien en 4 bits obtuvo 14,0 y 21,4 en el DGX Spark, segun el autor.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta version cuantizada. Los datos de KL y perplejidad provienen de la model card de Xylolabs.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,03 GB solo de pesos NVFP4; hay que anadir cache KV de MLA y buffers de activacion en 16 bits (segun longitud de contexto y batch).
- GPU compatible: el autor reporta arranque en NVIDIA DGX Spark con vLLM 0.35.0rc1.dev1031 y `--quantization modelopt_fp4 --max-model-len 32768`. La cuantizacion NVFP4 requiere soporte hardware para FP4 (arquitecturas NVIDIA Blackwell); no se indica compatibilidad con generaciones anteriores.
- Cabe en GPU consumer solo si la GPU soporta el formato FP4 (habria que validar arquitecturas; no disponible en la informacion proporcionada).
- Opciones de despliegue: vLLM con cuantizacion `modelopt_fp4` (comando publicado por el autor). No se menciona soporte de llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. El modelo activa solo 3B parametros por token, lo que en teoria reduce el coste de calculo por token frente a un modelo denso de 30B, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Kanana-2-30B-A3B-Instruct-2601 (BF16, Kakao Corp) | 30B totales / 3B activos | 32.768 | Kanana License | safetensors BF16 | base oficial |
| Kanana-2-30B-A3B-Thinking-2601 | 30B totales / 3B activos | 32.768 | Kanana License | safetensors | variante con modo thinking |
| Kanana-2-30B-A3B-Base-2601 | 30B totales / 3B activos | 32.768 | Kanana License | safetensors | base sin instruccion |
| Esta version (Xylolabs NVFP4) | 30B totales / 3B activos | 32.768 | Kanana License | safetensors NVFP4 | cuantizada, 18,03 GB |

No se dispone de datos comparativos de rendimiento frente a modelos de otros autores (por ejemplo, otros MoE de ~30B con 3B activos) en la informacion proporcionada. La unica comparacion disponible es la de Xylolabs entre la version NVFP4 y BF16 del mismo modelo, con las cifras de KL y perplejidad mostradas en la seccion de benchmarks.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce degradacion medible: divergencia KL media de 0,09028 y acuerdo top-1 del 88,39% frente a BF16; la perplejidad en held-out pasa de 20,2 a 20,5.
- El autor advierte de que la cuantizacion se realizo redondeando solo los pesos; la version con activaciones en 4 bits dio perplejidad notablemente peor (14,0 y 21,4 en el DGX Spark), por lo que no se recomienda mezclar cuantizaciones sin validar.
- La licencia Kanana License no es una licencia open source estandar (MIT, Apache 2.0, etc.); incluye terminos propios que hay que revisar antes de uso comercial o de redistribucion.
- El despliegue esta orientado a vLLM con `modelopt_fp4`; no se garantiza compatibilidad con otras herramientas (llama.cpp, Ollama, TGI, transformers estandar) ni con GPU sin soporte FP4.
- No se han publicado resultados de benchmarks estandar del modelo base (MMLU, HumanEval, GSM8K) en la informacion disponible; la evaluacion del rendimiento real es limitada.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; como modelo generativo, existe riesgo de alucinacion y de sesgos entre idiomas, especialmente en los menos representados.
- La model card del modelo base indica que no se usaron datos de usuarios de Kakao; no hay informacion sobre composicion del dataset ni sobre tecnicas de alineacion empleadas.
- La version cuantizada no es un modelo distinto en capacidades, pero al ser una transformacion de pesos conviene validar tareas de tool calling y reasoning antes de ponerla en produccion.
- El repo se actualizo el 2026-12-23 sustituyendo pesos; verificad el commit usado si se fija la version en un pipeline.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- Variante base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-base-2601
- Variante mid: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-mid-2601
- Variante thinking: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-thinking-2601
- Coleccion Kanana-2: https://huggingface.co/collections/kakaocorp/kanana-2
- Blog de preentrenamiento: https://tech.kakao.com/posts/807
- Blog de postentrenamiento: https://tech.kakao.com/posts/808
- Teaser blog: https://tech.kakao.com/posts/804
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4/blob/main/accuracy-by-size.csv
