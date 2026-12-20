# sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

`sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r1` es un checkpoint experimental de ajuste fino por LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native preference tuning" (RFT-SFT) centrado en el idioma min (minangkabau, Indonesia). El modelo busca mejorar el rendimiento aritmético en ese idioma de bajos recursos sin degradar en exceso el rendimiento en inglés, tarea evaluada con el benchmark GSM8K.

El entrenamiento se realizó sobre el dataset `sanggusti/gsm8k-min-rft` (427 filas, revisión fijada) con LoRA de rango 16 y `lora_alpha` 32 sobre todos los módulos lineales, durante 3 épocas. El resultado principal reportado es una mejora de +8,64 puntos porcentuales en exactitud sobre el modelo base en el conjunto nativo `min` (0,3639 frente a 0,2775), a costa de una caída de -3,64 puntos en inglés (0,7544 frente a 0,7908).

Se trata de un artefacto de investigación, no de un modelo listo para producción. Su interés radica en documentar el compromiso entre especialización lingüística y olvido catastrófico en modelos pequeños (2B) ajustados con datos escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; tipo `qwen3_5_text` segun tags) |
| Parametros totales | no disponible (recuento sin verificar; no inferir de pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | min (minangkabau); evaluación también en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de aproximadamente 2.000 millones de parámetros según la nomenclatura del modelo base. Sobre él se aplicó un ajuste fino con LoRA de rango 16, `lora_alpha` 32, `lora_dropout` 0,05 y módulos objetivo en todas las proyecciones lineales (`k_proj`, `q_proj`, `v_proj`, `o_proj`, `out_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones específicas de la arquitectura Qwen3.5 como `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`). El entrenamiento usó 3 épocas, batch size 4, tasa de aprendizaje 0,0002 con scheduler coseno, `warmup_ratio` 0,03, `weight_decay` 0,0 y `max_grad_norm` 1,0. Se entrenó con `train_on_inputs=True`.

El método se denomina RFT-SFT (rejection fine-tuning seguido de supervisión) dentro de un estudio de "native preference tuning". Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft` (427 filas, cobertura 0,427). No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de su tamaño. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional en el idioma min (minangkabau).
- Resolución de problemas aritméticos de tipo GSM8K en min y en inglés.
- Razonamiento numérico de varios pasos (implícito en la tarea GSM8K).
- Evaluación con decodificación determinista (temperatura 0,0, máximo 2048 tokens) según la model card.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada: el estudio evalúa inglés como comprobación de olvido y min como idioma objetivo; no hay evidencia de otros idiomas.

## Casos de uso

- Investigación sobre ajuste fino en idiomas de bajos recursos: el checkpoint sirve como referencia reproducible para estudiar el compromiso entre especialización en min y olvido en inglés, con métricas y revisiones de dataset fijadas.
- Evaluación de técnicas LoRA en modelos de 2B: los hiperparámetros documentados permiten replicar el experimento y comparar variantes (por ejemplo, el re-instantiation `pro1`).
- Generación de problemas aritméticos educativos en min: el modelo puede producir soluciones paso a paso para ejercicios escolares en ese idioma, aunque con exactitud moderada (~36 %).
- Punto de partida para ajustes posteriores: al estar en formato safetensors y con licencia MIT, puede servir como base para nuevos experimentos de fine-tuning en min.
- Análisis de olvido catastrófico: útil para medir cuánto se degrada el rendimiento en inglés tras un ajuste específico en un idioma de bajos recursos.
- Docencia y divulgación sobre preference tuning: el repositorio incluye configuraciones de serie, pines de datos y exportaciones de evaluación que facilitan explicar el flujo completo.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %. La referencia base es el modelo base evaluado en el mismo split; delta en puntos de exactitud.

| Eval | Condición | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés (comprobación de olvido) | 0,7544 [0,730; 0,777] | 1319 | 0,7908 | -3,64 |
| min | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,3639 [0,338; 0,390] | 1319 | 0,2775 | +8,64 |
| min (pro1) | Nativo sobre la re-instantiation pro1 | 0,3336 [0,309; 0,359] | 1319 | 0,2418 | +9,17 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, lo que orienta sobre el orden de magnitud de los pesos, pero no se debe inferir VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye en formato transformers (safetensors) y es compatible con endpoints según los tags; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA RFT-SFT) | ~2B (base) | no disponible | 0,3639 (GSM8K min) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | 0,2775 (GSM8K min) | no disponible en la información | Hugging Face |
| Alternativas de ajuste en min | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica que es un "research artifact" y remite a los informes del estudio para el alcance.
- Exactitud moderada: incluso tras el ajuste, la exactitud en GSM8K min es del 36,39 %, insuficiente para uso educativo o de producción sin supervisión.
- Olvido en inglés: se observa una caída de -3,64 puntos en la comprobación de regresión en inglés, lo que evidencia olvido catastrófico parcial.
- Datos de entrenamiento escasos: solo 427 filas, con cobertura 0,427, lo que limita la generalización.
- Idiomas: solo se documenta min; no hay evidencia de soporte para otros idiomas.
- Sin datos de contexto, cuantización ni hardware: no se puede planificar despliegue sin medir previamente.
- Licencia MIT: permite uso comercial, pero al ser un artefacto de investigación no se garantiza idoneidad para producción.
- Riesgo de alucinación: no se documenta explícitamente, pero es esperable en un modelo de 2B ajustado con datos escasos en tareas aritméticas de varios pasos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación min pro1: https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
- Dataset de evaluación inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
