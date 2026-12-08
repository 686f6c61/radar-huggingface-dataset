# xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-5bpw

## Resumen

SmolLM2-360M-Instruct-GLQ-trellis-3inst-5bpw es una versión cuantizada del modelo instructivo SmolLM2-360M-Instruct de Hugging Face, publicada por el usuario xv0y5ncu. La cuantización se ha realizado con la herramienta GLQ, empleando un codebook de tipo trellis (TCQ, *trellis-coded quantization*) inspirado en QTIP y la variante sin tabla de búsqueda denominada 3INST, a una tasa uniforme de 5 bits por peso en todas las capas. El resultado es un checkpoint de 146.095.040 parámetros efectivos almacenados que ocupa 0,27 GiB de pesos cargados, frente a los aproximadamente 0,67 GiB de la referencia en bf16.

El modelo base SmolLM2-360M es un transformer decoder-only de 360 millones de parámetros entrenado sobre 4 billones de tokens (FineWeb-Edu, DCLM, The Stack y datasets filtrados propios), con un post-entrenamiento en dos fases: SFT sobre smol-smoltalk y DPO sobre UltraFeedback binarizado. Su interés radica en que cabe en cualquier dispositivo, incluidos móviles y CPUs modestas, y sirve como banco de pruebas para técnicas de compresión agresivas.

La relevancia de esta ficha concreta es distinta: no es un modelo nuevo, sino una medición controlada del compromiso entre huella de memoria, velocidad de decodificación y perplejidad al bajar de 6 a 3 bits por peso. El autor publica una escalera completa (6, 5, 4 y 3 bpw) medida en la misma sesión sobre una RTX PRO 6000 Blackwell con vLLM 0.27.1, lo que permite comparar deltas de forma internamente consistente. A 5 bpw la perplejidad en wikitext-2 sube un 0,78 % respecto a bf16, un coste muy bajo para una reducción del 60 % en el peso de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), pesos cuantizados con GLQ trellis/TCQ variante 3INST |
| Parametros totales | 146.095.040 (según safetensors del checkpoint cuantizado); modelo base de 360M |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2 soporta 8.192 tokens según su documentación original) |
| Tipos de cuantizacion | GLQ trellis (TCQ) a 5 bits por peso, uniforme en todas las capas; existen variantes publicadas a 6, 4 y 3 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `trellis`, requiere `glq` >= 0.8.8 en tiempo de ejecución) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del SmolLM2-360M-Instruct: un transformer decoder-only con atención causal estándar, tokenizer propio de Hugging Face y plantilla de chat instructiva. El entrenamiento original del modelo base cubrió 4 billones de tokens con una mezcla de FineWeb-Edu, DCLM, The Stack y datasets filtrados adicionales; el post-entrenamiento consistió en SFT sobre smol-smoltalk (datasets públicos más datos propios curados) seguido de DPO con UltraFeedback binarizado. El modelo base incorpora además datos de Argilla como Synth-APIGen-v0.1, orientados a reescritura, resumen y function calling (la model card original atribuye el function calling específicamente al tamaño de 1.7B).

La innovación de esta publicación está exclusivamente en la compresión. GLQ sustituye la cuantización escalar por un codebook trellis de estilo QTIP: en lugar de redondear cada peso de forma independiente, codifica secuencias de pesos a través de un autómata de estados finitos, lo que reparte el error entre pesos vecinos y mejora la relación señal-ruido de cuantización (SQNR) a igual tasa de bits. La variante 3INST elimina la tabla de búsqueda del decodificador, lo que reduce el coste de decodificación en GPU. El proceso de producción fue `glq-quantize` con `--codebook trellis --bpw 5 --nsamples 128 --seqlen 2048` y `GLQ_TRELLIS_VARIANT=3inst`. A 5 bpw el SQNR medio de los pesos es de 27,67 dB, frente a 33,20 dB a 6 bpw y 22,04 dB a 4 bpw.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat instructiva.
- Instrucciones generales, reescritura de texto y resumen, capacidades adquiridas en el SFT del modelo base.
- Razonamiento básico y conocimiento factual propio de un modelo de 360M parámetros.
- Generación de código y matemáticas elementales, con calidad limitada por el tamaño del modelo base.
- Soporte de function calling: la model card original lo atribuye explícitamente al tamaño de 1.7B, por lo que en el 360M debe considerarse no fiable.
- Capacidades multilingües: no documentadas en la información disponible para este checkpoint.
- No dispone de visión, audio, modo de razonamiento extendido ni decodificación especulativa propia.
- El autor confirma salida coherente con plantilla de chat en la prueba de humo de las cuatro tasas de bits.

## Casos de uso

- Inferencia en dispositivo embebido o móvil: con 0,27 GiB de pesos cargados a 5 bpw, el modelo cabe holgadamente en la memoria unificada de un teléfono de gama media o en una SBC con 2 GB de RAM, permitiendo asistentes locales sin conexión.
- Servicio de alto throughput en GPU compartida: el autor mide 4.383 tokens/s agregados con lote de 32 en una RTX PRO 6000 Blackwell, lo que lo hace apto para atender muchas peticiones cortas simultáneas en una sola tarjeta.
- Clasificación y etiquetado de texto a gran escala: tareas de extracción de entidades, categorización de tickets o filtrado de contenido donde la latencia importa más que la profundidad de razonamiento.
- Generación de borradores y reescritura en herramientas de edición: el modelo base fue ajustado con datos de resumen y reescritura, y la ventana de contexto del SmolLM2 (8.192 tokens) permite procesar documentos cortos completos.
- Prototipado de pipelines de cuantización: sirve como referencia reproducible para validar implementaciones de GLQ/TCQ, ya que el autor publica la escalera completa de 3 a 6 bpw con métricas comparables.
- Evaluación de técnicas de compresión en investigación: el delta de perplejidad medido a través de vLLM (de +0,78 % a 5 bpw hasta +11,3 % a 3 bpw) ofrece un punto de calibración para estudiar el límite práctico de la cuantización sub-4 bits en modelos pequeños.
- Chatbot de soporte de baja criticidad con contexto corto: adecuado para respuestas de FAQ y guiones cerrados, siempre con validación posterior, dado el riesgo de alucinación de un modelo de 360M.

## Benchmarks y rendimiento

Los datos publicados son de perplejidad y rendimiento de inferencia, no de tareas. El autor indica explícitamente que no se ejecutaron evaluaciones de tareas a este tamaño de modelo.

| Rung | Pesos cargados | PPL wikitext-2 | Delta PPL vs bf16 | SQNR medio | tok/s B=1 | tok/s agregado B=32 |
|---|---|---|---|---|---|---|
| bf16 (referencia) | — | 12,735 | — | — | — | — |
| 6 bpw | 0,31 GiB | 12,755 | +0,16 % | 33,20 dB | 264 | 4.466 |
| 5 bpw (este) | 0,27 GiB | 12,834 | +0,78 % | 27,67 dB | 264 | 4.383 |
| 4 bpw | 0,24 GiB | 13,085 | +2,7 % | 22,04 dB | 303 | 6.478 |
| 3 bpw | 0,20 GiB | 14,173 | +11,3 % | 16,19 dB | 294 | 6.650 |

Condiciones de medida: RTX PRO 6000 Blackwell, vLLM 0.27.1, glq 0.8.8, CUDA graphs completos, decodificación de 256 tokens, plantilla de chat. Perplejidad teacher-forced sobre wikitext-2 con longitud de secuencia 2.048 y 128 ventanas no solapadas, medida a través de vLLM con la referencia bf16 ejecutada en la misma sesión. El TTFT fue de 16 ms a lote 1 en todas las tasas. Las tasas bajas decodifican más rápido por menor tráfico de memoria, aunque 5 y 6 bpw pagan una segunda etapa RVQ apilada.

## Requisitos de hardware

- VRAM para inferencia: 0,27 GiB de pesos a 5 bpw; con caché KV y overhead de runtime, menos de 1 GiB en configuraciones de contexto corto.
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con memoria compartida.
- GPU de datacenter validadas por el autor: RTX PRO 6000 Blackwell. No se han publicado medidas en A100 ni H100.
- Despliegue recomendado: vLLM con `--quantization glq` y `glq >= 0.8.8`, único runtime validado. La ruta de transformers no está probada para este checkpoint.
- No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no son opciones directas sin reconvertir.
- Throughput medido: 264 tok/s a lote 1, 4.383 tok/s agregados a lote 32, TTFT de 16 ms a lote 1.
- CPU: viable por tamaño, pero sin soporte de runtime validado para el formato GLQ.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL wikitext-2 | Licencia | Runtime |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-GLQ 5 bpw | 146M efectivos (base 360M) | no disponible | 12,834 (vLLM) | apache-2.0 | vLLM + glq |
| SmolLM2-360M-Instruct-GLQ 3 bpw | ~110M efectivos (base 360M) | no disponible | 14,173 (vLLM) | apache-2.0 | vLLM + glq |
| SmolLM2-360M-Instruct bf16 | 360M | 8.192 (modelo base) | 12,735 (vLLM) | apache-2.0 | transformers, vLLM, llama.cpp |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 | no disponible | apache-2.0 | amplio soporte |

La comparación directa con Qwen2.5-0.5B-Instruct en perplejidad no es posible con la información disponible, ya que el autor no publica evaluaciones de tareas ni medidas cruzadas entre familias. La ventaja de esta variante frente al bf16 es puramente de huella y velocidad, no de calidad: a 5 bpw se pierde un 0,78 % de perplejidad y se gana un 60 % de reducción de pesos.

## Limitaciones y advertencias

- Modelo de 360M parámetros: la calidad de razonamiento, matemáticas y código es intrínsecamente baja comparada con modelos de 7B o superiores; no debe usarse para tareas de alta criticidad sin verificación.
- Riesgo elevado de alucinación en conocimiento factual, especialmente con prompts abiertos y contextos largos.
- La cuantización a 5 bpw introduce una degradación medible (+0,78 % de perplejidad); a 3 bpw la degradación alcanza el 11,3 %, lo que desaconseja esa tasa para producción.
- El autor no ejecutó evaluaciones de tareas, por lo que no hay garantía de que las capacidades instructivas del modelo base se preserven tras la cuantización más allá de la prueba de humo.
- La ruta de transformers no está probada; el checkpoint depende de `glq >= 0.8.8` y vLLM, lo que limita la portabilidad y añade deuda de dependencias.
- No hay pesos GGUF ni soporte de llama.cpp/Ollama, lo que bloquea el despliegue en CPU y en entornos sin GPU.
- Idiomas soportados no documentados en este checkpoint; el modelo base está mayoritariamente en inglés.
- El function calling no es fiable en el tamaño 360M según la propia model card del modelo base.
- Licencia apache-2.0 permite uso comercial, pero el usuario asume la responsabilidad de validar la calidad tras la cuantización.
- Repositorio con 46 descargas y 0 likes: sin validación independiente de la comunidad.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-5bpw
- Variante 6 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-6bpw
- Variante 4 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw
- Variante 3 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio de GLQ: https://github.com/cnygaard/glq
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Repositorio SmolLM: https://github.com/huggingface/smollm
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO UltraFeedback binarizado: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Recetas de alineamiento SmolLM2: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
