# SimeronAI/Marlin-4B

## Resumen

Marlin-4B es un modelo de lenguaje de 4B parámetros desarrollado por Simeron Technologies (Konstantinos Sarantinos y Gregory Sarantinos) mediante fine-tuning sobre Qwen/Qwen3.5-4B. Su innovación principal es el "silent-reasoning": el modelo razona dentro de un presupuesto interno acotado (hasta 512 slots) y devuelve respuestas cortas y directas, sin añadir parámetros extra ni emitir cadenas de razonamiento visibles extensas.

Con un promedio de 66,0% en una batería de seis exámenes en BF16 y un footprint de 2,6 GB en cuantización Q4_K_M, el modelo se posiciona como líder de la frontera Pareto por debajo de 4 GB, superando a modelos más grandes como Phi-4 14B, Qwen3-8B o Ministral 3 (3B, 8B y 14B) y acercándose a Devstral Small 2 24B (65,1%). Su relevancia actual radica en combinar razonamiento eficiente, respuestas breves (149,5 tokens visibles de media frente a 770,5 de Qwen3.5-9B) y una velocidad de decodificación notable en hardware de consumo, como Apple M4 Max.

La ventana de contexto alcanza 256K tokens con un vocabulario de 248K, y se distribuye en formatos transformers/safetensors y GGUF, lo que facilita el despliegue local. Está publicado bajo licencia Apache-2.0 y solo declara inglés como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B (familia qwen3_5_text) con razonamiento interno acotado ("silent-reasoning", hasta 512 slots) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | GGUF (Q4_K_M, IQ3_M); BF16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

Marlin-4B parte de Qwen/Qwen3.5-4B y aplica un fine-tuning que introduce y entrena un mecanismo de "silent-reasoning": el modelo ejecuta su razonamiento en un presupuesto interno limitado a un máximo de 512 slots antes de producir la respuesta visible. Según la model card, este diseño no añade parámetros nuevos al modelo base y produce respuestas mucho más concisas: 5,0 tokens visibles en GPQA Diamond y 8,4 en MATH-500, frente a 1.656,5 y 979,9 de Qwen3.5-9B en la configuración estándar.

El paper asociado (arXiv:2612.39723) documenta el método. La model card no detalla el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos no están disponibles. Sobre la inferencia, la model card menciona dos modos: un modo acotado con presupuesto B=512 (empleado en la evaluación) y un modo "drop-in" k=1, que obtiene 64,8% de media en los seis exámenes frente al 66,0% del modo acotado con k=8.

## Capacidades

- Generación de texto y razonamiento con presupuesto interno acotado ("silent-reasoning", hasta 512 slots).
- Razonamiento científico y matemático: GPQA Diamond (54,0), MATH-500 (71,8, o 82,8 con grader `math_verify` equivalente), GSM8K (89,4 en evaluación extendida).
- Generación de código: HumanEval (86,6), MBPP (77,8), LiveCodeBench v6 (27,4).
- Seguimiento de instrucciones: IFEval prompt-strict (78,4).
- Capacidad de evaluación de código: CRUXEval (66,0 en evaluación extendida).
- Conocimiento general: MMLU-Redux (82,5) y MMLU-Pro (65,7) en evaluación extendida.
- Respuestas breves y directas: media de 149,5 tokens visibles por pregunta, útil en entornos con latencia o coste de tokens sensibles.
- Compatible con endpoints de inferencia estándar (etiqueta endpoints_compatible) y con el pipeline text-generation de transformers.
- Capacidades de multimodalidad, tool calling, agentes o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes locales en equipos de desarrollo: con 2,6 GB en Q4_K_M y 114,9 tok/s en Apple M4 Max, puede ejecutarse en portátiles con 8-16 GB de RAM y responder de forma concisa, ideal para consultas rápidas de código o documentación.
- Sistemas de preguntas y respuestas técnicas: su desempeño en GPQA Diamond (54,0) y MMLU-Redux (82,5), junto con respuestas cortas, encaja en herramientas de consulta científica con requisitos de baja latencia.
- Generación asistida de código en editores: HumanEval 86,6 y MBPP 77,8 con respuestas de baja verbosidad reducen el coste de integrarlo en autocompletado o revisiones inline, aunque para pipelines críticos conviene validar con LiveCodeBench (27,4).
- Clasificación y extracción de información en documentos en inglés: la ventana de 256K permite procesar contratos, informes o artículos extensos en una sola pasada en entornos con recursos limitados.
- Tutor educativo o asistente matemático: MATH-500 71,8 (82,8 con grader `math_verify`) y GSM8K 89,4 permiten explicaciones breves de problemas, con advertencia de que el idioma declarado es solo inglés.
- Evaluación comparativa y selección de modelos en entornos de investigación: publica protocolo de evaluación reproducible (H100, k=8, B=512, harness zero-shot greedy) y logs en `.eval_results/`, útil como referencia de eficiencia en la franja sub-4 GB.
- Prototipado de agentes conversacionales de un solo turno: las respuestas extremadamente cortas (149,5 tokens de media) reducen coste y latencia en chats de atención al cliente simples, si bien no hay evidencia publicada de soporte de tool calling ni de razonamiento multi-paso con herramientas.

## Benchmarks y rendimiento

Todos los resultados de los seis exámenes son BF16 en H100 con protocolo zero-shot greedy (`temperature=0.0`, `max_tokens=2048`, `enable_thinking=False` en baselines, `B=512` para Marlin).

| Benchmark | Metrica | Marlin-4B | Devstral 2 24B | Qwen3.5-9B | Ministral 3 14B | Gemma 4 E4B (8B) | Gemma 4 12B |
|---|---|---|---|---|---|---|---|
| GPQA Diamond | Pass@1 | 54,0 | 52,5 | 49,5 | 52,5 | 44,4 | 63,6 |
| MATH-500 | Pass@1 | 71,8 | 71,0 | 78,4 | 69,4 | 78,0 | 87,4 |
| HumanEval | Pass@1 | 86,6 | 84,8 | 88,4 | 82,3 | 91,5 | 98,2 |
| MBPP | Pass@1 | 77,8 | 79,0 | 82,1 | 76,6 | 83,3 | 89,5 |
| IFEval | Prompt Strict | 78,4 | 73,9 | 81,9 | 68,2 | 83,0 | 85,8 |
| LiveCodeBench v6 | Pass@1 | 27,4 | 29,7 | 32,6 | 27,4 | 34,9 | 43,4 |
| Media 6 examenes | Media (%) | 66,0 | 65,1 | 68,8 | 62,7 | 69,2 | 78,0 |
| Footprint GGUF 4-bit | Disco (GB) | 2,6 | 14,3 | 5,3 | 8,7 | 5,3 | 7,5 |
| Decode estimado (100 GB/s) | Segundos/pregunta | 11,2 | 85,4 | 40,8 | 58,2 | 43,1 | 45,8 |
| Respuesta visible media | Tokens/pregunta | 149,5 | 597,1 | 770,5 | 668,5 | 813,4 | 610,4 |

Evaluaciones adicionales publicadas:

| Benchmark | Metrica | Marlin-4B (k=8) | Marlin-4B (drop-in k=1) |
|---|---|---|---|
| MMLU-Redux | Pass@1 | 82,5 | No disponible |
| MMLU-Pro | Pass@1 | 65,7 | No disponible |
| GSM8K | Pass@1 | 89,4 | No disponible |
| CRUXEval | Pass@1 | 66,0 | No disponible |
| Media 10 examenes | Media (%) | 70,0 | No disponible |
| Media 6 examenes | Media (%) | 66,0 | 64,8 |

En el cuarto de fila de la tabla anterior, el modo acotado `k=8, B=512` obtiene 66,0% de media; el modo drop-in `k=1` obtiene 64,8%.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,0 GB en GGUF IQ3_M, 2,6 GB en Q4_K_M; en BF16 los pesos ocupan aproximadamente 8,4 GB (4.205.751.296 parámetros).
- GPU recomendadas: H100 (usada en la evaluación BF16); en consumo, Apple M4 Max reporta 114,9 tok/s en Q4_K_M y 106,2 tok/s en IQ3_M.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB y similares, al menos en cuantizaciones GGUF de 2-3 GB; en BF16 cabría en RTX 4090 24 GB.
- Opciones de despliegue: transformers (safetensors), GGUF (llama.cpp-compatible según la etiqueta gguf y la librería de inferencia local), endpoints compatibles; no se detallan integraciones específicas con vLLM, TGI ni Ollama en la documentación disponible.
- Latencia y throughput estimados: 11,2 s por pregunta a 100 GB/s (basado en 432,3 tokens generados entre ocultos y visibles multiplicado por 2,6 GB); 114,9 tok/s (Q4_K_M) y 106,2 tok/s (IQ3_M) en Apple M4 Max según la model card; 3,6 veces más rápido que Qwen3.5-9B (11,2 s frente a 40,8 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 6 examenes (%) | Licencia | Footprint 4-bit |
|---|---|---|---|---|---|
| Marlin-4B | 4,2B | 256K | 66,0 | Apache-2.0 | 2,6 GB |
| Devstral 2 24B | 24B | No disponible | 65,1 | No disponible | 14,3 GB |
| Qwen3.5-9B | 9B | No disponible | 68,8 | No disponible | 5,3 GB |
| Ministral 3 14B | 14B | No disponible | 62,7 | No disponible | 8,7 GB |
| Gemma 4 E2B (5B) | 5,1B | No disponible | 61,7 | No disponible | 3,1 GB |
| Gemma 4 E4B (8B) | 8,0B | No disponible | 69,2 | No disponible | 5,3 GB |
| Gemma 4 12B | 12B | No disponible | 78,0 | No disponible | 7,5 GB |

La model card define el "Pareto Leader Under 4 GB": Marlin-4B supera en precisión media a Devstral 2 24B (66,0 frente a 65,1) y a Ministral 3 (3B, 8B y 14B) con un footprint de 2,6 GB, mientras Gemma 4 12B y Gemma 4 E4B quedan por encima en precisión pero con mayor tamaño y sin esas cifras de latencia publicadas.

## Limitaciones y advertencias

- Idioma: solo declara inglés; no hay evidencia de calidad en castellano ni otros idiomas. No disponible el soporte multilingüe.
- Alucinaciones: no se publican tasas de alucinación ni evaluaciones de fidelidad; el modo acotado puede penalizar tareas que requieren razonamiento largo (GPQA 54,0 frente a 63,6 en Gemma 4 12B).
- Rendimiento a tener en cuenta: LiveCodeBench v6 con 27,4 puntos queda por debajo de alternativas (Qwen3.5-9B 32,6; Gemma 4 12B 43,4) y el modo drop-in k=1 baja la media a 64,8; conviene calibrar expectativas en tareas de programación compleja.
- El benchmark MATH-500 de Marlin-4B se reporta con grader estándar (71,8), mientras que Gemma 4 E2B/E4B se evaluaron con `math_verify` (sus valores de 72,2 y 78,0 no son directamente comparables con el 71,8); con `math_verify` Marlin-4B alcanza 82,8%.
- La evaluación usa `enable_thinking=False` en baselines y `B=512` en Marlin: las comparaciones no son totalmente homogéneas en configuración de inferencia.
- No se han publicado datos sobre tool calling, function calling ni uso agéntico; si el producto lo requiere es necesario validarlo aparte.
- Licencia Apache-2.0: uso comercial permitido conforme a sus términos, pero al derivar de Qwen/Qwen3.5-4B conviene revisar las condiciones de la licencia del modelo base.
- No se documenta el dataset de entrenamiento, sesgos conocidos ni evaluaciones de seguridad; en producción es recomendable auditar el comportamiento en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SimeronAI/Marlin-4B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SimeronAI/Marlin-4B-Demo
- Notebook de Colab: https://colab.research.google.com/github/simeronAI/marlin/blob/main/examples/marlin_4b_colab.ipynb
- Paper (arXiv:2612.39723): https://arxiv.org/abs/2612.39723
- Página del paper en Hugging Face: https://huggingface.co/papers/2612.39723
- Repositorio GitHub: https://github.com/simeronAI/marlin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/SimeronAI/Marlin-4B/blob/main/LICENSE
