# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r5` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimisation) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario de Hugging Face `sanggusti` como parte de un estudio de ajuste fino nativo de preferencias sobre lenguas de bajos recursos, en concreto el idioma `su` (sundanés). El resultado es un adaptador LoRA fusionado o checkpoint derivado orientado a tareas aritméticas del conjunto GSM8K traducido al sundanés.

El problema que aborda es la baja competencia de los modelos multilingües generalistas en lenguas con pocos recursos: el modelo base obtiene un 24,41 % de acierto en GSM8K en sundanés, y tras el ajuste KTO con 345 pares de preferencias se alcanza un 31,69 %, una mejora de +7,28 puntos. Al mismo tiempo, el rendimiento en inglés apenas se degrada (+0,45 puntos, de 79,08 % a 79,53 %), lo que sugiere que el ajuste preserva la capacidad general del modelo base.

Se trata de un artefacto de investigación, no de un modelo listo para producción. La información pública disponible es la de la model card y los metadatos de Hugging Face; no se han publicado detalles adicionales sobre la arquitectura interna del modelo base más allá de su nombre y familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen/Qwen3.5-2B; el nombre del tag sugiere arquitectura de texto tipo transformer con módulos de proyección lineal, pero no se detalla) |
| Parametros totales | no disponible (el nombre del modelo base indica 2B; no se verifica en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan cuantizaciones publicadas) |
| Idiomas soportados | `su` (sundanés) como idioma objetivo; evaluación de regresión en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino con LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) sobre todos los módulos lineales (`all-linear`), incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones de atención adicionales como `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj`. La presencia de estas últimas sugiere mecanismos de atención con estado o híbridos en el modelo base, aunque la model card no lo detalla.

El método de alineación es KTO (`loss_type: kto`) con `beta: 0.1`, sobre el dataset `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0`, 345 filas, cobertura 0.345). Hiperparámetros: 3 épocas, batch efectivo de 4 (batch 2 por dispositivo con acumulación de 2), learning rate 5e-06 con scheduler coseno, warmup ratio 0.03, weight decay 0.0, `max_grad_norm` 1.0, `max_length` 3072 y `train_on_inputs: True`. La semilla es 55. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto en sundanés (`su`) e inglés (`en`).
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K, con mejora medida de +7,28 puntos en sundanés.
- Conversación multi-turno (tag `conversational`).
- Ajuste de preferencias orientado a reducir respuestas no deseadas en el idioma objetivo (KTO).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingüe más allá del sundanés y el inglés evaluados.

## Casos de uso

- Evaluación de investigación en lenguas de bajos recursos: sirve como punto de comparación en estudios sobre ajuste de preferencias (KTO) aplicado a idiomas con pocos datos, midiendo la ganancia en GSM8K-sundanés frente al modelo base.
- Experimentos de regresión multilingüe: permite comprobar si un ajuste de preferencias en un idioma de bajos recursos degrada la capacidad en inglés, usando el par de métricas `en`/`su` publicadas.
- Generación de respuestas matemáticas en sundanés para prototipos educativos: el modelo puede resolver problemas aritméticos simples en sundanés, aunque con una tasa de acierto del 31,69 % que lo hace apto solo para demos y no para uso real.
- Reproducción de experimentos de alineación: los hiperparámetros y la revisión del dataset están fijados, lo que permite replicar el entrenamiento y comparar variantes (otras semillas, otros métodos como DPO).
- Estudio de adaptadores LoRA sobre modelos Qwen pequeños: la configuración `all-linear` con rango 16 sirve como referencia para ajustes eficientes en GPUs de consumo.
- Benchmark interno de pipelines de evaluación: el scorer `numeric_match_locale` y las métricas con intervalos de Wilson al 95 % pueden reutilizarse como plantilla de evaluación para otros checkpoints de la misma serie.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0.0 y máximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0.7953 [0.773, 0.816] | 1319 | 0.7908 | +0.45 | `sanggusti/gsm8k-en@675872dd` |
| su | Checkpoint KTO nativo | 0.3169 [0.292, 0.343] | 1319 | 0.2441 | +7.28 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 3,9 GB, lo que da una cota superior aproximada para pesos en safetensors sin cuantizar, pero no se confirma el tamaño real de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio (3,9 GB) cabría en GPUs de consumo con al menos 8 GB de VRAM en precisión reducida, pero es una estimación no verificada.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información proporcionada. Como referencia interna, el propio modelo base `Qwen/Qwen3.5-2B` actúa como línea base en las métricas de la model card (0,7908 en inglés y 0,2441 en sundanés frente a 0,7953 y 0,3169 del checkpoint ajustado).

| Modelo | Parámetros | Contexto | GSM8K en | GSM8K su | Licencia |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | 0.7908 | 0.2441 | no disponible |
| Este checkpoint (KTO) | no disponible | no disponible | 0.7953 | 0.3169 | MIT |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no está pensado para producción.
- Precisión baja en la tarea objetivo: 31,69 % en GSM8K-sundanés, insuficiente para aplicaciones reales de resolución de problemas matemáticos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; al ser un ajuste de preferencias sobre un modelo pequeño, el riesgo es relevante.
- Sesgos: no se documentan análisis de sesgo; el dataset de entrenamiento tiene solo 345 filas, lo que limita la cobertura y puede introducir sesgos de muestra.
- Cobertura de idiomas: solo se evalúan `su` e `en`; no hay garantías para otros idiomas.
- Licencia MIT: permite uso comercial, pero al derivar de `Qwen/Qwen3.5-2B` conviene verificar la licencia del modelo base, que no se detalla en la información proporcionada.
- Sin datos de cuantización, contexto efectivo ni requisitos de hardware publicados.
- El alcance del recuento de parámetros en Hugging Face está sin verificar; no debe inferirse el tamaño de los pesos a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
