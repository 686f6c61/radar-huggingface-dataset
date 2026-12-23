# Saucee/saturn-1.5b

## Resumen

Saturn-1.5B v0.1 es un lanzamiento de razonamiento matemático de 1.500 millones de parámetros construido sobre Qwen/Qwen2.5-Math-1.5B-Instruct (licencia Apache-2.0), publicado por Saucee / Neural Surgery lab el 22 de diciembre de 2026. El paquete incluye dos componentes: un adaptador LoRA (Saturn-S2R) entrenado con SFT sobre 1.200 filas curadas de deepscaler y openr1 sin datos de opción múltiple, y una receta de cómputo en tiempo de inferencia (Saturn-TTC) basada en votación por pluralidad sobre 8 muestras.

El adaptador, ajustado a una fuerza de dial α = 0,25 (lora_alpha = 16), iguala al modelo base en MATH-500 (74,6 %) y mejora GSM8K en 1,0 puntos porcentuales, una diferencia no significativa. La ganancia real del lanzamiento procede de TTC maj@8, que alcanza 79,0 % en MATH-500 (+4,4 pp, p = 1,95e-4) y 89,7 % en GSM8K (+3,7 pp, p = 0,019). Es relevante porque documenta con honestidad estadística un resultado nulo en el ajuste fino y un resultado positivo en test-time compute, además de publicar un intento fallido de SFT completo que fue revertido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Math-1.5B-Instruct) con adaptador LoRA r = 32, α de entrenamiento 64, liberado a α = 0,25 (lora_alpha 16) |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-Math-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (limitado a matematicas en ingles segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT: adapter_model.safetensors + adapter_config.json); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-Math-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros especializado en matemáticas. El adaptador Saturn-S2R se entrenó durante 150 pasos con r = 32 y α = 64, tasa de aprendizaje 1e-4, semilla 7, sobre un subconjunto curado de 1.200 filas procedente de deepscaler y openr1, excluyendo datos de opción múltiple. En la liberación se aplica un dial de fuerza α = 0,25 (lora_alpha = 16) que, según las ablaciones sobre una pantalla estratificada de 96 ítems de MATH-500, elimina el impuesto de estilo de opción múltiple (0 salidas con envoltorios `\textbf{(C)}` frente a 31 con α = 1,0) sin degradar la precisión.

El intento de SFT completo detrás del adaptador (S2: LoRA r32, 1 época, 1.358 pasos, lr 2e-4, 21.714 filas mixtas con datos de opción múltiple) falló con 30,4 % en MATH-500 y 68,3 % en GSM8K, y fue revertido por sobreentrenamiento y aprendizaje de un estilo de respuesta de opción múltiple. La innovación destacable del lanzamiento es Saturn-TTC: una receta de test-time compute con 8 muestras a temperatura 0,7, top_p 0,8, top_k 20 y max_new 1536, extracción de la última expresión `\boxed{...}` y votación por pluralidad de las respuestas normalizadas, descartando muestras no parseadas y resolviendo empates por mayor logprob media y luego respuesta más corta. No se entrenó ningún verificador.

## Capacidades

- Generación de texto y razonamiento matemático en inglés, con énfasis en problemas de competición (MATH-500) y de escuela primaria (GSM8K).
- Resolución de problemas multi-paso mediante cadenas de razonamiento y extracción de respuesta final en formato `\boxed{...}`.
- Modo de cómputo en tiempo de inferencia (TTC) con muestreo múltiple y votación por pluralidad (maj@8), que mejora la precisión a costa de 8× el cómputo.
- Evaluación con pass@8 y conf@8 para medir el margen de un futuro verificador.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito (etiquetas think).
- Capacidades multilingües limitadas al inglés en el dominio matemático.

## Casos de uso

- Resolución de problemas matemáticos de competición en modo TTC: desplegar el modelo base con la receta maj@8 (8 muestras, temperatura 0,7, top_p 0,8, top_k 20) para obtener 79,0 % en MATH-500, adecuado cuando la precisión importa más que el coste de inferencia.
- Tutoría matemática automatizada en inglés: el adaptador a α = 0,25 mantiene la precisión del base (74,6 % en MATH-500) eliminando el estilo de respuesta de opción múltiple, lo que produce explicaciones más limpias para estudiantes.
- Evaluación de pipelines de razonamiento: usar pass@8 (87,4 % en MATH-500) y conf@8 (75,8 %) como métricas de techo para decidir si merece la pena entrenar un verificador.
- Generación de soluciones paso a paso para GSM8K en producción: con TTC maj@8 alcanza 89,7 % en GSM8K con 0 % de muestras no parseadas y 0,7 % truncadas, lo que facilita el parseo automático de respuestas.
- Investigación en ajuste fino eficiente: el adaptador LoRA de 0,1 GB sirve como caso de estudio reproducible de dial de fuerza α y de cómo un SFT mal diseñado introduce un impuesto de estilo.
- Integración en pipelines de evaluación estadística: los informes JSON incluidos (scorecard y métricas crudas) permiten reproducir pruebas pareadas de McNemar y comparar configuraciones greedy frente a TTC.
- Clasificación y filtrado de problemas matemáticos: el modelo base puede usarse para generar soluciones candidatas y detectar ítems donde la votación por pluralidad no converge, señalando problemas ambiguos.

## Benchmarks y rendimiento

| Configuracion | MATH-500 (500 items) | GSM8K (300 items) |
|---|---:|---:|
| Base Qwen2.5-Math-1.5B-Instruct, greedy | 74,6 % (373) | 86,0 % (258) |
| Saturn-S2R @ α = 0,25, greedy | 74,6 % (373) | 87,0 % (261) |
| Saturn-TTC maj@8 (base, T 0,7 / p 0,8 / k 20) | 79,0 % (395) | 89,7 % (269) |
| TTC pass@8 · conf@8 | 87,4 % · 75,8 % | 95,3 % · 86,7 % |

Pruebas pareadas: α = 0,25 frente al base en MATH-500, 19 ganadas / 19 perdidas (p = 1,0, empate); en GSM8K, 5 ganadas / 2 perdidas (p = 0,45, no significativo). TTC frente a greedy: MATH-500, 28 ganadas / 6 perdidas (p = 1,95e-4); GSM8K, 15 ganadas / 4 perdidas (p = 0,019). Desglose por nivel en MATH-500: L1 41→41, L2 85→85, L3 93→98, L4 89→99, L5 65→72. Calidad de muestras TTC: en MATH-500, 1,5 % no parseadas, 1,5 % truncadas, media de 553 tokens, precisión media por muestra 74,9 %; en GSM8K, 0 % no parseadas, 0,7 % truncadas, media de 307 tokens, precisión media por muestra 86,5 %.

Ablaciones sobre pantalla estratificada de 96 ítems de MATH-500 (solo cribado, no panel de afirmación):

| Fuerza del adaptador α | 0 (base) | 0,25 | 0,5 | 1,0 |
|---|---:|---:|---:|---:|
| Precisión en pantalla-96 | 72 (75,0 %) | 76 (79,2 %) | 74 (77,1 %) | 36 (37,5 %) |
| Salidas con envoltorios `\textbf{(C)}` | 0 | 0 | 1 | 31 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 1.500 millones de parámetros, las estimaciones habituales rondarían 3-4 GB en FP16 y 1-2 GB en cuantización de 4 bits, pero no se aportan cifras medidas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente sí por tamaño (1,5B), pero no se confirma en la información disponible.
- Opciones de despliegue: la model card muestra uso con Transformers + PEFT (`AutoModelForCausalLM` + `PeftModel`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada. El TTC maj@8 multiplica por 8 el cómputo respecto a una respuesta greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | GSM8K | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Saturn-1.5B (S2R α 0,25, greedy) | 1,5B + LoRA r32 | No disponible | 74,6 % | 87,0 % | Apache-2.0 | Hugging Face (Saucee/saturn-1.5b) |
| Saturn-TTC maj@8 (base) | 1,5B | No disponible | 79,0 % | 89,7 % | Apache-2.0 | Receta sobre Qwen2.5-Math-1.5B-Instruct |
| Qwen2.5-Math-1.5B-Instruct (base) | 1,5B | No disponible | 74,6 % | 86,0 % | Apache-2.0 | Hugging Face (Qwen) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- MATH-500 y GSM8K se solapan con la distribución de entrenamiento del modelo base; son benchmarks de regresión y sanidad, no afirmaciones limpias de capacidad. Existe un holdout sellado posterior al corte de 284 ítems que no se evaluó en este lanzamiento.
- El resultado del adaptador en modo greedy es nulo: empate en MATH-500 y +1,0 pp no significativo en GSM8K. Su valor es de higiene (elimina el impuesto de estilo del SFT sin coste), no de mejora de capacidad.
- El TTC multiplica por 8 el cómputo de una respuesta greedy; pass@8 = 87,4 % indica margen para un verificador, pero no se entrenó ninguno.
- Un único seed, un único modelo base y sin RL; limitado a matemáticas en inglés.
- Los números de TTC corresponden al modelo base, no al adaptador.
- El intento de SFT completo (S2) falló por sobreentrenamiento y aprendizaje de estilo de opción múltiple; cualquier reentrenamiento debe evitar datos de opción múltiple y controlar el número de pasos.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-Math-1.5B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/Saucee/saturn-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- Informe de puntuaciones: reports/scorecard_saturn_v0.1.json (incluido en el repositorio)
- Métricas crudas del harness: reports/*.metrics.json (incluidos en el repositorio)
- Paper, blog, repositorio de código o demo: no disponible en la informacion proporcionada
