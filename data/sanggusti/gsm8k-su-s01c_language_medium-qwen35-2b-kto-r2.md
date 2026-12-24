# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r2

## Resumen
`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r2` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti. Forma parte de un estudio de ajuste de preferencias nativo en lengua sundanés (`su`), orientado a mejorar el razonamiento aritmético (GSM8K) en un idioma de bajos recursos.

El problema que aborda es la degradación del rendimiento matemático de modelos multilingües cuando se evalúan en idiomas de bajos recursos como el sundanés. El checkpoint se entrena con 345 filas del dataset `sanggusti/gsm8k-su-rft-pairs` mediante LoRA (r=16, alpha=32, todos los módulos lineales) y KTO, con 3 épocas y longitud máxima de 3072 tokens. Según la model card, la precisión en sundanés pasa de 0,2441 en el base a 0,3161 (+7,20 puntos) sin pérdida apreciable en inglés (0,7908 → 0,7998).

Es relevante como artefacto de investigación reproducible: fija revisiones de datos, hiperparámetros y evaluación con intervalos de Wilson, y demuestra que un ajuste ligero puede cerrar parte de la brecha de idioma en un modelo de 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según tag `qwen3_5_text`); adaptador LoRA sobre Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (el recuento no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la longitud máxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sondanés (`su`); evaluación adicional en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,9 GB) |

## Arquitectura y entrenamiento
El checkpoint deriva del modelo de texto Qwen/Qwen3.5-2B mediante ajuste fino con LoRA. Se entrenaron todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) con rango 16, alpha 32 y dropout 0,05. La función de pérdida fue KTO con beta 0,1, lo que implica entrenamiento con pares de preferencia (respuestas aceptadas y rechazadas) en lugar de RLHF clásico.

Hiperparámetros: batch 4 (por dispositivo 2 con acumulación 2), tasa de aprendizaje 5e-06 con scheduler coseno, 3 épocas, warmup 0,03, weight decay 0, max grad norm 1, semilla 22. Los datos son 345 filas de `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0...`), con cobertura 0,345. La evaluación se realizó con el scorer `numeric_match_locale` a temperatura 0,0 y 2048 tokens máximos.

## Capacidades
- Generación de texto conversacional (tag `conversational`).
- Razonamiento aritmético en sundanés orientado a problemas tipo GSM8K.
- Mantenimiento del rendimiento en inglés tras el ajuste (0,7998 de precisión en la evaluación de regresión).
- Ajuste por preferencias con KTO (formato de pares aceptado/rechazado).
- Capacidades de tool calling, agentes o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso
- Investigación sobre ajuste de preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (revisión de datos e hiperparámetros fijados) para estudiar cómo KTO afecta al razonamiento aritmético en sundanés.
- Prototipos educativos en sundanés: resolución de problemas matemáticos de primaria y secundaria (GSM8K) con un modelo de 2B desplegable en hardware modesto.
- Evaluación de la brecha de idioma: comparar la precisión en su (0,3161) frente a inglés (0,7998) para cuantificar el coste de transferencia cross-lingual en modelos pequeños.
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA entrenado sobre Qwen3.5-2B, puede reutilizarse o fusionarse como base para experimentos con otros métodos (DPO, SFT) o más datos.
- Despliegue ligero en entornos sin GPU de datacenter: al tratarse de un modelo de 2B, es viable ejecutarlo en portátiles o GPUs de consumo, aunque la cuantización no está documentada.
- Benchmarking de pipelines de evaluación numérica: el uso del scorer `numeric_match_locale` con intervalos Wilson sirve como referencia para construir evaluaciones de matemáticas en idiomas locales.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7998 [0,777; 0,821] | 1319 | 0,7908 | +0,91 | `sanggusti/gsm8k-en@675872dd` |
| su | KTO nativo | 0,3161 [0,292; 0,342] | 1319 | 0,2441 | +7,20 | `sanggusti/gsm8k-su@f1708e79` |

Decodificación a temperatura 0,0 y 2048 tokens máximos; intervalos de confianza Wilson al 95 %.

## Requisitos de hardware
- VRAM estimada: no disponible (no se documenta cuantización; el repo ocupa 3,9 GB en safetensors).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica `transformers`; opciones como vLLM, llama.cpp o Ollama no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento su (GSM8K) | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (s01c_language_medium, KTO r2) | 2B (base) + LoRA r=16 | No disponible (entrenado con 3072) | 0,3161 | MIT | Ajuste KTO sobre Qwen3.5-2B |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,2441 | No disponible en la información | Referencia base del estudio |

No se dispone de información sobre otros modelos comparables de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias
- Artefacto de investigación: la model card indica explícitamente que se consulten los informes del estudio para conocer su alcance; no está pensado como producto en producción.
- Precisión absoluta en sundanés baja: 0,3161, es decir, aproximadamente dos tercios de las respuestas de GSM8K-su son incorrectas.
- Riesgo de alucinación: no evaluado en la información proporcionada; en tareas numéricas, el scorer solo mide coincidencia numérica, no corrección del razonamiento.
- Sesgos: no documentados.
- Contexto: no se documenta la ventana máxima del modelo base; la longitud de entrenamiento fue 3072 tokens, lo que puede limitar prompts más largos.
- Licencia MIT permite uso comercial, pero el modelo base (Qwen/Qwen3.5-2B) tiene su propia licencia que debe verificarse por separado.
- Evaluación limitada a dos idiomas (su y en) y a un único benchmark (GSM8K) con 1319 ejemplos por condición.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Datasets de evaluación: `sanggusti/gsm8k-en`, `sanggusti/gsm8k-su` (revisiones citadas en la model card)
- Papers, blogs o repos adicionales: no disponibles en la información proporcionada.
