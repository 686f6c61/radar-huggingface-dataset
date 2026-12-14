# Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-3bit es una version cuantizada a 3 bits, en formato MLX, del modelo Qwen3-4B-Thinking-2507 desarrollado por Alibaba Qwen. La cuantizacion la firma Xylolabs mediante su herramienta tensix-bfp-gptq, y esta pensada especificamente para ejecucion en hardware Apple Silicon a traves del framework MLX. El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin contar embeddings) con 36 capas y atencion GQA (32 cabezas de consulta y 8 de clave-valor).

El modelo base es una revision de la familia Qwen3 orientada exclusivamente a razonamiento ("thinking"), publicada en julio de 2025, que mejora de forma notable las capacidades de razonamiento logico, matematicas, ciencia y codigo respecto a la version original Qwen3-4B-Thinking, ademas de reforzar el seguimiento de instrucciones, el uso de herramientas y la comprension de contexto largo de hasta 262.144 tokens nativos. Esta variante de 3 bits reduce el peso del repositorio a unos 2,06 GB, lo que permite desplegar el modelo en equipos con memoria unificada limitada, a costa de una perdida de fidelidad medible frente a la referencia BF16.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar localmente un modelo de razonamiento de 4B con ventana de contexto de 256K en portatiles y equipos de sobremesa con Apple Silicon, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 3 bits (esta release); existen variantes MLX de 4 y 8 bits del mismo autor |
| Idiomas soportados | no disponible (el modelo base Qwen3 es multilingue, pero la model card no detalla la lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3: transformer decoder-only con 36 capas, normalizacion RMSNorm, activacion SwiGLU y atencion con grouped-query attention (32 cabezas Q y 8 KV), lo que reduce el coste de memoria de la cache KV. El modelo fue sometido a preentrenamiento y postentrenamiento (fases de instruccion y alineacion con preferencias humanas), y esta revision 2507 se centra en escalar la capacidad de razonamiento, incrementando la longitud de las cadenas de pensamiento. La model card no detalla el volumen exacto de tokens de entrenamiento ni la composicion del dataset.

La innovacion principal de esta release concreta es la cuantizacion a 3 bits realizada por Xylolabs con su pipeline tensix-bfp-gptq, que produce pesos MLX de 2,06 GB. El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar el coste de la compresion. El modelo base solo admite modo thinking: la plantilla de chat incluye por defecto la etiqueta think de apertura, de modo que la salida puede contener unicamente la etiqueta de cierre.

## Capacidades

- Generacion de texto y razonamiento profundo en modo thinking, con cadenas de pensamiento mas largas que la version original.
- Razonamiento matematico y cientifico de nivel competitivo para su tamano (AIME25, HMMT25, GPQA).
- Generacion y comprension de codigo, con evaluaciones en LiveCodeBench, CFEval y OJBench.
- Uso de herramientas y function calling, con resultados en BFCL-v3 y en los entornos TAU1 y TAU2.
- Comportamiento agentico multi-paso en escenarios de retail, aerolineas y telecomunicaciones.
- Capacidades multilingues (MultiIF, MMLU-ProX, INCLUDE, PolyMATH en el modelo base).
- Comprension de contexto largo de hasta 262.144 tokens.
- Seguimiento de instrucciones reforzado (IFEval 87,4) y calidad de escritura creativa mejorada.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas de competicion y explicar el desarrollo paso a paso, aprovechando su modo thinking obligatorio y su rendimiento en AIME25 y HMMT25, todo ello en un portatil Apple Silicon.
- Asistente de codigo en el editor: con 4B parametros y cuantizacion de 3 bits cabe en memoria unificada de 8-16 GB, lo que permite integrarlo en plugins de VS Code o similares mediante MLX sin depender de la nube.
- Agente de atencion al cliente con contexto largo: su ventana de 262K tokens permite mantener historiales de conversacion extensos o adjuntar documentacion de producto completa en una sola sesion.
- Automatizacion de tareas con tool calling: los resultados en BFCL-v3 y TAU permiten construir agentes que consulten APIs, reservas o sistemas de ticketing en flujos multi-paso.
- Analisis de documentos tecnicos largos: informes, papers o bases de codigo que superan los 100K tokens pueden procesarse en una unica pasada gracias al contexto nativo extendido.
- Prototipado e investigacion en razonamiento: util para estudiar el efecto de la cuantizacion agresiva (3 bits) sobre la calidad del razonamiento, comparando con las variantes de 4 y 8 bits del mismo autor.
- Educacion y tutoria automatizada: explicaciones detalladas de conceptos cientificos y matematicos con cadenas de razonamiento visibles, ejecutables en equipos de estudiante sin GPU dedicada.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion publicadas por Xylolabs frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta release) | 2,06 GB | 0,101756 | 87,28% | 0,104437 | 87,78% | 0,087469 | 86,24% | 7/7 |
| MLX 4-bit | 2,32 GB | 0,055407 | 88,86% | 0,061059 | 89,20% | 0,067007 | 87,63% | no disponible |
| MLX 8-bit | 4,27 GB | 0,001442 | 98,27% | 0,002618 | 98,65% | 0,001809 | 97,86% | no disponible |

Resultados del modelo base Qwen3-4B-Thinking-2507 frente a Qwen3-4B-Thinking y Qwen3-30B-A3B Thinking:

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

Los benchmarks del modelo base se midieron con longitud de salida de 81.920 tokens para tareas de razonamiento y codigo, y de 32.768 tokens para el resto. Las metricas de la variante cuantizada miden divergencia respecto a BF16, no rendimiento absoluto en benchmarks.

## Requisitos de hardware

- Memoria: el repositorio pesa 2,1 GB y los pesos cuantizados ocupan 2,06 GB; la memoria total necesaria depende de la cache KV, que con contexto largo crece de forma significativa.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada. Con 8 GB de RAM puede ejecutarse con contexto corto; para aprovechar ventanas de decenas de miles de tokens conviene disponer de 16 GB o mas.
- No esta pensado para GPU NVIDIA ni CUDA: el formato MLX solo se ejecuta en el ecosistema Apple.
- Despliegue: `mlx_lm.generate` de la libreria MLX-LM es la via documentada; tambien puede integrarse en aplicaciones Python mediante la API de mlx-lm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs Qwen3-4B-Thinking-2507-MLX-3bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors | 2,06 GB, top-1 87,28% frente a BF16 |
| Xylolabs Qwen3-4B-Thinking-2507-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors | 2,32 GB, top-1 88,86% |
| Xylolabs Qwen3-4B-Thinking-2507-MLX-8bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors | 4,27 GB, top-1 98,27% |
| Qwen3-4B-Thinking-2507 (BF16) | 4,0B | 262.144 | Apache 2.0 | safetensors | Referencia sin cuantizar |

Frente a las variantes de 4 y 8 bits del mismo autor, la version de 3 bits ocupa un 11% menos que la de 4 bits y un 52% menos que la de 8 bits, pero pierde entre 1,6 y 1,9 puntos de acuerdo top-1. La eleccion depende del presupuesto de memoria disponible.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una divergencia medible (KL de 0,10 en WikiText-2) y reduce el acuerdo top-1 al 87%, lo que puede degradar tareas de razonamiento de alta precision.
- El modelo solo funciona en modo thinking: no admite respuestas directas sin cadena de razonamiento, lo que incrementa la latencia y el consumo de tokens.
- La longitud de pensamiento ampliada puede producir respuestas muy largas en tareas simples.
- Solo se ejecuta en el ecosistema MLX (Apple Silicon); no es portable a CUDA ni a llama.cpp sin reconversion.
- La model card no detalla sesgos conocidos ni la lista de idiomas soportados; el modelo base Qwen3 presenta sesgos habituales de los corpus web y riesgo de alucinacion en dominios especializados.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial a gran escala.
- El rendimiento en produccion con contexto muy largo puede verse limitado por la memoria disponible en el dispositivo, no por el modelo en si.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
