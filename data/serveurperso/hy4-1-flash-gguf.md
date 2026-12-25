# Serveurperso/Hy4.1-flash-GGUF

## Resumen

Hy4.1-flash es un modelo MoE multimodal (texto e imagen) de 218,9 mil millones de parámetros totales y 12 mil millones activos, desarrollado por Tencent. Esta ficha corresponde a la colección de cuantizaciones GGUF de Serveurperso, publicada el 25 de diciembre de 2026, que permite ejecutar el modelo con llama.cpp en hardware de consumo y de gama profesional mediante una importante reducción de memoria.

La particularidad de esta colección es la separación de la tabla Engram, una tabla de búsqueda por token que puede residir en RAM del sistema o en SSD, de modo que solo el resto de los pesos necesita memoria rápida (GPU). Además, los expertos enrutados de los cuants de Q2 a Q5 se refinan con gguf-refine: partiendo de una matriz de importancia (imatrix), se recalcula el redondeo de los pesos para que la salida de cada experto se aproxime a la del modelo original, manteniendo los mismos tipos y el tamaño estándar de GGUF.

El modelo base destaca en tareas de agente: según la model card, en Agent Arena puntúa junto a Gemini 3.8 Flash, Claude Haiku 5.5 y Grok 4.7 con un coste de 0,06 USD por tarea frente a 0,57 USD de la mediana (23 de diciembre de 2026). Esas cifras corresponden al modelo original con esfuerzo de razonamiento alto, no a las cuantizaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal texto-imagen; detalles de capas no disponibles |
| Parámetros totales | 218.938.353.741 (≈218,9 mil millones) |
| Parámetros activos | 12 mil millones (denominación A12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, IQ4_XS_XL, Q3_K_XL, IQ3_XXS_XL, además de BF16 y matriz de importancia; los tipos de los expertos varían por capa dentro de cada tamaño (layouts publicados) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other", enlazada en el repo del modelo base) |
| Formato de pesos | GGUF (llama.cpp), BF16, proyector de visión mmproj en GGUF BF16 |

Tamaños de la colección (tabla de la model card):

| Cuantización | Tamaño total | Pesos (VRAM/RAM) | Engram (RAM/SSD) | KLD medio docs | Mediana docs | Coincidencia top token docs | KLD medio chat | Mediana chat | Coincidencia top token chat |
|---|---|---|---|---|---|---|---|---|---|
| Q8_0 | 232,8 GB | 165,5 GB | 67,3 GB (Q8_0) | 0,190 | 0,0022 | 92,3 % | 0,271 | 0,0017 | 90,0 % |
| IQ4_XS_XL | 154,3 GB | 86,9 GB | 67,3 GB (Q8_0) | 0,265 | 0,0053 | 89,8 % | 0,380 | 0,0042 | 87,6 % |
| Q3_K_XL | 143,8 GB | 76,5 GB | 67,3 GB (Q8_0) | 0,351 | 0,0083 | 87,9 % | 0,477 | 0,0066 | 85,5 % |
| IQ3_XXS_XL | 132,2 GB | 64,9 GB | 67,3 GB (Q8_0) | 0,464 | 0,0127 | 85,8 % | 0,580 | 0,0107 | 83,7 % |

La KLD es la divergencia KL frente al modelo en BF16 (menor es mejor); "top token" es la frecuencia con que el cuant elige el mismo token que BF16.

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con 218,9 mil millones de parámetros totales y 12 mil millones activos por token, con soporte de visión a través de un proyector multimodal (`mmproj`). La cuantización GGUF conserva esa arquitectura y añade una tabla Engram por token, que en los cuants ocupa 67,3 GB y puede mantenerse en RAM del sistema (`-ot per_layer_token_embd=CPU --lazy-mode off`) o leerse bajo demanda desde SSD (`--lazy-mode on`). No se dispone de detalles sobre el número de capas, el número de expertos ni la arquitectura del codificador visual.

No hay información disponible sobre el dataset de entrenamiento, el número de tokens vistos, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente indica que el modelo original se evaluó en Agent Arena con esfuerzo de razonamiento alto y que el proceso de cuantización usó una matriz de importancia (imatrix) y gguf-refine para reajustar el redondeo de los expertos enrutados en los cuants de Q2 a Q5. El repositorio publica los layouts de tipos por tensor (para `llama-quantize --tensor-type-file`) y los logs crudos de KLD en `kld_data/`.

## Capacidades

- Generación de texto conversacional en formato chat (tags `conversational`, `endpoints_compatible`).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con proyector visual mmproj en BF16.
- Orientado a uso como agente: sesiones de agente, llamadas a herramientas y razonamiento en varios pasos, según los corpus de evaluación de chat de la model card.
- Razonamiento de alto esfuerzo ("high reasoning effort") en el modelo original, según la descripción de Agent Arena.
- Código y matemáticas: los corpus de evaluación incluyen código y matemáticas en la plantilla de chat.
- Capacidad multilingüe: no disponible (idiomas no declarados en los metadatos).
- No se documentan capacidades de audio, modo de pensamiento explícito ni otras modalidades adicionales.

## Casos de uso

- Agentes autónomos en local o en servidor propio: el modelo base compite en Agent Arena con modelos comerciales a un coste mucho menor; con IQ4_XS_XL (86,9 GB de pesos en memoria rápida) se puede desplegar con llama-server y `--jinja` para tareas de agente con llamadas a herramientas.
- Asistencia sobre documentación de imágenes y capturas: al soportar entrada de imagen mediante el mmproj BF16, sirve para extraer información de diagramas, capturas de pantalla o documentos escaneados en flujos de soporte técnico.
- Generación y revisión de código en pipelines internos: el modelo se evaluó sobre código y llamadas a herramientas dentro de su propia plantilla de chat, por lo que encaja en asistentes de revisión de código o agentes de CI/CD que invocan herramientas.
- Evaluación de calidad de cuantizaciones en entornos de investigación: el repositorio publica logs de KLD y corpus de calibración (`kld_data/`), lo que permite reproducir los experimentos y comparar cuants sin acceso a GPU de gran memoria.
- Despliegue en estaciones con 96 GB de VRAM: la model card señala IQ4_XS_XL como el cuant más grande que cabe en una tarjeta de 96 GB (86,9 GB de pesos) dejando la tabla Engram en RAM.
- Procesamiento por lotes con memoria mixta: en servidores con mucha RAM y SSD rápido, IQ3_XXS_XL reduce los pesos a 64,9 GB y mantiene la tabla Engram en SSD o RAM, útil para servicios con pocos recursos de GPU.

## Benchmarks y rendimiento

No hay resultados publicados de benchmarks clásicos (MMLU, HumanEval, GSM8K). Los únicos datos cuantitativos de la model card son las métricas de calidad de cuantización (KLD y coincidencia de top token frente a BF16) y la posición en Agent Arena, sin cifras numéricas de puntuación:

| Métrica | Q8_0 | IQ4_XS_XL | Q3_K_XL | IQ3_XXS_XL |
|---|---|---|---|---|
| KLD medio en docs | 0,190 | 0,265 | 0,351 | 0,464 |
| Mediana KLD en docs | 0,0022 | 0,0053 | 0,0083 | 0,0127 |
| Top token docs | 92,3 % | 89,8 % | 87,9 % | 85,8 % |
| KLD medio en chat | 0,271 | 0,380 | 0,477 | 0,580 |
| Mediana KLD en chat | 0,0017 | 0,0042 | 0,0066 | 0,0107 |
| Top token chat | 90,0 % | 87,6 % | 85,5 % | 83,7 % |

Los corpus de evaluación fueron 56 archivos Markdown de documentación técnica en inglés (comandos de shell, C++ y Python), 12 fragmentos de 4096 tokens para docs y 32 fragmentos de 4096 tokens de chat retenido (conversaciones, sesiones de agente, llamadas a herramientas, código y matemáticas) no presentes en la calibración. En Agent Arena, el modelo original puntúa junto a Gemini 3.8 Flash, Claude Haiku 5.5 y Grok 4.7 a 0,06 USD por tarea frente a 0,57 USD de la mediana (23 de diciembre de 2026).

## Requisitos de hardware

- VRAM para inferencia (solo pesos, sin la tabla Engram): 165,5 GB (Q8_0), 86,9 GB (IQ4_XS_XL), 76,5 GB (Q3_K_XL) y 64,9 GB (IQ3_XXS_XL).
- Memoria adicional para la tabla Engram: 67,3 GB en Q8_0, que puede ir en RAM del sistema o en SSD (con `--lazy-mode on`, a costa de latencia de lectura).
- GPU recomendadas: el cuant más grande para una tarjeta de 96 GB es IQ4_XS_XL; IQ3_XXS_XL (64,9 GB) apunta a tarjetas de 80 GB (A100, H100). No se indica compatibilidad con GPU de consumo en la información disponible: incluso el cuant más pequeño necesita 64,9 GB de memoria rápida para los pesos, por lo que no cabe en RTX 4090 (24 GB) ni similares.
- Despliegue: llama.cpp mediante `llama-server`, con los comandos exactos publicados: `hf download Serveurperso/Hy4.1-flash-GGUF Hy4.1-flash-220B-A12B-v1.0-IQ4_XS_XL.gguf mmproj-Hy4.1-flash-220B-A12B-v1.0-BF16.gguf` y `llama-server -m ... --mmproj ... -ot per_layer_token_embd=CPU --lazy-mode off -ngl 999 --jinja`.
- Latencia y throughput: no disponibles; no se publican mediciones de rendimiento de inferencia. La única referencia de coste es la de Agent Arena sobre el modelo original (0,06 USD por tarea).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash (original, Tencent) | 218,9 mil millones totales / 12 mil millones activos | no disponible | Puntuación en Agent Arena junto a Gemini 3.8 Flash, Claude Haiku 5.5 y Grok 4.7 (sin cifras) | tencent-hy-license | Repo `tencent/Hy4.1-flash` en Hugging Face |
| Hy4.1-flash GGUF (Serveurperso, este repo) | Mismos parámetros que el original | no disponible | Calidad de cuantización medida por KLD frente a BF16 (tabla anterior) | tencent-hy-license | Este repositorio GGUF, 1103,7 GB |
| Gemini 3.8 Flash | no disponible | no disponible | Referencia en Agent Arena junto a Hy4.1-flash | Propietaria | No aplica (servicio comercial) |
| Claude Haiku 5.5 | no disponible | no disponible | Referencia en Agent Arena junto a Hy4.1-flash | Propietaria | No aplica (servicio comercial) |
| Grok 4.7 | no disponible | no disponible | Referencia en Agent Arena junto a Hy4.1-flash | Propietaria | No aplica (servicio comercial) |

No se dispone de comparativas numéricas con otros modelos abiertos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El repositorio ocupa 1103,7 GB: incluye BF16 (438,8 GB), todos los cuants, el mmproj, la imatrix, layouts y logs. Hay que descargar solo los archivos necesarios.
- La tabla Engram (67,3 GB) no cabe en la memoria rápida de una GPU de 96 GB junto con los pesos; requiere RAM del sistema o SSD. Con `--lazy-mode on` la latencia de lectura desde SSD puede penalizar el rendimiento (no cuantificado).
- El modelo base tiene 218,9 mil millones de parámetros: no es viable en GPU de consumo con ninguna cuantización publicada.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación ni evaluaciones de seguridad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no declarados; las evaluaciones de cuantización se hicieron con corpus en inglés, por lo que el comportamiento en castellano no está medido.
- Longitud de contexto: no disponible; no se puede planificar el uso en conversaciones largas sin consultar la documentación del modelo base.
- Licencia `tencent-hy-license` (licencia "other"): hay que revisar las restricciones de uso comercial y redistribución en el archivo LICENSE del repo base antes de producción.
- Las cifras de Agent Arena corresponden al modelo original en BF16 con esfuerzo de razonamiento alto, no a las cuantizaciones; la degradación por cuantización solo está acotada por las métricas de KLD y coincidencia de top token publicadas.
- Los cuants mezclan tipos por capa dentro de cada tamaño: es necesario usar el GGUF tal como se distribuye (o el layout publicado) para reproducir la calidad medida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Serveurperso/Hy4.1-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Herramienta gguf-refine: https://github.com/AesSedai/gguf-refine
- Agent Arena (Hy4.1-flash): https://arena.ai/leaderboard/agent/models/hy4.1-flash-high-pi5c
- Logs de calidad KLD: https://huggingface.co/Serveurperso/Hy4.1-flash-GGUF/tree/main/kld_data
- Proyector de visión: https://huggingface.co/Serveurperso/Hy4.1-flash-GGUF/blob/main/mmproj-Hy4.1-flash-220B-A12B-v1.0-BF16.gguf
- Matriz de importancia: https://huggingface.co/Serveurperso/Hy4.1-flash-GGUF/blob/main/Hy4.1-flash-220B-A12B-v1.0-imatrix.gguf
- Layouts de tipos por tensor: https://huggingface.co/Serveurperso/Hy4.1-flash-GGUF/tree/main/layouts
