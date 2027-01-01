# SLM-Records/bench-labs__cagliostro-v2

## Resumen

Cagliostro-v2 es un modelo de lenguaje causal de 150 millones de parámetros entrenado desde cero por SLM-Records sobre 50.000 millones de tokens. Es la segunda iteración de la familia cagliostro y se publica con el objetivo de explorar qué rendimiento se puede alcanzar en la horquilla de los 150M con un presupuesto de entrenamiento modesto (unas 40 horas en 4x RTX 5090), midiendo cada mejora con ablaciones emparejadas sobre shards idénticos.

El modelo alcanza un Open SLM Intelligence Index de 19,99 (media de dos ejecuciones de scoring: 20,05 y 19,93), lo que supone +0,84 respecto a cagliostro-v1 re-evaluado con el mismo arnés (lm-eval). Incorpora dos modificaciones arquitectónicas sin parámetros adicionales —Exclusive Self Attention y logit soft-capping con cap 15— que exigen `trust_remote_code` para cargar correctamente los pesos.

Su relevancia radica en dos puntos: por un lado, la eficiencia de tokens (una puntuación comparable a un run interno de 70B con solo 50B tokens y sin aritmética sintética); por otro, la documentación transparente de ablaciones negativas y de la corrección del arnés de evaluación de la versión anterior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal con GQA, RoPE, RMSNorm y SwiGLU; Exclusive Self Attention y logit soft-capping (cap 15) |
| Parámetros totales | 150.038.400 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB), librería transformers con código custom |

Detalles arquitectónicos adicionales: 30 capas, hidden size 640, 10 cabezas de atención, 5 cabezas KV (grouped-query), MLP hidden 1600, vocabulario de 32.768 tokens, embeddings atados, norm por cabeza en q/k, theta de RoPE 100000. Parámetros sin embeddings: 129.066.880.

## Arquitectura y entrenamiento

El modelo es un decoder transformer estándar con dos adiciones que no añaden tensores al state dict. La primera es Exclusive Self Attention (arXiv:2603.09078), que tras la atención elimina de la salida de cada cabeza la componente alineada con su propio vector value, de modo que el bloque deja de recodificar información ya presente en el residual stream; medido en -0,0785 nats sobre 123 lecturas emparejadas. La segunda es el logit soft-capping mediante `cap * tanh(logits / cap)` con cap 15, medido en -0,027 nats y estable a lo largo de cuatro cuartiles de una ablación de 5B tokens. Como ninguna de las dos añade parámetros, un checkpoint cargado sin el código custom supera todas las comprobaciones de forma pero puntúa a nivel de azar; el config registra ambas y el código de modelado incluido las implementa.

El entrenamiento consumió 50.000 millones de tokens en 508.625 pasos de 98.304 tokens cada uno, con AdamW (betas 0,9/0,95, weight decay 0,1), LR pico 1,5e-3, schedule warmup-stable-decay (200 pasos de warmup, 15% final decaído), precisión bfloat16 y una pérdida final de 2,8489. Se ejecutó en 4x RTX 5090 durante unas 40 horas a 348k tokens/s. Los datasets citados son HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0 y HuggingFaceTB/smollm-corpus; no se documenta en la información disponible el uso de RLHF o DPO.

Las ablaciones de 5B tokens contra baseline idéntico descartaron Canon layers (-0,0027 nats pero con 9% de coste en throughput, superado por invertir ese tiempo en más tokens), value residual (+0,0001) y ReLU squared MLP (+0,021).

## Capacidades

- Generación de texto autoregresiva en inglés (idiomas declarados no disponibles) con ventana de 2048 tokens.
- Razonamiento de sentido común y tareas de conocimiento básico evaluadas mediante HellaSwag, ARC-Easy, ARC-Challenge y PIQA.
- Aritmética básica evaluada con ArithMark-3 (35,20).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento extendido (etiquetas think no mencionadas).
- Requiere `trust_remote_code=True` para activar Exclusive Self Attention y el soft-capping de logits.

## Casos de uso

- Clasificación y filtrado de texto en pipelines de datos: con 150M parámetros y 0,3 GB de pesos, puede ejecutarse en CPU o en una única GPU consumer para puntuar o filtrar grandes volúmenes de documentos en tareas de detección de calidad o toxicidad.
- Prototipado de investigación en eficiencia de entrenamiento: sirve como baseline reproducible para probar modificaciones arquitectónicas sin parámetros adicionales, dado que el modelo documenta sus ablaciones emparejadas sobre shards idénticos.
- Generación de texto embebida en dispositivos con recursos limitados: la ventana de 2048 tokens y el tamaño reducido permiten autocompletado o redacción asistida offline en portátiles y equipos de borde.
- Evaluación comparativa de arneses: el modelo es un caso útil para validar harnesses propios (lm-eval y bencharithmark-3) porque publica dos ejecuciones de scoring con dispersión de 0,12 en el índice.
- Educación y divulgación técnica: al publicar config, código de modelado y curvas de entrenamiento, permite estudiar el efecto del schedule warmup-stable-decay y de la fase de decay sobre métricas downstream.
- Tareas de completado de texto en documentación o formularios: con contexto corto (2048) es adecuado para sugerencias de continuación dentro de plantillas estructuradas, no para conversaciones largas.
- Investigación en aritmética de modelos pequeños: ArithMark-3 (35,20) ofrece un punto de partida para estudiar cómo mejoran las capacidades numéricas con currículos, comparando con el run interno de 70B que incluía aritmética sintética.

## Benchmarks y rendimiento

Resultados declarados en la model card (lm-eval 0-shot acc_norm para HellaSwag, ARC y PIQA; bencharithmark-3 para ArithMark):

| Componente | cagliostro-v2 | cagliostro-v1 (re-evaluado) | Run interno 70B |
|---|---|---|---|
| HellaSwag | 36,76 | 36,70 | 36,92 |
| ARC-Easy | 47,43 | 48,95 | 47,39 |
| ARC-Challenge | 28,58 | 26,19 | 25,43 |
| CombinedARC | 38,00 | 37,57 | 36,41 |
| PIQA | 65,67 | 65,34 | 65,29 |
| ArithMark-3 | 35,20 | 33,20 | 37,20 |
| **Index** | **20,05** | 19,22 | 19,80 |

El índice reportado es 19,99, media de dos ejecuciones (20,05 y 19,93) que difirieron en 0,12. La fórmula del índice en el momento del lanzamiento es `(N(HellaSwag,25) + N(CombinedARC,25) + N(PIQA,50) + 0,65*N(ArithMark,25)) / 3,65`, con `N(v,c) = 100(v-c)/(100-c)`.

Nota importante: el 16 de diciembre de 2026 el leaderboard cambió la métrica sustituyendo ArithMark-3 por ArithMark-4 (peso 0,75), y con esa fórmula cagliostro-v2 puntúa 17,16 (ArithMark-4: 24,98). Las cifras publicadas por el autor de v1 (17,85 y 19,13) provienen de un arnés retirado que sobreestimaba ARC-Challenge en 3,9 puntos; el 19,22 de la tabla es v1 re-puntuado con lm-eval.

## Requisitos de hardware

- Pesos en safetensors: el repositorio ocupa 0,3 GB, lo que corresponde a unos 0,3 GB en bf16 y aproximadamente 75-80 MB en cuantizaciones de 4 bits (estimación orientativa; no se publican cuantizaciones GGUF oficiales).
- VRAM estimada para inferencia: con 2048 tokens de contexto, el estado KV es pequeño (5 cabezas KV, 30 capas, hidden 640), por lo que el grueso de la VRAM es el peso del modelo; en bf16 cabe holgadamente en cualquier GPU de 8 GB o más, y en 4 bits en GPUs consumer de 4-6 GB.
- GPU recomendadas: cualquier RTX 3060/4060/4090 o superior para bf16; también es viable en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, prácticamente en todas las actuales, incluidas las integradas con 4 GB o más tras cuantizar.
- Entrenamiento: el autor usó 4x RTX 5090 durante unas 40 horas (508.625 pasos, 98.304 tokens/paso) a 348k tokens/s.
- Opciones de despliegue: transformers con `trust_remote_code=True` es el camino soportado; vLLM, llama.cpp, Ollama y TGI no están documentados en la información disponible y requerirían exportar la lógica de Exclusive Self Attention y soft-capping, ya que un checkpoint sin ese código puntúa a nivel de azar.
- Latencia y throughput: no se publican cifras de inferencia; solo la tasa de entrenamiento de 348k tokens/s agregada en 4 GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cagliostro-v2 | 150M | 2048 | Index 19,99 (fórmula de lanzamiento); 17,16 con ArithMark-4 | Apache 2.0 | Hugging Face |
| cagliostro-v1 | No disponible | No disponible | Index 19,22 re-evaluado con lm-eval | Apache 2.0 | Hugging Face |
| Run interno 70B (sin publicar) | Mismo número de parámetros, entrenado con 70B tokens | No disponible | Index 19,80 | No publicado | No disponible |
| Otros modelos de ~150M | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

La model card no incluye comparativas frente a familias externas como SmolLM2 u otros SLMs de tamaño similar; solo compara contra su versión anterior y el run interno no publicado.

## Limitaciones y advertencias

- El modelo requiere `trust_remote_code=True`; cargarlo sin el código custom pasa las comprobaciones de forma pero puntúa a nivel de azar, un fallo silencioso en producción.
- Contexto muy corto (2048 tokens): inadecuado para conversaciones multi-turno largas, RAG con muchos documentos o código de archivos extensos.
- Métricas absolutas bajas: ARC-Challenge 28,58 está solo 3,6 puntos por encima del suelo de azar del 25%; HellaSwag 36,76 y PIQA 65,67 indican capacidad de sentido común limitada. Es un modelo de investigación, no un asistente general.
- Riesgo de alucinación alto por el tamaño y el volumen de entrenamiento (50B tokens).
- Idiomas soportados no declarados; los datasets son predominantemente en inglés, por lo que el rendimiento en castellano no está garantizado.
- La puntuación del Index depende de la versión del leaderboard: 19,99 con la fórmula histórica y 17,16 con ArithMark-4, lo que puede generar confusión al comparar cifras de distintas fechas.
- Sesgos conocidos no documentados en la información disponible, pero esperables en cualquier modelo entrenado desde cero sobre corpus web filtrados.
- Licencia Apache 2.0 permite uso comercial sin restricciones destacadas, pero no hay declaración de uso responsable ni evaluación de seguridad publicada.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/bench-labs__cagliostro-v2
- Paper Exclusive Self Attention: https://arxiv.org/abs/2603.09078
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset mlfoundations/dclm-baseline-1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Imágenes de la model card referenciadas pero sin URL directa: leaderboard.png, components.png, index_curve.png, ablations.png (alojadas en el repositorio del modelo)
