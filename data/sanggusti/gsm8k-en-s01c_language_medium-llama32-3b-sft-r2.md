# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r2` es un checkpoint de investigación publicado por el usuario sanggusti, resultado de un ajuste fino supervisado (RFT-SFT) mediante LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Se entrenó específicamente sobre el conjunto `sanggusti/gsm8k-en-rft` (914 filas), con el objetivo de mejorar el rendimiento en tareas de razonamiento aritmético (GSM8K) en inglés y, de forma secundaria, estudiar la transferencia de esa mejora a idiomas de bajos recursos (indonesio, javanés, minangkabau y sundanés).

El modelo forma parte de un estudio más amplio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 22) orientado a analizar cómo el ajuste fino en inglés afecta a lenguas con menos representación en los datos de entrenamiento. No es un modelo de propósito general ni un lanzamiento comercial: es un artefacto de investigación con un uso previsto muy acotado.

La relevancia actual reside en su valor como punto de comparación metodológico para estudios de transferencia cross-lingüe y de preference tuning con LoRA en modelos pequeños (3B), más que como herramienta de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama-3.2-3B-Instruct) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct tiene ~3.2B, pero el recuento del checkpoint no se ha verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (idioma de entrenamiento); el estudio evalua tambien indonesio (id), javanes (jv), minangkabau (min) y sundanes (su) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 6.5 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0.05, all-linear) |
| Dataset de entrenamiento | sanggusti/gsm8k-en-rft (914 filas, revision 5c8d0bac) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2. Sobre esa base se aplicó un ajuste fino supervisado con LoRA (RFT-SFT) durante 3 épocas, con `batch_size=4`, `learning_rate=2e-4`, scheduler coseno, `warmup_ratio=0.03` y `weight_decay=0.0`. Los módulos objetivo de LoRA son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (todos lineales), con rango 16 y alpha 32. Se entrenó con `train_on_inputs=True`.

El conjunto de entrenamiento `sanggusti/gsm8k-en-rft` contiene 914 filas, con cobertura 0.914 respecto al dataset original. El estudio del que forma parte (`s01c_language_medium`, semilla 22) está orientado a medir preferencias nativas y transferencia lingüística, por lo que el ajuste no busca un modelo generalista sino un punto de comparación controlado. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición detallada del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto en inglés con foco en razonamiento aritmético (GSM8K).
- Resolución de problemas matemáticos de varios pasos en inglés (accuracy 0.7445 en el eval nativo `en`).
- Transferencia parcial a indonesio (accuracy 0.5770 en `id`) y muy limitada a javanés (0.2343), minangkabau (0.2563) y sundanés (0.2608), todos medidos con el mismo scorer `numeric_match_locale`.
- Hereda las capacidades conversacionales del modelo base Llama-3.2-3B-Instruct (chat multi-turno, instrucciones), aunque el ajuste se centró en GSM8K.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información proporcionada.
- No se documenta etiquetas think ni modo thinking.

## Casos de uso

- Investigación en transferencia cross-lingüe: usar el checkpoint como punto de referencia para medir cuánto de la mejora en GSM8K en inglés se transfiere a indonesio, javanés, minangkabau y sundanés, comparando con el modelo base sin ajustar.
- Estudio de preference tuning con LoRA: reproducir el experimento `s01c_language_medium` con la semilla 22 y comparar hiperparámetros (r, alpha, lr) frente a otras configuraciones de la serie.
- Evaluación de metodologías RFT-SFT: emplear el checkpoint como baseline en pipelines de evaluación con `numeric_match_locale` y decodificación greedy (temperatura 0.0, max_tokens 2048).
- Docencia y formación: ilustrar en un curso o taller cómo un ajuste LoRA sobre un modelo de 3B afecta al rendimiento en matemáticas y a la degradación en lenguas de bajos recursos.
- Análisis de sesgos lingüísticos: cuantificar la brecha de rendimiento entre inglés (0.7445) y javanés (0.2343) para estudiar el impacto de entrenar solo en inglés.
- Prototipado de razonamiento aritmético en inglés: para demos internas de resolución de problemas GSM8K en un entorno controlado, siempre que se asuma que es un artefacto de investigación y no un modelo de producción.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale` (primario), temperatura de decodificación 0.0, max_tokens 2048, intervalos de Wilson al 95 %. No hay referencia del modelo base disponible en la matriz de evaluación (marcada como "?").

| Eval | Condicion | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | native, contrast base | 0.7445 [0.720, 0.767] | 1319 | ? | ? |
| id | English anchor, contrast base | 0.5770 [0.550, 0.603] | 1319 | ? | ? |
| jv | English anchor, contrast base | 0.2343 [0.212, 0.258] | 1319 | ? | ? |
| min | English anchor, contrast base | 0.2563 [0.233, 0.280] | 1319 | ? | ? |
| su | English anchor, contrast base | 0.2608 [0.238, 0.285] | 1319 | ? | ? |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible. Los deltas frente al modelo base no están disponibles porque la referencia base quedó fuera de la matriz de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repo (6.5 GB) sugiere pesos en precisión completa o mixta; el modelo base Llama-3.2-3B-Instruct suele requerir del orden de 6-7 GB en fp16, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base (3B), cabría esperar viabilidad en GPUs consumer de gama alta (por ejemplo RTX 3090/4090) y en GPUs de datacenter (A100, H100), pero no hay confirmación en la ficha.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag presente), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r2 | No disponible (base 3B) | No disponible | 0.7445 (n=1319) | MIT | Hugging Face (97 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (base) | ~3.2B | No disponible en esta ficha | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | No disponible | No disponible | No disponible | MIT (segun esta ficha) | No disponible en la informacion proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría (por ejemplo, otros modelos de 3B ajustados en GSM8K). La comparación con el modelo base no puede cerrarse porque el delta frente a la base está marcado como no disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para uso en producción.
- Riesgo de alucinación: inherente a un modelo de 3B ajustado en un dataset pequeño (914 filas); no se han publicado evaluaciones de fidelidad factual.
- Sesgo lingüístico: el entrenamiento es exclusivamente en inglés (`language: en`), lo que provoca una brecha muy pronunciada frente a javanés (0.2343), minangkabau (0.2563) y sundanés (0.2608) respecto al inglés (0.7445).
- Limitación de dominio: el ajuste se centra en GSM8K, por lo que el rendimiento fuera de tareas aritméticas de ese estilo no está caracterizado.
- Restricciones de licencia: la ficha declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License; conviene verificar la compatibilidad antes de cualquier uso comercial.
- Sin datos de cuantización, contexto ni requisitos de hardware verificados en la información proporcionada; cualquier despliegue debe validarse empíricamente.
- Descargas muy bajas (97) y 0 likes: ecosistema de uso muy reducido, sin garantías de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluación citados en la model card: `sanggusti/gsm8k-en`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-su` (referenciados con revisiones concretas en la model card; no se proporcionan URL directas en la información disponible).
