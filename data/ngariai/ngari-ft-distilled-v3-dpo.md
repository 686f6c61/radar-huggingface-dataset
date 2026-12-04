# NGARiAI/ngari-ft-distilled-v3-dpo

## Resumen

NGARi ngari-ft-distilled-v3-dpo es un ajuste fino del modelo Qwen2.5-1.5B-Instruct, desarrollado por NGARiAI dentro de su programa "Open Source Saturday". Se trata del tercer checkpoint de una linaje de destilación (v3) que ha sido sometido a una etapa de optimización por preferencias directas (DPO), en lugar de continuar acumulando datos supervisados. El modelo se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M, con un tamaño de fichero de 0,99 GB y 1.543.714.304 parámetros totales, lo que lo sitúa en la categoría de modelos pequeños para despliegue en el borde (edge AI).

El modelo resuelve un problema de formato más que de conocimiento: según la propia model card, el objetivo de la etapa DPO era mejorar la detección de llamadas a herramientas (tool calling), y el resultado es un compromiso explícito. La detección de herramientas subió de 0,35 (en v3) a 0,55, pero la puntuación media de chat cayó de 0,4188 a 0,3679. El autor publica el checkpoint como "resultado de método", no como una mejora de producto, y advierte que está superado por `NGARiAI/ngari-ft-distilled` desde el 29 de noviembre de 2026.

Es relevante ahora por su honestidad metodológica: incluye las ejecuciones de evaluación por ejemplo con los nombres de campo originales, publica la receta de entrenamiento y los datos en `NGARiAI/ngari-datasets`, y rechaza explícitamente presentar comparaciones de capacidad con modelos mayores. Para desarrolladores que evalúan linajes de destilación y el efecto de DPO sobre modelos de 1,5B, este checkpoint es un artefacto de estudio reproducible, no un modelo de producción recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`ngari-ft-distilled-v3-dpo-q4_K_M.gguf`, 0,99 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar y 1.543.714.304 parámetros. El autor declara que el modelo base se ha modificado únicamente mediante el adaptador o ajuste fino descrito en la model card, sin cambios estructurales adicionales. El checkpoint se distribuye en GGUF Q4_K_M, lo que implica una cuantización de 4 bits con bloque K-quant de tamaño medio, orientada a inferencia en CPU y GPU de gama baja.

El entrenamiento de esta versión consiste en una etapa de DPO (Direct Preference Optimization) aplicada sobre el checkpoint v3. No se especifica el número de tokens de entrenamiento, la composición del dataset de preferencias ni los hiperparámetros del DPO. La model card indica explícitamente que "the preference data behind it is not published", aunque la receta general de entrenamiento sí se publica en el repositorio `NGARiAI/ngari-datasets` bajo el directorio `training/`. La innovación técnica destacable no es algorítmica sino metodológica: el autor documenta el trade-off entre tool calling y calidad de chat como resultado del objetivo de preferencias, y adjunta las evaluaciones por ejemplo (`ngari-ft-distilled-v3-dpo_chat_eval.json` y `ngari-ft-distilled-v3-dpo_tool_eval.json`) con los nombres de campo originales del evaluador.

## Capacidades

- Generación de texto conversacional en inglés, heredada del ajuste de instrucciones de Qwen2.5-1.5B-Instruct.
- Detección de llamadas a herramientas (tool calling) mejorada respecto a v3: 0,55 frente a 0,35 según la evaluación del autor.
- Razonamiento multi-turno básico, limitado por el tamaño de 1,5B parámetros.
- Capacidades multilingües: la model card declara únicamente inglés (`language: en`); no se garantiza rendimiento en otros idiomas.
- No se documentan capacidades de visión, audio, modo thinking ni decodificación especulativa.
- Soporte de agentes y razonamiento multi-paso: no documentado; el tool calling mejorado sugiere uso en pipelines simples de función única, no en agentes complejos.

## Casos de uso

- Estudio del efecto de DPO sobre modelos pequeños: el checkpoint permite reproducir la comparación v3 frente a v3-dpo con las evaluaciones adjuntas, útil para investigadores que analizan cómo un objetivo de preferencias desplaza el modelo hacia formatos y away de respuestas correctas.
- Clasificación y enrutamiento de intenciones con salida de herramienta: con una tasa de detección de tool calling de 0,55, puede emplearse como primer filtro en un pipeline que decida si una consulta requiere invocar una API, aceptando que aproximadamente la mitad de los casos requerirán un modelo mayor como respaldo.
- Prototipado en dispositivos de borde: el fichero GGUF Q4_K_M de 0,99 GB cabe en dispositivos con 1-2 GB de RAM libre y puede ejecutarse con llama.cpp u Ollama, adecuado para demos offline en Raspberry Pi o portátiles antiguos.
- Evaluación de linajes de destilación: sirve como punto de comparación en estudios sobre destilación secuencial y degradación de calidad conversacional en modelos de 1,5B.
- Generación de texto corto en inglés para tareas de formato estructurado (JSON, plantillas), donde el sesgo hacia formatos introducido por DPO puede ser una ventaja.
- Docencia y formación: el modelo y su model card ilustran de forma explícita el compromiso entre métricas y la importancia de publicar las evaluaciones negativas, útil en cursos de evaluación de modelos.

## Benchmarks y rendimiento

Los únicos datos publicados son las evaluaciones internas del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual, sin re-derivación:

| Metrica | v3 | v3-dpo | Variacion |
|---|---|---|---|
| Tool detection | 0,35 | 0,55 | +0,20 |
| Chat avg_score | 0,4188 | 0,3679 | -0,0509 |

No se han publicado resultados de benchmarks estándar en la información disponible. El autor rechaza explícitamente presentar resultados de un solo tablero como resultado de flota.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,5 GB con la cuantización Q4_K_M publicada (fichero de 0,99 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM; RTX 3050, RTX 4060, GTX 1650. En GPUs de datacenter (A100, H100) el modelo está infrautilizado y no aporta ventaja.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU discreta de los últimos ocho años, y también en CPU.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta `ollama` en el repo), y cualquier runtime compatible con GGUF. No se distribuyen pesos safetensors en este repositorio, por lo que vLLM y TGI requerirían conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ngari-ft-distilled-v3-dpo | 1,54B | no disponible | Apache-2.0 | GGUF Q4_K_M | Checkpoint superado por `ngari-ft-distilled` |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | no disponible | Apache-2.0 | safetensors, GGUF | Modelo base sin DPO; referencia de calidad conversacional |
| ngari-ft-distilled-v3 | 1,54B | no disponible | Apache-2.0 | GGUF | Versión previa; mejor chat (0,4188), peor tool calling (0,35) |
| ngari-ft-distilled (actual) | no disponible | no disponible | Apache-2.0 | no disponible | Modelo vigente del linaje según la model card |

No se dispone de datos de benchmarks estándar para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint superado: la model card indica "Superseded — 2026-11-29"; el modelo vigente es `NGARiAI/ngari-ft-distilled`. No está mantenido.
- Regresión en calidad de chat: la puntuación media cae de 0,4188 a 0,3679 respecto a v3. El autor lo declara explícitamente: "Not an improvement on v3 for chat".
- Datos de preferencias no publicados: la receta de DPO no es reproducible en su totalidad, aunque la receta general de entrenamiento sí está en `NGARiAI/ngari-datasets`.
- Solo inglés: la model card declara `language: en`; no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación: inherente a un modelo de 1,5B parámetros; no se documentan mitigaciones específicas.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías de rendimiento y desaconseja presentarlo como mejora de producto.
- Contexto no documentado: no se especifica la longitud de ventana, lo que impide planificar cargas con prompts largos.
- Sin datos de benchmarks estándar: no es posible comparar con MMLU, HumanEval o GSM8K de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NGARiAI/ngari-ft-distilled-v3-dpo
- Modelo vigente del linaje: https://huggingface.co/NGARiAI/ngari-ft-distilled
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Datasets y receta de entrenamiento: https://huggingface.co/datasets/NGARiAI/ngari-datasets
- Colección Open Source Saturday: https://huggingface.co/collections/NGARiAI/open-source-saturday-6b0a5e2732568212b40439a4
- Programa y reglas: https://ngari.ai/open-source-saturday
