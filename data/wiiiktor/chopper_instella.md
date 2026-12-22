# wiiiktor/chopper_instella

## Resumen

Chopper integrado en Instella-MoE-16B-A3B es un modelo especializado en compresión de contexto para pipelines RAG, desarrollado por el usuario wiiiktor sobre el modelo base AMD Instella-MoE-16B-A3B-Base. No es un modelo generativo al uso: es un «chopper» (recortador) que lee una pregunta junto con los pasajes recuperados y marca cada token como conservar o descartar, devolviendo únicamente citas exactas («chops») que el modelo de respuesta consume después.

La relevancia práctica está en que reduce el texto de entrada a alrededor del 4,9 % en escenarios de 20 pasajes, lo que combate el «context rot» (degradación de respuestas cuando el contexto crece) y mejora la precisión de las respuestas del modelo base del 50,8 % al 64,2 % en su conjunto de evaluación de 400 preguntas multi-salto. Además, reduce la latencia: 162 ms frente a 270 ms del modelo completo leyendo todo, medido en una L40S.

El artefacto publicado pesa 0,5 GB e incluye una LoRA (r128, 119M parámetros) y una cabeza lineal KEEP sobre una porción congelada del modelo base (936M pesos, todos los cabezales de atención y el experto compartido de cada capa, sin expertos enrutados). La licencia es ResearchRAIL, solo para uso académico o de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Slice de transformer MoE (todos los cabezales de atención y experto compartido por capa, sin expertos enrutados) + LoRA r128 + cabeza lineal KEEP |
| Parámetros totales | 936M en la slice + 119M en la LoRA (sobre un base MoE de 16B con 3B activos) |
| Parámetros activos | 936M en la slice, equivalente al 41 % de lo que usa el modelo base por token |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en fp32 según la model card) |
| Idiomas soportados | No disponibles (el conjunto de entrenamiento incluye preguntas en inglés) |
| Licencia | ResearchRAIL (AMD, heredada de Instella-MoE); solo investigación |
| Formato de pesos | safetensors (`chopper_instella.safetensors`) |

## Arquitectura y entrenamiento

El chopper se construye a partir del propio modelo de respuesta: una slice del Instella-MoE-16B-A3B-Base que conserva todos los cabezales de atención (16) y el experto compartido de cada capa, descartando los expertos enrutados. Sobre esa slice congelada se entrenan una LoRA de rango 128 (119M parámetros) y una cabeza lineal KEEP. El modelo lee la pregunta y los pasajes dos veces: en la segunda lectura marca cada token como conservar o descartar, y los tramos conservados se devuelven como citas exactas sin reescritura. Existe además un modo de segunda ronda («round 2») para búsquedas iterativas, en el que el modelo recibe `Searching for: <pregunta de seguimiento>` y `Already found: <chops previos>` y conserva solo el dato que falta.

El entrenamiento usó 234.428 filas: 209.695 de primera ronda (102.654 del chopper universal más preguntas nuevas en inglés) y 24.733 de segunda ronda, con las preguntas de test y sus pasajes dorados eliminados. Se entrenó una época, 39.071 pasos de 6 filas, en una RTX 5090 durante unas 17 horas, con AdamW, lr 1,1e-4 para la LoRA y 1e-3 para la cabeza KEEP, 100 pasos de warm-up, decaimiento lineal en el último 25 % y pérdida BCE ponderada (0,15 en tokens conservados, 0,85 en descartados).

## Capacidades

- Compresión extractiva de contexto: selecciona los tramos relevantes de los pasajes recuperados como citas exactas, sin reescritura.
- Marcado token a token (keep/drop) mediante cabeza lineal KEEP sobre la doble lectura de pregunta y pasajes.
- Segunda ronda de búsqueda: identifica únicamente el dato aún ausente dado el conjunto de chops ya encontrados, sin repetir los previos.
- Integración en pipelines RAG: la salida (`[{"passage", "start", "end", "text"}, ...]`) se pasa directamente al modelo de respuesta.
- Reducción de contexto: mantiene el 4,9 % del texto en 20 pasajes y el 17,9 % en 2-6 pasajes.
- No es un modelo generativo: no produce respuestas, solo selecciona fragmentos.
- Soporte multilingüe: no disponible (entrenamiento documentado en inglés).

## Casos de uso

- RAG de preguntas multi-salto: el chopper reduce 20 pasajes al 4,9 % del texto y eleva la precisión de respuesta del 50,8 % al 64,2 % en el conjunto de evaluación del autor, lo que lo hace adecuado para sistemas de preguntas y respuestas sobre corpus documentales.
- Búsqueda iterativa con múltiples rondas: el modo round 2 permite encadenar búsquedas donde cada ronda conserva solo el hecho que falta, útil en agentes de búsqueda con presupuesto de contexto limitado.
- Reducción de costes de inferencia en producción: al recortar el contexto al 4,9 %, disminuye el número de tokens procesados por el modelo de respuesta, con impacto directo en coste por consulta.
- Mejora de latencia en pipelines RAG: en L40S, el chopper más el modelo de respuesta leyendo los chops tarda 162 ms frente a 270 ms del modelo completo leyendo todo (20 pasajes).
- Atención al cliente con base de conocimiento: el chopper extrae los fragmentos exactos de la documentación relevantes para la consulta, y el modelo de respuesta redacta la contestación sin arrastrar ruido documental.
- Evaluación y auditoría de respuestas: al devolver citas exactas con posición (`start`, `end`) y pasaje, facilita la trazabilidad de la evidencia usada en cada respuesta.
- Investigación sobre context rot: sirve como componente experimental para estudiar cómo la selección extractiva mitiga la degradación con contextos largos.

## Benchmarks y rendimiento

Resultados publicados por el autor en su conjunto de test de 400 preguntas multi-salto (1 a 4 saltos), 20 pasajes por pregunta, con pasajes dorados excluidos del entrenamiento. F1 medido a nivel de carácter frente a las frases doradas; chops con p > 0,5, huecos de 5 tokens o menos unidos y tramos de menos de 4 tokens descartados.

| Escenario | Chop F1 | Precisión / recall | Texto conservado |
|---|---|---|---|
| 20 pasajes | 0,669 | 0,65 / 0,69 | 4,9 % |
| 2-6 pasajes | 0,752 | 0,81 / 0,70 | 17,9 % |
| Round 2 (buscar lo que falta) | 0,689 | 0,62 / 0,78 | 4,5 %; chops previos repetidos: 2,8 % |
| Comparativa: chopper universal mmBERT-small, 20 pasajes | 0,53 | No disponible | No disponible |
| Comparativa: slice del 20 % de MiniCPM3-4B (primer chopper integrado), 20 pasajes | 0,24 | No disponible | No disponible |

Precisión de las respuestas del mismo modelo base (few-shot, evaluadas con gpt-5.6-luna) sobre las mismas 400 preguntas:

| Contexto leído por el modelo de respuesta | Correctas |
|---|---|
| Los 20 pasajes completos | 50,8 % |
| Los chops de los 20 pasajes | 64,2 % |
| Los 48 pasajes (28 aleatorios extra) | 45,2 % |
| Los chops de los 48 pasajes | 64,8 % |
| Solo las frases doradas (cota superior) | 83,0 % |

## Requisitos de hardware

- Memoria: el modelo base Instella-MoE-16B-A3B-Base se ejecuta en CPU con aproximadamente 32 GB de RAM en bf16; la slice del chopper ocupa unos 3 GB de VRAM en GPU.
- GPU recomendadas: el autor midió latencia en una L40S; el entrenamiento se realizó en una RTX 5090.
- GPU de consumo: la slice (3 GB) cabe en cualquier GPU de consumo moderna; el modelo base completo (32 GB en bf16) requiere cuantización o descarga a CPU.
- Despliegue: el código de referencia es `integrated/instella_chopper.py` del repositorio de GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 162 ms en L40S con 20 pasajes (slice leyendo dos veces más el modelo completo leyendo solo los chops), frente a 270 ms del modelo completo leyendo todo.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (20 pasajes) | Licencia |
|---|---|---|---|---|---|
| Chopper integrado en Instella-MoE-16B-A3B | Slice MoE + LoRA + cabeza KEEP | 936M slice + 119M LoRA | No disponible | Chop F1 0,669; respuestas 64,2 % | ResearchRAIL (solo investigación) |
| Chopper universal mmBERT-small (`wiiiktor/chopper_mmbert`) | Chopper universal | No disponible | No disponible | Chop F1 0,53 | MIT |
| Slice del 20 % de MiniCPM3-4B (primer chopper integrado) | Slice integrado | No disponible | No disponible | Chop F1 0,24 | No disponible |

## Limitaciones y advertencias

- Licencia ResearchRAIL: uso exclusivamente académico o de investigación; para uso comercial el autor remite al chopper universal `wiiiktor/chopper_mmbert` (MIT).
- Las restricciones del Attachment A de la licencia AMD ResearchRAIL aplican a estos pesos derivados.
- El modelo no genera respuestas: solo selecciona fragmentos; la calidad final depende del modelo de respuesta y del prompt few-shot empleado.
- Los resultados de respuesta (64,2 %) se evaluaron con un juez automático (gpt-5.6-luna) y un protocolo few-shot concreto; no se documentan evaluaciones con otros modelos de respuesta ni con otros jueces.
- El conjunto de entrenamiento documentado es en inglés; el rendimiento en otros idiomas no está evaluado.
- El repo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de validación independiente.
- La longitud de contexto soportada, los tipos de cuantización y el throughput no están documentados.
- Riesgo de alucinación: no aplica directamente al chopper (no genera texto), pero la selección errónea de fragmentos puede omitir evidencia necesaria para la respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiiiktor/chopper_instella
- Modelo base: https://huggingface.co/amd/Instella-MoE-16B-A3B-Base
- Chopper universal (MIT): https://huggingface.co/wiiiktor/chopper_mmbert
- Código y demo: https://github.com/wiiiktor/chopper_demo (`integrated/instella_chopper.py`)
- Paper de Instella-MoE (AMD): arXiv 2609.00791
