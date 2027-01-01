# SLM-Records/SLM-Archive__LowOnMind-300k

## Resumen
LowOnMind-300k es un modelo de lenguaje de tipo decoder-only con 296.960 parámetros, entrenado desde cero por DedeProGames (archivado por SLM-Records) sobre 200M de tokens del dataset `HuggingFaceFW/fineweb-edu` (muestra sample-10BT). No busca ser un modelo útil, sino medir qué logra realmente un tercio de millón de parámetros bajo condiciones controladas de escalado.

Es una variante extrema de `DedeProGames/DynamicMind-Mini` (8,9M de parámetros), reducida aproximadamente 30x, que forma una pareja experimental con `DedeProGames/LowOnMind-1M` (escalado 3,3x con el mismo tokenizador, datos, presupuesto de tokens y ratio de aspecto). Su relevancia es metodológica: caracteriza los límites prácticos del escalado por debajo del millón de parámetros, con una ventana de contexto de 512 tokens y un vocabulario de solo 1024 tokens.

Se entrena con AdamW durante 6.103 pasos (200M de tokens, 673 tokens por parámetro), lo que lo sitúa unas 30 veces por encima del ratio óptimo de Chinchilla: el modelo está hambriento de parámetros, no de datos. La pérdida de entrenamiento y validación se mantuvo a menos de 0,05 de distancia durante todo el entrenamiento, sin señales de sobreajuste. De acuerdo con el autor, su salida de muestra no es coherente semánticamente, y los resultados de la BananaMind Base Bench 1.1 (Elo 833 frente a un nivel de azar de 805) sitúan el rendimiento apenas por encima del azar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM) con GQA y QK-Norm |
| Parámetros totales | 296.960 |
| Parámetros activos | no aplica (no es MoE; 65.536 en embeddings atados, 231.360 en 6 bloques, 64 en la norm final) |
| Longitud de contexto | 512 |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, código personalizado `custom_code`) |

Detalles de la arquitectura: `hidden_size` 64, `intermediate_size` 136 (2,12x hidden), 6 capas, 4 cabezas de query y 2 de key/value (GQA, `head_dim` 16), vocabulario de 1024 tokens con BPE byte-level propio, embeddings atados.

## Arquitectura y entrenamiento
Es un transformer decoder-only con atención por GQA y QK-Norm (RMSNorm por cabeza sobre queries y keys antes de RoPE, 32 parámetros por bloque), que según el autor es lo que permite sobrevivir a una learning rate de 2e-3 en esta escala. Incluye RoPE precomputado con caché que se reexpande automáticamente para secuencias más largas que `max_position_embeddings`, e inicialización residual escalada (`o_proj` y `down_proj` a `std / sqrt(2 * num_layers)`). El vocabulario se limitó a 1024 tokens para caber en el presupuesto de parámetros (con 8192 tokens el embedding superaría al modelo entero), a costa de una compresión de aproximadamente 2,35 caracteres por token.

El entrenamiento usa 200M de tokens de `HuggingFaceFW/fineweb-edu` (sample-10BT) en 6.103 pasos de 32.768 tokens, secuencia de 512, batch de 64, AdamW (betas 0.9/0.95, weight decay 0.1), learning rate pico 2e-3 con decaimiento coseno hasta 2e-4 y 250 pasos de warmup, grad clip 1.0. Se ejecutó en una sola Tesla T4 en 43 minutos. No se documenta RLHF ni DPO: es un modelo base preentrenado únicamente. La pérdida de validación final es 3,2982 nats/token (perplejidad 27,06; 2,03 bits por carácter).

## Capacidades
- Generación de texto autoregresiva con ventana de 512 tokens.
- Continuación de texto a nivel de token, con ortografía plausible en palabras que no existen como tokens individuales (el modelo compone fragmentos en orden correcto).
- Aprendizaje de estructura superficial del inglés (concordancia, formato de listas, puntuación) a partir de la muestra de salida.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el rendimiento en context_tracking y logical_reasoning apenas supera el azar.
- Capacidades multilingües: limitadas al inglés (único idioma declarado).
- Modo de razonamiento (thinking mode), visión o audio: no disponible.
- Razonamiento, código y matemáticas: capacidades muy limitadas y cercanas al azar según los benchmarks publicados.

## Casos de uso
- Investigación sobre límites de escalado: el modelo sirve como punto de referencia experimental por debajo del millón de parámetros, junto con LowOnMind-1M, para estudiar curvas de pérdida frente a tamaño con datos y tokenizador constantes.
- Validación de pipelines de entrenamiento desde cero: por su coste (43 minutos en una T4), permite verificar código de entrenamiento, tokenizador, QK-Norm, RoPE precomputado e inicializaciones antes de lanzar runs mayores.
- Enseñanza de arquitecturas transformer: con 296.960 parámetros se puede inspeccionar íntegramente la asignación de pesos (65.536 en embeddings, 231.360 en bloques, 64 en la norm final) y estudiar ablaciones como el tamaño de vocabulario o el número de capas.
- Estudio de compresión y tokenización byte-level: el modelo permite analizar cómo un vocabulario de 1024 tokens afecta a la perplejidad (27,06) y a las métricas portables como bits por carácter (2,03), útil para decidir vocabularios en modelos pequeños.
- Benchmarking metodológico de modelos base: al estar evaluado con una especificación oficial en BananaMind Base Bench 1.1 con validación de SHA-256 y esquema, sirve como plantilla para replicar evaluaciones estrictas de modelos diminutos.
- Pruebas de integración en Hugging Face transformers: el modelo requiere `custom_code` y `trust_remote_code`, por lo que es un caso de prueba para verificar el soporte de modelos con implementación personalizada en local, sin GPU, y con tamaños de repositorio de 0,0 GB.
- Demostraciones educativas de generación de texto y sus fallos: la muestra incluida en la model card ilustra de forma concreta cómo un modelo con Estos parámetros produce texto gramaticalmente superficial pero incoherente semánticamente.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Pérdida de validación | 3,2982 nats/token |
| Perplejidad de validación | 27,06 |
| Bits por carácter | 2,03 |

BananaMind Base Bench 1.1 (350 ítems, continuación en inglés, selección por mayor log-probabilidad condicional media):

| Categoría | Precisión | Precisión ponderada | Elo |
|---|---:|---:|---:|
| language_completion | 46,0% | 52,5% | 921 |
| commonsense | 34,0% | 35,6% | 848 |
| quantitative | 32,0% | 35,0% | 938 |
| logical_reasoning | 24,0% | 25,4% | 905 |
| world_knowledge | 22,0% | 21,6% | 728 |
| code_completion | 14,0% | 15,0% | 789 |
| context_tracking | 14,0% | 15,9% | 707 |

| Agregado | Valor |
|---|---:|
| Elo global | 833 |
| Elo a nivel de azar (misma rejilla de ítems) | 805 |
| Precisión bruta | 26,6% |
| IC 95% | [22,0%, 31,2%] |
| z frente al azar | +0,69 |
| Precisión ponderada | 27,9% |
| Azar | 25,0% |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible. La validez de la ejecución del benchmark se verificó mediante coincidencia de SHA-256 del dataset, validación completa del esquema y ausencia de truncamiento de contexto contra la ventana de 512 tokens.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en precisión nativa (el repositorio de pesos ocupa 0,0 GB según el Hub, menos de 300.000 parámetros).
- GPU recomendadas: no requiere aceleración; funciona en CPU. El propio entrenamiento se hizo en una única Tesla T4 en 43 minutos.
- Cabe en cualquier GPU de consumo (e incluso en modelos muy antiguos) y en CPU sin problemas; el cuello de botella es la latencia del entorno de ejecución, no la memoria.
- Opciones de despliegue: `transformers` con `trust_remote_code` (necesario por `custom_code`); no se documentan soporte en vLLM, llama.cpp, Ollama ni TGI, y no hay variantes GGUF publicadas.
- Latencia y throughput estimados: no disponible. Con una ventana de 512 tokens y este tamaño, el throughput esperado está dominado por el overhead del framework; no se ofrecen mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LowOnMind-300k | 296.960 | 512 | Elo 833 en BananaMind Base Bench 1.1; ppl validación 27,06 | Apache 2.0 | Hugging Face (transformers, `custom_code`) |
| LowOnMind-1M | 3,3x mayor (mismo tokenizador, datos y presupuesto de tokens) | no disponible | no disponible | no disponible | Hugging Face (DedeProGames) |
| DynamicMind-Mini | 8,9M | no disponible | no disponible | no disponible | Hugging Face (DedeProGames) |

La comparativa relevante es la pareja controlada LowOnMind-300k / LowOnMind-1M, cuyo objetivo declarado es medir el efecto de escalar 3,3x bajo condiciones idénticas. No se dispone de cifras de rendimiento del modelo de 1M ni de DynamicMind-Mini en la información proporcionada.

## Limitaciones y advertencias
- Calidad lingüística muy baja: la muestra de salida del propio autor es incoherente semánticamente y produce frases sin sentido; las métricas globales se sitúan cerca del azar (Elo 833 frente a 805 de azar, z = +0,69).
- Alfabetización limitada del vocabulario: con 1024 tokens, palabras habituales se descomponen en 4-5 fragmentos y la compresión es de ~2,35 caracteres por token; el modelo no es apto para tareas que requieran precisión léxica.
- Idiomas: solo inglés; cualquier otro idioma se degrada sin garantías.
- Ventana de contexto corta (512 tokens); no sirve para tareas de contexto largo ni seguimiento conversacional extendido.
- Riesgo de alucinación: alto, derivado de un modelo base sin ajuste por instrucciones ni RLHF; no debe usarse en producción para generación fiable.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero con un modelo de esta calidad el uso comercial no es realista; además, al ser un modelo archivado por SLM-Records, conviene comprobar la procedencia exacta de los pesos antes de cualquier uso.
- Requiere `trust_remote_code` por el uso de `custom_code`, lo que implica ejecutar código del repositorio; auditar la implementación antes de desplegar.
- No es un modelo de chat: no hay plantilla de conversación documentada ni capacidad de tool calling.
- El benchmark publicado es un benchmark de continuación de 350 ítems en inglés; los resultados no extrapolan a tareas generativas abiertas.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/SLM-Archive__LowOnMind-300k
- Modelo base relacionado (DynamicMind-Mini): https://huggingface.co/DedeProGames/DynamicMind-Mini
- Pareja de escalado (LowOnMind-1M): https://huggingface.co/DedeProGames/LowOnMind-1M
- Benchmark BananaMind Base Bench 1.1: https://huggingface.co/datasets/BananaMind/BananaMind-Base-Bench-1.1
- Dataset de entrenamiento (quoted en la model card): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Perfil del autor original: https://huggingface.co/DedeProGames
- Perfil del archivo: https://huggingface.co/SLM-Records
- Papers, blogs y repos adicionales: no disponibles en la información proporcionada.
