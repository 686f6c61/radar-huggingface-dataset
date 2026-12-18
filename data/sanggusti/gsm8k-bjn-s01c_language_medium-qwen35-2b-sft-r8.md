# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r8` es un adaptador LoRA de ajuste fino supervisado (SFT) derivado del estudio de ajuste fino con preferencias nativas del autor `sanggusti`. Se construye sobre el modelo base `Qwen/Qwen3.5-2B` y se entrena sobre el conjunto `sanggusti/gsm8k-bjn-rft` (529 filas) para mejorar el razonamiento aritmético en bjn (banjar), una lengua de Indonesia con recursos limitados.

El checkpoint se enmarca en el estudio `s01c_language_medium` con semilla 88, y su objetivo es evaluar si el ajuste fino con LoRA sobre un modelo de 2B de parámetros mejora la precisión en tareas GSM8K en un idioma de bajos recursos sin degradar el rendimiento en inglés. Los resultados reportados muestran una mejora de +6,44 puntos de precisión en bjn nativo (0,4094 frente a 0,3450 del base) y +7,73 puntos en la re-instantación `pro1`, manteniendo intacta la precisión en inglés (0,7908 en ambos casos).

Es relevante porque documenta de forma reproducible una receta de ajuste fino para lenguas minoritarias, con hiperparámetros, revisiones de dataset fijadas y evaluaciones con intervalos de confianza de Wilson, lo que facilita la replicación y el análisis de olvido catastrófico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | No disponible (modelo base Qwen3.5-2B; el adaptador LoRA tiene r=16, alpha=32) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | bjn (banjar), con evaluación de regresión en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout=0,05) aplicado sobre `Qwen/Qwen3.5-2B`, con módulos entrenables `all-linear` que cubren las proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `gate_proj`, `down_proj`, `out_proj`, y proyecciones específicas del bloque lineal `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`). El entrenamiento se realiza con SFT sobre 529 filas del dataset `sanggusti/gsm8k-bjn-rft` (revisión `790e4430`), con `batch_size=4`, `learning_rate=2e-4`, 3 épocas, scheduler coseno con 0,5 ciclos, warmup del 3 %, `weight_decay=0` y `max_grad_norm=1.0`.

La innovación metodológica del estudio es el uso de RFT-SFT (rejection fine-tuning con SFT) y la evaluación con el scorer `numeric_match_locale` a temperatura 0,0 y `max_tokens=2048`, con intervalos de Wilson al 95 %. Se reporta también una evaluación de regresión en inglés para medir olvido catastrófico.

## Capacidades

- Generación de texto y razonamiento aritmético en bjn (banjar), orientado a problemas de tipo GSM8K.
- Resolución de problemas matemáticos de varios pasos con razonamiento numérico.
- Evaluación de regresión en inglés: mantiene el rendimiento del base (0,7908 de precisión en `gsm8k-en`).
- Formato conversacional (`conversational` en los tags).
- No se reportan capacidades de tool calling, agentes, visión ni audio en la información disponible.
- No se reporta modo de razonamiento extendido (thinking) ni etiquetas think en la model card.

## Casos de uso

- Evaluación de investigación en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible para medir el efecto de LoRA SFT sobre un modelo de 2B en bjn, con métricas y revisiones de dataset fijadas.
- Ajuste de modelos para matemáticas en banjar: puede desplegarse como base para experimentos posteriores de RLHF/DPO o para ampliar el dataset de 529 filas con más ejemplos.
- Análisis de olvido catastrófico: al mantener la precisión en inglés (0,7908), es útil como referencia para estudiar el equilibrio entre especialización lingüística y retención multilingüe.
- Prototipado de asistentes educativos en bjn: para resolver problemas aritméticos escolares en este idioma, aunque la precisión del 40,9 % limita su uso en producción sin supervisión.
- Generación de datos sintéticos: puede usarse para producir soluciones de problemas GSM8K en bjn que luego se filtren y se incorporen a datasets de entrenamiento.
- Benchmarking de adaptadores LoRA: como ejemplo de receta reproducible (hiperparámetros, semilla, revisión de datos) para comparar métodos de ajuste fino en modelos de 2B.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | nativo (train y eval coinciden) | 0,4094 [0,383; 0,436] | 1319 | 0,3450 | +6,44 |
| bjn (pro1) | nativo sobre re-instantación pro1 | 0,3935 [0,367; 0,420] | 1319 | 0,3161 | +7,73 |
| en | regresión en inglés (olvido) | 0,7908 [0,768; 0,812] | 1319 | 0,7908 | +0,00 |

Scorer `numeric_match_locale`, temperatura 0,0, `max_tokens=2048`, intervalos de Wilson al 95 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base es de 2B parámetros y el adaptador LoRA es ligero, pero no se especifican requisitos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada); no se reportan otras (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión bjn (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | Base 2B + LoRA r=16 | No disponible | 0,4094 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,3450 | No disponible | Hugging Face |
| Alternativas de ajuste fino en lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: el autor indica que la identificación de idioma (LID) está por debajo del umbral de 0,90 (`pool_exclude`).
- La precisión en bjn es del 40,9 %, insuficiente para uso en producción sin supervisión humana.
- Riesgo de alucinación en razonamiento aritmético: no se reportan métricas de calibración ni de fidelidad de las cadenas de razonamiento.
- El adaptador LoRA requiere cargar el modelo base `Qwen/Qwen3.5-2B`; no es un modelo autónomo.
- No se reportan datos de sesgo, toxicidad ni evaluación de seguridad.
- La licencia MIT se declara en la model card, pero no se especifican restricciones adicionales del modelo base.
- El tamaño del repo (3,9 GB) sugiere pesos del modelo base o artefactos adicionales; no se detalla su composición.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
