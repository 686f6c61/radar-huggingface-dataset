# Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-6bit es una cuantizacion en 6 bits del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por Xylolabs para su uso con la libreria MLX de Apple. El modelo base es un transformer causal de 4.022 millones de parametros (3.6B no pertenecientes a embeddings) disenado especificamente para razonamiento en modo thinking, con una ventana de contexto nativa de 262.144 tokens. Esta version cuantizada reduce el peso de los pesos de 8,05 GB en BF16 a 3,27 GB, lo que permite ejecutarlo en Macs con Apple Silicon.

La relevancia de esta ficha radica en que combina dos tendencias actuales: por un lado, la familia Qwen3-2507, que mejora sustancialmente el razonamiento del Qwen3-4B original (AIME25 pasa de 65,6 a 81,3; GPQA de 55,9 a 65,8); por otro, la cuantizacion MLX de 6 bits, que mantiene una divergencia KL de 0,003970 frente al BF16 de referencia con un 96,81% de acuerdo top-1 en WikiText-2. Es, por tanto, una opcion practica para desarrolladores que quieran razonamiento de calidad en hardware de consumo Apple sin renunciar apenas a fidelidad numerica.

El modelo solo soporta modo thinking (no modo instruct), lo que condiciona su uso: es adecuado para tareas complejas de matematicas, ciencia, codigo y agentes, pero no para respuestas rapidas de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA (32 cabezas Q, 8 cabezas KV), 36 capas |
| Parametros totales | 4.022.468.096 (4.0B); 3.6B no-embedding |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 6 bits (esta release); el autor publica tambien 4-bit y 8-bit |
| Idiomas soportados | no disponible en la model card de la cuantizacion; el modelo base Qwen3 es multilingue (se reportan benchmarks MultiIF, MMLU-ProX, INCLUDE, PolyMATH) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3,27 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal decoder-only con 36 capas y atencion con query grouping (GQA) de 32 cabezas para Q y 8 para KV, lo que reduce el coste de memoria del KV cache en contextos largos. El modelo fue entrenado en dos fases (pretraining y post-training) por el equipo Qwen de Alibaba, e incorpora mejoras de razonamiento respecto al Qwen3-4B original: mayor profundidad y calidad de las cadenas de pensamiento, mejor seguimiento de instrucciones, uso de herramientas y comprension de contexto largo de 256K. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni confirma el uso de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La innovacion principal de esta release concreta es la cuantizacion MLX en 6 bits realizada por Xylolabs. Segun la model card, los pesos se midieron contra una referencia BF16 en GPU completa con un control de auto-KL de 0,000000, y se reportan metricas de divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out. El resultado es una perdida de fidelidad muy baja (KL de 0,003970 en WikiText-2, 96,81% top-1) a cambio de reducir el tamano a 3,27 GB, lo que hace viable la inferencia en equipos Apple Silicon con memoria unificada.

## Capacidades

- Generacion de texto y razonamiento profundo en modo thinking: el modelo solo funciona en este modo y la plantilla de chat anade automaticamente la etiqueta think de apertura, por lo que la salida puede contener solo la etiqueta de cierre.
- Razonamiento matematico y cientifico de alto nivel: los benchmarks del modelo base muestran AIME25 81,3, HMMT25 55,5, GPQA 65,8.
- Generacion y razonamiento sobre codigo: LiveCodeBench v6 55,2, CFEval 1852, OJBench 17,9.
- Soporte de tool calling y function calling: BFCL-v3 71,2 en el modelo base.
- Capacidades de agente multi-paso: TAU1-Retail 66,1, TAU1-Airline 48,0, TAU2-Retail 53,5, TAU2-Airline 58,0, TAU2-Telecom 27,2.
- Capacidades multilingues: MultiIF 77,3, MMLU-ProX 64,2, INCLUDE 64,4, PolyMATH 46,2 en el modelo base.
- Comprension de contexto largo: ventana nativa de 262.144 tokens.
- Seguimiento de instrucciones y escritura creativa: IFEval 87,4, Arena-Hard v2 34,9, Creative Writing v3 75,6, WritingBench 83,3.
- No soporta vision ni audio segun la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de competicion (AIME25 81,3 en el base) y explicar el desarrollo paso a paso. Adecuado para tutoria, generacion de problemas y verificacion de soluciones, siempre que se acepte la latencia del modo thinking.
- Generacion de codigo en produccion: con LiveCodeBench v6 55,2 y soporte de tool calling, puede integrarse en pipelines de CI/CD para generar tests, parchear funciones o revisar diffs, ejecutandose localmente en un Mac.
- Agentes conversacionales con herramientas: los resultados en BFCL-v3 y TAU permiten construir asistentes que consulten APIs, reserven o gestionen pedidos en dominios como retail o aerolineas, con la ventaja de que el modelo corre en local sin enviar datos a la nube.
- Analisis de documentos largos: con 262.144 tokens de contexto, puede resumir contratos, informes tecnicos o bases de codigo completas en una sola pasada, algo inviable en modelos de contexto corto.
- Prototipado en Apple Silicon: al estar cuantizado en MLX 6-bit (3,27 GB), permite experimentar con razonamiento de calidad en un MacBook con 16 GB o mas de memoria unificada, sin GPU dedicada.
- Educacion y divulgacion cientifica: el modelo puede generar explicaciones razonadas de conceptos de fisica, quimica o biologia (GPQA 65,8 en el base), utiles para materiales didacticos.
- Investigacion en interpretabilidad: al ser una cuantizacion de un modelo abierto con licencia Apache 2.0 y pesos safetensors, es adecuado para estudiar como afecta la cuantizacion a las cadenas de razonamiento comparando con las versiones 4-bit y 8-bit del mismo autor.

## Benchmarks y rendimiento

La model card de la cuantizacion reporta metricas de fidelidad frente al BF16 de referencia, no benchmarks de tareas:

| Metrica | 6-bit (esta release) | 8-bit | 4-bit |
|---|---:|---:|---:|
| Tamano | 3,27 GB | 4,27 GB | 2,32 GB |
| WikiText-2 KL | 0,003970 | 0,001442 | 0,055407 |
| WikiText-2 top-1 | 96,81% | 98,28% | 88,86% |
| Chat KL | 0,004281 | 0,002618 | 0,061059 |
| Chat top-1 | 97,10% | 98,65% | 89,20% |
| Held-out KL | 0,004056 | 0,001809 | 0,067007 |
| Held-out top-1 | 96,84% | 97,86% | 87,63% |
| Answer check | 7/7 | no disponible | no disponible |

Benchmarks del modelo base Qwen3-4B-Thinking-2507 (extraidos de la model card de Qwen):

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

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,27 GB de pesos en 6-bit; con overhead de KV cache para 262K tokens la huella crece de forma notable, por lo que se recomienda al menos 16 GB de memoria unificada para contextos moderados y 32 GB o mas para contextos muy largos.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con memoria unificada suficiente; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon; no es compatible de forma nativa con CUDA sin reconvertir los pesos.
- Opciones de despliegue: runtime MLX (mlx-lm) es el soportado por esta release; para otros entornos habria que usar los pesos originales de Qwen en safetensors o GGUF con llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modo thinking incrementa la longitud de salida y, por tanto, la latencia frente a un modelo instruct.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs Qwen3-4B-Thinking-2507-MLX-6bit | 4,0B | 262.144 | Apache 2.0 | safetensors MLX 6-bit | Esta release; 3,27 GB; KL 0,003970 |
| Xylolabs Qwen3-4B-Thinking-2507-MLX-8bit | 4,0B | 262.144 | Apache 2.0 | safetensors MLX 8-bit | 4,27 GB; KL 0,001442; mayor fidelidad |
| Xylolabs Qwen3-4B-Thinking-2507-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | safetensors MLX 4-bit | 2,32 GB; KL 0,055407; mayor degradacion |
| Qwen/Qwen3-4B-Thinking-2507 (BF16) | 4,0B | 262.144 | Apache 2.0 | safetensors | Referencia sin cuantizar; ~8 GB |

No se dispone de datos de benchmarks de tareas especificos para la version cuantizada; los valores de la tabla de rendimiento corresponden al modelo base.

## Limitaciones y advertencias

- Solo modo thinking: no existe modo instruct, por lo que todas las respuestas incluyen razonamiento extenso y la latencia es mayor. No es adecuado para aplicaciones que requieran respuestas inmediatas.
- La plantilla de chat anade automaticamente la etiqueta think de apertura; la salida puede contener solo la etiqueta de cierre, lo que puede confundir a parsers mal implementados.
- Riesgo de alucinacion: como todo modelo generativo, puede producir razonamientos plausibles pero incorrectos, especialmente en tareas de conocimiento factual fuera de su distribucion.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el modelo base Qwen3 puede heredar sesgos de sus datos de entrenamiento.
- Idiomas: la model card de la cuantizacion no lista idiomas; el modelo base es multilingue pero con rendimiento desigual (MMLU-ProX 64,2 frente a 74,0 en MMLU-Pro en ingles).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen y las condiciones de la toolchain MLX.
- Compatibilidad: el formato MLX limita el despliegue a entornos Apple; para servidores NVIDIA hay que usar los pesos originales o convertir a GGUF.
- La cuantizacion en 6 bits introduce una degradacion medible (KL 0,003970, top-1 96,81%) frente al BF16; para tareas de altisima precision puede ser preferible la version 8-bit.

## Enlaces

- Hugging Face (esta release): https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Version 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Repositorio de la toolchain de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
