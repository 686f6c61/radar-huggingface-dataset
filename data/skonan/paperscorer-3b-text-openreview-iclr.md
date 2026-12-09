# skonan/PaperScorer-3B-Text-OpenReview-ICLR

## Resumen

PaperScorer-3B-Text-OpenReview-ICLR es un ajuste fino por supervisión (SFT) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario skonan y vinculado al proyecto PaperScorer del laboratorio zlab-princeton. Su propósito es predecir el veredicto de aceptación o rechazo de artículos académicos enviados a ICLR, a partir del texto completo del manuscrito, emulando el criterio de revisión de dicha conferencia. El modelo resuelve un problema concreto de investigación: la estimación automática de probabilidades de aceptación en revisión por pares, útil para estudiar sesgos del proceso y para herramientas de asistencia a autores.

Técnicamente es un transformer denso de 3.085.938.688 parámetros (3B), heredado de la arquitectura Qwen2.5, con una ventana de contexto de entrenamiento de 24.480 tokens (cutoff_len), lo que permite procesar artículos completos en una sola pasada. Se entrenó sobre el conjunto iclr-21k con un split equilibrado 85/5/10 y cuatro épocas completas, alcanzando el checkpoint del paso 2644.

La relevancia actual radica en su enfoque de calibración explícita: el modelo no solo emite una decisión binaria, sino que expone la log-odds de la decisión y una fórmula de escalado por temperatura (τ = 1.570) con término de tasa base (π = 0.306) para convertir esa evidencia en una probabilidad calibrada de aceptación. Es un caso poco habitual de modelo pequeño con metodología de calibración publicada y verificable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), ajuste fino SFT |
| Parámetros totales | 3.085.938.688 (3B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 24.480 tokens (cutoff_len de entrenamiento) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Framework de entrenamiento | LLaMA-Factory + FSDP2 |
| Dataset de entrenamiento | iclr-21k (split equilibrado 85/5/10) |
| Checkpoint | Paso 2644, fin de época 4 de 4 |
| Tamaño del repositorio | 13,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso con atención estándar y RoPE, y se ajusta mediante supervisión completa (SFT) con LLaMA-Factory sobre FSDP2. No se trata de un MoE ni de una arquitectura híbrida: es un transformer clásico de 3B parámetros. El entrenamiento utiliza conversaciones de tres turnos en formato sharegpt (system, human, gpt), donde el system prompt es idéntico en los ocho modelos de la familia PaperScorer y el preámbulo de usuario varía según el dominio de entrenamiento (en este caso, ICLR).

Los hiperparámetros documentados son: learning rate 1e-6, scheduler cosine_then_constant con decay_ratio 0.75 y min_lr_rate 0.001, batch size 32, cutoff_len 24.480 y cuatro épocas sobre iclr-21k (aproximadamente 21.000 ejemplos, 5.296 pasos totales, checkpoint en el paso 2.644). No se menciona RLHF ni DPO; es SFT puro. La innovación destacable no está en la arquitectura sino en el protocolo de calibración: el modelo emite la log-odds ℓ = logprob(Accept) − logprob(Reject) en el token de decisión, y la probabilidad calibrada se obtiene como p_accept = σ(ℓ/τ + log(π/(1−π))) con τ = 1.570 y π = 0.306. La decisión binaria se mantiene invariante: acepta si ℓ ≥ 0, equivalente a p_accept ≥ π.

## Capacidades

- Clasificación binaria de artículos académicos en Accept/Reject con formato de respuesta `\boxed{Accept}` o `\boxed{Reject}`.
- Emisión de log-odds de decisión en el token de decisión, lo que permite extraer probabilidades calibradas.
- Procesamiento de artículos completos en una sola pasada gracias a la ventana de 24.480 tokens.
- Acepta entrada en markdown (cuerpo del artículo) y también PDF o directorio LaTeX a través del orquestador PaperScorer.
- Integración con API OpenAI-compatible mediante vLLM (`vllm serve`).
- Soporte de servidor FastAPI con endpoints `/submit`, `/submit_latex` y `/submit_arxiv` en el orquestador.
- Capacidad de calibración a distintas tasas de aceptación de conferencia mediante el parámetro π.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio en esta variante de texto.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Predicción de veredicto para autores antes de enviar: el modelo procesa el artículo completo (hasta 24.480 tokens) y devuelve una probabilidad calibrada de aceptación en ICLR, permitiendo priorizar revisiones internas antes del envío.
- Estudio de sesgos en revisión por pares: al aplicar el modelo a corpus históricos, se pueden analizar patrones de decisión y comparar con veredictos reales, usando la calibración por tasa base para ajustar a la distribución del venue.
- Herramienta de triaje editorial: un comité puede usar el modelo para estimar la probabilidad de aceptación de envíos y detectar artículos con evidencia fuerte de rechazo o aceptación, priorizando la asignación de revisores.
- Integración en pipelines de investigación reproducible: el orquestador PaperScorer permite enviar PDFs anonimizados o directorios LaTeX vía API, lo que facilita experimentos a escala sobre conjuntos de artículos.
- Análisis de sensibilidad a la tasa de aceptación: con la fórmula de calibración se puede recalcular la probabilidad para venues con distintas tasas (por ejemplo, π = 0.25), útil para comparar la dificultad relativa de conferencias.
- Despliegue en infraestructura modesta: al ser un modelo de 3B, puede servirse con vLLM en una GPU consumer o de gama media, lo que abarata experimentos académicos frente a modelos de 7B o superiores.
- Componente de un sistema de asistencia a revisores: combinado con el servidor FastAPI, puede ofrecer una estimación cuantitativa previa que el revisor humano contraste con su propio juicio.

## Benchmarks y rendimiento

Resultados en distribución sobre `iclr-balanced-test` (artículos de 2025/26), con decisión tomada por el propio modelo (ℓ ≥ 0, sin umbral ajustado):

| n_test | Accuracy | AUC | pA (tasa predicha de aceptación) | A_rec (recall aceptación) | R_rec (recall rechazo) |
|---|---|---|---|---|---|
| 1667 | 67,1% | 0,718 | 55% | 72,4% | 61,7% |

Calibración (error de calibración esperado, 10 bins):

| Conjunto | ECE sin término de tasa base | ECE con término de tasa base |
|---|---|---|
| iclr-balanced-test (π = 0,5) | 0,047 | 0,038 |
| Split natural de ICLR | 0,155 | 0,026 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6-7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 8-10 GB con contexto largo.
- En cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se documentan cuantizaciones oficiales para este modelo.
- GPU recomendadas: A100, H100 o L40S para producción con contexto completo; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8-12 GB de VRAM para contexto largo en precisión completa, y en 6-8 GB con cuantización.
- Opciones de despliegue: vLLM (documentado por el autor, con `--gpu-memory-utilization 0.85`), servidor FastAPI del orquestador PaperScorer, y potencialmente llama.cpp u Ollama si se generan cuantizaciones GGUF (no documentadas).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaperScorer-3B-Text-OpenReview-ICLR | 3B | 24.480 | Predicción Accept/Reject ICLR | other | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3B | 32.768 (típico de la familia) | Instrucción general | Apache 2.0 (según familia Qwen) | Hugging Face |
| PaperScorer 7B (variante de la familia) | 7B | No disponible | Predicción Accept/Reject | other | Hugging Face (familia PaperScorer) |

La comparación con el modelo base es relevante porque este ajuste fino especializa un modelo de instrucción general en una tarea de clasificación binaria con calibración. La variante de 7B de la misma familia existe según la model card, pero sus especificaciones detalladas no están disponibles en la información proporcionada. No se conocen otros modelos públicos directamente comparables en la tarea de predicción de veredictos ICLR.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para ICLR y sobre el dataset iclr-21k; su generalización a otras conferencias o dominios no está validada.
- Solo soporta inglés; artículos en otros idiomas quedan fuera de su ámbito.
- Riesgo de alucinación y de sobreajuste a patrones superficiales del corpus de entrenamiento; la accuracy del 67,1% implica un margen de error considerable.
- La licencia es "other" y no se detallan los términos exactos; es imprescindible revisar las condiciones antes de un uso comercial.
- La asimetría de tamaño de entrenamiento respecto a variantes entrenadas con arXiv (brecha de ~3× en datos) invalida comparaciones directas sin ajustar por ese factor.
- La calibración depende de la tasa de aceptación π del venue; usar un π incorrecto produce probabilidades mal calibradas, aunque no altera la decisión binaria.
- El modelo no sustituye la revisión por pares humana; debe usarse como señal auxiliar y no como criterio de decisión editorial.
- No se documentan cuantizaciones oficiales ni resultados de latencia/throughput, lo que limita la planificación de despliegues en producción.
- El checkpoint corresponde al fin de la época 4; no se reportan métricas de validación por época ni curvas de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skonan/PaperScorer-3B-Text-OpenReview-ICLR
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio del orquestador PaperScorer: https://github.com/zlab-princeton/PaperScorer
- Documentación de LLaMA-Factory (framework de entrenamiento): no disponible en la información proporcionada
- Paper asociado (sección de calibración, Tabla I.1): no disponible el enlace directo en la información proporcionada
