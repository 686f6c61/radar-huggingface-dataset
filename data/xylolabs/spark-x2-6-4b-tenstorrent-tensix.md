# Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix

## Resumen
Spark-X2.6-4B-Tenstorrent-Tensix es una distribucion cuantizada de los pesos del modelo XHToken/Spark-X2.6-4B, adaptada por Xylolabs para su ejecucion en NPUs de Tenstorrent basadas en arquitectura Tensix (chips Wormhole y Blackhole). El modelo original es un generador de texto de 4.000 millones de parametros con soporte para ingles y chino.

La relevancia de esta release radica en que ofrece los mismos pesos en formatos de bloque de punto flotante (bfloat4_b y bfloat8_b) optimizados para el ecosistema de software de Tenstorrent (tt-metal, ttNN y tt-forge), empaquetados en carpetas independientes con distintos compromisos entre tamano y fidelidad numerica. El repo ocupa 16,4 GB e incluye los runners de codigo abierto necesarios para ejecutar la inferencia directamente sobre hardware Tensix.

No se especifican en la informacion disponible ni el numero de tokens de entrenamiento, ni la arquitectura exacta del modelo base mas alla de tratarse de un transformer con pesos en safetensors, ni la longitud maxima de contexto del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Spark-X2.6-4B); pesos cuantizados con esquema block-floating-point (BFP) sobre Tenstorrent Tensix |
| Parametros totales | 4B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8) en MLP y atencion, resto en bf16; bfloat4_b (BFP4) en MLP y atencion, resto en bf16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/ y bfp8/) |

## Arquitectura y entrenamiento
El modelo base XHToken/Spark-X2.6-4B del que derivan estos pesos no proporciona en la informacion disponible detalles sobre su arquitectura interna (atencion, capas, dimensiones) salvo que se trata de un modelo de generacion de texto de aproximadamente 4.000 millones de parametros. Xylolabs aplica sobre esos pesos una cuantizacion de bloque de punto flotante (BFP) especifica para las unidades Tensix de Tenstorrent: en la variante bfp8 las capas MLP y de atencion usan formato bfloat8_b mientras que el resto permanece en bf16; en bfp4 se usa bfloat4_b para las mismas capas. Las variantes se empaquetan en carpetas separadas (bfp4/, bfp8/) dentro del repositorio, con tamanos empacados de 2,798 GB y 4,685 GB respectivamente, frente a los 16,4 GB totales del repo.

Las metricas de fidelidad frente al modelo en BF16 publicadas por el autor son una KL media de 0,06221 para BFP4 y 0,00091 para BFP8, evaluadas sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). La implementacion usa el ecosistema tt-metal/ttnn de Tenstorrent y se ejecuta con el repositorio tensix-runner. No se proporciona informacion sobre proceso de entrenamiento, datasets ni etapas de RLHF o DPO.

## Capacidades
- Generacion de texto autoregresiva en ingles y chino.
- Inferencia sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal/ttnn.
- Exportacion a dos formatos de cuantizacion (BFP8 y BFP4) con la misma API de ejecucion.
- Decodificacion con trazas (traced decode) y modo eager, con coincidencia exacta greedy entre ambos (32/32 en las pruebas reportadas).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, razonamiento multi-paso ni agentes.

## Casos de uso
- Despliegue de bajo consumo en aceleradores Tenstorrent: el repo ofrece pesos BFP8 y BFP4 listos para ejecutarse en Wormhole y Blackhole con `tensix-runner`, lo que permite servir generacion de texto en entornos con presupuestos de energia estrictos (el autor reporta 63,2 W de consumo de placa y 1,307 J/token en un Blackhole p300c).
- Evaluacion de fidelidad numerica de BFP: los datos de KL (0,00091 en BFP8 y 0,06221 en BFP4) permiten elegir la variante adecuada en funcion de la perdida de calidad aceptable frente al ahorro de memoria (4,685 GB frente a 2,798 GB empacados).
- Prototipos de inferencia en Python con ttNN: investigadores que quieran probar el stack tt-metal pueden usar el runner y los pesos cuantizados como referencia de extremo a extremo, con trazas disponibles para depurar kernels.
- Integracion en pipelines de generacion de texto bilingue EN/ZH: el modelo soporta ambos idiomas y puede usarse para tareas de completado, chat simple o generacion de resumenes en esos dos idiomas.
- Comparativa de backends: los mismos pesos base existen en formato nativo (XHToken/Spark-X2.6-4B) y estas variantes permiten contrastar rendimiento y calidad frente a la ejecucion en GPU o CPU.
- Formacion y benchmarking de hardware: los datos de throughput (pp512 ~4.096 tok/s, tg128 ~47 tok/s en Blackhole p300c) son utiles para dimensionar despliegues en placas QuietBox 2 con varios chips.

## Benchmarks y rendimiento
El autor publica fidelidad numerica frente al modelo BF16 y velocidad en un chip Blackhole p300c (QuietBox 2, tensix-runner del 2026-12-21, median de 3 ejecuciones).

| Metrica | BFP8 | BFP4 |
|---|---|---|
| Mean KL a BF16 | 0,00091 | 0,06221 |
| Tamano empacado (GB) | 4,685 | 2,798 |

Rendimiento de bfp8 en 1 chip Blackhole p300c:

| Metrica | Valor |
|---|---|
| pp512 (tok/s) | 4.096,63 |
| tg128 d0 (tok/s) | 47,06 |
| tg128 d4096 (tok/s) | 45,09 |
| tg512 (tok/s) | 48,33 |
| Consumo de placa | 63,2 W |
| Energia | 1,307 J/tok |

No se publican benchmarks de tareas (MMLU, GSM8K, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware
- NPU Tenstorrent Tensix: Wormhole y Blackhole; el autor reporta mediciones en un unico chip Blackhole p300c (QuietBox 2).
- Tamano de pesos: 4,685 GB en BFP8 y 2,798 GB en BFP4 empacados; el repo completo ocupa 16,4 GB.
- No se proporcionan requisitos de VRAM para GPU convencional ni se indica compatibilidad con A100, H100 o RTX 4090 (los pesos estan formateados para tt-metal/ttnn, no para CUDA).
- Opciones de despliegue: `tensix-runner` (repositorio oficial del autor) sobre tt-metal/ttnn/tt-forge; no se indica soporte en vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: ~4.096 tok/s de prefill (pp512), ~47 tok/s de decodificacion single-user (tg128) en un chip Blackhole p300c con 63,2 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Backend / hardware | Fidelidad / rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix (BFP8/BFP4) | 4B | no disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole (tt-metal) | KL 0,00091 / 0,06221; ~47 tok/s tg en 1 chip Blackhole |
| XHToken/Spark-X2.6-4B (base) | 4B | no disponible | Apache 2.0 (segun licencia heredada) | GPU/CPU (formato nativo) | no disponible |
| Alternativas de 4B con soporte NPU no disponibles en la informacion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No hay datos sobre datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad del modelo base.
- El riesgo de alucinacion no esta cuantificado en la informacion disponible.
- La longitud de contexto soportada no se indica; el unico dato es que se evaluaron hasta 4.096 posiciones en los benchmarks de decodificacion (tg128 d4096).
- Solo se declaran idiomas ingles y chino; no hay soporte documentado de castellano.
- Los pesos estan empaquetados especificamente para tt-metal/ttnn; no son utiles directamente en GPUs NVIDIA/AMD ni en stacks estandar como vLLM o llama.cpp.
- BFP4 introduce una degradacion mayor (KL 0,06221) que puede ser inaceptable en tareas sensibles; la variante BFP8 reduce esa perdida a 0,00091.
- La licencia Apache 2.0 permite uso comercial con atribucion; el proyecto es comunitario y no esta afiliado a Tenstorrent Inc. (segun el propio autor), por lo que el soporte de hardware y software puede depender de terceros.
- El repositorio tiene pocas descargas (26) y ningun like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-tenstorrent-tensix/
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: archivo BENCHMARKS.md dentro del repositorio
