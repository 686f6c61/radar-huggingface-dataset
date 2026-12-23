# rusting-studio/SparkV1-10M-A7M

## Resumen

SparkV1-10M-A7M es un modelo de lenguaje conversacional en inglés desarrollado por rusting-studio (RustingStudio) dentro de su tier ligero "Spark". Se trata de un experimento de arquitectura orientado a conversaciones cortas en inglés, entrenado desde cero en una única RTX 3060 de 12 GB de VRAM, que combina un transformer pequeño con mecanismos poco habituales: Mixture of Recursions (bloques reutilizados hasta tres veces según gates aprendidos), Mixture of Experts con expertos compartidos y enrutados, y memoria de n-gramas aprendida.

El modelo tiene aproximadamente 9,21 M de parámetros de transformer y 16,79 M de valores de n-gramas aprendidos (en total unos 26 M de valores almacenados, según los metadatos del Hub: 25.991.608 parámetros). Su relevancia radica en que demuestra que es posible entrenar un LM conversacional viable con presupuesto de cómputo mínimo: en una evaluación de 3.000 preguntas de opción múltiple obtuvo un 40,3 % de acierto, frente al 42,3 % de GPT-2 124M y el 35,5 % de FineWeb 10M Base, con una fracción del cómputo de entrenamiento de modelos comparables.

Se distribuye exclusivamente en formato GGUF (cuantizaciones F32, F8, Q6_K y Q4_K) y está pensado para ejecutarse en CPU mediante la herramienta RustingStrata del propio autor. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Recursions (2 bloques reutilizables hasta 3 veces), Mixture of Experts (1 experto compartido + 2 de 8 enrutados por token), atención local, atención latente global, estado recurrente y memoria de n-gramas con 8 tablas hasheadas |
| Parametros totales | ~25,99 M valores aprendidos (metadatos Hub); ~9,21 M de parámetros de transformer + 16,79 M de valores de n-gramas |
| Parametros activos | ~6,84 M pesos de transformer activos por token (contando cada bloque compartido una vez); la etiqueta "A7M" redondea este valor |
| Longitud de contexto | 32.768 posiciones (metadato `max_seq_len`); el autor advierte que los builds que esperan 2.048 posiciones fallan |
| Tipos de cuantizacion | F32 (104,5 MB), F8 (26,6 MB, E4M3FN escalado en tensores I8), Q6_K (23,3 MB), Q4_K (16,9 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tokenizer, umbrales de enrutamiento, tablas de n-gramas y plantilla de conversación incluidos en el archivo) |

## Arquitectura y entrenamiento

La arquitectura combina tres innovaciones sobre un transformer pequeño de seis bloques: (1) Mixture of Recursions, donde dos de los seis bloques pueden ejecutarse hasta tres veces y gates aprendidos deciden qué tokens continúan el bucle; (2) Mixture of Experts dentro de cada bloque de bucle, con un experto compartido y selección de dos de ocho expertos enrutados por token; y (3) un sistema de memoria que combina atención local, atención latente global y estado recurrente para procesar la conversación, complementado con ocho tablas hasheadas de n-gramas que aportan patrones aprendidos de pares y triples de tokens (cada token lee 128 valores). El tokenizer tiene 8.192 entradas.

El entrenamiento se realizó desde cero en una sola RTX 3060 de 12 GB, cubriendo 2.280 millones de posiciones de token en 556.201 actualizaciones con ventanas de 512 tokens. Los primeros 500 M de posiciones se repartieron a partes iguales entre código Rust e inglés de FineWeb-Edu; después se mezcló FineWeb-Edu, Cosmopedia v2 y más código Rust. Para el ajuste conversacional se eliminó la cabeza auxiliar de predicción, se congelaron las tablas de n-gramas y se entrenó sobre respuestas del asistente, ranking de respuestas plausibles a preguntas de ciencia y práctica de aritmética y correcciones. El código de entrenamiento en Rust está publicado en el repositorio KazeTraining, aunque los datasets originales no se incluyen.

## Capacidades

- Generación de texto y conversación corta en inglés, con plantilla de conversación incluida en el GGUF.
- Razonamiento básico y selección de respuestas en tareas de opción múltiple (ARC-Easy, OpenBookQA, PIQA, HellaSwag, WinoGrande, BoolQ).
- Aritmética elemental y práctica de correcciones, según la fase de chat fine-tuning descrita.
- Memoria de patrones de n-gramas (pares y triples de tokens) mediante tablas hasheadas aprendidas.
- Ajuste conversacional (chat tuning) con ranking de respuestas plausibles.
- Capacidad multilingüe: no disponible; solo inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Evaluación de arquitecturas experimentales: investigadores pueden reproducir el pipeline de entrenamiento (KazeTraining en Rust) y comparar Mixture of Recursions + MoE + n-gram memory frente a transformers densos del mismo presupuesto de cómputo, usando los 2.280 M de posiciones de token como referencia.
- Experimentos educativos de entrenamiento de LM desde cero: el modelo cabe en una RTX 3060 de 12 GB y el código de entrenamiento está publicado, lo que permite reproducir pretraining y chat fine-tuning en hardware de consumo.
- Inferencia en CPU y dispositivos de recursos limitados: los GGUF Q4_K (16,9 MB) y Q6_K (23,3 MB) permiten ejecutar conversaciones cortas en CPU con RustingStrata sin GPU, útil para demos, prototipos y entornos embebidos.
- Benchmarking de cuantización: el autor publica cuatro cuantizaciones (F32, F8, Q6_K, Q4_K) con el mismo pipeline, lo que permite medir el impacto de la cuantización en precisión sobre las 3.000 preguntas de evaluación (aunque la precisión de las versiones cuantizadas está sin verificar).
- Selección de respuestas en preguntas de ciencia y sentido común: el modelo fue entrenado específicamente para ranking de respuestas plausibles y obtuvo 58,4 % en BoolQ y 55,2 % en PIQA, por lo que puede usarse como componente de scoring en tareas de opción múltiple en inglés.
- Estudio de eficiencia de cómputo: con 104,5 PFLOP de cómputo estimado de pretraining frente a 13.700 PFLOP de Pythia 14M o 1.610.000 PFLOP de SmolLM2 135M, sirve como caso de estudio de rendimiento por FLOP en modelos sub-10M.
- Base para fine-tuning ligero: al ser Apache 2.0 y con pesos en GGUF, puede adaptarse a dominios concretos en inglés con presupuesto de GPU mínimo, aunque el formato GGUF limita el fine-tuning directo (habría que reconvertir).

## Benchmarks y rendimiento

Evaluación del autor sobre 3.000 preguntas de opción múltiple (500 por tarea, prompts zero-shot, selección por suma de log-probabilidades; el azar uniforme promedia 37,5 %):

| Modelo | Parámetros transformer | Precisión media | Cómputo pretraining estimado |
|---|---|---|---|
| SparkV1 Chat | 9,21 M | 40,3 % | 104,5 PFLOP |
| FineWeb 10M Base | 10,10 M | 35,5 % | 12,1 PFLOP |
| Pythia 14M | 14,07 M | 36,4 % | 13.700 PFLOP |
| Pythia 31M | 30,49 M | 38,1 % | 31.700 PFLOP |
| Pythia 70M | 70,43 M | 40,1 % | 80.400 PFLOP |
| GPT-2 | 124,44 M | 42,3 % | no disponible |
| SmolLM2 135M | 134,52 M | 49,3 % | 1.610.000 PFLOP |
| SmolLM2 135M Instruct | 134,52 M | 44,0 % | 1.610.000 PFLOP |
| LFM2-350M | 354,48 M | 40,6 % | 21.300.000 PFLOP |
| Qwen2.5 0.5B Instruct | 494,03 M | 52,4 % | no disponible |

Desglose de SparkV1 por tarea:

| Tarea | Precisión |
|---|---|
| ARC-Easy | 34,2 % |
| OpenBookQA | 18,4 % |
| PIQA | 55,2 % |
| HellaSwag | 24,8 % |
| WinoGrande | 50,8 % |
| BoolQ | 58,4 % |

Notas del autor: SparkV1 acertó 144 preguntas más que FineWeb 10M Base (94 de ellas en BoolQ); LFM2-350M quedó ocho respuestas por delante, pero en las 870 preguntas donde solo uno acertó, Spark obtuvo 431 y LFM2 439. El autor advierte que Spark vio ejemplos de entrenamiento de las mismas familias de benchmarks (se filtró solapamiento, pero la exposición previa es posible) y que los resultados miden selección de respuesta en una muestra familiar, no chat abierto. La precisión de las cuantizaciones F8, Q6_K y Q4_K está sin verificar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; el archivo más grande (F32) ocupa 104,5 MB y el más pequeño (Q4_K) 16,9 MB.
- GPU recomendadas: cualquier GPU consumer; el propio autor entrenó el modelo en una RTX 3060 de 12 GB. No requiere GPU para inferencia.
- Cabe en consumer GPU: sí, en cualquier GPU con más de ~200 MB de VRAM libre, y también en CPU.
- Opciones de despliegue: RustingStrata (herramienta oficial del autor, comando `rustingstrata chat --model <archivo>.gguf --temp 0`). El autor indica que hace falta un build que acepte el metadato de 32.768 posiciones; los builds que esperan 2.048 posiciones fallan con `unsupported KazeT config field max_seq_len`. No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media (3.000 preguntas) | Licencia | Formato |
|---|---|---|---|---|---|
| SparkV1-10M-A7M | 9,21 M transformer + 16,79 M n-gramas | 32.768 | 40,3 % | Apache 2.0 | GGUF |
| FineWeb 10M Base | 10,10 M | no disponible | 35,5 % | no disponible | no disponible |
| Pythia 14M | 14,07 M | 2.048 (estándar Pythia) | 36,4 % | Apache 2.0 | safetensors |
| Pythia 70M | 70,43 M | 2.048 (estándar Pythia) | 40,1 % | Apache 2.0 | safetensors |
| GPT-2 124M | 124,44 M | 1.024 | 42,3 % | MIT | safetensors |
| LFM2-350M | 354,48 M | no disponible | 40,6 % | no disponible | no disponible |
| SmolLM2 135M Instruct | 134,52 M | no disponible | 44,0 % | Apache 2.0 | safetensors/GGUF |

SparkV1 compite en la categoría sub-10M con FineWeb 10M Base y Pythia 14M, superando a ambos en precisión media con un contexto declarado de 32.768 posiciones (frente a las 2.048 típicas de Pythia). Frente a LFM2-350M (354 M de parámetros) el resultado es prácticamente empate estadístico en esta muestra. Queda por debajo de GPT-2 124M y de SmolLM2 135M Instruct, pero con un presupuesto de cómputo de pretraining varios órdenes de magnitud menor.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación: es un modelo de 9,21 M de parámetros de transformer; su conocimiento factual es muy limitado (OpenBookQA 18,4 %, HellaSwag 24,8 %), por lo que no es fiable para generación abierta ni para tareas que requieran conocimiento del mundo.
- Sesgos conocidos: no disponible; no se han publicado análisis de sesgos.
- Exposición previa a benchmarks: el autor reconoce que el modelo vio ejemplos de entrenamiento de las mismas familias de benchmarks evaluadas; las puntuaciones miden selección de respuesta en una muestra familiar y dicen poco sobre chat abierto.
- Precisión de cuantizaciones sin verificar: solo F32 conserva los pesos evaluados; F8, Q6_K y Q4_K pasaron comprobaciones de conversión y generación, pero su precisión en benchmarks no está medida.
- Compatibilidad de herramientas: requiere un build de RustingStrata que acepte el metadato de 32.768 posiciones; el autor probó los cuatro archivos con un parche local del loader. No hay soporte documentado en llama.cpp, Ollama, vLLM o TGI.
- Identidad del modelo: el autor advierte que este release conserva los pesos originales, por lo que el modelo puede presentarse como "Kaze".
- Datasets de entrenamiento no incluidos: el repositorio KazeTraining contiene el código, pero no los datos originales, lo que limita la reproducibilidad completa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un modelo experimental de 9,21 M de parámetros no se recomienda su uso en producción para tareas críticas.

## Enlaces

- Hugging Face: https://huggingface.co/rusting-studio/SparkV1-10M-A7M
- Repositorio de entrenamiento (KazeTraining): https://github.com/RustingStudio/KazeTraining
- Guía de entrenamiento 10M: https://github.com/RustingStudio/KazeTraining/tree/main/models/kaze-t1-10m
- Pesos GGUF F32: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-F32.gguf
- Pesos GGUF F8: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-F8.gguf
- Pesos GGUF Q6_K: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-Q6_K.gguf
- Pesos GGUF Q4_K: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-Q4_K.gguf
- Paper referenciado en tags (arXiv:2001.08361): https://arxiv.org/abs/2001.08361
