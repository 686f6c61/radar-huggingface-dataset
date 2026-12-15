# sergei23090/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8

## Resumen

Qwen4-35B-A3B-Ungarbled-RU-EN-FP8 es un ajuste fino derivado de Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario sergei23090. Se trata de un modelo de arquitectura MoE (mixture of experts) multimodal de tipo image-text-to-text, cuantizado en FP8, que aplica dos correcciones complementarias orientadas a la calidad del texto en ruso: la corrección sin entrenamiento contra fugas de caracteres CJK del checkpoint voves/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8, y la fusión de un adaptador LoRA de rango 1 (Russian-Fix) en la matriz `lm_head.weight`.

El modelo resuelve un problema concreto documentado en la model card: la aparición de caracteres CJK y de palabras híbridas latino-rusas («Какsleep») en las respuestas en ruso del modelo base. La fusión del adaptador añade deltas contra palabras latinas sueltas e injertos entre alfabetos, mientras que el parche previo eliminaba las inserciones CJK. El resultado es un checkpoint de 56.823.261.843 parámetros totales, con 33 shards safetensors y un tamaño de repositorio de 64.2 GB, listo para ejecutarse en vLLM, SGLang o transformers sin flags adicionales.

Su relevancia radica en que demuestra una metodología reproducible de corrección de fugas de alfabeto mediante fusión de pesos, con evaluación emparejada (22.847 peticiones, seis suites) que muestra una mejora estadísticamente significativa de +0,96 pp en ruMMLU-pro sin regresiones en las demás tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4, multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 35B-A3B segun nomenclatura (no se detalla el numero exacto de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (safetensors) |
| Idiomas soportados | ru, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de la familia Qwen4, con capacidad multimodal image-text-to-text, y se distribuye en formato FP8 sobre 33 shards safetensors. El checkpoint base es Qwen/Qwen4-35B-A3B-FP8, sobre el que se aplica primero la corrección sin entrenamiento de voves/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8, que escala 59.122 filas de la cabeza contra inserciones CJK.

Sobre ese checkpoint se fusiona un LoRA de rango 1 (alpha 1, escala nativa 1.0) en el tensor `lm_head.weight` (BF16, forma [248320, 2048]), dentro de `model-00032-of-00033.safetensors`. La fusión aplica `W += scale * (B @ A)` con el producto F16 acumulado en F32 y redondeo a BF16 (round-to-nearest-even). Cambiaron 433.836.220 de 508.559.360 elementos, con un delta máximo de 0,0534668 y un delta absoluto medio de 0,00281537. El resto de los 32 shards son idénticos byte a byte al repositorio original. No se documenta el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en ruso e inglés.
- Capacidades multimodales image-text-to-text (pipeline declarado en el Hub).
- Razonamiento matemático: evaluado en GSM8K, MGSM-RU y MATH-500.
- Generación de código: evaluado en HumanEval con ejecución de tests en sandbox.
- Respuestas a preguntas de opción múltiple: evaluado en MMLU-Pro y ruMMLU-pro.
- Salida en ruso sin contaminación CJK ni palabras híbridas latino-rusas en las pruebas de dominio realizadas.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Atención al cliente en ruso: el modelo genera respuestas en ruso limpio, sin caracteres CJK ni palabras híbridas latino-rusas, lo que lo hace adecuado para interfaces de usuario donde una fuga de alfabeto degrada la confianza del usuario final.
- Generación de documentación técnica bilingüe ru/en: el modelo mantiene calidad en ambas lenguas (MMLU-Pro 48,50 en inglés y ruMMLU-pro 48,98 en ruso), útil para equipos que producen manuales y guías en paralelo.
- Asistencia matemática en ruso: con 93,60 en MGSM-RU, puede resolver problemas aritméticos de varios pasos en ruso, por ejemplo para herramientas educativas o de cálculo asistido.
- Generación de código en inglés: con 81,10 en HumanEval, sirve para autocompletado y generación de funciones en pipelines de desarrollo, aunque requiere validación con tests.
- Evaluación de modelos y control de calidad: el repositorio documenta una metodología de evaluación emparejada con intervalos de Wilson y McNemar exacto, reutilizable como referencia para comparar checkpoints corregidos frente a los originales.
- Investigación sobre fugas de alfabeto: el checkpoint sirve como caso de estudio reproducible de fusión de LoRA de rango 1 en `lm_head` para corregir injertos de escritura sin reentrenamiento.
- Despliegue en inferencia de alto rendimiento: al ser FP8 safetensors con el mismo layout de 33 shards, se puede servir en vLLM, SGLang o transformers sin flags adicionales, integrándose en infraestructura existente de Qwen4-35B-A3B.

## Benchmarks y rendimiento

Evaluación emparejada en despliegue real: 22.847 peticiones emparejadas (≈46k llamadas al modelo), decodificación greedy (t=0), intervalos de confianza de Wilson al 95% y McNemar exacto. Base = checkpoint voves Ungarbled; este repo = base + adaptador Russian-Fix fusionado.

| Benchmark | Idioma | n | voves Ungarbled | + Russian-Fix (este) | Δ (pp) | McNemar p | Veredicto |
|---|---|---:|---:|---:|---:|---:|---|
| HumanEval | EN | 164 | 80,49 | 81,10 | +0,61 | 1,00 | no significativo |
| GSM8K | EN | 1319 | 96,66 | 96,36 | −0,30 | 0,62 | no significativo |
| MATH-500 | EN | 500 | 78,80 | 81,00 | +2,20 | 0,21 | no significativo |
| MMLU-Pro | EN | 9087 | 48,34 | 48,50 | +0,15 | 0,71 | no significativo |
| ruMMLU-pro | RU | 11527 | 48,02 | 48,98 | +0,96 | 0,014 | significativo, favorable a este merge |
| MGSM-RU | RU | 250 | 94,40 | 93,60 | −0,80 | 0,69 | no significativo |

Higiene de fugas CJK y latinas:

| Metrica | voves Ungarbled | + Russian-Fix (este) |
|---|---:|---:|
| Sonda de dominio: 30 prompts de oficina en ruso, ajustes por defecto | 0/30 respuestas, 0 caracteres CJK † | 0/30, 0 caracteres |
| Sonda de dominio: 30 prompts de oficina en ruso, preset cool (t=0,7) | 0/30, 0 caracteres † | 0/30, 0 caracteres, 0 palabras con pegamento latino |
| Palabras con pegamento latino en texto ruso («Какsleep»), preset cool | 2/30 † | 0/30 |
| Caracteres CJK en toda la suite de regresión (esta ventana) | 9 | 1 |

Puntos de referencia (distinto día e instancias, no emparejados): el Qwen4-35B-A3B de serie midió 81,71 / 96,82 / 78,40 / 48,01 / 47,60 / 94,00 en las mismas suites, con contaminación CJK de 5/30 y 4/30 respuestas en ruso y 12.713 caracteres CJK en el conjunto de ~23k respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 56.823.261.843 parámetros en FP8 y un repositorio de 64,2 GB, el peso en memoria ronda los 57 GB, por lo que se necesita al menos una GPU con 80 GB (A100 80GB, H100 80GB) para cargar el modelo completo en FP8.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para servir en producción.
- GPU de consumo: no cabe en GPUs de consumo actuales (RTX 4090 con 24 GB) en FP8 sin cuantización adicional; se requeriría una versión GGUF de menor precisión (la model card menciona una release GGUF del mismo modelo, UD-Q4_K_XL, aunque no se detalla aquí).
- Opciones de despliegue: vLLM, SGLang y transformers, con el mismo layout de 33 shards y sin flags adicionales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sergei23090/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8 (este) | 56,82B totales (MoE 35B-A3B) | no disponible | ruMMLU-pro 48,98; HumanEval 81,10; MATH-500 81,00 | apache-2.0 | Hugging Face, FP8 |
| voves/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8 | 56,82B totales (MoE 35B-A3B) | no disponible | ruMMLU-pro 48,02; HumanEval 80,49; MATH-500 78,80 | apache-2.0 | Hugging Face, FP8 |
| Qwen/Qwen4-35B-A3B-FP8 (base de serie) | 56,82B totales (MoE 35B-A3B) | no disponible | ruMMLU-pro 47,60; HumanEval 81,71; MATH-500 78,40; contaminación CJK 12.713 caracteres en ~23k respuestas | apache-2.0 | Hugging Face, FP8 |

## Limitaciones y advertencias

- La comparación † de la sonda de dominio (2/30 → 0/30 en palabras con pegamento latino) es direccional, no probada estadísticamente, y el conjunto de control completo estilo langleak (código, marcas, tool calls) no se volvió a ejecutar.
- MGSM-RU muestra −0,80 pp (2 ítems de 250, p=0,69): dentro del ruido para ese n, pero conviene vigilarlo.
- La evidencia GGUF sobre el adaptador (1 de 18 respuestas en ruso con fuga en UD-Q4_K_XL frente a 24/36 de serie y 29/36 con el merge multilingual-fix v3.2; controles de código, traducción, marcas y tool calls 18/18) proviene de otro motor y otra cuantización, por lo que debe tratarse como evidencia sobre el adaptador y no sobre este archivo FP8.
- El modelo solo declara soporte para ruso e inglés; no se documenta cobertura de otros idiomas.
- No se documenta longitud de contexto, sesgos conocidos ni riesgo de alucinación en la información disponible.
- Licencia apache-2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen/Qwen4-35B-A3B-FP8 y del adaptador Russian-Fix antes de desplegar en producción.
- El repositorio tiene solo 77 descargas y 1 like, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/sergei23090/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Checkpoint voves Ungarbled: https://huggingface.co/voves/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8
- LoRA Russian-Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
