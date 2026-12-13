# Theunixroot/Qwen4-9B-A3B

## Resumen

Qwen4-9B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Theunixroot como experimento de investigación sobre compresión de modelos. Se obtiene a partir de Qwen/Qwen4-35B-A3B mediante poda estructural de expertos (de 256 a 48 expertos por capa) seguida de un ajuste fino ligero de "sanación". El resultado es un modelo de 9.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, distribuidos en 40 capas con enrutamiento top-8.

El modelo resuelve un problema de investigación concreto: medir hasta qué punto se puede reducir un MoE grande manteniendo fluidez textual y compresión, y documentar los resultados negativos. No está pensado para producción, respuesta factual ni razonamiento científico. El autor lo archiva explícitamente como artefacto de investigación cerrado, con un rendimiento en GPQA Diamond cercano al azar (29,29 % frente al 86,9 % del modelo profesor).

Es relevante ahora por su transparencia metodológica: publica el coste de entrenamiento (aproximadamente 4,6 EUR en una H100 durante 84 minutos), el conjunto de datos abierto utilizado y las mediciones comparativas contra el modelo base. La licencia es Apache 2.0, heredada del modelo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe_text), 40 capas, enrutamiento top-8 |
| Parametros totales | 8.999.892.131 (9,0 B) |
| Parametros activos | Aproximadamente 3 B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors) y Q4_K_M (GGUF) |
| Idiomas soportados | No disponible (datos de entrenamiento en inglés 35 %, español 20 %, código 20 %, etiquetas think 20 %, chat 5 %) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 5 shards, 16,8 GiB) y GGUF (Q4_K_M, 5,2 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE de 256 expertos por capa. Mediante el criterio REAP-total se podan los expertos hasta 48 por capa, conservando el enrutamiento top-8 sobre 40 capas. La poda elimina también la torre de visión y las cabezas MTP, dejando un modelo solo de texto. La versión sin entrenamiento (v2) no es coherente por sí sola y se conserva como referencia de estudio.

La sanación (v3) entrena 712 millones de parámetros (7,9 % del total) durante 200 pasos de 65.536 tokens, un total de 13,1 millones de tokens, con entropía cruzada simple y sin destilación del profesor. Se ajustan la tabla PLE compacta, las proyecciones PLE, los routers, las hiperconexiones y las normas, además de LoRA con r=16 y α=32 sobre atención, DeltaNet, expertos compartidos y los 48 expertos fusionados, que se integran después en los pesos BF16. Los datos de entrenamiento son 23,9 millones de tokens de fuentes abiertas (fineweb-edu, fineweb-2, finemath, tulu-3-sft-mixture, codeparrot-clean, CodeFeedback-Filtered-Instruction, OpenR1-Math-220k y ultrachat_200k), deduplicados contra los fragmentos de evaluación.

## Capacidades

- Generación de texto y continuación de secuencias con fluidez recuperada tras la sanación (perplejidad 10,30 frente a 6,92 del profesor en el conjunto base).
- Compresión y resumen de texto, con perplejidad de 2,18 en fragmentos con etiquetas think.
- Generación de código: perplejidad de 7,52 en fragmentos de código y 4,75 en el conjunto fuera de distribución de CPython.
- Conversación multi-turno básica: 4 de 5 prompts cortos resueltos correctamente en modo greedy.
- Soporte de etiquetas think para trazas de razonamiento, aunque con riesgo elevado de bucles en trazas largas fuera de distribución (17,17 %).
- Capacidad multilingüe limitada: español con perplejidad 18,4 en el conjunto base y 19,59 fuera de distribución.
- No soporta tool calling, function calling ni razonamiento agéntico multi-paso de forma fiable.
- Sin capacidades de visión ni audio (torre de visión eliminada).

## Casos de uso

- Investigación sobre compresión de MoE: el modelo sirve como referencia reproducible para estudiar el efecto de la poda agresiva de expertos y las técnicas de sanación, con scripts y mediciones publicados en el repositorio AI-infra-study.
- Docencia y divulgación: permite explicar en un aula o artículo cómo se degrada un MoE al reducir expertos y qué recupera un ajuste fino ligero, usando las tablas de perplejidad comparadas.
- Pruebas de infraestructura de inferencia: su tamaño Q4_K_M de 5,2 GiB permite validar despliegues de llama.cpp con la arquitectura qwen4exp en hardware modesto.
- Generación de texto creativo de baja exigencia: continuación de prosa y textos breves donde la fluidez importa más que la precisión factual.
- Experimentos de cuantización: comparar BF16 y Q4_K_M sobre el mismo checkpoint para medir la degradación adicional introducida por la cuantización.
- Evaluación de sesgos y alucinación: al ser un modelo degradado conocido, sirve como caso de control en estudios sobre fiabilidad de modelos comprimidos.
- Prototipado de pipelines de texto en español: tareas de resumen o clasificación simple donde no se requiera exactitud factual.

## Benchmarks y rendimiento

| Metrica | Profesor Qwen4-35B-A3B | v2 (sin entrenamiento) | v3 (este modelo) |
|---|---:|---:|---:|
| Perplejidad, 8 fragmentos base | 6,92 | 20,77 (3,0x) | 10,30 (1,49x) |
| Perplejidad, 16 fragmentos | 7,45 | 34,15 | 16,13 (2,17x) |
| Perplejidad EN / ES / codigo / think | 12,7 / 11,6 / 3,36 / 4,64 | 74,8 / 32,7 / 14,1 / 5,38 | 37,3 / 18,4 / 7,52 / 2,18 |
| Perplejidad EN extra (8 fragmentos) | 8,01 | 56,2 | 25,3 (3,15x) |
| Bateria Q4_K_M, 12 prompts: aciertos / bucles | n/a | 6/12 / 4 | 10/12 / 0 |
| GPQA Diamond 0-shot MC (acc_norm) | 86,9 % | n/a | 29,29 % ± 3,24 % |
| GPQA Diamond 0-shot CoT (raw lm-eval) | 86,9 % | n/a | 21,21 % ± 2,91 % |
| GPQA Diamond CoT con rescate de formato | 86,9 % | n/a | 26,77 % (53/198) |
| WikiText-2 perplejidad | n/a | n/a | 24,38 |
| ARC-Challenge 25-shot | n/a | n/a | 45,05 % ± 1,45 % |

En el conjunto fuera de distribución (24 fragmentos de 256 tokens: WikiText-2 test, Wikipedia en español y biblioteca estándar de CPython), la perplejidad de v3 es 33,33 en inglés, 19,59 en español, 4,75 en código y 14,58 en el total, frente a 84,55, 49,12, 8,63 y 32,97 de v2.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 17-18 GiB, suficiente para una GPU de 24 GiB como la RTX 4090 o la L40S.
- VRAM estimada para Q4_K_M: aproximadamente 6 GiB, cabe en GPUs de consumo como la GTX 1050 (con limitaciones de velocidad), RTX 3060, RTX 4060 o superiores.
- GPU recomendadas: H100 o A100 para BF16 y entrenamiento; L40S para evaluaciones con vLLM; RTX 4090 para inferencia BF16 en local.
- Despliegue: transformers para BF16, llama.cpp con la arquitectura qwen4exp (probado con el commit fda623a) para GGUF, y vLLM para evaluaciones con etiquetas think.
- Latencia y throughput: no disponibles en la información proporcionada.
- El entrenamiento de sanación se realizó en una sola H100 durante 84 minutos con un coste aproximado de 4,6 EUR.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-9B-A3B (este) | 9,0 B | ~3 B | No disponible | 29,29 % | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (profesor) | 35 B | ~3 B | No disponible | 86,9 % | Apache 2.0 | Hugging Face |
| v2 sin entrenamiento | 9,0 B | ~3 B | No disponible | No disponible | Apache 2.0 | Hugging Face (tag v2-zero-train) |

La comparación directa con otras familias de modelos del mismo tamaño (por ejemplo, Qwen3-8B o Llama 3.1 8B) no está disponible en la información proporcionada, y no se han publicado mediciones cruzadas con ellas.

## Limitaciones y advertencias

- Estado cerrado y archivado: el autor lo declara no recomendado para producción, respuesta factual ni razonamiento científico.
- Razonamiento científico degradado: GPQA Diamond en torno al 29 %, cerca del azar en preguntas de cuatro opciones, frente al 86,9 % del modelo profesor.
- Bucles de repetición en el 17,17 % de las trazas de razonamiento largas fuera de distribución.
- Alucinación factual demostrada: en el prompt sobre el autor del Quijote responde "William Quixote".
- Perplejidad entre 1,49 y 3,15 veces superior a la del profesor según el dominio, con mayor degradación en inglés fuera de distribución.
- Contexto máximo no documentado; no se debe asumir la ventana del modelo base.
- Idiomas: sin lista oficial; el español funciona con perplejidad notablemente peor que el inglés.
- Licencia Apache 2.0 permite uso comercial, pero el estado del modelo desaconseja cualquier despliegue en producción.
- Requiere una compilación de llama.cpp con soporte para la arquitectura qwen4exp; las versiones estándar no cargarán el GGUF.
- Sin torre de visión ni cabezas MTP: no admite entradas multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen4-9B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de estudio: https://github.com/TheUnixRoot/AI-infra-study
- Colección Edge & MoE Compression Lab: https://huggingface.co/collections/Theunixroot/edge-and-moe-compression-lab-gtx-1050-and-low-budget-h100-6b17ede5715c776528152679
- Rama v2 sin entrenamiento: https://huggingface.co/Theunixroot/Qwen4-9B-A3B/tree/v2-zero-train
- llama.cpp (commit probado fda623a): https://github.com/ggml-org/llama.cpp
