# SLM-Records/BananaMind__BananaMind-2.1-Unified

## Resumen
BananaMind-2.1-Unified es un modelo de lenguaje causal decoder-only de arquitectura experimental "three-tower" (tres torres) entrenado desde cero por BananaMind. Con 34.999.041 parámetros, ventana de contexto de 4.096 tokens y un tokenizador BPE byte-level de 8k tokens con manejo de dígitos, se plantea como el primer modelo de la familia en el que las torres externas (A y C) no pueden comunicarse directamente: toda información compartida debe atravesar una torre intermedia de retransmisión (B) sin cabeza de salida ni término de pérdida propio.

La propuesta es relevante como experimento de arquitectura en el ámbito de los SLM (small language models): explora el enrutado indirecto entre subredes y una mezcla final en espacio de probabilidades en lugar de suma de logits. Se entrenó sobre una mezcla plana de 38B tokens procedente de FineWeb-HQ, DCLM, SmolLM-corpus y FineMath, y se distribuye en formato safetensors fp32 con licencia Apache-2.0.

Es un modelo base, sin ajuste por instrucciones, y su uso previsto es la investigación y la experimentación con arquitecturas personalizadas (requiere `trust_remote_code`) más que el despliegue en producción directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BananaMind21Unified three-tower relay Transformer (decoder-only causal LM, 3 torres: A, B relay, C) |
| Parametros totales | 34.999.041 (34.975.744 en operaciones de matmul) |
| Parametros activos | no disponible (no es MoE; todas las torres participan en cada paso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32), con código personalizado (`trust_remote_code`) |

Datos adicionales de arquitectura: 25 capas en total (14 de A + 5 de B + 6 de C), embedding compartido de dimensión 384, head dim 64, atención GQA con QK norm, MLP SwiGLU, RoPE con theta 100.000, RMSNorm con epsilon 1e-6, vocabulario de 8.192 tokens, embeddings no atados y dos cabezas de salida.

## Arquitectura y entrenamiento
El modelo divide el cálculo en tres pilas transformer que comparten un embedding de dimensión d=384. La torre A (14 capas, hidden 256, 4 cabezas, 1 cabeza KV, intermediate 704, 9.872.128 parámetros de bloque) y la torre C (6 capas, hidden 384, 6 cabezas, 2 cabezas KV, intermediate 1.024, 9.442.560 parámetros) son las torres externas y cada una tiene su propia cabeza de salida (`lm_head_a` de 2.097.152 parámetros y `lm_head_c` de 3.145.728). La torre B (5 capas, hidden 320, 5 cabezas, 1 cabeza KV, intermediate 960, 5.840.640 parámetros) actúa como relé: no tiene cabeza de salida ni función de pérdida propia y se entrena únicamente con el gradiente que llega a través de sus cuatro familias de puentes (A→B, C→B, B→A, B→C), que suman 1.232.640 parámetros.

El intercambio entre torres sigue un calendario de tres rondas, con numeración de capas 1-indexada: en la ronda 1 A lee en la capa 5, C en la 2 y la señal aterriza en B antes de L1; en la ronda 2 A lee en la 9, C en la 4, y en la ronda 3 A lee en la 12 y C en la 5. Cada puente tiene compuerta por canal inicializada a 0,01 (no a cero, para garantizar gradiente en el paso 0 en una torre sin pérdida propia) y todas crecieron entre 4x y 47x; las compuertas hacia B son mayores que las de salida de B, y B→C es el canal más débil. La distribución del siguiente token no es una suma de logits, sino una mezcla en espacio de probabilidades con un peso alpha por token calculado por un `mix_head` de 641 parámetros sobre las representaciones finales de A y C. En una pasada de prueba mezclada (historia/matemáticas/ciencia, 84 tokens), el peso medio de A fue 0,433 con rango 0,049–0,865.

El entrenamiento consumió 37.999.869.952 tokens (38B, mezcla plana procedente de epfml/FineWeb-HQ, mlfoundations/dclm-baseline-1.0, HuggingFaceTB/smollm-corpus con Cosmopedia-v2 y HuggingFaceTB/finemath) en 72.479 pasos. La model card no documenta RLHF, DPO ni ajuste por instrucciones: el checkpoint es el de un modelo base. Soporta caché KV sobre las 25 capas aplanadas (A 0–13, B 14–18, C 19–24) y expone 7 modos de ablación (`full`, `cut_bridges`, `bypass_b`, `ab_only`, `cb_only`, `a_only`, `c_only`) para estudiar la contribución de cada torre.

## Capacidades
- Generación de texto autoregresiva en inglés como modelo base (sin instrucciones).
- Razonamiento y conocimiento general a escala de 35M parámetros, procedente de la mezcla de fineweb, DCLM y corpus sintético y matemático (Cosmopedia-v2, FineMath).
- Tokenizador BPE byte-level de 8.192 tokens con manejo de dígitos (digit-tokenizer), pensado para robustez numérica.
- Soporte de caché KV para generación incremental con ventana de 4.096 tokens.
- Mezcla de dos cabezas de salida en espacio de probabilidades con ponderación por token.
- Modos de ablación de arquitectura para análisis científico (7 configuraciones).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, multilingüismo ni modo de razonamiento explícito.

## Casos de uso
- Investigación en arquitecturas multi-torre: el modelo permite ejecutar los 7 modos de ablación para medir cuánto aportan los puentes y el relé B frente a un modelo monolítico del mismo presupuesto de parámetros.
- Estudio de compuertas de comunicación entre subredes: los valores finales de las 12 compuertas (de 0,041 a 0,469) documentan cómo la información se concentra en las rondas profundas, útil para diseñar esquemas de intercambio posteriores.
- Educación y divulgación: con 35M parámetros y 0,1 GB de repo, sirve como ejemplo ejecutable de GQA, RoPE, SwiGLU, RMSNorm y mezcla de cabezas para cursos de deep learning.
- Prototipado de tokenizadores: el vocabulario de 8k con manejo de dígitos permite probar pipelines de preprocesado numérico y evaluar su efecto en generación de cifras.
- Experimentos de decodificación sobre mezcla de distribuciones: el peso alpha por token (rango 0,049–0,865) hace de este modelo una plataforma para estudiar cómo evoluciona la contribución de cada torre en distintos dominios.
- Fine-tuning ligero como prueba de concepto: su pequeño tamaño permite ajuste completo o LoRA en una única GPU consumer para experimentos académicos, aunque no se recomienda para aplicaciones de producción orientadas a usuarios finales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye métricas internas de compuertas, presupuesto de parámetros y la distribución de pesos alpha del mezclador.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos publicados en fp32 ocupan aproximadamente 140 MB (34.999.041 × 4 bytes); en fp16 serían unos 70 MB y en int8 unos 35 MB, más el pequeño presupuesto de estado de la caché KV (25 capas aplanadas con 1–2 cabezas KV y head dim 64) para 4.096 tokens.
- Cualquier GPU consumer con 4–8 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar el modelo con holgura; las GPU de datacenter (A100, H100) no son necesarias.
- Cabe en CPU exclusivamente: el repo pesa 0,1 GB.
- Opciones de despliegue: requiere código personalizado de Transformers (`trust_remote_code`); no se documenta conversión a GGUF ni soporte de llama.cpp, Ollama, vLLM o TGI. La ruta directa es `AutoModelForCausalLM` con la arquitectura `BananaMind21UnifiedForCausalLM`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad/rendimiento |
|---|---|---|---|---|
| BananaMind-2.1-Unified | 34.999.041 | 4.096 | Apache-2.0 | Safetensors fp32 con código custom; sin benchmarks publicados |
| BananaMind-2-Unified | no disponible en la información | no disponible | no disponible | Antecesor experimental de la misma familia; dos torres con pérdida propia y comunicación directa |
| BananaMind-2-Mini | no disponible en la información | no disponible | no disponible | Misma familia y mismo tokenizador digit-aware de 8k |
| no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones completas de otros modelos de la misma categoría para comparar rendimiento.

## Limitaciones y advertencias
- Es un modelo base: no está ajustado por instrucciones, por lo que no obedece prompts ni mantiene formato de asistente.
- Solo soporta inglés según los metadatos del modelo.
- Ventana de contexto corta (4.096 tokens) para tareas que requieran documentos extensos o conversaciones muy largas.
- Riesgo de alucinación presente y acentuado por su escala de 35M parámetros y por el entrenamiento en 38B tokens de una mezcla plana.
- Sesgos heredados de FineWeb-HQ, DCLM y SmolLM-corpus, no evaluados ni mitigados según la model card.
- Restricciones estructurales de la arquitectura: las capas 13–14 de A corren después de la última lectura de puente y no pueden influir en C; la capa 6 de C corre después de que B haya terminado y no puede influir en A.
- Requiere `trust_remote_code` y código de arquitectura personalizado, con los riesgos de seguridad y mantenimiento que ello implica en producción.
- Licencia Apache-2.0: permitida la explotación comercial, pero no hay garantías de calidad ni datos de benchmarks que respalden su uso en producción con usuarios finales.
- El canal B→C tiene compuertas finales muy bajas (0,041–0,059), lo que sugiere que la información desde el relé hacia la torre C es marginal; posibles desequilibrios por token no están evaluados.
- No se ofrecen cuantizaciones oficiales (GGUF, int4/int8), lo que limita el despliegue en herramientas estándar sin trabajo previo de conversión.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/BananaMind__BananaMind-2.1-Unified
- Dataset epfml/FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset mlfoundations/dclm-baseline-1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
