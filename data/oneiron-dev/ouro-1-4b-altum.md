# oneiron-dev/Ouro-1.4B-Altum

## Resumen

Ouro-1.4B-Altum es un checkpoint derivado de ByteDance/Ouro-1.4B publicado por oneiron-dev. No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: es una reescritura de pesos (weight rewriting) que aplica la edición Altum descrita en el articulo arXiv:2611.38273 ("Language Models Can Manufacture and Scale Looped Transformers via Weight Rewriting"). El modelo base es un transformer con bucle (looped transformer) de profundidad recurrente, con 1.434.652.673 parametros y 24 capas.

La edicion Altum modifica unicamente dos grupos de pesos, sin pasos de gradiente, sin parametros adicionales y sin coste en tiempo de ejecucion por token: escala por 1,10 la ganancia del RMSNorm de salida del MLP de cada capa (24 tensores `post_attention_layernorm_2.weight`) y escala por 0,80 cinco filas del `lm_head` correspondientes a tokens de vacilacion (" wait", "wait", " Wait", "Wait", " Hmm"). Los calculos se hacen en FP32 y se almacenan en BF16.

La relevancia del modelo esta en que demuestra que una intervencion quirurgica sobre los pesos puede mitigar la degradacion que sufre un looped transformer cuando se aumenta la profundidad de bucle en inferencia (test-time scaling). Segun los resultados del autor, la mejora media en precision global a traves de profundidades T = 3, 4, 5, 6 y 8 es de +4,76 puntos porcentuales sobre el modelo original, con un pico de +10,55 puntos en T = 6. La licencia es Apache-2.0 y el checkpoint es reproducible desde cero con el script incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) de profundidad recurrente, 24 capas |
| Parametros totales | 1.434.652.673 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base ByteDance/Ouro-1.4B: un transformer con bucle de profundidad recurrente, en el que un mismo bloque de 24 capas se reutiliza iterativamente un numero configurable de veces (`total_ut_steps`, por defecto 4 en el modelo base). Esta recurrencia permite escalar la profundidad efectiva en tiempo de inferencia sin aumentar el numero de parametros, a costa de degradacion progresiva a medida que se anaden bucles.

El checkpoint Altum no anade entrenamiento: parte de la revision `574fa66cb8bf5abdc979642d01cf2b79b16bfab1` de ByteDance/Ouro-1.4B y aplica dos transformaciones deterministas sobre los pesos. Primero, multiplica por 1,10 la ganancia del RMSNorm posterior a la atencion en las 24 capas (`model.layers.0..23.post_attention_layernorm_2.weight`). Segundo, multiplica por 0,80 las filas del `lm_head` asociadas a cinco tokens de vacilacion (" wait", "wait", " Wait", "Wait", " Hmm"). Ambas operaciones se calculan en FP32 y se almacenan en BF16. No hay datos publicados sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo RLHF o DPO.

La innovacion tecnica es precisamente el metodo de reescritura de pesos: sugiere que ciertas capacidades latentes de un looped transformer pueden desbloquearse o estabilizarse mediante ediciones dirigidas de normas y cabezas de salida, sin reentrenamiento. El autor incluye `apply_altum_edit.py`, que recrea el checkpoint desde el modelo base en unos segundos en CPU.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy y muestreo, heredada del modelo base.
- Razonamiento aritmetico y de sentido comun: evaluado en GSM8K y ARC-Challenge en el split held-out del autor.
- Razonamiento multi-paso a traves de la profundidad de bucle configurable (`total_ut_steps`), lo que funciona como una forma de test-time scaling sin parametros adicionales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no documentado en la model card; el autor menciona "agent research sessions" como material licenciable, pero no describe capacidades agenticas del modelo.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: mitigacion de la degradacion por profundidad de bucle (deep-loop retention) y reduccion de tokens de vacilacion en la generacion.

## Casos de uso

- Razonamiento aritmetico en produccion con presupuesto de computo ajustable: el modelo permite elegir la profundidad de bucle (T = 3, 4, 5, 6, 8) segun la latencia disponible, y Altum mantiene la precision mejor que el modelo base en profundidades altas (T = 6: 78,12% frente a 67,58%), lo que resulta util en pipelines donde se quiere escalar el razonamiento sin cambiar de modelo.
- Evaluacion de metodos de test-time scaling: investigadores que estudien looped transformers pueden usar este checkpoint como referencia reproducible para comparar tecnicas de escalado en inferencia, ya que el script de edicion permite regenerar el modelo desde el base.
- Sustitucion directa (drop-in) en aplicaciones ya construidas sobre Ouro-1.4B: al no anadir parametros ni coste por token, se puede reemplazar el checkpoint base sin cambiar el codigo de inferencia, solo ajustando `total_ut_steps`.
- Prototipado de asistentes de razonamiento en hardware de consumo: con 1,4B parametros en BF16, el modelo cabe en una RTX 4090 (donde el autor midio los resultados) y permite iterar rapidamente sobre prompts y profundidades de bucle.
- Investigacion sobre control de tokens de vacilacion: la supresion de "wait", " Wait", " Hmm" mediante escalado del `lm_head` es un caso de estudio para quienes trabajen en control de estilo y verbosidad en modelos pequenos.
- Generacion de explicaciones paso a paso en dominios de educacion o tutoria: el aumento de longitud media de generacion (de 214,8 a 434,3 tokens en T = 4) indica trazas mas detalladas, utiles cuando se prioriza exhaustividad sobre brevedad, siempre que se gestione el riesgo de truncamiento.

## Benchmarks y rendimiento

Resultados del autor en el split held-out `ouro_altum_heldout_v1.jsonl` (n = 256: 160 GSM8K + 96 ARC-Challenge), decodificacion greedy, `max_new_tokens=768`, una ronda, medido en una RTX 4090 en BF16. Comparacion pareada contra ByteDance/Ouro-1.4B sin modificar:

| Bucles T | Stock global | Altum global | Delta pareado (IC bootstrap, p) | Stock GSM8K | Altum GSM8K | Stock ARC-C | Altum ARC-C | Stock trunc. | Altum trunc. | Stock tokens medios | Altum tokens medios |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 80,86% | 81,25% | +0,39% (-4,30% a +5,08%, p=1,0) | 81,25% | 77,50% | 80,21% | 87,50% | 2,73% | 12,11% | 241,4 | 413,5 |
| 4 | 80,86% | 83,98% | +3,12% (-2,34% a +8,98%, p=0,3363) | 80,00% | 79,37% | 82,29% | 91,67% | 1,95% | 14,45% | 214,8 | 434,3 |
| 5 | 74,22% | 78,12% | +3,91% (-1,95% a +10,16%, p=0,2499) | 72,50% | 76,88% | 77,08% | 80,21% | 13,67% | 17,97% | 301,5 | 455,1 |
| 6 | 67,58% | 78,12% | +10,55% (+3,91% a +17,19%, p=0,003) | 71,88% | 74,38% | 60,42% | 84,38% | 7,42% | 22,66% | 244,3 | 482,9 |
| 8 | 67,19% | 73,05% | +5,86% (0,00% a +12,11%, p=0,0655) | 64,38% | 73,12% | 71,88% | 72,92% | 3,52% | 11,33% | 199,5 | 286,8 |

Hallazgos clave reportados por el autor: margen medio de +4,76 puntos porcentuales en T = 3, 4, 5, 6, 8; pico en T = 4 (83,98% global, ARC-C 91,67%); mejora estadisticamente significativa en T = 6 (+10,55%, p = 0,003); y en T = 8 se mantiene la mejora (+5,86%, p = 0,0655). El autor advierte que Altum no hace que T = 5 supere al stock en T = 4 (-2,73%, p = 0,4438): mitiga la degradacion profunda y eleva el pico, no desplaza el optimo.

## Requisitos de hardware

- VRAM estimada: en BF16, los 1.434.652.673 parametros ocupan aproximadamente 2,87 GB; el repositorio pesa 2,9 GB. Con overhead de activaciones y KV cache, se estima un uso de VRAM en torno a 4-6 GB en BF16 (estimacion a partir del tamano de pesos; el autor no publica cifras exactas).
- GPU recomendadas: el autor midio los resultados en una RTX 4090. Cualquier GPU consumer con 8 GB o mas de VRAM deberia poder ejecutar el modelo en BF16; para cuantizacion no hay datos publicados.
- Cabe en GPU consumer: si, con holgura en RTX 4090, RTX 3090 y probablemente en RTX 4070/4060 Ti de 8-16 GB (estimacion; no verificado por el autor).
- Opciones de despliegue: el modelo requiere `trust_remote_code=True` y usa codigo personalizado, por lo que la via documentada es `transformers` con PyTorch. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles. El autor solo indica que la edicion no anade coste en tiempo de ejecucion por token; el coste computacional depende de la profundidad de bucle T elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-1.4B-Altum | 1,43B | no disponible | Looped transformer con reescritura de pesos | Apache-2.0 | Hugging Face |
| ByteDance/Ouro-1.4B | 1,43B | no disponible | Looped transformer base | Apache-2.0 | Hugging Face |
| Alternativas de ~1,4B (p. ej. Qwen2.5-1.5B, SmolLM2-1.7B) | ~1,5-1,7B | 32k (Qwen2.5) / 8k (SmolLM2) | Transformer denso convencional | Apache-2.0 | Hugging Face |

La comparacion directa mas relevante es contra su propio modelo base: Altum mejora la precision global en todas las profundidades medidas, con un delta medio de +4,76 puntos, a cambio de generaciones mas largas y mayor tasa de truncamiento. Frente a transformers densos de tamano similar, la ventaja diferencial de Altum es la profundidad de bucle configurable como mecanismo de test-time scaling; no se dispone de benchmarks cruzados con esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Generaciones mas largas y mas truncamientos: la supresion de tokens de vacilacion y el escalado de las normas MLP alargan la salida (de 214,8 a 434,3 tokens en T = 4; de 244,3 a 482,9 en T = 6) y elevan la tasa de truncamiento a `max_new_tokens=768` (de 1,95% a 14,45% en T = 4; de 7,42% a 22,66% en T = 6). En produccion conviene ampliar el limite de tokens o anadir criterios de parada.
- Ambito de evaluacion limitado: los resultados provienen de 256 prompts de GSM8K y ARC-Challenge con decodificacion greedy, una sola ronda y sin repeticion. No se midieron trazas largas de matematicas de competicion ni muestreo no greedy, por lo que el comportamiento en esos regimenes es desconocido.
- Brazos de control no ejecutados: las ablaciones opcionales (`gain_only_1p1`, `altum_random_ctrl`, `altum_tuned`) se saltaron por el limite de tiempo del job. No hay evidencia publicada de que la mejora se deba especificamente a la combinacion de ambas ediciones frente a cada una por separado.
- No supera al stock en T = 4 cuando se ejecuta en T = 5: la mitigacion de la degradacion profunda no convierte profundidades mayores en mejores que el pico del modelo original.
- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar los pesos del modelo base, es probable que arrastre sus sesgos, pero no hay analisis publicado.
- Riesgo de alucinacion: no evaluado en la model card; el modelo es de 1,4B parametros y no se han publicado metricas de factualidad.
- Idiomas: no disponibles. No se documenta soporte multilingue.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True` y codigo personalizado; conviene auditar el codigo remoto antes de desplegarlo en produccion.
- Reproducibilidad: el checkpoint es reproducible desde el base con `apply_altum_edit.py`, lo que facilita la verificacion, pero los resultados de benchmarks no han sido replicados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Ouro-1.4B-Altum
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Articulo del metodo Altum: https://arxiv.org/abs/2611.38273
- Contacto del autor (licenciamiento de datos de sesiones de agentes): contact@oneiron.dev
