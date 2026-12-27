# Sunny8804/slm-125m-bio-grpo

## Resumen

`slm-125m-bio-grpo` es un pequeño modelo de lenguaje (SLM) de 125,8 millones de parámetros especializado en respuesta a preguntas biomédicas ancladas en contexto (grounded context QA), desarrollado por el usuario Sunny8804. Se trata de un checkpoint obtenido mediante Group Relative Policy Optimization (GRPO) inicializado desde el modelo SFT de la misma familia (`Sunny8804/slm-125m-bio-sft`), que a su vez deriva de una preentrenación desde cero sobre 1,63 mil millones de tokens biomédicos.

El problema que aborda es el de la fidelidad de la respuesta en tareas clínicas o biomédicas: el modelo debe responder usando exclusivamente el contexto aportado y rechazar contestar cuando la información no está presente. La relevancia actual reside en su enfoque de entrenamiento con recompensas verificables y deterministas (sin crítico ni juez LLM en el bucle), aplicado a un modelo muy pequeño que cabe en hardware de gama alta-consumo y que demuestra un pipeline completo de alineamiento (preentrenación, SFT, DPO, GRPO, RLAIF y RAFT) con un coste total de proyecto de 23,33 dólares.

No obstante, el propio autor lo etiqueta como un escaparate de investigación e ingeniería y advierte explícitamente de que no debe emplearse para decisiones clínicas ni médicas, dado que puede alucinar hechos, dosis o mecanismos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (arquitectura `llama` en transformers) |
| Parametros totales | 125.848.320 (125,8 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; compatible con cuantizaciones estándar de transformers) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 0,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama estándar en versión compacta de 125,8 M de parámetros, entrenada desde cero por el autor. La preentrenación de la familia base (`slm-125m-bio-base`) empleó 2 épocas sobre 1,63 mil millones de tokens biomédicos (3,26 mil millones vistos), con una perplejidad de validación de 14,48. Sobre esa base se aplicó un SFT multitarea orientado a QA anclado en contexto, y posteriormente una cadena de métodos de alineamiento: DPO (`beta=0.1`), GRPO, RLAIF/PPO (`kl_coef=0.08`) y RAFT.

El checkpoint `slm-125m-bio-grpo` se obtiene mediante GRPO sin red crítica y con recompensas deterministas y verificables que combinan: anclaje numérico de la respuesta, corrección del rechazo (cuando la pregunta no es respondible), formato y diversidad. El grupo de entrenamiento es `B_rl` con 516 prompts disjuntos, hiperparámetros `group_size=4`, `kl_coef=0.04`, `lr=3e-6`, `max_new_tokens=96`, entrenado en 1 GPU H100. La recompensa media pasó de 0,7348 a 0,8738 (+18,9%, comparando los primeros 5 pasos con los últimos 5), con una deriva KL controlada (perplejidad de validación 28,915 frente a 28,929 del SFT) y un coste de entrenamiento de 0,126 dólares en GPU (0,15 facturados).

## Capacidades

- Generación de texto en inglés en tareas de respuesta a preguntas biomédicas ancladas en un contexto proporcionado en el prompt.
- Formato de rechazo aprendido: cuando la respuesta no está en el contexto, el modelo indica que no tiene información suficiente para responder.
- Anclaje numérico: incorpora cifras exactas del contexto en las respuestas cuando procede.
- Seguimiento de instrucciones de sistema mediante plantilla con etiquetas especiales (`<|bos|>`, `<|system|>`, `<|eos|>`, `<|user|>`, `<|assistant|>`).
- Generación determinista con `do_sample=False`; el autor recomienda decodificación greedy.
- Capacidad multilingüe limitada: el modelo está etiquetado solo para inglés.
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión, audio ni capacidades de agente multi-paso según la información disponible.

## Casos de uso

- Investigación en alineamiento de modelos pequeños: el checkpoint sirve como banco de pruebas reproducible para comparar GRPO frente a DPO, RLAIF o RAFT sobre recompensas verificables en dominios con respuesta exacta.
- Esquemas de evaluación de fiabilidad de QA biomédico: permite medir tasas de rechazo correcto (precisión y recall de abstención) frente a respuestas inventadas en preguntas no respondibles.
- Pipelines de extracción de datos clínicos con verificación: usar el modelo para contestar preguntas sobre informes de laboratorio o artículos y, a continuación, aplicar una capa de validación numérica o de formato externa.
- Experimentación con cuantización y despliegue en GPUs pequeñas: al ser 125,8 M de parámetros, funciona como sujeto de prueba para pipelines de cuantización, TGI, vLLM o llama.cpp.
- Generación de respuestas breves y ancladas en bases de conocimiento: con una media de 15,4 tokens de salida, puede servir para completar fichas estructuradas a partir de fragmentos de contexto.
- Base para adaptaciones de dominio: la familia ofrece variantes base, SFT, DPO, GRPO, RLAIF y RAFT que permiten aislar qué método de alineamiento contribuye a cada objetivo, sin partidas de coste elevadas.
- Prototipado educativo del ciclo de entrenamiento completo: documenta un flujo end-to-end (preparación de datos, tokenizador, preentrenamiento de 2 épocas en 8×H100, alineamiento y evaluación) con un presupuesto de 23,33 dólares.

## Benchmarks y rendimiento

La model card publica una comparativa de la familia completa evaluada sobre un pool retenido `D_eval` de 240 prompts (sin solapamiento de 13-gramas con los pools de entrenamiento ni con PubMedQA/MedMCQA) y sobre una porción de validación cruda (`val_bin[:4]`). Los win rates se obtienen con un juez Gemini con intercambio de posición (A,B)/(B,A) e intervalos de confianza del 95%.

| Modelo | PPL val. compartida | Anclaje numérico % (n) | Refusal P / R / F1 | Tok. salida medios | Win rate vs SFT (n=60, ±95% CI) | Respondibles (n=30) | No respondibles (n=30) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `slm-125m-bio-base` | 23,813 | 72,29 % (16) | 0,000 / 0,000 / 0,000 | 107,8 | 10,0 % ± 5,1 % (significativamente peor) | 20,0 % ± 8,9 % | 0,0 % ± 0,0 % |
| `slm-125m-bio-sft` | 28,929 | 97,69 % (36) | 0,931 / 0,900 / 0,915 | 15,0 | Línea base | Línea base | Línea base |
| `slm-125m-bio-dpo` | 28,930 | 97,69 % (36) | 0,900 / 0,900 / 0,900 | 15,0 | 50,0 % ± 2,3 % (n.s.) | 50,0 % ± 4,7 % | 50,0 % ± 0,0 % |
| **`slm-125m-bio-grpo`** | 28,915 | 96,08 % (34) | 0,923 / 0,900 / 0,911 | 15,4 | 50,8 % ± 1,6 % (n.s.) | 51,7 % ± 3,3 % | 50,0 % ± 0,0 % |
| `slm-125m-bio-rlaif` | 28,925 | 97,47 % (33) | 0,878 / 0,900 / 0,889 | 15,2 | 52,5 % ± 3,6 % (n.s.) | 55,0 % ± 7,2 % | 50,0 % ± 0,0 % |
| `slm-125m-bio-raft` | 28,379 | 93,14 % (34) | 0,841 / 0,925 / 0,881 | 15,1 | 51,7 % ± 4,0 % (n.s.) | 53,3 % ± 8,1 % | 50,0 % ± 0,0 % |

Conclusiones declaradas por el autor: GRPO mejora su recompensa verificable un +18,9 % manteniendo la deriva KL acotada, pero en el juez con `n=60` obtiene 50,8 % ± 1,6 % frente al SFT (1 victoria, 59 empates, 0 derrotas, sin flips de posición) y no alcanza significación estadística. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Con 125,8 M de parámetros en los pesos, la inferencia en precisión completa o bfloat16 ocupa en torno a 250-500 MB de memoria de modelo, más caché KV y activaciones; el repositorio completo pesa 0,3 GB.
- Cabe holgadamente en GPUs de consumo (RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090) e incluso en CPU para pruebas de baja carga.
- El autor entrenó GRPO en 1×H100; la preentrenación de la familia base se hizo en 8×H100 (2 épocas).
- El benchmark de caché KV publicado se ejecutó en 1×H100 con `batch=1, seq=128, gen=64`: todos los checkpoints están limitados por lanzamientos de kernels de Python, con un rendimiento de 190-209 tok/s y un `kv_speedup_x ≈ 0,98-1,00×` (es decir, sin ganancia apreciable por optimizaciones de caché KV).
- Opciones de despliegue: `transformers` (librería etiquetada), text-generation-inference (TGI) y endpoints compatibles según las etiquetas del Hub; no se confirma compatibilidad explícita con vLLM, llama.cpp u Ollama en la información disponible, aunque el formato safetensors y el tamaño reducido la hacen plausible.
- Latencia y throughput en GPU de consumo no están publicados.

## Comparativa con modelos similares

No hay datos publicados de benchmarks externos frente a otros modelos de la misma categoría (otros SLM biomédicos de ~100-150 M de parámetros). La comparación disponible procede del propio autor dentro de la familia `Sunny8804`:

| Modelo | Parámetros | Licencia | Diferencia clave frente a GRPO |
|---|---:|---|---|
| `slm-125m-bio-base` | 125,8 M | Apache 2.0 | Mejor PPL de validación (23,813) pero sin capacidad de rechazo ni de seguir el formato QA (win rate 10,0 % vs SFT) |
| `slm-125m-bio-sft` | 125,8 M | Apache 2.0 | Mejor anclaje numérico (97,69 %) y mejor F1 de rechazo (0,915); línea base de win rate |
| `slm-125m-bio-dpo` | 125,8 M | Apache 2.0 | Win rate 50,0 % vs SFT, sin diferencia significativa; F1 de rechazo 0,900 |
| `slm-125m-bio-rlaif` | 125,8 M | Apache 2.0 | Ligeramente mejor win rate direccional (52,5 %) pero F1 de rechazo inferior (0,889) |
| `slm-125m-bio-raft` | 125,8 M | Apache 2.0 | Mejor PPL tras alineamiento (28,379) y mejor recall de rechazo (0,925), con menor F1 global (0,881) |

## Limitaciones y advertencias

- El propio autor declara que el modelo no debe usarse para decisiones clínicas o médicas: puede alucinar hechos, dosis o mecanismos.
- Sesgos conocidos no documentados en la información disponible; al estar entrenado solo en inglés, no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación inherente a un modelo de 125,8 M de parámetros: la model card muestra que el anclaje numérico pasa de 97,69 % (SFT) a 96,08 % (GRPO), una ligera degradación.
- Impuesto de alineamiento (alignment tax): la perplejidad de validación empeora de 23,813 en la base a 28,379-28,930 tras adaptar el modelo a respuestas cortas de chat.
- Las variantes RL con regularización KL conservadora (`dpo`, `grpo`, `rlaif`) producen 54-59 empates de 60 frente al SFT en decodificación greedy; ninguna alcanza significación estadística frente al 50 % con `n=60`.
- La métrica de juez con intercambio de posición es direccional y no concluyente: con `n=30` por categoría, los intervalos de confianza son amplios.
- Longitud de contexto no especificada; el formato de uso emplea una plantilla con etiquetas especiales que debe respetarse para obtener respuestas correctas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero al tratarse de un escaparate de investigación sin validación externa, no es apto para producción médica.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe evidencia pública de validación independiente.
- Coste total del proyecto declarado por el autor: 23,33 dólares facturados en toda la tubería end-to-end.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sunny8804/slm-125m-bio-grpo
- Modelo base (preentrenado): https://huggingface.co/Sunny8804/slm-125m-bio-base
- Modelo inicial del GRPO (SFT): https://huggingface.co/Sunny8804/slm-125m-bio-sft
- Variante DPO: https://huggingface.co/Sunny8804/slm-125m-bio-dpo
- Variante RLAIF: https://huggingface.co/Sunny8804/slm-125m-bio-rlaif
- Variante RAFT: https://huggingface.co/Sunny8804/slm-125m-bio-raft
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
