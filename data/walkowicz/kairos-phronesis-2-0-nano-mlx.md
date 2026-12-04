# Walkowicz/kairos-phronesis-2.0-nano-mlx

## Resumen

Kairos Phronesis 2.0 Nano es un ajuste fino (finetune) del modelo base IFM/K2-Horizon-0.9B, desarrollado por el usuario Walkowicz y distribuido en formato nativo para Apple Silicon mediante la librería MLX. Con 1.080 millones de parámetros, el modelo se posiciona como un "modelo de decisión" orientado a tareas de razonamiento de sistema uno, calibración y abstención activa, no como un generador de texto de propósito general. Su relevancia radica en que aplica un pipeline de entrenamiento poco habitual en modelos de este tamaño: SFT contrastivo seguido de GRPO con RLVR (refuerzo con recompensa verificable) y un proceso explícito de calibración.

El modelo se distribuye en tres variantes de precisión (bf16, 8bit y 5bit) con cuantización afín de grupo g=64, y está pensado para ejecutarse localmente en chips de la serie M de Apple. Es bilingüe inglés y portugués de Brasil, con una proporción declarada de 50/50 en el entrenamiento sin destilación de datos. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La propuesta diferencial es el llamado "decision index" y el benchmark propio DecisionBench, que miden la capacidad del modelo para tomar decisiones calibradas y abstenerse cuando corresponde, en lugar de maximizar la fluidez del texto generado. Esto lo sitúa en una categoría distinta a la de los modelos conversacionales al uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de IFM/K2-Horizon-0.9B); detalles internos no disponibles |
| Parámetros totales | 1.080 millones (1.08B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16, 8-bit afín (g=64), 5-bit afín (g=64) |
| Idiomas soportados | Inglés (en) y portugués de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); existe edición GGUF/Ollama en repo separado |

## Arquitectura y entrenamiento

El modelo parte del checkpoint IFM/K2-Horizon-0.9B y se ajusta mediante un pipeline declarado de tres fases: SFT contrastivo, GRPO con RLVR (recompensa verificable) y calibración posterior. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención ni tipo de tokenizador), por lo que esos datos deben considerarse no disponibles. Tampoco se especifica el volumen de tokens de entrenamiento ni la composición exacta del dataset, aunque se menciona que el entrenamiento es bilingüe 50/50 EN/PT-BR y "zero-distillation", es decir, sin destilar de un modelo mayor.

La innovación técnica destacable es el uso de GRPO con recompensas verificables para optimizar decisiones discretas (incluida la abstención), junto con un proceso de calibración que se refleja en métricas como ECE (error de calibración esperado) y NLL. La exportación a MLX emplea cuantización afín de grupo g=64 con paridad de dequantización verificada: coseno medio de 0.999595 para 8-bit y 0.998503 para 5-bit, lo que indica que la pérdida por cuantización es mínima.

## Capacidades

- Generación de texto bilingüe inglés/portugués de Brasil.
- Toma de decisiones calibrada con índice de decisión (decision index) explícito.
- Abstención activa: el modelo puede declinar responder cuando la confianza es baja, con una tasa declarada de 6/14 en el conjunto de abstención de Gauntlet 2.0.
- Salida estructurada en JSON con una tasa declarada del 88% en Gauntlet 2.0.
- Razonamiento de sistema uno (respuestas rápidas y directas, sin cadena de pensamiento extendida).
- Manejo de pares de casos "twins" (variantes casi idénticas con decisión distinta), con 5/7 aciertos declarados.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Clasificación y enrutamiento de decisiones en pipelines: el modelo puede actuar como clasificador binario o multiclase con salida JSON, aprovechando su calibración para umbralizar decisiones con confianza explícita.
- Moderación con abstención: en lugar de forzar una etiqueta, el modelo puede abstenerse ante casos ambiguos, lo que reduce falsos positivos en sistemas de revisión de contenido.
- Asistentes locales en Mac: al ejecutarse en MLX sobre Apple Silicon con 741 MB en 5-bit, encaja en portátiles para tareas de decisión offline sin conexión.
- Evaluación de pares contrafactuales: su entrenamiento con casos "twins" lo hace adecuado para detectar diferencias sutiles entre dos entradas casi idénticas, por ejemplo en control de calidad de datos.
- Soporte a atención al cliente en portugués de Brasil: puede clasificar y decidir la siguiente acción en conversaciones, aunque no está pensado para diálogo largo.
- Investigación en calibración y RLVR: sirve como banco de pruebas pequeño y reproducible para estudiar abstención y recompensas verificables en modelos de menos de 2B.
- Filtrado previo en sistemas RAG: decidir si una consulta requiere recuperación externa o puede responderse con conocimiento interno, con abstención cuando la evidencia es insuficiente.

## Benchmarks y rendimiento

| Benchmark | Resultado declarado |
|---|---|
| 14-Task DI Public Probe | 48.19 (+23.62 sobre línea base) |
| 5-Task DI | 39.53 |
| Unseen DI | 34.20 |
| Hanno DecisionBench | 58.84% |
| ECE (calibración) | 0.1117 |
| NLL | 1.4431 |
| Gauntlet 2.0 (80 casos) | 60.00% |
| Gauntlet 2.0 JSON válido | 88% |
| Twins | 5/7 |
| Abstención | 6/14 |
| Paridad dequant 8-bit (coseno) | 0.999595 |
| Paridad dequant 5-bit (coseno) | 0.998503 |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores provienen de benchmarks propios del autor y no son directamente comparables con métricas convencionales.

## Requisitos de hardware

- VRAM/memoria unificada: 741.51 MB en 5-bit y 1145.83 MB en 8-bit; bf16 no se cuantifica en la tabla pero el repo completo ocupa 4.0 GB.
- GPU recomendadas: chips Apple Silicon M1, M2, M3 y M4; el autor recomienda 8-16 GB de memoria unificada para 5-bit y 16 GB o más para 8-bit.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no está empaquetado para CUDA en este repo (existe edición GGUF/Ollama separada).
- Opciones de despliegue: mlx-lm como librería principal; la edición GGUF permite llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Phronesis 2.0 Nano | 1.08B | No disponible | Decisión y calibración | Apache 2.0 | MLX y GGUF |
| IFM/K2-Horizon-0.9B (base) | 0.9B | No disponible | Generación de texto | No disponible | Hugging Face |
| Modelos de decisión pequeños (p. ej. clasificadores fine-tuned) | <2B | Variable | Clasificación | Variable | Variable |

No se dispone de información sobre benchmarks comparativos con alternativas de la misma categoría, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo de nicho: no es un generador conversacional general; su uso fuera de tareas de decisión puede dar resultados pobres.
- Idiomas limitados a inglés y portugués de Brasil; no se declara soporte de castellano.
- Longitud de contexto no documentada, lo que impide planificar usos con ventanas largas.
- Los benchmarks son propios del autor (DecisionBench, Gauntlet 2.0) y no han sido validados de forma independiente.
- Riesgo de alucinación inherente a modelos pequeños; la abstención mitiga pero no elimina el problema.
- Sesgos no documentados; al entrenarse con datos bilingües EN/PT-BR puede heredar sesgos de esas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de validación externa desaconseja desplegarlo en producción crítica sin evaluación propia.
- El repo MLX está orientado exclusivamente a Apple Silicon; para otros entornos hay que acudir a la edición GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano-mlx
- Edición GGUF/Ollama: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano
- Benchmark completo (BENCHMARK.md): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano-mlx/blob/main/BENCHMARK.md
- Dataset card (DATASET_CARD.md): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano-mlx/blob/main/DATASET_CARD.md
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
