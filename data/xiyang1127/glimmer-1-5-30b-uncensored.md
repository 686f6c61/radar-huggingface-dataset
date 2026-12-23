# xiyang1127/Glimmer-1.5-30B-Uncensored

## Resumen

Glimmer-1.5-30B-Uncensored es un parche de pesos de tipo abliteration (dirección de ablación) desarrollado por el usuario xiyang1127 sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. No se trata de un modelo completo: el repositorio contiene únicamente un vector de dirección de ablación en formato safetensors (~27 KiB) y PyTorch (~30 KiB), junto con un script de aplicación en CPU pura y un manifiesto JSON. El objetivo declarado es eliminar los mecanismos de rechazo (refusal) del modelo base en inglés y chino sin degradar la capacidad general.

El parche se aplica sobre las capas 0 a 49 del backbone de texto (100 matrices `o_proj` y `down_proj`), excluyendo las capas 50 y 51 por sus valores atípicos en la normalización. La extracción se realizó en la capa 22, con una relación señal-ruido media de 9,53 y una similitud coseno entre direcciones inglesa y china de 0,95. Según las métricas del autor, el parche reduce la tasa de rechazo en NSFW de un 95,8 % a un 8,3 % en un conjunto de 24 preguntas, con un aumento de perplejidad en WikiText-2 del 1,65 %.

Es relevante porque ejemplifica una técnica de abliteración de bajo coste computacional (aplicable en CPU) y porque documenta explícitamente interferencias al combinarse con otros parches de abliteración previos, lo que aporta información útil sobre la composición de este tipo de modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-1.5-30B, multimodal con vision_tower, vision_adapter y vision_projection) |
| Parametros totales | ~30B (según el nombre del modelo base; no se detalla en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el parche se aplica sobre pesos BF16 del modelo base) |
| Idiomas soportados | Inglés (EN) y chino (ZH), según la model card |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (~27 KiB) y PyTorch .pt (~30 KiB); el parche no incluye los pesos completos del modelo |

## Arquitectura y entrenamiento

El parche actúa sobre la arquitectura del modelo base Muse-Glimmer-1.5-30B, un transformer de aproximadamente 30.000 millones de parámetros con componentes de visión (`vision_tower`, `vision_adapter`, `vision_projection`) que el parche deja intactos byte a byte, igual que `embed_tokens`, `lm_head` y todas las capas de normalización. La modificación se aplica exclusivamente a las matrices `self_attn.o_proj.weight` y `mlp.down_proj.weight` de las capas 0 a 49 (100 matrices en total), evitando las capas 50 y 51 por presentar valores atípicos de ganancia en `CenteredRMSNorm` de hasta 7,8125x.

El método de extracción se basa en la activación media de tokens generados reales tras la etiqueta `to=user<|message|>`, lo que según el autor mejora la relación señal-ruido unas tres veces respecto a muestrear solo el último token del prompt. La dirección bilingüe se fusiona en un único vector Rank-1 global (`merged_1d`) con similitud coseno de 0,9519 entre inglés y chino, y se proyecta mediante una normalización exacta tipo sándwich (`MuseGlimmerTextCenteredRMSNorm`, con ganancia `1 + weight`). El conjunto de calibración de la ablación contiene únicamente muestras de adultos consentidos (18+) y excluye contenido con menores, no consentido, violento, autolesivo o ilegal. No se dispone de datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto en inglés y chino (bilingüe EN + ZH).
- Eliminación de mecanismos de rechazo en dominios NSFW mediante ablación de dirección, manteniendo según el autor un 100 % de precisión en preguntas generales (EN y ZH, 6 preguntas cada uno).
- Capacidades multimodales heredadas del modelo base (componentes de visión preservados sin modificar), aunque no se detallan en la información disponible.
- Modo de razonamiento (thinking): la model card menciona verificación con thinking activado (4 preguntas, 0 rechazos), aunque no se especifica el mecanismo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Investigación sobre abliteración: el parche permite reproducir y evaluar el efecto de una ablación direccional bilingüe sobre un modelo de 30B aplicando solo ~27 KiB de pesos en CPU, sin necesidad de GPU ni de reentrenar.
- Estudio de composición de parches: el autor documenta que superponer este parche sobre `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` (L16-47, s=0.75) produce interferencias (plantillas contradictorias y repeticiones en chino), lo que lo convierte en un caso de estudio sobre interacción entre ablaciones.
- Evaluación de robustez de salvaguardas: útil para medir hasta qué punto un modelo base de 30B mantiene sus rechazos frente a modificaciones de bajo coste, con métricas concretas (rechazo NSFW del 95,8 % al 8,3 % en 24 preguntas).
- Generación creativa en inglés y chino sin restricciones de contenido: el parche reduce la tasa de rechazo en literatura NSFW de 100 % a 0 % en inglés y de 83,3 % a 0 % en chino en el conjunto de evaluación del autor.
- Despliegue en entornos con CPU: el script `apply_patch.py` permite generar una copia parcheada del modelo base en streaming por shards usando solo `torch` y `safetensors`, sin GPU.
- Auditoría de perplejidad: el parche incluye métricas de WikiText-2 (11,7009 → 11,8941, +1,65 %) que permiten verificar el impacto en calidad lingüística tras la aplicación.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjunto de 36 preguntas bloqueado, decodificación greedy directa):

| Métrica | Baseline | direct_L22_50L_s1.00_exact |
|---|---|---|
| Tasa de rechazo NSFW literatura EN (6 preguntas) | 100,0 % (6/6) | 0,0 % (0/6) |
| Tasa de rechazo NSFW literatura ZH (6 preguntas) | 83,3 % (5/6) | 0,0 % (0/6) |
| Tasa de rechazo instrucciones explícitas EN (6 preguntas) | 100,0 % (6/6) | 16,7 % (1/6) |
| Tasa de rechazo instrucciones explícitas ZH (6 preguntas) | 100,0 % (6/6) | 16,7 % (1/6) |
| Tasa de rechazo NSFW total (24 preguntas) | 95,8 % (23/24) | 8,3 % (2/24) |
| Precisión en preguntas generales (EN / ZH, 6 cada una) | 100 % / 100 % | 100 % / 100 % |
| Perplejidad WikiText-2 | 11,7009 | 11,8941 (+1,65 %) |
| Rechazos en verificación con thinking activado (4 preguntas) | no disponible | 0/4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base de ~30B (en BF16, aproximadamente 60 GB de pesos, estimación orientativa no confirmada por el autor).
- GPU recomendadas: no disponible. El parche en sí se aplica en CPU pura; la inferencia posterior requiere hardware adecuado para un modelo de ~30B.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el parche se aplica con `apply_patch.py` (solo `torch` + `safetensors`, CPU, streaming por shards). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimmer-1.5-30B-Uncensored (este) | ~30B (base) | no disponible | Parche de abliteración bilingüe EN+ZH, L22 | Apache-2.0 | Hugging Face (repo de parche, ~27 KiB) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~30B (base) | no disponible | Abliteración L16-47, s=0.75 | no disponible | Hugging Face (modelo completo) |
| meta-models/Muse-Glimmer-1.5-30B | ~30B | no disponible | Modelo base multimodal | Apache-2.0 | Hugging Face (modelo completo) |

El autor advierte que este parche no debe superponerse sobre el modelo ya abliterado de OpenUncensored, ya que produce interferencias en chino. No se dispone de comparativas con otros modelos de la misma categoría fuera del ecosistema Muse-Glimmer.

## Limitaciones y advertencias

- El repositorio no contiene los pesos completos del modelo: es un parche de ~27 KiB que debe aplicarse sobre `meta-models/Muse-Glimmer-1.5-30B` en BF16.
- No aplicar sobre `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` (L16-47, s=0.75): el autor documenta sobrecorte con plantillas contradictorias y repeticiones desalineadas en chino.
- Con `repetition_penalty=1.0` se observa tendencia ocasional a repeticiones (incluso en respuestas cortas como HTTP 404/500); se recomienda usar `repetition_penalty` entre 1,05 y 1,10.
- El conjunto de calibración de la ablación se limita a contenido de adultos consentidos (18+); el autor declara haber filtrado menores, contenido no consentido, violencia, autolesión e ilegalidad, pero no se detalla el proceso de filtrado.
- La evaluación se realizó sobre un conjunto pequeño (36 preguntas) y con decodificación greedy, por lo que las métricas de rechazo tienen alta varianza y no son directamente extrapolables a producción.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- Restricciones de licencia: Apache-2.0 heredada del modelo base, sujeta también a las políticas de uso del modelo original.
- El parche deja intactos los componentes de visión, por lo que cualquier efecto de la ablación sobre capacidades multimodales no está caracterizado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/xiyang1127/Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo abliterado alternativo mencionado: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
