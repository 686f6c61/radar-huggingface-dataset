# smgjch/Qwen3.5-4B-Arena-AIST5050

## Resumen

Qwen3.5-4B-Arena-AIST5050 es un checkpoint de ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario smgjch como artefacto de reproducibilidad de un proyecto final del curso CUHK AIST 5050 (Optimization for Large Language Models). El modelo está especializado en una tarea muy concreta: actuar como juez de preferencias calibrado para el benchmark LLM Classification Finetuning de Kaggle, es decir, predecir qué respuesta prefiere un usuario humano entre dos candidatas.

El ajuste se realizó mediante LoRA (r=32, alpha=64) fusionado en pesos FP16, con un entrenamiento completo de 1.0 época (808 pasos de optimizador, seed=42). El checkpoint exportado incorpora una temperatura de calibración óptima (T*=0.9609) plegada en las filas de salida, además de un sesgo de clase post-hoc y una configuración de prompt dinámico de 1.408 tokens. El resultado es un modelo de 4.000 millones de parámetros (aproximadamente) orientado a clasificación conversacional y puntuación de pares de respuestas.

Su relevancia es fundamentalmente académica y de verificación empírica: permite reproducir la curva de entrenamiento completa (808/808 pasos) frente a la ejecución limitada por cuota de GPU (195/808 pasos) presentada en la competición oficial de Kaggle. No está pensado como modelo generalista de generación de texto, sino como artefacto de investigación con fines de auditoría y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer causal, con GatedDeltaNet en el solver recursivo) |
| Parametros totales | 4B (según nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt de evaluación configurado a 1.408 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint exportado en FP16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP16, untied) + config.json + tokenizer.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer causal de la familia Qwen 3.5. El ajuste fino se realizó con LoRA de rango 32 y alpha 64, posteriormente fusionado en los pesos base en precisión FP16, con embeddings de entrada y salida "untied" (no compartidos). El entrenamiento cubrió exactamente 1.0 época, equivalente a 808 pasos de optimizador con seed=42, sobre un conjunto de validación estratificado por grupos de 10 folds (fold0, N=5.748 muestras) diseñado para evitar fugas de datos.

Una innovación técnica destacable es la inclusión del archivo `qwen35_fast_ops.py`, que implementa un solver recursivo de bloques triangulares 2x2 para GatedDeltaNet con complejidad O(log₂ C), acotado incondicionalmente. Además, el checkpoint incorpora calibración post-hoc: una temperatura T*=0.9609 plegada en las filas de salida [A, B, T] (dimensiones [32, 33, 51]) y un sesgo de clase ajustado, lo que permite obtener probabilidades calibradas directamente en una sola pasada. El prompt de evaluación es dinámico, con una ventana head-tail de 1.408 tokens.

## Capacidades

- Clasificación y puntuación de preferencias entre pares de respuestas (tarea principal del ajuste).
- Predicción de probabilidad calibrada mediante temperatura y sesgo de clase incorporados.
- Razonamiento conversacional multi-turno heredado del modelo base Qwen3.5-4B.
- Generación de texto autoregresiva estándar (pipeline text-generation).
- Soporte de evaluación con Swap-TTA (test-time augmentation por intercambio de pares).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación automática de sistemas de diálogo: el modelo puntúa pares de respuestas generadas por distintos chatbots y devuelve una probabilidad calibrada de preferencia, útil para comparar versiones de un asistente sin anotación humana continua.
- Reproducción académica de experimentos: investigadores pueden cargar el checkpoint y verificar la curva de entrenamiento de 808 pasos registrada en `train_steps.jsonl` y `val_metrics.jsonl`, auditando la reproducibilidad del ajuste LoRA.
- Construcción de datasets de preferencias: el modelo actúa como juez automático para filtrar o etiquetar pares de respuestas en pipelines de RLHF/DPO, reduciendo el coste de anotación humana.
- Benchmarking de modelos generativos: integrado en pipelines de evaluación tipo arena, permite obtener métricas de LogLoss y accuracy comparables entre candidatos bajo un protocolo fijo (prompt de 1.408 tokens, Swap-TTA).
- Investigación en calibración de LLMs: el checkpoint sirve como caso de estudio de cómo plegar temperatura y sesgo de clase en los pesos para obtener probabilidades calibradas en una sola pasada.
- Docencia en optimización de LLMs: el repositorio incluye logs paso a paso y el solver GatedDeltaNet, lo que lo convierte en material didáctico para cursos sobre fine-tuning eficiente y calibración.
- Auditoría de competiciones Kaggle: permite verificar empíricamente la diferencia entre la ejecución limitada por cuota de GPU (195 pasos, LogLoss 0.91088) y la ejecución completa (808 pasos, LogLoss 0.88235).

## Benchmarks y rendimiento

Resultados de validación sobre fold0 (N=5.748, stratified group 10-fold, seed=42):

| Checkpoint (paso) | Época | LogLoss calibrado 1 pasada | LogLoss raw Swap-TTA | LogLoss calibrado Swap-TTA | Accuracy |
|---:|---:|---:|---:|---:|---:|
| 0 (precondicionado) | 0.000 | 1.02114 | 1.00804 | 1.00758 | 49.51% |
| 150 | 0.186 | 0.95123 | 0.97310 | 0.94492 | 52.97% |
| 195 (Kaggle 10h T4) | 0.241 | 0.91422 | 0.91709 | 0.91088 | 56.00% |
| 300 | 0.371 | 0.91158 | 0.91297 | 0.90520 | 56.12% |
| 450 | 0.557 | 0.90616 | 0.90655 | 0.90257 | 57.64% |
| 600 | 0.743 | 0.89146 | 0.88964 | 0.88825 | 58.16% |
| 750 | 0.928 | 0.88638 | 0.88358 | 0.88347 | 58.91% |
| 808 (exportado) | 1.000 | 0.88596 | 0.88365 | 0.88235 | 58.72% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8-9 GB para pesos (4B parámetros a 2 bytes) más overhead de activaciones y KV cache, en torno a 10-12 GB en total.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para FP16 sin cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16; en GPUs de 12-16 GB requeriría cuantización a 8 bits o 4 bits (no se proporcionan pesos GGUF en el repositorio).
- Opciones de despliegue: transformers (librería declarada en el repositorio); vLLM, TGI, llama.cpp u Ollama no están confirmados como soportados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Arena-AIST5050 | 4B | no disponible | Juez de preferencias calibrado | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Generación generalista | apache-2.0 | Hugging Face |
| Modelos juez de arena (p. ej. Prometheus, Skywork-Reward) | 7B-8B | 4K-8K típico | Evaluación de preferencias | varía | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. El modelo se distingue de su base por la calibración incorporada y la especialización en la tarea de clasificación de preferencias, pero no se han publicado métricas comparativas frente a otros jueces.

## Limitaciones y advertencias

- Especialización estrecha: el checkpoint está ajustado para una tarea concreta (juez de preferencias en el benchmark de Kaggle); su rendimiento en generación generalista puede degradarse respecto al modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente al modelo base Qwen3.5-4B; no se han publicado evaluaciones específicas de fidelidad tras el ajuste.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud máxima de contexto; el prompt de evaluación está fijado a 1.408 tokens, lo que sugiere un diseño para entradas acotadas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener términos adicionales que conviene verificar antes de producción.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes, y su propósito declarado es la verificación empírica académica; no hay evidencia de validación en entornos de producción ni de soporte activo.
- El accuracy final (58,72%) es moderado y está por debajo del mejor checkpoint intermedio (58,91% en el paso 750), lo que indica que el paso 808 no es necesariamente el óptimo para todas las métricas.

## Enlaces

- Hugging Face: https://huggingface.co/smgjch/Qwen3.5-4B-Arena-AIST5050
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Benchmark Kaggle LLM Classification Finetuning: https://www.kaggle.com/competitions/llm-classification-finetuning
