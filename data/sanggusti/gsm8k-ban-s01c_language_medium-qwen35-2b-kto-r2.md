# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

Checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el autor sanggusti como parte de un estudio de ajuste fino con preferencias nativas (configuración `s01c_language_medium`). El objetivo es mejorar el rendimiento en tareas aritméticas de tipo GSM8K en balinés (`ban`), un idioma de bajos recursos, sin degradar en exceso el rendimiento en inglés.

Se trata de un adaptador LoRA (r=16, alpha=32, todos los módulos lineales) entrenado con KTO (`beta=0.1`) sobre 364 pares de preferencia del dataset `sanggusti/gsm8k-ban-rft-pairs`, con `max_length=3072` y 3 épocas. El checkpoint reporta una mejora de +4,40 puntos de precisión en balinés (0,2267 frente a 0,1827 del base) y una caída de -1,59 puntos en inglés (0,7748 frente a 0,7908).

Es relevante como artefacto de investigación reproducible para estudiar cómo el ajuste fino por preferencias afecta a idiomas de bajos recursos y el compromiso entre idioma objetivo y regresión en inglés. No es un modelo de producción: la propia model card lo etiqueta como "research artifact".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B; tipo `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se debe inferir del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `max_length=3072`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Balinés (`ban`); el modelo base soporta además inglés y otros idiomas, pero no se detallan |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen 3.5 con módulos de atención y proyecciones lineales estándar (se observan `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones `in_proj_*`, compatibles con mecanismos de atención híbridos o lineales del modelo base). Sobre él se aplicó un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y todos los módulos lineales como objetivo.

El entrenamiento emplea KTO (Kahneman-Tversky Optimization) como método de ajuste por preferencias, con `beta=0.1`, `learning_rate=5e-06`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, batch efectivo de 4 (batch por dispositivo 2, acumulación 2) y 3 épocas. Los datos provienen de `sanggusti/gsm8k-ban-rft-pairs` (revisión `c8727510c990e33585e938b9f9c8461d2ec12a66`), con 364 filas y cobertura 0,364. Se entrenó con `train_on_inputs=True` y `max_length=3072`. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal específica del checkpoint.

## Capacidades

- Generación de texto conversacional en balinés (`ban`), orientada a resolución de problemas aritméticos de estilo GSM8K.
- Razonamiento matemático de varios pasos en balinés, evaluado con `numeric_match_locale` y decodificación determinista (`temperature=0.0`, `max_tokens=2048`).
- Capacidad de generación en inglés heredada del modelo base (0,7748 de precisión en GSM8K en inglés tras el ajuste).
- Ajuste por preferencias (KTO) para alinear respuestas hacia pares preferidos del dataset de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües más allá del balinés e inglés: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 22, configuración `s01c_language_medium`) para medir cómo KTO con LoRA afecta a la precisión aritmética en balinés frente al modelo base.
- Evaluación de regresión multilingüe: útil para estudiar el compromiso entre mejora en el idioma objetivo (+4,40 puntos en `ban`) y degradación en inglés (-1,59 puntos), replicando el scorer `numeric_match_locale` con decodificación a temperatura 0.
- Estudio de hiperparámetros de KTO: el checkpoint documenta `beta=0.1`, LoRA r=16/alpha=32 y 3 épocas, lo que permite comparar frente a otras configuraciones de la misma serie (`s01c_language_medium`).
- Generación de respuestas matemáticas en balinés para conjuntos de evaluación: se puede usar para producir predicciones sobre `sanggusti/gsm8k-ban@cfd6043c` y calcular intervalos de Wilson al 95 %.
- Docencia y divulgación sobre ajuste fino con preferencias: ejemplo concreto y de tamaño pequeño (repo de 3,9 GB) para ilustrar el flujo LoRA + KTO con `transformers`.
- Prototipado de asistentes en balinés: punto de partida experimental para tareas de aritmética elemental en ese idioma, siempre con validación humana y sin uso en producción.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| ban | Checkpoint KTO nativo | 0,2267 [0,205; 0,250] | 1319 | 0,1827 | +4,40 |
| en | Regresión en inglés, checkpoint KTO | 0,7748 [0,752; 0,797] | 1319 | 0,7908 | -1,59 |

Scorer `numeric_match_locale`, decodificación a temperatura 0,0, `max_tokens=2048`, intervalos de Wilson al 95 %. Datos de evaluación: `sanggusti/gsm8k-ban@cfd6043c` y `sanggusti/gsm8k-en@675872dd`. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El recuento de parámetros no está verificado y no debe inferirse del tamaño del repo (3,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el checkpoint es compatible con `transformers` (pipeline `text-generation`, `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r2 | No disponible (base Qwen3.5-2B) | No disponible | ban: 0,2267; en: 0,7748 | MIT | Hugging Face (27 descargas) |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | ban: 0,1827; en: 0,7908 | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría (ajuste por preferencias en idiomas de bajos recursos).

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope". No está pensado para producción.
- Precisión baja en el idioma objetivo: 0,2267 en GSM8K en balinés, lejos de un uso fiable sin supervisión.
- Regresión en inglés: el ajuste reduce la precisión en inglés en 1,59 puntos respecto al base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; el scorer `numeric_match_locale` solo mide coincidencia numérica.
- Cobertura de datos limitada: 364 filas de entrenamiento con cobertura 0,364, lo que restringe la generalización.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que no se detalla en la información proporcionada y debe verificarse.
- Idiomas: solo se documenta balinés (`ban`) como idioma de entrenamiento; el resto de capacidades multilingües no están verificadas.
- No se documentan cuantizaciones ni requisitos de hardware, por lo que el despliegue en producción requeriría validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Dataset de evaluación (balinés): https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
