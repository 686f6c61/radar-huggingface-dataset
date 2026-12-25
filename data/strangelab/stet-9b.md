# strangelab/stet-9b

## Resumen

Stet-9B es un modelo de generación de texto especializado en edición de prosa en inglés, desarrollado por strangelab como un ajuste fino (fine-tune) sobre Qwen/Qwen3.5-9B. Su propósito es reescribir, corregir y condensar textos manteniendo la fidelidad a la fuente: fechas, excepciones, atribuciones y matices legales o técnicos deben sobrevivir intactos a la edición. Frente a la tendencia de los modelos generalistas a "mejorar" el texto alterando el significado, Stet prioriza la preservación de hechos y cualificaciones.

El modelo tiene 9B parámetros (según su nombre y modelo base, no verificado por el recuento de parámetros) y se distribuye en safetensors en BF16, además de una versión GGUF de 5,71 GB para uso local con llama.cpp. La arquitectura subyacente es la de Qwen3.5-9B (transformador denso), y el ajuste se realizó mediante DPO y LoRA/PEFT. Su relevancia actual reside en un nicho concreto: asistentes de escritura y edición técnica donde la fidelidad factual es un requisito, no un extra.

La evaluación publicada por el autor es una comparación ciega de 96 tareas de edición contra Cadence-9B, Qwen3.5-9B base y una variante de Qwen con prompt estricto de doble pasada, con resultados favorables a Stet en preservación de hechos y cualificaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformador denso (base Qwen3.5-9B) |
| Parámetros totales | 9B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (safetensors); GGUF en paquete aparte de 5,71 GB |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF (versión separada) |

## Arquitectura y entrenamiento

Stet-9B parte de Qwen/Qwen3.5-9B, un transformador denso de 9B parámetros, y se ha ajustado como fine-tune mediante DPO (Direct Preference Optimization) con adaptadores LoRA/PEFT. No se han publicado detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni el número de tokens utilizados.

La innovación destacada en la model card es el flujo "verify-and-repair": el modelo se acompaña de un auditor que revisa la edición en una segunda pasada y corrige errores de fidelidad, como cambios de tiempo verbal o eliminación de localizaciones y límites de una observación. En los ejemplos publicados, el auditor marca etiquetas de diagnóstico como `[tense_shift]` y restaura el fragmento original mientras mantiene la mejora de estilo. El paquete GGUF incluye el editor, su auditor correspondiente y un cliente en Python.

## Capacidades

- Generación y reescritura de texto en inglés con foco en prosa clara y concisa.
- Edición técnica y copyediting: corrección, proofreading y condensación de borradores.
- Preservación de hechos: mantiene fechas, excepciones, atribuciones y cualificaciones del texto fuente.
- Parafraseo controlado y conversión de notas fuente en párrafos redactados.
- Autoverificación y reparación mediante un auditor de segunda pasada.
- Acepta instrucciones breves ("briefs") del tipo "haz mi escritura más clara, conserva cada fecha, excepción y atribución".
- Modo conversacional y compatibilidad con endpoints de inferencia.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitado a inglés.
- Visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Edición de documentación técnica: el modelo condensa y clarifica manuales o guías manteniendo cifras, versiones y salvedades, lo que lo hace adecuado para equipos que revisan prosa técnica sin riesgo de introducir cambios factuales.
- Revisión de textos legales o normativos: los ejemplos de la model card muestran conservación de tiempos verbales ("have been working closely") y del alcance de una consulta gubernamental, útil para borradores de comunicación institucional.
- Transformación de notas de campo en párrafos: convierte notas telegráficas (por ejemplo, registros de observación de campo) en prosa coherente sin perder localizaciones ni condiciones de la observación.
- Asistente de escritura para redactores: integrado en un editor o endpoint, responde a briefs de estilo y corrección sobre borradores, reduciendo la deriva semántica frente a modelos generalistas.
- Limpieza de borradores generados por IA: elimina redundancias y "prosa inflada" manteniendo la información del original.
- Flujo local de edición con llama.cpp: el paquete GGUF de 5,71 GB con editor, auditor y cliente Python permite desplegar el flujo completo en una máquina local sin GPU de gran memoria.
- Integración en pipelines de documentación: al ser compatible con vLLM y endpoints de inferencia, puede servir como paso de revisión de estilo en un CI de documentación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados). Evaluación ciega con juez AI en ambos órdenes de presentación, 96 tareas de edición emparejadas, umbral fijo de reparación que difiere del helper descargable.

| Rival | Victorias de Stet | Victorias del rival | Empates | Desacuerdos de orden |
|---|---|---|---|---|
| Cadence-9B | 86 | 6 | 1 | 3 |
| Qwen3.5-9B base | 71 | 13 | 1 | 11 |
| Qwen3.5-9B con prompt estricto y autochequeo (dos pasadas) | 32 | 32 | 18 | 14 |

Datos adicionales declarados por el autor:

- En 80 reescrituras, Stet conservó el 97,54% de los hechos y el 96,84% de las cualificaciones, con 19 errores frente a 27 de Qwen con prompt estricto.
- En las 96 tareas, Stet y Qwen con prompt estricto empataron en conjunto; el juez prefirió a Qwen estricto en 9 de las 16 tareas de notas y a Stet en 3.
- En una comprobación separada de las dos versiones descargables (paquete GGUF), cada una conservó todos los hechos materiales en 4 de 5 ediciones.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada (el autor advierte que no se infiera el tamaño de pesos ni la VRAM a partir del recuento de parámetros). El paquete GGUF ocupa 5,71 GB, lo que orienta su despliegue en memoria de 8-16 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; la disponibilidad de paquete GGUF de 5,71 GB sugiere viabilidad en equipos con 8 GB o más de memoria unificada o VRAM.
- Opciones de despliegue: vLLM (etiqueta en el modelo), llama.cpp para la versión GGUF con cliente Python, soporte de endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stet-9B | 9B | No disponible | 86/96 victorias frente a Cadence-9B; 71/96 frente a Qwen3.5-9B base | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Cadence-9B | 9B (según nombre) | No disponible | 6 victorias frente a Stet en 96 tareas | No disponible | Hugging Face (strangelab) |
| Qwen3.5-9B base | 9B | No disponible | 13 victorias frente a Stet; 32/96 frente a Stet con prompt estricto | Apache-2.0 (base) | Hugging Face (Qwen) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El umbral de reparación fijo usado en la tabla de resultados difiere del helper descargable, que genera un veredicto; los resultados no son directamente trasladables al flujo de quickstart.
- En la comparación con Qwen con prompt estricto y autochequeo, el resultado global fue un empate (32-32-18), con desventaja en tareas de notas.
- Los resultados son declarados por el autor con juez AI ciego y no están verificados; el propio autor recomienda revisar siempre el resultado frente a la fuente.
- Riesgo de alucinación o alteración de hechos si no se usa el auditor o si se aplica el modelo sin brief claro.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; revisar las condiciones de la licencia del modelo base Qwen3.5-9B.
- No se han publicado datos de contexto máximo ni de requisitos de hardware, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/stet-9b
- Versión GGUF con editor, auditor y cliente Python: https://huggingface.co/strangelab/stet-9b-GGUF
- Versión Byline-9B (reescritura más amplia de borradores de IA): https://huggingface.co/strangelab/byline-9b-humanizer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo comparable Cadence-9B: https://huggingface.co/abhisheke203/cadence-9b
- README de referencia con mediciones y limitaciones: https://huggingface.co/strangelab/stet-9b/blob/1529000c508ceecaadf7090ec0825425e2c5ef92/README.md
