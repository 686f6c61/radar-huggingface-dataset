# projectj/Qwen3.8-27B-RecurrentDepth-L24-39

## Resumen

Qwen3.8-27B-RecurrentDepth-L24-39 es un checkpoint de investigación publicado por el usuario projectj que implementa un adaptador de profundidad recurrente sobre el modelo base unsloth/Qwen3.8-27B-unsloth-bnb-4bit, una versión cuantizada en 4 bits de Qwen3.8-27B. El adaptador, bautizado como Pure Boundary Mixer, ocupa 7,9 MB (3,95 millones de parámetros, un 0,014 % del modelo base) y se entrena con todas las capas del base congeladas y sin LoRA en ningún bloque transformer. Su función es reejecutar el tramo intermedio de capas L24-L39 (16 capas, compuestas por cuatro bloques híbridos de 3×Gated DeltaNet + 1×Full Attention) por dos pasadas (T=2), lo que eleva la profundidad efectiva de 64 a 80 capas.

El interés del checkpoint radica en estudiar si un mixer de frontera muy pequeño, entrenado sobre apenas 1.037 ejemplos cortos (GSM8K, ARC, MBPP y tareas sintéticas de estado y memoria), puede desbloquear ganancias de profundidad recurrente sin modificar los pesos internos del modelo. En la comparativa de cinco ventanas publicado por el autor, la variante L24-L39 obtiene mejoras apreciables en generación libre (HumanEval+ 95,0 % frente al 90,0 % del base; BBH Generativo 88,0 % frente al 24,0 %; MATH-500 58,0 % frente al 20,0 % bajo un límite de 512 tokens). El propio autor advierte, no obstante, que no existe todavía una prueba concluyente de que el bucle mejore la inteligencia del modelo base, ya que el control sin truncamiento del base alcanza el 83,3 % en MATH-500 y falta el control T=1 sin bucle del adaptador.

Es, por tanto, un artefacto de investigación con página de modelo recién creada (25 de diciembre de 2026), cero descargas y cero likes, licencia Apache 2.0 y etiqueta explícita de uso exclusivo para investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (bloques 3×Gated DeltaNet + 1×Full Attention) con adaptador de profundidad recurrente Pure Boundary Mixer |
| Parametros totales | 3,95 millones en el adaptador (0,014 % del modelo base); parámetros del base: no disponible |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); adaptador en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 64 capas en el que cuatro bloques híbridos ocupan las capas L24-L39: cada bloque combina tres capas Gated DeltaNet (atención lineal con estado recurrente) con una capa de atención completa. Sobre ese base congelado se inserta un único CrossPassMixer BF16 en la frontera del bucle, que mezcla la salida de la pasada T=1 con la información de la pasada T=2 al reejecutar esas 16 capas. Con T=1 el adaptador es bit-idéntico al base (max_logit_diff = 0,0), de modo que toda diferencia observada procede del segundo pase.

El entrenamiento se realizó sobre 1.037 ejemplos cortos extraídos de GSM8K, ARC, MBPP y tareas programáticas sintéticas de estado y memoria. Los objetivos de GSM8K, ARC y MBPP se generaron con Qwen4-35B-A3B, es decir, se trata de datos destilados de otro modelo. No se emplearon LoRA ni modificaciones de pesos internos, y el autor no documenta si hubo etapas de RLHF o DPO. El diseño recurrente y el mixer de profundidad se inspiran en las referencias arXiv incluidas en las etiquetas del repositorio (2502.05171, 2510.25741, 1807.03819 y 2507.10524).

## Capacidades

- Generación de texto con el modelo base Qwen3.8-27B, con el adaptador añadiendo una segunda pasada sobre las capas L24-L39.
- Razonamiento matemático de competición limitado: los resultados de MATH-500 se obtuvieron con un tope de 512 tokens de generación.
- Razonamiento lógico y deductivo evaluado en cinco subtareas de BBH (tracking y logical_deduction de siete objetos, reasoning_about_colored_objects, formal_fallacies y date_understanding).
- Generación de código en Python evaluada con HumanEval+ (40 problemas, 80 pruebas unitarias por solución).
- Conocimiento en múltiples dominios (matemáticas, física, informática, química, ingeniería y derecho) medido con MMLU-Pro en modo Zero-CoT de 10 vías.
- Tareas sintéticas de seguimiento de estado y memoria programática como parte del entrenamiento del adaptador.
- No hay constancia de soporte de tool calling, function calling, uso agente, capacidades de visión o audio, ni modo de razonamiento explícito más allá del parámetro enable_thinking heredado del base.

## Casos de uso

- Investigación sobre profundidad recurrente: servir de punto de partida reproducible para estudiar si el bucle de capas L24-L39 mejora el rendimiento sin reentrenar el base. El archivo de 7,9 MB y la condición de bit-identidad en T=1 lo hacen apropiado para experimentos controlados.
- Ablación de ventanas de bucle: el autor publica cinco ventanas (L16-L31, L24-L39, L24-L35, L20-L43 y L32-L47) y una tabla comparativa completa, útil para replicar qué tramo de capas concentra el efecto.
- Evaluación de generación de código bajo presión de longitud: en HumanEval+ con tope de 512 tokens el modelo redujo las truncaciones a cero (0/40 en L24-L39) frente a una truncación del base, lo que lo hace útil para estudiar la compresión de respuestas.
- Razón matemático con presupuesto corto: en MATH-500 con 512 tokens alcanza 58,0 % frente al 20,0 % del base truncado y 56,0 % de Qwen4-35B-A3B, un escenario relevante cuando la latencia o el coste obligan a respuestas cortas.
- Estudio de respuestas en un solo token: las tareas Zero-CoT de un token de MMLU-Pro y BBH muestran ambos beneficios y costes del bucle, útiles para analizar métricas de log-verosimilitud (nll) en vez de precisión.
- Reproducción de experimentos en tarjeta de consumo: el autor ejecutó el barrido de cinco ventanas en una única RTX 5090 durante aproximadamente cuatro horas, lo que permite reproducir la batería completa en una sola GPU.
- Base para desarrollar un control T=1: el propio autor señala la necesidad de entrenar el mismo adaptador sin bucle (misma semilla, mismos 1.037 ejemplos) para separar el efecto del bucle del efecto de un simple adaptador entrenado con objetivos cortos; este checkpoint es el insumo natural de esa comparación.

## Benchmarks y rendimiento

Todos los resultados se obtuvieron con enable_thinking=False, decodificación greedy (temperatura 0) y presupuestos de tokens fijados en 512 (R2 y R4) y 256 (R3 Gen). No se publican resultados para MMLU clásico, GSM8K ni GPQA.

| Modelo / ventana | Span de bucle / modo | R1 MMLU-Pro (10 vías Zero-CoT) | R2 MATH-500 (tope 512) | R3 BBH Zero-CoT (1 token) | R3 BBH Gen (tope 256) | R4 HumanEval+ (80× tests) |
|---|---|---|---|---|---|---|
| Qwen3.8-27B base (T=1) | 64L congelado, 4 bits | 51,7 % (nll 1,58) | 20,0 % (482 tok, 39 trunc.) | 68,0 % (nll 0,87) | 24,0 % (239 tok, 43 trunc.) | 90,0 % (36/40) |
| Qwen4-35B-A3B (T=1) | 40L MoE, UD-IQ4_XS | 25,0 %† (nll 14,58) | 56,0 % (354 tok, 20 trunc.) | 48,0 %† (nll 6,40) | 64,0 % (168 tok) | 90,0 % (36/40) |
| W1_L16_L31 (T=2) | 16L, sin LoRA | 48,3 % (nll 1,79) | 60,0 % (338 tok, 13 trunc.) | 72,0 % (nll 0,83) | 82,0 % (127 tok, 5 trunc.) | 92,5 % (37/40) |
| W2_L24_L39 (T=2) | 16L central, sin LoRA | 55,0 % (nll 1,61) | 58,0 % (338 tok, 15 trunc.) | 68,0 % (nll 1,01) | 88,0 % (118 tok, 5 trunc.) | 95,0 % (38/40) |
| W3_L24_L35 (T=2) | 12L estrecha, sin LoRA | 45,0 % (nll 1,97) | 42,0 % (395 tok, 24 trunc.) | 72,0 % (nll 0,91) | 74,0 % (142 tok, 9 trunc.) | 92,5 % (37/40) |
| W4_L20_L43 (T=2) | 24L ancha, sin LoRA | 48,3 % (nll 2,62) | 52,0 % (327 tok, 14 trunc.) | 68,0 % (nll 1,92) | 76,0 % (162 tok, 13 trunc.) | 42,5 % (17/40) |
| W5_L32_L47 (T=2) | 16L profunda (incl. L45), sin LoRA | 51,7 % (nll 1,63) | 50,0 % (388 tok, 21 trunc.) | 66,0 % (nll 0,87) | 64,0 % (161 tok) | 92,5 % (37/40) |

† Qwen4-35B-A3B se sirvió mediante la API de llama.cpp con un límite de top_logprobs = 20 y tokens de prefijo ocasionales, lo que deprime artificialmente sus columnas de un token (R1 y R3 Zero-CoT). Las tres columnas de generación libre (R2, R3 Gen y R4) son directamente comparables.

Control sin truncamiento: con max_new_tokens = 4096, el base (T=1) alcanzó 40/48 = 83,3 % en MATH-500 (42/48 = 87,5 % contando dos coincidencias menores de formato LaTeX), con 6 elementos agotando el techo de 4.096 tokens. El autor detuvo la prueba en el ítem 48 de 50 porque el almacenamiento en caché de logits de vocabulario completo elevó la VRAM de la RTX 5090 a 31,98 de 32,6 GB, provocando paginación a RAM host y ralentizando los ítems largos unas tres veces. La evaluación completa a 4096 de W2 (T=2) seguía pendiente en el momento de redactar la model card.

## Requisitos de hardware

- El modelo base se distribuye en cuantización 4 bits (unsloth-bnb-4bit) y el adaptador añade solo 7,9 MB en BF16, por lo que el grueso de los requisitos corresponde al base de 27B.
- VRAM observada por el autor: 31,98 de 32,6 GB en una NVIDIA RTX 5090 al evaluar MATH-500 con max_new_tokens = 4096 y almacenamiento de logits de vocabulario completo (output_scores=True), con paginación a RAM host.
- El barrido completo de cinco ventanas se ejecutó en una sola RTX 5090 en aproximadamente cuatro horas, lo que indica que cabe en una GPU de consumo de gama alta con cuantización de 4 bits.
- La VRAM exacta para inferencia con pesos en 4 bits sin caché de logits no está publicada en la información disponible.
- No se documentan GPUs de datacenter (A100, H100) ni opciones de despliegue concretas para este checkpoint; el autor menciona llama.cpp API únicamente para el modelo comparador Qwen4-35B-A3B.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | licencia | Resultados clave disponibles | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-RecurrentDepth-L24-39 (T=2) | Base 27B en 4 bits + adaptador de 3,95 M | No disponible | Apache 2.0 | MMLU-Pro 55,0 %; MATH-500 58,0 % (512); BBH Gen 88,0 %; HumanEval+ 95,0 % | HF, solo investigación |
| Qwen3.8-27B base (T=1) | 27B en 4 bits | No disponible | no disponible en la información proporcionada | MMLU-Pro 51,7 %; MATH-500 20,0 % truncado a 512 y 83,3 % sin truncar; BBH Gen 24,0 %; HumanEval+ 90,0 % | HF (unsloth), cuantizado |
| Qwen4-35B-A3B | MoE, parámetros activos no disponibles | No disponible | no disponible en la información proporcionada | MMLU-Pro 25,0 %†; MATH-500 56,0 %; BBH Gen 64,0 %; HumanEval+ 90,0 % | llama.cpp, UD-IQ4_XS |

## Limitaciones y advertencias

- El autor declara explícitamente que el checkpoint es solo para investigación y que no está pensado como modelo de producción.
- No hay prueba concluyente de que el bucle y el mixer aumenten la inteligencia del modelo base. Las ganancias en MATH-500 y BBH Generativo se comparan frente a un base truncado a 512 y 256 tokens, y el control sin truncamiento del base (83,3 % en MATH-500) supera ampliamente a las ventanas con bucle evaluadas a 512 tokens.
- Falta el control T=1 sin bucle del adaptador (mismos 1.037 ejemplos y misma semilla), por lo que no se puede separar cuánto de la compresión de salida o de la mejora en HumanEval+_93 proviene del bucle recurrente y cuánto de entrenar un adaptador de frontera con objetivos cortos.
- La ventana W4_L20_L43 muestra un colapso severo en HumanEval+ (42,5 %, 17/40) frente al base (90,0 %), lo que indica que ventanas anchas pueden degradar la generación de código.
- El adaptador se entrenó sobre datos generados por Qwen4-35B-A3B, con lo que hereda los sesgos y errores de ese maestro; no se publica análisis independiente de sesgos.
- Riesgo de alucinación no evaluado; las métricas publicadas se basan en coincidencia estricta y las salidas son en su mayoría cortas, lo que sesga la medición hacia respuestas retenidas.
- Idiomas soportados no disponibles; las evaluaciones son en inglés.
- Contexto máximo no documentado.
- El etiquetado «qwen3.8» y las referencias a un modelo base cuantizado en 4 bits implican dependencias de versiones de transformers y de kernels de cuantización no fijadas en la model card; el autor no detalla el procedimiento de carga.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base y sus restricciones no están documentados en la información proporcionada y deben verificarse antes de cualquier despliegue.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/projectj/Qwen3.8-27B-RecurrentDepth-L24-39
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
- Paper de referencia (€arXiv 2502.05171): https://arxiv.org/abs/2502.05171
- Paper de referencia (€arXiv 2510.25741): https://arxiv.org/abs/2510.25741
- Paper de referencia (€arXiv 1807.03819): https://arxiv.org/abs/1807.03819
- Paper de referencia (€arXiv 2507.10524): https://arxiv.org/abs/2507.10524
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset BBH (lighteval): https://huggingface.co/datasets/lighteval/bbh
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
