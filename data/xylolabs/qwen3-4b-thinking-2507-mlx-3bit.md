# Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-3bit es una version cuantizada a 3 bits en formato MLX del modelo Qwen3-4B-Thinking-2507, desarrollado originalmente por el equipo Qwen de Alibaba. La cuantizacion la firma Xylolabs, que aplica su pipeline de compresion sobre los pesos originales en BF16 para producir un artefacto de 2,06 GB que puede ejecutarse en hardware Apple Silicon mediante la libreria MLX. El modelo base es un transformer causal de 4.022 millones de parametros (3.600 millones sin embeddings), 36 capas y atencion con GQA (32 cabezas de consulta, 8 de clave-valor), disenado exclusivamente para razonamiento en modo thinking.

La relevancia de esta ficha concreta esta en la compresion: pasar de los aproximadamente 8 GB del BF16 a 2,06 GB permite ejecutar un modelo de razonamiento de 4B en Macs con memoria unificada modesta (16 GB o incluso 8 GB), a costa de una degradacion medible en calidad. Segun los datos del autor, la cuantizacion a 3 bits mantiene un top-1 de acuerdo del 87,28 % en WikiText-2 y del 87,78 % en chat respecto a la referencia BF16, con una divergencia KL de 0,101756, claramente superior a la de las variantes de 4 y 8 bits del mismo autor.

El modelo hereda las capacidades del Qwen3-4B-Thinking-2507: contexto nativo de 262.144 tokens, modo thinking obligatorio, soporte de tool calling y mejoras sustanciales en matematicas, codigo y tareas de agente respecto a la generacion anterior. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA (32 cabezas Q, 8 cabezas KV), 36 capas |
| Parametros totales | 4.022.468.096 (4,0B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 3 bits (esta version), MLX; el autor publica tambien variantes de 4 y 8 bits |
| Idiomas soportados | no disponible en la model card (el modelo base Qwen3 es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal denso de 36 capas con atencion de consulta agrupada (GQA), 32 cabezas de consulta y 8 de clave-valor, y 3.600 millones de parametros no pertenecientes a embeddings sobre un total de 4.000 millones. El contexto nativo alcanza los 262.144 tokens. La version 2507 se entreno para incrementar la longitud y profundidad del razonamiento respecto a Qwen3-4B original, con mejoras en instrucciones, uso de herramientas y alineacion con preferencias humanas. La model card del modelo base no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset, ni confirma si se aplico RLHF o DPO en la fase de post-entrenamiento.

La contribucion de Xylolabs es exclusivamente de cuantizacion: convierte los pesos BF16 a 3 bits mediante su pipeline (referenciado en el repositorio tensix-bfp-gptq) y los empaqueta en formato MLX. El autor reporta metricas de fidelidad frente a la referencia BF16 en GPU completa, con control de auto-KL a 0,000000: KL de 0,101756 y top-1 del 87,28 % en WikiText-2, KL de 0,104437 y top-1 del 87,78 % en chat, y KL de 0,087469 y top-1 del 86,24 % en held-out, con 7 de 7 comprobaciones de respuesta superadas. No se documenta ninguna innovacion arquitectonica adicional sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento profundo en modo thinking obligatorio: el modelo solo opera en modo pensamiento, con etiquetas think incluidas por defecto en la plantilla de chat.
- Razonamiento matematico y cientifico de nivel competitivo (AIME25, HMMT25, GPQA, SuperGPQA).
- Generacion de codigo y resolucion de problemas de programacion (LiveCodeBench, CFEval, OJBench).
- Tool calling y function calling, con soporte para agentes multi-paso (BFCL-v3, benchmarks TAU1 y TAU2).
- Comprension de contexto largo de hasta 262.144 tokens.
- Capacidades multilingues heredadas del modelo base (MultiIF, MMLU-ProX, INCLUDE, PolyMATH), aunque la model card de la cuantizacion no lista idiomas concretos.
- Seguimiento de instrucciones y generacion creativa (IFEval, Arena-Hard v2, Creative Writing v3, WritingBench).
- No dispone de vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Razonamiento matematico en local sobre Mac: el modelo resuelve problemas de competicion (AIME25 81,3 en el base) y, cuantizado a 3 bits, cabe en un MacBook con 16 GB de memoria unificada, lo que permite prototipar tutores o verificadores matematicos sin GPU dedicada.
- Asistente de codigo en el portatil: con 2,06 GB de pesos se puede integrar en editores o CLI que corran sobre Apple Silicon, usando el modo thinking para tareas de depuracion o generacion de funciones completas.
- Agentes con tool calling en entornos con memoria limitada: los benchmarks TAU1 y TAU2 del modelo base (hasta 66,1 en TAU1-Retail) lo hacen apto para orquestar APIs y flujos multi-paso, aunque la cuantizacion a 3 bits degrada la fiabilidad en tareas de agente exigentes.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo se pueden analizar informes, expedientes o bases de codigo extensas en una sola pasada, siempre que la memoria disponible lo permita (el contexto completo excede con creces la VRAM de un portatil, por lo que en la practica se usara una fraccion).
- Experimentacion e investigacion en cuantizacion: sirve como caso de estudio de la perdida de calidad a 3 bits frente a 4 y 8 bits del mismo autor, con metricas KL y top-1 publicadas y reproducibles.
- Despliegue offline y privado: al ejecutarse con MLX en local, es adecuado para entornos sin conectividad o con requisitos de confidencialidad, donde no se puede enviar datos a una API externa.
- Generacion de texto asistida en castellano y otros idiomas: el modelo base muestra resultados multilingues razonables (MultiIF 77,3), aunque la calidad en espanol no esta medida especificamente en la informacion disponible.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion publicadas por Xylolabs (referencia BF16 en GPU completa):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 2,06 GB | 0,101756 | 87,28 % | 0,104437 | 87,78 % | 0,087469 | 86,24 % | 7/7 |
| MLX 4-bit | 2,32 GB | 0,055407 | 88,86 % | 0,061059 | 89,20 % | 0,067007 | 87,63 % | no disponible |
| MLX 8-bit | 4,27 GB | 0,001442 | 98,27 % | 0,002618 | 98,65 % | 0,001809 | 97,86 % | no disponible |

Benchmarks del modelo base Qwen3-4B-Thinking-2507 frente a Qwen3-4B Thinking y Qwen3-30B-A3B Thinking (datos de la model card de Qwen):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |
| TAU2-Telecom | 22,8 | 17,5 | 27,2 |
| MultiIF | 72,2 | 66,3 | 77,3 |
| MMLU-ProX | 73,1 | 61,0 | 64,2 |
| INCLUDE | 71,9 | 61,8 | 64,4 |
| PolyMATH | 46,1 | 40,0 | 46,2 |

Nota: para tareas de alta dificultad (PolyMATH y todas las de razonamiento y codigo) Qwen uso una longitud de salida de 81.920 tokens; para el resto, una longitud menor no especificada en el fragmento disponible. Las cifras corresponden al modelo base en BF16, no a la version cuantizada a 3 bits.

## Requisitos de hardware

- VRAM/memoria estimada: 2,06 GB de pesos en 3 bits; con overhead de MLX y cache KV, el uso real partira de unos 3-4 GB en contextos cortos y crecera con la longitud de contexto.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada. La libreria MLX esta optimizada para estos chips.
- Cabe en GPUs de consumo: si, en Macs con 8 GB o mas de memoria unificada para contextos moderados; 16 GB recomendable para contextos largos. No es un formato pensado para CUDA.
- Despliegue: runtime MLX (mlx-lm) exclusivamente; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que requieren otros formatos (GGUF, safetensors estandar). Para esos entornos habria que usar el modelo base o cuantizaciones GGUF de terceros.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependeran del chip Apple concreto y de la longitud de generacion; el modo thinking incrementa notablemente el numero de tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs Qwen3-4B-Thinking-2507 MLX 3-bit | 4,0B | 262.144 | MLX 3 bits, 2,06 GB | Apache 2.0 | Top-1 87,28 % vs BF16; maxima compresion |
| Xylolabs Qwen3-4B-Thinking-2507 MLX 4-bit | 4,0B | 262.144 | MLX 4 bits, 2,32 GB | Apache 2.0 | Top-1 88,86 %; mejor equilibrio calidad/tamano |
| Xylolabs Qwen3-4B-Thinking-2507 MLX 8-bit | 4,0B | 262.144 | MLX 8 bits, 4,27 GB | Apache 2.0 | Top-1 98,27 %; casi sin perdida |
| Qwen3-4B-Thinking-2507 (base) | 4,0B | 262.144 | BF16, ~8 GB | Apache 2.0 | Referencia de calidad |
| Qwen3-4B Thinking (generacion anterior) | 4,0B | no disponible en la informacion | BF16 | Apache 2.0 | Peor en razonamiento, agente y escritura |

## Limitaciones y advertencias

- Perdida de calidad medible: la cuantizacion a 3 bits eleva la KL a 0,101756 (frente a 0,055407 en 4 bits y 0,001442 en 8 bits) y reduce el top-1 al 87,28 %, lo que puede traducirse en errores en tareas de razonamiento o codigo sensibles.
- Modo thinking obligatorio: el modelo no admite modo no-thinking; siempre genera cadenas de razonamiento largas, lo que aumenta la latencia y el consumo de tokens.
- Riesgo de alucinacion: como cualquier LLM de 4B, puede inventar hechos, APIs o resultados, especialmente en dominios especializados; la cuantizacion agresiva puede agravar este comportamiento.
- Contexto largo en la practica: aunque el modelo soporta 262.144 tokens, en un Mac de 8-16 GB el contexto util sera mucho menor por el coste de la cache KV; no se debe asumir el contexto completo en hardware de consumo.
- Idiomas: la model card de la cuantizacion no lista idiomas soportados; el rendimiento en castellano no esta medido y el modelo base muestra peores resultados en MMLU-ProX e INCLUDE que la generacion anterior de 30B.
- Formato propietario de runtime: los pesos MLX no son portables a ecosistemas CUDA sin reconversion; limita el despliegue en servidores tradicionales.
- Uso comercial: la licencia Apache 2.0 lo permite sin restricciones, pero conviene verificar la licencia del modelo base y las condiciones del pipeline de cuantizacion de Xylolabs.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se publico en diciembre de 2026; no hay validacion independiente de las metricas del autor.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Cuantizacion MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
