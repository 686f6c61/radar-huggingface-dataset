# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-sft-r4` es un checkpoint de ajuste fino por LoRA publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste por preferencias nativas (native-preference-tuning) centrado en el idioma `su` (sundanes), un idioma de bajos recursos dentro del conjunto de lenguas indonesias. El entrenamiento combina RFT (rejection fine-tuning) y SFT sobre un subconjunto de 390 filas del dataset `sanggusti/gsm8k-su-rft`, con semilla 44.

El modelo resuelve un problema concreto de investigación: medir hasta qué punto un ajuste fino ligero (LoRA, r=16) sobre un modelo pequeño de 2B parámetros puede mejorar el rendimiento aritmético en un idioma de bajos recursos sin degradar significativamente el rendimiento en inglés. Los resultados del autor muestran una mejora de +3,11 puntos en precisión nativa en `su` (de 0,2441 a 0,2752) con una pérdida de -1,52 puntos en la comprobación de regresión en inglés (de 0,7908 a 0,7756).

Es relevante como artefacto reproducible de investigación sobre adaptación multilingüe eficiente en parámetros, con hiperparámetros, revisiones de datos y evaluaciones documentadas de forma explícita. No está pensado como modelo de producción, sino como evidencia empírica de una metodología de ajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según `qwen3_5_text` en los tags) |
| Parámetros totales | 2B (modelo base Qwen/Qwen3.5-2B); adaptador LoRA con r=16, alpha=32 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | `su` (sundanes) como idioma de entrenamiento; el modelo base es multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-2B, un transformer de 2B parámetros. El ajuste se realizó con la técnica RFT-SFT (rejection fine-tuning seguido de supervisión fina) sobre 390 filas del dataset `sanggusti/gsm8k-su-rft` en su revisión `aea949aa550a4a515552406caf98c40807848b02`, con una cobertura de 0,390. La configuración LoRA usa r=16, alpha=32, dropout de 0,05 y módulos lineales completos, incluyendo proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`) y de MLP (`gate_proj`, `up_proj`, `down_proj`, `out_proj`), lo que indica que el modelo base emplea mecanismos de atención con proyecciones adicionales propias de la familia Qwen3.5.

Los hiperparámetros documentados incluyen batch_size=4, learning_rate=2e-4, 3 épocas, scheduler coseno con 0,5 ciclos, warmup_ratio=0,03, max_grad_norm=1,0, weight_decay=0,0 y `train_on_inputs=True`. La evaluación se realizó con el scorer `numeric_match_locale`, decodificación con temperatura 0,0 y máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las 390 filas indicadas.

## Capacidades

- Generación de texto y razonamiento aritmético en el dominio de GSM8K (problemas matemáticos de nivel escolar).
- Resolución de problemas matemáticos en sundanes (`su`), idioma de bajos recursos.
- Capacidad multilingüe heredada del modelo base Qwen/Qwen3.5-2B, con regresión medida en inglés.
- Ajuste por instrucciones y formato conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación sobre adaptación multilingüe eficiente: el checkpoint sirve como evidencia reproducible de que un LoRA de r=16 sobre un modelo de 2B mejora +3,11 puntos en `su` con una pérdida de -1,52 puntos en inglés, útil para estudios comparativos de métodos de ajuste en idiomas de bajos recursos.
- Evaluación de técnicas RFT-SFT: los hiperparámetros, revisiones de datos y particiones de evaluación están documentados, lo que permite reproducir o contrastar la metodología en otros idiomas de bajos recursos.
- Punto de partida para ajuste adicional en sundanes: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede servir como inicialización para experimentos posteriores en tareas aritméticas o de razonamiento en `su`.
- Análisis de olvido catastrófico (catastrophic forgetting): la comprobación de regresión en inglés (0,7756 frente a 0,7908 del base) permite estudiar el equilibrio entre mejora en el idioma objetivo y degradación en el idioma original.
- Prototipado de asistentes matemáticos en sundanes: con una precisión del 27,52 % en el conjunto de evaluación nativo, es adecuado para demostraciones de investigación, no para uso en producción.
- Benchmarking de modelos pequeños multilingües: permite comparar el efecto de LoRA frente a ajuste completo en modelos de 2B parámetros sobre tareas GSM8K traducidas.

## Benchmarks y rendimiento

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (comprobación de olvido) | 0,7756 [0,752; 0,797] | 1319 | 0,7908 | -1,52 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,2752 [0,252; 0,300] | 1319 | 0,2441 | +3,11 | `sanggusti/gsm8k-su@f1708e79` |
| su (pro1) | Nativo sobre la reinstanciación pro1 | 0,2472 [0,225; 0,271] | 1319 | 0,2100 | +3,71 | `sanggusti/gsm8k-su-pro1@3dfc5940` |

Los intervalos son Wilson al 95 %. El scorer empleado es `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens. La referencia base es el modelo Qwen/Qwen3.5-2B fijado y evaluado sobre la misma partición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 3,9 GB, lo que da una referencia aproximada del espacio en disco de los pesos en safetensors, pero no se documenta el consumo en VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo base es de 2B parámetros, pero no se documenta la huella de memoria ni el formato de carga del adaptador.
- Opciones de despliegue: transformers (librería declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, pero no se detallan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-sft-r4 | 2B (LoRA r=16) | No disponible | 0,2752 en `su`; 0,7756 en `en` | MIT | Hugging Face (130 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,2441 en `su`; 0,7908 en `en` | No disponible en la información | Hugging Face |
| Alternativas de 2B para idiomas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la única comparación documentada es frente al modelo base Qwen/Qwen3.5-2B.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está validado para producción.
- Precisión baja en el idioma objetivo: 0,2752 en `su` y 0,2472 en la reinstanciación pro1, lo que limita su uso en aplicaciones reales.
- Olvido en inglés: la regresión de -1,52 puntos en la comprobación en inglés indica cierta degradación de capacidades del modelo base.
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no documentado; al ser un modelo de 2B parámetros entrenado con 390 filas, el riesgo en tareas fuera de dominio es previsiblemente alto, pero no hay datos específicos.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el entrenamiento se limita al idioma `su` y a la tarea GSM8K.
- Restricciones de licencia: licencia MIT, que permite uso comercial, aunque el modelo base Qwen/Qwen3.5-2B tiene su propia licencia no detallada en la información disponible.
- Caveat de producción: el adaptador LoRA debe cargarse junto con el modelo base; no se documenta el procedimiento de fusión ni de cuantización para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación en `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación pro1: https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
