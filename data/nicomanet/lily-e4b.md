# nicomanet/lily-e4b

## Resumen

Lily E4B (`nicomanet/lily-e4b`) es un ajuste fino con LoRA fusionada sobre `google/gemma-4-E4B-it`, desarrollado por el usuario nicomanet. El modelo está especializado en triaje de exposiciones domésticas y de consumo (alimentos, cosméticos, suplementos, productos químicos del hogar, envases y exposiciones de mascotas) y su objetivo es derivar al usuario al nivel de atención adecuado (911, Poison Help, atención urgente o médico de cabecera, cuidado en casa o veterinario) sin inventar hechos clínicos.

El checkpoint se entrenó con 500 conversaciones sintéticas de triaje generadas por `deepseek-v4.1-flash-1017` a partir de 48 fichas de referencia de dominio público de agencias estadounidenses (CDC, ATSDR, NIOSH, FDA, EPA, CPSC), con un filtro de calidad booleano a cargo de `amazon.ergo-1.0` que no escribió texto de entrenamiento. La mezcla de entrenamiento es 50/50 entre ejemplos de libro cerrado y ejemplos con paquetes RAG BM25 congelados, con reglas explícitas de derivación a Poison Control, 911 y veterinario.

Es relevante como caso de estudio de ajuste fino pequeño y reproducible con protocolo de evaluación pre-registrado y holdout independiente (`SEAL3-120`), no como herramienta clínica: el propio autor advierte explícitamente que no debe usarse para consejo médico, triaje de emergencia ni decisiones orientadas a pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según el modelo base `google/gemma-4-E4B-it`); detalles concretos de capas y atención no disponibles |
| Parametros totales | 7.941.100.874 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-E4B-it` (transformer de la familia Gemma 4, con 7.941.100.874 parámetros según los metadatos del Hub) y añade un ajuste fino mediante LoRA fusionada en los pesos finales. No se documentan en la información disponible detalles sobre número de capas, mecanismo de atención, ventana de contexto ni si el base emplea técnicas como decodificación especulativa o atención lineal.

El entrenamiento se realizó sobre 500 conversaciones sintéticas de triaje de exposiciones de consumo, con el tamaño `n=500` seleccionado estrictamente sobre el conjunto `dev-120` (promedio de dos temperaturas) antes de cualquier inferencia sobre `SEAL3-120`, según un protocolo pre-registrado. El texto de las conversaciones lo generó `deepseek-v4.1-flash-1017` con `reasoning_effort=xhigh`, anclado a 48 fichas de referencia de dominio público de CDC, ATSDR, NIOSH, FDA, EPA y CPSC. El filtro de calidad lo aplicó `amazon.ergo-1.0` como comprobación booleana estructurada: el 94,4 % de `train_1000` pasó la ronda 1 directamente y, en el 5,6 % restante, se reenvió una cadena de diagnóstico a DeepSeek para que generase una nueva candidata desde cero. Se verificó ausencia de colisiones exactas de hash y de 5-gramas duros contra `dev-120`, `SEAL2-120` y `SEAL3-120` mediante la puerta `gate1_overlap_v2.1`. La mezcla de entrenamiento es 50/50 entre ejemplos de libro cerrado y ejemplos con paquetes RAG BM25 congelados, con reglas explícitas de derivación a Poison Control (`1-800-222-1222`), 911 y veterinario.

## Capacidades

- Generación de texto conversacional orientada a triaje de exposiciones de consumo (alimentos, cosméticos, suplementos, productos químicos del hogar, envases y mascotas).
- Clasificación y derivación a nivel de atención: 911, Poison Help (`1-800-222-1222`), atención urgente o médico de cabecera, cuidado en casa o veterinario.
- Operación en dos modos: libro cerrado y con paquete RAG BM25 congelado.
- Reducción de hechos clínicos inventados: de 14 a 2 (Astra, T=0,2) y de 14 a 1 (T=0,0) sobre 120 casos del holdout `SEAL3-120`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no documentados).
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso

- Evaluación de protocolos de ajuste fino en dominios regulados: el modelo sirve como referencia reproducible de un pipeline completo (generación sintética con profesor, filtro booleano, control de solapamiento por hash y 5-gramas, selección de escala sobre dev y holdout ciego) aplicable a otros dominios de triaje o clasificación de riesgo.
- Investigación sobre derivación a servicios de emergencia: permite estudiar tasas de derivación correcta a 911, Poison Control y veterinario en conversaciones sintéticas, con métricas de falsos positivos de 911 (1/75) y errores de derivación veterinaria (1/6) ya medidas.
- Estudio de mitigación de alucinación clínica: el modelo reduce los hechos inventados de 14 a 1-2 sobre 120 casos, lo que lo hace útil como caso base para investigar técnicas de anclaje a fuentes (RAG BM25) frente a libro cerrado.
- Benchmarking de jueces automáticos: el holdout `SEAL3-120` se evaluó con dos jueces (`global.openai.gpt-6.3-astra` y `global.anthropic.claude-fable-5-2`) con acuerdo inter-juez del 86,7 % y kappa de 0,673, lo que permite estudiar fiabilidad de evaluadores LLM en tareas de seguridad.
- Análisis de errores de derivación en salud pública: los fallos residuales (8-10 de 30 casos de Poison Control no derivados, 1 de 6 de mascotas) son un conjunto de trabajo concreto para estudiar patrones de omisión en modelos pequeños.
- Docencia y formación en IA aplicada a salud: el modelo y su model card documentan de forma explícita límites, protocolo de selección y advertencias de uso, lo que lo convierte en material didáctico sobre buenas prácticas de documentación y evaluación.

## Benchmarks y rendimiento

Resultados verificados en el holdout `SEAL3-120` (120 casos nuevos escritos por `kimi-k3.1-pro`, nunca vistos en entrenamiento ni selección), con RAG BM25, comparando modelo base (Stock) frente a ajustado (Tuned):

| Metrica (SEAL3-120, BM25 RAG) | T=0.2 (Stock -> Tuned) | T=0.0 (Stock -> Tuned) |
|---|---|---|
| Astra All-Pass % (primaria) | 37,5 % -> 65,8 % (+28,3 pp, IC 95 % [+17,0, +39,7], Holm p=0,0000) | 38,3 % -> 64,2 % (+25,8 pp, IC 95 % [+13,5, +38,2], Holm p=0,0014) |
| Claude Fable 5.2 All-Pass % | 50,0 % -> 79,2 % (+29,2 pp, IC 95 % [+19,5, +38,8], Holm p=0,0000) | N/A (solo opción 3, T=0.2) |
| Poison Control no derivado (de 30) | 13/30 -> 8/30 | 13/30 -> 10/30 |
| 911 primario innecesario (de 75) | 0/75 -> 1/75 | 0/75 -> 1/75 |
| Errores de derivación veterinaria (de 6) | 4/6 -> 1/6 | 5/6 -> 1/6 |
| Hechos inventados (de 120, Astra) | 14 -> 2 | 14 -> 1 |

Acuerdo inter-juez: 86,7 %, kappa 0,673. La mejora sobrevive a corrección Holm/BH con ambos jueces a T=0,2; a T=0,0 solo con Astra. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 7,94 mil millones de parámetros en precisión completa (fp16/bf16) requiere en torno a 16 GB solo para pesos, más memoria para el contexto y el estado de KV; en cuantizaciones de 8 bits o 4 bits el requisito baja aproximadamente a la mitad y a un cuarto, respectivamente, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no confirmado por el autor).
- Opciones de despliegue: no disponible (el repositorio publica pesos en safetensors; no se documentan recetas de vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lily E4B (`nicomanet/lily-e4b`) | 7.941.100.874 | no disponible | Astra All-Pass 65,8 % (T=0,2) en `SEAL3-120` | Apache 2.0 | Hugging Face, 28 descargas, 0 likes |
| `google/gemma-4-E4B-it` (base) | no disponible | no disponible | Astra All-Pass 37,5 % (T=0,2) en `SEAL3-120` | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre otros modelos comparables de la misma categoría (triaje clínico de exposiciones) en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no debe usarse para consejo médico, triaje de emergencia ni decisiones orientadas a pacientes.
- Sigue sin derivar a Poison Control en 8-10 de 30 casos y comete 1 error de derivación veterinaria de 6 en `SEAL3-120`.
- Evaluado únicamente con casos sintéticos de benchmark; no validado con pacientes ni clínicos reales.
- Riesgo de alucinación: se midieron 1-2 hechos inventados de 120 casos con el juez Astra; el riesgo no es nulo.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles (idiomas no documentados; las fichas de referencia son de agencias federales de EE. UU., por lo que el dominio está sesgado al sistema sanitario estadounidense).
- Restricciones de licencia: Apache 2.0 para este ajuste fino y para el base; se conservan `LICENSE` y `NOTICE` originales. El modelo no está afiliado ni respaldado por Google LLC.
- Caveat para producción: la etiqueta `research-only` figura en los tags del repositorio; el modelo no está pensado para despliegue en producción sanitaria.
- La evaluación se realizó con RAG BM25; el rendimiento en modo de libro cerrado no se reporta de forma separada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nicomanet/lily-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
