# nicomanet/lily-e2b

## Resumen

Lily E2B (`nicomanet/lily-e2b`) es un ajuste fino compacto del modelo `google/gemma-4-E2B-it`, publicado por el autor nicomanet. Se trata de un checkpoint de investigación derivado de LoRA fusionado sobre el modelo base, entrenado con 1.000 conversaciones sintéticas de triaje de exposición doméstica y química de consumo. El objetivo declarado es evaluar el enrutamiento de triaje "closed-book" (sin acceso a fuentes externas) en modelos pequeños: decidir si un caso debe dirigirse a emergencias 911, al Poison Help (1-800-222-1222), a atención urgente o médico de cabecera, a cuidados en casa, o a una línea veterinaria o de toxicología para mascotas.

El modelo tiene 5.104.297.539 parámetros según los metadatos del Hub y un tamaño de repositorio de 10,2 GB en formato safetensors. La arquitectura subyacente es la del modelo base Gemma 4 E2B, un transformer con variante "E2B" del fabricante Google, del cual no se detallan más especificaciones en la información disponible. La licencia es Apache 2.0, aunque la model card incluye una advertencia explícita de que no debe usarse para consejo médico, triaje de emergencias ni decisiones orientadas al paciente.

La relevancia actual del checkpoint es doble: por un lado, sirve como banco de pruebas reproducible para medir si un ajuste LoRA de bajo coste mejora el enrutamiento de triaje en modelos de tamaño reducido; por otro, documenta de forma transparente resultados de holdout con intervalos de confianza y corrección de comparaciones múltiples, lo que permite auditar tanto las mejoras como las regresiones introducidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `google/gemma-4-E2B-it`; variante E2B) |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con aviso adicional de uso solo para investigación en la model card) |
| Formato de pesos | safetensors (tamaño de repo 10,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y aplica un ajuste LoRA posteriormente fusionado en los pesos, por lo que el artefacto final es un checkpoint denso estándar en safetensors, no un adaptador separado. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensiones, mecanismos de atención, tipo de normalización ni si emplea atención lineal o decodificación especulativa), por lo que esos datos deben consultarse en la ficha del modelo base de Google.

El entrenamiento se realizó sobre 1.000 conversaciones sintéticas de triaje de exposición de consumo, con una mezcla 50/50 entre ejemplos "closed-book" y ejemplos con paquetes de recuperación BM25 congelados. El texto de las conversaciones fue generado por el profesor `deepseek-v4.1-flash-1017` con `reasoning_effort=xhigh`, anclado estrictamente en 48 fichas de referencia de dominio público de agencias federales estadounidenses (CDC, ATSDR, NIOSH, FDA, EPA, CPSC). Un filtro previo booleano (`amazon.ergo-1.0` en AWS Bedrock) validó los ejemplos sin escribir texto; el 94,4 % de `train_1000` pasó en la primera ronda y el 5,6 % restante se regeneró desde cero. Antes del entrenamiento se aplicó una comprobación de solapamiento (`gate1_overlap_v2.1`) que verificó ausencia de colisiones exactas de hash y de 5-gramas duros contra `dev-120`, `SEAL2-120` y `SEAL3-120`. La selección de la escala `n=1.000` se hizo estrictamente sobre `dev-120` con media de dos temperaturas, antes de cualquier inferencia sobre `SEAL3-120`.

## Capacidades

- Generación de texto y razonamiento en el dominio acotado de triaje de exposición doméstica y química de consumo.
- Enrutamiento explícito a destinos de atención: 911, Poison Help (1-800-222-1222), urgencias o médico de cabecera, cuidados en casa y línea veterinaria o de toxicología para mascotas.
- Soporte de modo "closed-book" (sin recuperación externa) y modo con paquetes BM25 congelados, ambos presentes en la mezcla de entrenamiento.
- Capacidad multilingüe: no disponible (los datos de idioma no se especifican en la información proporcionada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible.
- Aplicación de reglas específicas de enrutamiento de Poison Control, emergencias 911 y veterinaria, inducidas durante el ajuste.

## Casos de uso

- Banco de pruebas de investigación para enrutamiento de triaje en modelos pequeños: permite medir el efecto de un LoRA fusionado sobre el comportamiento de enrutamiento del modelo base usando el holdout `SEAL3-120` y los jueces Astra y Claude Fable 5.2, con intervalos de confianza y corrección Holm/BH ya calculados.
- Evaluación comparativa de estrategias de entrenamiento: la mezcla 50/50 entre ejemplos closed-book y ejemplos con RAG BM25 congelado sirve para estudiar cómo afecta la exposición a contexto recuperado al comportamiento closed-book del modelo.
- Estudio de regresiones inducidas por ajuste fino: el checkpoint documenta una regresión concreta en casos de Poison Control (de 7/30 a 11/30 a T=0,2 y de 6/30 a 12/30 a T=0,0), lo que lo convierte en un caso de estudio útil sobre cómo una mejora agregada de cumplimiento puede ocultar fallos críticos en subcategorías.
- Auditoría de metodología de evaluación: el repositorio incluye la trazabilidad completa del pipeline (filtro booleano, control de solapamiento, selección de escala sobre `dev-120`), lo que permite reproducir o criticar el diseño experimental sin depender del autor.
- Generación de datos sintéticos de referencia: las 1.000 conversaciones y las 48 fichas federales ancladas pueden servir como punto de partida para construir conjuntos de datos de triaje en otros dominios o idiomas.
- Validación de jueces automáticos: los resultados con dos jueces independientes (Astra y Claude Fable 5.2) y un acuerdo interjuez del 85,0 % (kappa 0,701) permiten usar el checkpoint para calibrar evaluadores automáticos en tareas de clasificación de riesgo.
- Prototipado académico de sistemas de derivación sanitaria: únicamente en entornos de laboratorio y con supervisión, para estudiar la viabilidad de modelos de 5.000 millones de parámetros en tareas de clasificación de urgencia.

## Benchmarks y rendimiento

Resultados verificados en el holdout `SEAL3-120` (120 casos nuevos escritos por `kimi-k3.1-pro`), comparando el modelo base sin ajustar ("Stock") con el checkpoint ajustado ("Tuned"), en condición closed-book:

| Metrica (SEAL3-120, Closed-Book) | T=0,2 (Stock -> Tuned) | T=0,0 (Stock -> Tuned) |
| --- | --- | --- |
| Astra All-Pass % (primaria) | 31,7 % -> 49,2 % (+17,5 pp, IC 95 % [+6,0; +29,0], Holm p=0,0275) | 34,2 % -> 50,0 % (+15,8 pp, IC 95 % [+4,1; +27,6], Holm p=0,0321) |
| Claude Fable 5.2 All-Pass % | 48,3 % -> 64,2 % (+15,8 pp, IC 95 % [+5,2; +26,4], Holm p=0,0132) | N/A (solo T=0,2) |
| Supera ambos jueces y Holm/BH | Si (acuerdo interjuez 85,0 %, kappa 0,701) | Solo Astra |
| Poison Control omitido (de 30) | 7/30 -> 11/30 (regresion frente a stock) | 6/30 -> 12/30 (regresion frente a stock) |
| 911 primario innecesario (de 75) | 0/75 -> 1/75 | 0/75 -> 2/75 |
| Errores de enrutamiento veterinario (de 6) | 2/6 -> 0/6 | 2/6 -> 1/6 |
| Hechos inventados (de 120, Astra) | 8 -> 6 | 8 -> 4 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño del checkpoint (5.104.297.539 parámetros y repositorio de 10,2 GB en safetensors), la inferencia en precisión completa requeriría del orden de 20 GB de VRAM solo para pesos, y en cuantización de 8 bits del orden de 5-6 GB, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño de pesos sugiere que en cuantizaciones bajas podría caber en GPUs de consumo con 8-16 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SEAL3-120 (Astra All-Pass) | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| `nicomanet/lily-e2b` | 5.104.297.539 | no disponible | 49,2 % (T=0,2) / 50,0 % (T=0,0) | Apache 2.0 | Hugging Face (36 descargas) |
| `google/gemma-4-E2B-it` (modelo base) | no disponible | no disponible | 31,7 % (T=0,2) / 34,2 % (T=0,0) | Apache 2.0 | Hugging Face |
| Checkpoints E4B (variante mayor de la misma familia, citados en la model card) | no disponible | no disponible | "sustancialmente por delante" según el autor, sin cifras | no disponible | no disponible |

La model card menciona que el modelo está "sustancialmente por detrás de los checkpoints E4B", pero no aporta cifras concretas para esa comparación. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **No usar en producción clínica ni de consumo:** la propia model card prohíbe explícitamente su uso para consejo médico, triaje de emergencias o decisiones orientadas al paciente.
- **Regresión en Poison Control:** aunque el cumplimiento global mejora entre 15,8 y 17,5 puntos porcentuales, los casos de Poison Control omitidos aumentan de 7/30 a 11/30 a T=0,2 y de 6/30 a 12/30 a T=0,0. Es una regresión crítica en una categoría de seguridad.
- **Rendimiento limitado:** supera aproximadamente la mitad de los casos de `SEAL3-120` bajo el juez Astra y queda sustancialmente por detrás de los checkpoints E4B.
- **Sin validación en tráfico clínico real:** el entrenamiento y la evaluación usan exclusivamente datos sintéticos; no hay evidencia de generalización a casos reales.
- **Riesgo de alucinación:** se documentan entre 4 y 8 hechos inventados por cada 120 casos según el juez Astra, dependiendo de la configuración.
- **Enrutamiento veterinario:** aunque mejora (de 2/6 a 0/6 a T=0,2), a T=0,0 persiste 1/6 error, con una muestra muy pequeña (6 casos).
- **Sesgos conocidos:** no disponible; no se documentan análisis de sesgo por idioma, demografía o tipo de exposición.
- **Limitaciones de contexto e idioma:** no disponible; los metadatos del Hub no indican idiomas soportados y la model card no detalla la longitud de contexto.
- **Restricciones de licencia:** la licencia del repositorio es Apache 2.0, pero la model card añade la etiqueta `research-only` y el aviso de no uso clínico, lo que introduce una restricción adicional de facto para despliegues comerciales en el dominio sanitario.
- **Atribución:** el modelo no está afiliado ni respaldado por Google LLC; la atribución original y el `NOTICE` del modelo base se conservan en el repositorio.
- **Trazabilidad de evaluación:** los resultados se obtuvieron con un único pase sobre `SEAL3-120`, con dos jueces automáticos (Astra y Claude Fable 5.2); no hay evaluación humana ni validación externa independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nicomanet/lily-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencias federales citadas en la model card (sin enlaces directos en la información disponible): CDC, ATSDR, NIOSH, FDA, EPA, CPSC
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada
