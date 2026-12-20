# sanggusti/dev-gsm8k-min-grpo-500-r1

## Resumen

`dev-gsm8k-min-grpo-500-r1` es un checkpoint de ajuste fino mediante LoRA y GRPO sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de preference tuning nativo. El modelo está orientado a razonamiento matemático en idioma minangkabau (`min`), una lengua regional de Indonesia, y se enmarca en una línea de investigación sobre modelos de bajo recurso. Se trata de un checkpoint de desarrollo (pilot/smoke run) fuera del registro oficial del estudio, no un modelo listo para producción.

El modelo hereda la arquitectura Qwen3.5-2B (transformer denso de aproximadamente 2.000 millones de parámetros) y aplica adaptadores LoRA con rango 16 y alpha 32 sobre módulos de atención y MLP. Su relevancia radica en que documenta un experimento reproducible de ajuste con GRPO para tareas GSM8K en una lengua con escasos recursos, con métricas de evaluación reportadas en `min` y en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-2B) con adaptadores LoRA |
| Parametros totales | No disponible (base Qwen3.5-2B, ~2B según nomenclatura) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | Minangkabau (`min`), ingles (evaluado), multilingue heredado de Qwen3.5-2B |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de la familia Qwen 3.5. Sobre la base se aplicó un ajuste fino con adaptadores LoRA configurados con `lora_r=16`, `lora_alpha=32` y `lora_dropout=0.05`, apuntando a los módulos `gate_proj`, `k_proj`, `out_proj`, `down_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_b`, `up_proj`, `in_proj_z`, `in_proj_a` y `q_proj`. El método de optimización es GRPO (Group Relative Policy Optimization), una variante de RL usada habitualmente para reforzar razonamiento paso a paso con recompensas verificables.

Los datos de entrenamiento no están registrados en el repositorio para esta ejecución. El autor indica que se trata de un checkpoint de desarrollo (pilot/smoke run) y que los hiperparámetros más allá de la configuración del adaptador no están documentados. La evaluación se realizó con el scorer `numeric_match_locale` sobre conjuntos GSM8K en `min` y `en`, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto y razonamiento matemático en minangkabau y en inglés.
- Resolución de problemas aritméticos de tipo GSM8K (problemas de primaria multi-paso).
- Capacidad multilingüe heredada del modelo base Qwen3.5-2B.
- Ajuste específico para preferencias de razonamiento mediante GRPO.
- No se ha documentado soporte de tool calling, function calling, agentes o visión en este checkpoint.

## Casos de uso

- Investigación en modelos de bajo recurso: el checkpoint sirve como referencia reproducible para experimentos de RL con GRPO sobre lenguas con pocos datos, permitiendo comparar configuraciones de LoRA y recompensas.
- Evaluación de razonamiento matemático en minangkabau: útil para medir el impacto del ajuste en una lengua regional sobre tareas GSM8K, con métricas ya reportadas (28,66 % de precisión en `min`).
- Estudio de transferencia lingüística: permite analizar cómo el ajuste en una lengua de bajo recurso afecta el rendimiento en inglés (78,92 % en la evaluación reportada).
- Prototipado de pipelines de preference tuning: el repositorio documenta hiperparámetros de LoRA y el flujo de evaluación, sirviendo como plantilla para otros experimentos.
- Análisis de degradación en checkpoint de desarrollo: útil para estudiar qué ocurre cuando se entrena con datos no registrados y sin referencia base.
- Docencia y formación: ejemplo práctico de ajuste fino con LoRA + GRPO sobre un modelo de 2B, adecuado para laboratorios de aprendizaje.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,2866 [0,263; 0,312] | 1319 | ? | ? |
| en | dev eval (fuera de la matriz) | 0,7892 [0,766; 0,810] | 1319 | ? | ? |

Los intervalos son de Wilson al 95 %. No hay referencia base disponible para calcular el delta.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, lo que sugiere pesos en fp16/bf16 del modelo base más adaptadores.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (~2B), cabría en GPUs consumer como RTX 3060 12 GB o superiores en cuantización, pero no hay datos confirmados en la ficha.
- Opciones de despliegue: compatible con `transformers` (librería declarada) y `endpoints_compatible`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dev-gsm8k-min-grpo-500-r1 | ~2B (base Qwen3.5-2B) | no disponible | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | no disponible | Hugging Face |
| Otros checkpoints GSM8K de bajo recurso | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): no está pensado para producción.
- Datos de entrenamiento no registrados en el repositorio, lo que impide auditar la composición del dataset.
- Hiperparámetros más allá de la configuración LoRA no documentados.
- No hay referencia base para interpretar los deltas de rendimiento.
- Precisión en minangkabau baja (28,66 %), lo que limita su uso práctico en esa lengua.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen3.5-2B, no evaluados específicamente.
- Licencia MIT: permite uso comercial, pero el estado de desarrollo y la falta de documentación desaconsejan su despliegue en producción sin validación adicional.
- Longitud de contexto no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-grpo-500-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación `min`: `sanggusti/gsm8k-min@d468efb6`
- Dataset de evaluación `en`: `sanggusti/gsm8k-en@7b1298ef`
