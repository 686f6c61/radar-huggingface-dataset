# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r2

## Resumen

`gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino (LoRA) publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste por preferencias nativo (native-preference-tuning), en la configuración de serie `s01c_language_medium`, y su objetivo es mejorar el razonamiento aritmético en balinés (`ban`), un idioma de bajos recursos.

El ajuste se realizó mediante RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) con LoRA sobre el conjunto de datos `sanggusti/gsm8k-ban-rft` (418 filas, revisión fijada). La model card reporta una mejora de +7,58 puntos de precisión en balinés respecto al modelo base (0,2585 frente a 0,1827) y una regresión de -2,65 puntos en inglés, lo que lo convierte en un artefacto de investigación útil para estudiar el equilibrio entre adaptación a idiomas de bajos recursos y olvido catastrófico.

Es relevante ahora porque documenta de forma reproducible (semilla, hiperparámetros, revisiones de dataset y evaluación con intervalos de Wilson) cómo un ajuste LoRA ligero sobre un modelo de 2B puede mejorar el rendimiento en un idioma poco representado, a costa de una pérdida medible en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Balinés (`ban`); el modelo base Qwen/Qwen3.5-2B soporta adicionalmente otros idiomas, no detallados en la ficha |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (r=16, alpha=32, dropout=0,05) aplicado sobre todos los módulos lineales del modelo base Qwen/Qwen3.5-2B, incluyendo proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), MLP (`gate_proj`, `up_proj`, `down_proj`) y módulos específicos del bloque (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`). El entrenamiento usó 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, weight decay 0,0 y `train_on_inputs=True`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-ban-rft` (revisión `a9eb6632...`, 418 filas, cobertura 0,418), un conjunto derivado de GSM8K traducido al balinés. El método es RFT-SFT: primero se generan trayectorias de rechazo y después se ajusta con supervisión. La evaluación se realizó con el scorer `numeric_match_locale`, temperatura 0,0 y máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto conversacional en balinés.
- Razonamiento aritmético de varios pasos orientado a problemas tipo GSM8K.
- Ajuste específico para el idioma `ban`, con mejora medida sobre el modelo base en esa tarea.
- Capacidad multilingüe heredada del modelo base Qwen/Qwen3.5-2B (no detallada en la ficha).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible en la información proporcionada.
- Modo de pensamiento (thinking), visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 22, hiperparámetros fijados) para estudiar cómo el RFT-SFT con LoRA afecta a un idioma con pocos datos.
- Evaluación del olvido catastrófico: la model card reporta una regresión de -2,65 puntos en inglés, por lo que el modelo es útil como caso de estudio para medir el compromiso entre adaptación y retención.
- Generación de soluciones aritméticas en balinés: para problemas de matemáticas de primaria (estilo GSM8K) en ese idioma, con una precisión de referencia del 25,85 %.
- Análisis de robustez de traducciones: la evaluación sobre la re-instanciación `pro1` (0,2411) permite medir la sensibilidad del modelo a variaciones en el corpus de evaluación.
- Línea base para comparativas de adaptadores LoRA: al ser un adaptador pequeño sobre Qwen3.5-2B, se puede comparar frente a otros adaptadores del mismo estudio (por ejemplo, otras configuraciones de serie) en igualdad de condiciones.
- Prototipado educativo de pipelines de ajuste: los hiperparámetros y revisiones de dataset documentados permiten reproducir el entrenamiento en entornos con recursos limitados.
- Evaluación de modelos pequeños en producción de bajo coste: el modelo base de 2B con adaptador LoRA es adecuado para despliegues con presupuesto de cómputo reducido, siempre que el dominio sea balinés y tareas aritméticas.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| ban | nativo (idioma de entrenamiento y evaluación coinciden) | 0,2585 [0,236; 0,283] | 1319 | 0,1827 | +7,58 |
| ban (pro1) | nativo sobre la re-instanciación pro1 | 0,2411 [0,219; 0,265] | 1319 | 0,1676 | +7,35 |
| en | regresión en inglés (comprobación de olvido) | 0,7642 [0,741; 0,786] | 1319 | 0,7908 | -2,65 |

Los intervalos son de Wilson al 95 %. El scorer es `numeric_match_locale`, con temperatura 0,0 y máximo de 2048 tokens. El delta se expresa en puntos de precisión respecto al modelo base fijado y evaluado sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir de ese dato.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el modelo está etiquetado como `endpoints_compatible` y usa la librería `transformers`; no se detallan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r2 | No disponible | No disponible | 0,2585 en balinés; 0,7642 en inglés | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,1827 en balinés; 0,7908 en inglés | No disponible en la ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada. La única comparación directa disponible es frente al modelo base Qwen/Qwen3.5-2B, que se incluye en la tabla de benchmarks.

## Limitaciones y advertencias

- Es un artefacto de investigación; el alcance está definido en los informes del estudio, no en la ficha.
- La precisión en balinés es baja en términos absolutos (0,2585), insuficiente para uso en producción sin verificación humana.
- Regresión documentada de -2,65 puntos en inglés respecto al modelo base (olvido catastrófico parcial).
- El conjunto de entrenamiento tiene solo 418 filas, lo que limita la generalización.
- La evaluación se realizó con un único scorer (`numeric_match_locale`), temperatura 0,0 y máximo de 2048 tokens; no se reportan otras métricas.
- No se detallan sesgos conocidos ni riesgos de alucinación específicos en la información disponible.
- La licencia es MIT, lo que permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- El recuento de parámetros no está verificado; no se deben inferir requisitos de VRAM a partir del tamaño del repo.
- No se dispone de información sobre tool calling, agentes, modo de pensamiento ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft
- Dataset de evaluación (balinés): https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluación (balinés, pro1): https://huggingface.co/datasets/sanggusti/gsm8k-ban-pro1
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
