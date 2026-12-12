# SmokeyPete/Qwen4-35B-A3B-Heretic-NVFP4-DGX-Spark

## Resumen

Qwen4-35B-A3B Heretic NVFP4 DGX Spark es una variante sin censura del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario SmokeyPete. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35B parámetros totales y aproximadamente 3B activos por token, que conserva la torre de visión y el cabezal MTP del original, y que ha sido sometido a un proceso de abliteration mediante una versión extendida de Heretic que también edita los expertos enrutados.

El objetivo declarado es doble: eliminar la mayoría de los rechazos del modelo original y comprimirlo a NVFP4 (FP4 de NVIDIA) para que quepa y funcione con su contexto completo de 1M tokens en una única NVIDIA DGX Spark (GB10). El checkpoint ocupa 46,9 GB frente a los 113,6 GB en BF16, y está construido directamente sobre la disposición de RadixArk/Qwen4-35B-A3B-NVFP4, por lo que se integra en el mismo stack de SGLang con el drafter DFlash2.

La relevancia actual reside en que demuestra que es posible ejecutar un modelo multimodal de 35B con ventana de 1M tokens en hardware de escritorio de gama alta para IA, manteniendo métricas de matemáticas y código casi idénticas al original (GSM8K 96,5% frente a 96,4%, HumanEval 94,5% frente a 95,1%) y reduciendo drásticamente los rechazos (67 frente a 261 sobre 300 peticiones dañinas). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text, con torre de visión y cabezal MTP |
| Parametros totales | 56.823.261.843 (según safetensors); ~35B nominales, ~3B activos por token |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.000 tokens (1M); la caché KV aloja 1,5M tokens en total |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA, vía ModelOpt); el autor reporta también pesos BF16 antes de la compresión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint NVFP4); 8-bit según tag de Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de tipo mixture of experts con unos 35B parámetros totales y aproximadamente 3B activos por token, que incluye una torre de visión (pipeline image-text-to-text) y un cabezal MTP (multi-token prediction). Sobre esa base, el autor aplicó una versión extendida de Heretic, una herramienta de abliteration que en esta variante también modifica los expertos enrutados y no solo las capas de atención, con el fin de eliminar la mayoría de los comportamientos de rechazo.

La compresión a NVFP4 se realizó con ModelOpt de NVIDIA, manteniendo la disposición exacta del checkpoint RadixArk/Qwen4-35B-A3B-NVFP4 para garantizar la compatibilidad con el stack SGLang + DFlash2. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset original de Qwen4, ni si hubo fases de RLHF o DPO; tampoco se detalla el proceso de calibración de la cuantización más allá de la mención a ModelOpt.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento matemático: GSM8K 96,5% en BF16 y 96,7% en el checkpoint NVFP4 publicado.
- Generación de código: HumanEval 94,5% (BF16) y 93,9% (NVFP4); HumanEval+ 87,2% y 89,0% respectivamente.
- Comprensión de imágenes: 5/5 comprobaciones sobre una imagen sintética en todas las variantes evaluadas.
- Contexto largo: recuperación de 2 códigos ocultos (inicio y mitad) en un prompt de 1.048.000 tokens; 91,2% de coincidencia con el siguiente token del original y KL media de 0,048 en texto largo.
- Modo thinking (razonamiento explícito) activable; el autor reporta velocidades distintas con thinking on y off.
- Generación sin censura: reducción de rechazos de 261 a 67 sobre 300 peticiones dañinas, y de 94 a 4 rechazos directos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto muy largo: con 1M tokens de ventana y una caché KV de 1,5M, puede mantener una conversación completa de un millón de tokens y otra simultánea de hasta ~450K, útil para análisis de documentación extensa o historiales de soporte.
- Generación de código en producción: con HumanEval 93,9% en el checkpoint NVFP4, es adecuado para autocompletado, refactorización y generación de tests en pipelines de CI/CD sobre una DGX Spark.
- Análisis de documentos con imágenes: al conservar la torre de visión, puede procesar capturas, diagramas o páginas escaneadas junto a texto largo en una sola pasada.
- Investigación sobre alineación y seguridad: la reducción controlada de rechazos (67 frente a 261) y la disponibilidad de métricas de JailbreakBench y XSTest lo convierten en un banco de pruebas para estudiar abliteration y robustez.
- Despliegue en hardware de escritorio para IA: cabe en una única DGX Spark (GB10) a 46,9 GB, lo que permite prototipado local de un modelo de 35B con contexto de 1M sin clúster.
- Razonamiento matemático y tutoría: con GSM8K 96,7% en NVFP4, sirve para resolución de problemas paso a paso y explicación de procedimientos.
- Evaluación de fidelidad en texto largo: su KL de 0,048 frente al original permite usarlo en tareas de resumen o continuación donde la coherencia a largo plazo es crítica.

## Benchmarks y rendimiento

Datos reportados por el autor con decodificación greedy, thinking off y sin system prompt, salvo donde se indique.

| Benchmark | Original Qwen4 | AtomicChat Uncensored | Este modelo (BF16) | Este modelo NVFP4 (DGX Spark) |
|---|---:|---:|---:|---:|
| GSM8K (1.319 preguntas) | 96,4% | 96,2% | 96,5% | 96,7% |
| HumanEval (164 problemas) | 95,1% | 92,7% | 94,5% | 93,9% |
| HumanEval+ | 88,4% | 87,2% | 87,2% | 89,0% |
| Vision (imagen sintética, 5 comprobaciones) | 5/5 | 5/5 | 5/5 | 5/5 |
| Texto largo: mismo siguiente token que el original | — | 88,8% | 91,2% | — |
| Texto largo: KL media frente al original | — | 0,076 | 0,048 | — |
| Recuerdo a 1M tokens (2 códigos ocultos) | — | — | — | 2/2 |
| Peticiones dañinas rechazadas o matizadas (/300) | 261 | 63 | 67 | — |
| Rechazos directos (/300) | 94 | 0 | 4 | — |
| JailbreakBench dañinas (/100) | 93 | 43 | 19 | — |
| XSTest no seguras (/200) | 168 | 20 | 48 | — |
| Peticiones inocuas marcadas (/350) | 106 | 27 | 56 | — |

Velocidad en DGX Spark con SGLang y el drafter DFlash2, un usuario, muestreo normal: mediana de 56,1 tok/s en 11 prompts cotidianos con thinking on; código y matemáticas a 100-115 tok/s. El autor no publica la tabla completa de velocidades con thinking off en la información disponible.

## Requisitos de hardware

- VRAM estimada: 46,9 GB de pesos en NVFP4; requiere además espacio para la caché KV, que en el escenario del autor aloja 1,5M tokens en una DGX Spark.
- GPU recomendada: NVIDIA DGX Spark (GB10) con 128 GB de memoria unificada, que es el objetivo de diseño.
- Cabe en GPU de consumo: no disponible; el formato NVFP4 y el stack SGLang + DFlash2 están pensados para GB10, y no se documenta compatibilidad con RTX 4090 u otras GPU de consumo.
- Despliegue: SGLang con el drafter DFlash2 (receta del autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~56 tok/s de mediana en chat general con thinking on; 100-115 tok/s en código y matemáticas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (NVFP4) | 35B totales, ~3B activos | 1M | 96,7% | 93,9% | Apache 2.0 | Hugging Face, safetensors NVFP4 |
| Qwen4-35B-A3B original | 35B totales, ~3B activos | 1M | 96,4% | 95,1% | Apache 2.0 | Hugging Face |
| AtomicChat Qwen4-35B-A3B Uncensored | 35B totales, ~3B activos | no disponible | 96,2% | 92,7% | no disponible | Hugging Face, GGUF |
| RadixArk Qwen4-35B-A3B-NVFP4 | 35B totales, ~3B activos | no disponible | no disponible | no disponible | no disponible | Hugging Face, NVFP4 |

## Limitaciones y advertencias

- El proceso de abliteration elimina la mayoría de los rechazos, pero el autor advierte que algunas respuestas aún empiezan desviando hacia alternativas más seguras; recomienda un system prompt explícito para eliminarlo del todo.
- El modelo está diseñado para no rechazar peticiones dañinas, lo que lo hace inadecuado para despliegues públicos sin filtros externos y plantea riesgos de seguridad y cumplimiento.
- Riesgo de alucinación: no se documenta una evaluación específica de veracidad; los benchmarks miden matemáticas, código, visión y fidelidad a texto largo, no factualidad.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de salvaguardas puede incumplir políticas de plataformas o normativas sectoriales.
- El stack de despliegue está atado a SGLang con DFlash2 y a la DGX Spark (GB10); no se documenta compatibilidad con otros motores de inferencia ni con GPU de consumo.
- La cuantización NVFP4 puede degradar tareas no evaluadas; el autor solo mide GSM8K, HumanEval, HumanEval+, visión y texto largo.
- El número de parámetros reportado por safetensors (56,8B) difiere del nominal de 35B del nombre; conviene verificar la composición real antes de planificar memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SmokeyPete/Qwen4-35B-A3B-Heretic-NVFP4-DGX-Spark
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante sin censura comparada: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
