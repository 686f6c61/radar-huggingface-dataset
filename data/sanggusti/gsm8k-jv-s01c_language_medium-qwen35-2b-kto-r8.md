# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r8` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) publicado por el usuario `sanggusti` como parte de un estudio de *native-preference-tuning* sobre modelos Qwen3.5-2B orientado a lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento en razonamiento matemático de nivel escolar en idioma javanés (`jv`) usando un conjunto de pares de preferencia derivados de GSM8K traducido (`sanggusti/gsm8k-jv-rft-pairs`, 325 filas).

El modelo parte de `Qwen/Qwen3.5-2B` como modelo base y aplica un adaptador LoRA entrenado con KTO (r=16, alpha=32, `all-linear` sobre 12 módulos, incluidos `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b`, lo que indica que el backbone incorpora capas con proyecciones de tipo SSM/Mamba o híbridas). El resultado declarado es una mejora de +4,55 puntos de precisión en GSM8K javanés (0,2350 → 0,2805) con un impacto mínimo en inglés (0,7908 → 0,7983, +0,76).

Es relevante ahora porque los checkpoints de ajuste fino idiomático con datos de baja densidad son escasos, y este documento las decisiones de entrenamiento (revisión del dataset, hiperparámetros, seeds, intervalos de Wilson) de forma trazable, algo cada vez más exigido en investigación reproducible. Con 102 descargas y etiqueta `research`, no es un modelo pensado para producción directa, sino para experimentación en alineamiento por preferencias para lenguas no inglesas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA sobre Qwen3.5-2B (etiqueta de librería: `qwen3_5_text`). El listado de `target_modules` incluye `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`, lo que sugiere capas híbridas con proyecciones tipo SSM: no disponible en detalle |
| Parametros totales | El nombre indica 2B (modelo base Qwen3.5-2B). El recuento exacto de parámetros no está disponible |
| Parametros activos | No aplica / no disponible (no se declara como MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa `max_length: 3072`; no se declara la ventana de inferencia) |
| Tipos de cuantizacion | No disponible (solo se ofrecen pesos safetensors en el repo) |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; el estudio evalúa también inglés (`en`) como métrica de regresión. No se declara una lista completa |
| Licencia | MIT |
| Formato de pesos | Safetensors (`transformers`); tamaño del repo 3,9 GB |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (r=16, alpha=32, dropout 0,05) sobre `Qwen/Qwen3.5-2B`, entrenado con KTO (`loss_type: kto`) y `beta: 0.1`. Los módulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` (componentes estándar de atención y MLP) más `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, lo que confirma que el backbone integra bloques híbridos con proyecciones de estado de tipo SSM/Mamba junto con atención clásica.

El entrenamiento usa 325 filas del dataset `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a`, cobertura 0,325), 3 epochs, batch efectivo de 8 (batch_size 4, grad_accum 2, per_device_batch 2), learning rate 5e-06 con scheduler coseno (num_cycles 0,5, warmup_ratio 0,03), weight_decay 0,0, max_grad_norm 1,0, `min_lr_ratio: 0.0` y `train_on_inputs: True`. Seed 88. No se declara número total de tokens de entrenamiento ni composición detallada del dataset más allá del número de filas.

## Capacidades

- Generación de texto conversacional en javanés e inglés (etiqueta `conversational`; idioma declarado `jv`).
- Razonamiento matemático de nivel escolar (GSM8K): el ajuste está específicamente alineado para resolver problemas aritméticos de varios pasos.
- Mejora por preferencias en un idioma de bajos recursos: el ajuste KTO está orientado a preferir respuestas correctas frente a incorrectas en javanés.
- Funciona como checkpoint de investigación reproducible: incluye trazabilidad completa de datos (revisión del dataset), hiperparámetros y métricas con intervalos de confianza.
- Multi-turno conversacional heredado del modelo base (no verificado en la model card; no disponible).
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Evaluación de técnicas de alineamiento por preferencias en lenguas no inglesas: el checkpoint permite reproducir el experimento s01c_language_medium y comparar KTO frente a otros métodos (DPO, RLHF) sobre el mismo base y dataset.
- Investigación en matemáticas de primaria para javanés: útil como referencia de precisión (0,2805) frente a otras estrategias (SFT directo, RFT, etc.) en GSM8K-jv.
- Benchmark de regresión multilingüe: sirve como caso de estudio para medir si el ajuste fino en un idioma de bajos recursos degrada el rendimiento en inglés (aquí se observó +0,76, es decir, no degradó).
- Estudio de curricula de entrenamiento: el sufijo `s01c_language_medium` sugiere un barrido de series; el checkpoint permite comparar entre seeds y configuraciones.
- Análisis de calibración y sesgo de preferencia: los intervalos de Wilson 95% (0,257–0,305 en jv) sirven para estudiar incertidumbre estadística en datasets pequeños.
- Punto de partida para mayor ajuste con más datos: como adaptador LoRA sobre Qwen3.5-2B, es fácil de combinar con otros adaptadores o continuar el ajuste en javanés.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, max_tokens 2048. Intervalos Wilson 95%. Delta = checkpoint − base.

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés | 0,7983 [0,776; 0,819] | 1319 | 0,7908 | +0,76 |
| jv | KTO nativo en javanés | 0,2805 [0,257; 0,305] | 1319 | 0,2350 | +4,55 |

Datos de dataset usados: `sanggusti/gsm8k-en@675872dd` (en) y `sanggusti/gsm8k-jv@2b92d78b` (jv). No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el nombre indica un modelo base de 2B parámetros. En FP16/BF16 serían ~4 GB de pesos más overhead de activaciones; en cuantización 4-bit (int4/GGUF Q4) podría bajar a ~1,5–2 GB. Estimación orientativa, no confirmada por la model card.
- El repo pesa 3,9 GB, coherente con pesos del modelo base (los adaptadores LoRA suelen ser mucho más pequeños; el tamaño del repo indica que se ha empaquetado el base completo o pesos fusionados).
- GPU recomendadas: una RTX 4090, L4, A10G o RTX 3090 permitiría cargarlo holgadamente en BF16; también cabe en consumer GPU con ≥8 GB (RTX 3060, 4060, etc.) en BF16 y en GPUs con ≥4 GB en cuantización 4-bit.
- Opciones de despliegue: `transformers` (librería declarada), y por compatibilidad con `endpoints_compatible`, puede servirse con vLLM, TGI o llama.cpp si se fusiona y cuantiza el adaptador LoRA. No se ha probado en Ollama ni llama.cpp según el autor.
- Latencia y throughput: no disponibles. Con 2B parámetros y contexto moderado se esperan decenas de tokens/s en una RTX 4090 y centenares/s en H100, pero el autor no los ha medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r8 | 2B (base) | no disponible (entrenamiento 3072) | en 0,7983 · jv 0,2805 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | en 0,7908 · jv 0,2350 | no disponible en la ficha | Hugging Face |
| Otros checkpoints de la serie s01c (mismo base y dataset, distintos métodos o seeds) | 2B (base) | no disponible | no disponible | MIT | Hugging Face (si se publican) |
| Modelos multilingües 2–3B comparables (referencia general) | 2–3B | no disponible | no disponible | varias | varias |

No se han publicado comparativas oficiales con otros modelos en la información disponible. La comparación más informativa es frente a su propio modelo base: la mejora es de +4,55 puntos en javanés con impacto nulo en inglés.

## Limitaciones y advertencias

- Etiquetado explícitamente como `research`: el autor indica "Research artifact; see the study reports for scope". No es un checkpoints pensado para uso en producción.
- Accuracy en javanés del 0,2805: rendimiento bajo en términos absolutos, esperable en lenguas de bajos recursos, pero insuficiente para aplicaciones serias de matemáticas.
- Intervalos de confianza amplios (Wilson 95%: 0,257–0,305 en jv) por tamaño de muestra (n=1319) y varianza alta; los deltas deben interpretarse con cautela.
- Entrenado con solo 325 filas del dataset: riesgo elevado de sobreajuste al dominio GSM8K-jv y baja generalización fuera de él.
- Sesgos: no se documentan análisis de sesgos. Al ser un checkpoint de investigación sobre un modelo base comercial de bajo tamaño, hereda sesgos de Qwen3.5-2B.
- Riesgo de alucinación: no evaluado; en razonamiento matemático de varios pasos con modelo 2B la tasa de errores intermedios es alta, como muestra la precisión del 28% en javanés.
- Idiomas: solo se declara entrenamiento en javanés; soporte fuera de javanés e inglés no verificado.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe cumplirse; consultar la ficha del base.
- Requiere cargar el adaptador sobre `Qwen/Qwen3.5-2B` o fusionarlo; el procedimiento exacto de fusión no está documentado en la ficha.
- Formato de pesos: solo safetensors; no hay versiones GGUF ni cuantizadas publicadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Papers o blogs adicionales: no disponibles en la información proporcionada.
