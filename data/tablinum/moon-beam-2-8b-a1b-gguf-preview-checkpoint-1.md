# tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1

## Resumen

Moon-Beam 2 · 8B-A1B · Checkpoint 1 es un checkpoint intermedio de investigación de la familia Moon-Beam 2, publicada por el usuario tablinum en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) de aproximadamente 8.000 millones de parámetros totales y unos 1.000 millones activos, cuantizado en formato GGUF con precisión MXFP4 para su ejecución en llama.cpp.

El modelo está pensado como material reproducible de investigación: corresponde a un punto intermedio del entrenamiento (2.278 pasos, unos 300 millones de tokens) previo a la etapa de contexto largo, por lo que mantiene una ventana de 131.072 tokens. Su relevancia radica en que supera a Moon-Beam 1 en 8 de las 11 pruebas de razonamiento evaluadas, con mejoras notables en GPQA Diamond (de 54,17 % a 61,99 %) e IMO-AnswerBench (de 18,75 % a 31,50 %).

La versión final recomendada por el autor es otra: el release completo Moon-Beam 2, con ventana de 3,1 millones de tokens y un mecanismo de registro de sesión para recuperar conversaciones largas. Este checkpoint debe considerarse, por tanto, una instantánea de investigación y no un modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con "lite-beam" y uso único de cada capa por token |
| Parámetros totales | 7.893.392.800 (≈ 8B) |
| Parámetros activos | ≈ 1B (según la nomenclatura 8B-A1B del autor) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | GGUF con MXFP4; el repositorio incluye varios ficheros cuantizados (entre ellos Q4_K_M) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 39,9 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) con aproximadamente 8B de parámetros totales y cerca de 1B activos por token. El autor la describe como "lite-beam" y especifica que el modelo usa cada capa una sola vez por token. El checkpoint corresponde a la etapa 1 del entrenamiento: los 8B de parámetros llevaban 2.278 pasos de entrenamiento con el bucle de entrenamiento en su sitio, lo que equivale a unos 300 millones de tokens. La etapa de contexto largo llegó después, de modo que esta instantánea conserva la ventana de 131.072 tokens en lugar de la ventana de 3,1M del release final.

El autor menciona un modo de dos pasadas en el que SGLang ejecuta una copia de 32 capas del modelo, duplicando las capas 12 a 19 con routers propios para la segunda pasada. Esta configuración coincidió con la referencia en PyTorch en 64 de 64 tokens consecutivos en chat, matemáticas, uso de herramientas y prompts de 3.000 tokens. No se detalla en la información disponible la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. El modelo emplea etiquetas think para el razonamiento y el autor recomienda activar el modo de pensamiento.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático de alto nivel: resuelve problemas de competición (AIME 2024/2025/2026, HMMT, IMO-AnswerBench) con promedios de varias pasadas.
- Razonamiento científico y de conocimiento experto: evaluado en GPQA Diamond y Humanity's Last Exam.
- Modo de pensamiento (etiquetas think) con cadenas de razonamiento largas; el autor recomienda reservar al menos 32K tokens de salida para problemas difíciles.
- Uso de herramientas (tool use), verificado en las pruebas de paridad con la referencia PyTorch.
- Soporte de dos pasadas con routers específicos en las capas 12 a 19 (implementación de referencia en SGLang).
- Capacidades multilingües: no disponibles; el modelo está etiquetado únicamente como inglés.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación reproducible en MoE: el checkpoint permite replicar los resultados intermedios del entrenamiento de Moon-Beam 2, comparar la evolución respecto a Moon-Beam 1 y validar el bucle de entrenamiento con 2.278 pasos documentados.
- Evaluación de razonamiento matemático: con 131K de contexto y modo de pensamiento, puede usarse para generar soluciones paso a paso en problemas de tipo AIME u Olimpiada, con muestreo a temperatura 1,0, top-p 0,95 y top-k 20.
- Experimentos de inferencia en dos pasadas: al duplicar las capas 12 a 19 con routers propios, el modelo sirve para estudiar si una segunda pasada mejora la precisión en tareas de razonamiento, con paridad verificada frente a PyTorch.
- Despliegue local con llama.cpp: al estar en GGUF con MXFP4, puede ejecutarse con `llama-server` en equipos con GPU consumer, útil para prototipos de asistentes conversacionales en inglés.
- Análisis de conversaciones largas en investigación: la ventana de 131K permite estudiar el comportamiento del modelo en prompts extensos antes de pasar al release final con registro de sesión.
- Evaluación comparativa de cuantizaciones: el repositorio incluye varios ficheros GGUF, lo que permite medir el impacto de la cuantización en las métricas de razonamiento del propio autor.
- Base para pipelines de tool calling en prototipos: el soporte de uso de herramientas verificado en las pruebas de paridad lo hace apto para experimentos de agentes de un solo paso en entornos de investigación.

## Benchmarks y rendimiento

Resultados publicados por el autor (BF16 en SGLang, modo de pensamiento activado, temperatura 1,0, top-p 0,95, top-k 20, hasta 32K tokens de salida):

| Prueba | Ling-3.0-tiny | Moon-Beam 1 | Checkpoint 1, una pasada | Checkpoint 1, dos pasadas |
|---|---:|---:|---:|---:|
| GSM8K (n=1.319) | 94,92 % | 95,53 % | 95,45 % | 95,38 % |
| GSM8K-Platinum (n=1.209) | 97,77 % | 98,10 % | 97,77 % | 97,77 % |
| MATH-500 (n=500) | 84,40 % | 86,00 % | 87,20 % | 87,40 % |
| GPQA Diamond (198 × 4, avg@4) | 50,51 % | 54,17 % | 61,99 % | 60,86 % |
| AIME 2026 (30 × 8, avg@8) | 51,67 % | 60,83 % | 65,83 % | 64,17 % |
| AIME 2025 (30 × 8, avg@8) | 53,33 % | 55,00 % | 60,00 % | 60,00 % |
| AIME 2024 (30 × 8, avg@8) | 65,00 % | 72,08 % | 77,08 % | 75,42 % |
| HMMT Feb 2026 (33 × 8, avg@8) | 28,03 % | 31,82 % | 35,23 % | 34,09 % |
| HMMT Feb 2025 (30 × 8, avg@8) | 42,92 % | 52,92 % | 42,50 % | 43,75 % |
| IMO-AnswerBench (n=400) | 15,25 % | 18,75 % | 31,50 % | 32,00 % |
| Humanity's Last Exam (solo texto, n=2.158, juzgado) | 4,08 % (88) | 5,89 % (127) | 7,46 % (161) | 6,81 % (147) |

Notas del autor: no hubo diferencias significativas entre una y dos pasadas (McNemar pareado: p = 0,39 en Humanity's Last Exam, p = 0,90 en IMO-AnswerBench, p = 1,0 en MATH-500 y GSM8K). En Humanity's Last Exam, una pasada superó a Ling-3.0-tiny (p = 3,8e-7) y a Moon-Beam 1 (p = 0,025). En GPQA Diamond, el 97,6 % de las respuestas del checkpoint terminaron dentro del límite de 32K, frente al 68,3 % de Moon-Beam 1 y el 58,3 % de Ling-3.0-tiny. El juez de Humanity's Last Exam fue Qwen3-30B-A3B-Instruct-2507-FP8 con el prompt oficial.

Comprobación previa con decodificación voraz (greedy):

| Prueba | Moon-Beam 1 | Dos pasadas | Una pasada |
|---|---:|---:|---:|
| GSM8K (1.319 problemas) | 93,4 % | 88,2 % | 88,9 % |
| GSM8K-Platinum (1.209, limpiado a mano) | 96,2 % | 91,5 % | 92,5 % |
| MATH-500 | 89,4 % | 86,2 % | 88,6 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Con ≈ 8B de parámetros totales, una cuantización Q4_K_M ronda los 4-5 GB de pesos, más la caché KV para 131.072 tokens, que puede ser el factor dominante.
- GPU recomendadas: no disponibles en la información. El autor valida SGLang sobre BF16 (entorno de servidor) y llama.cpp con `-ngl 99` para descarga completa en GPU.
- GPU consumer: el formato GGUF y el tamaño de los pesos hacen viable la ejecución en GPU consumer; el autor no especifica modelos concretos.
- Opciones de despliegue: llama.cpp (`llama-server` con `-c 131072 -ngl 99 -fa on`) y SGLang (usado para los benchmarks y para la variante de dos pasadas). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que las respuestas difíciles pueden necesitar al menos 32K tokens de salida.
- Parámetros de muestreo recomendados: temperatura 1,0, top-p 0,95, top-k 20, con modo de pensamiento activado. No usar decodificación voraz ni temperaturas bajas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 2 · 8B-A1B · Checkpoint 1 | ≈ 8B totales, ≈ 1B activos | 131.072 | GPQA Diamond 61,99 %; IMO-AnswerBench 31,50 % | MIT | GGUF en Hugging Face |
| Moon-Beam 1 | no disponible | no disponible | GPQA Diamond 54,17 %; IMO-AnswerBench 18,75 % | no disponible | referenciado por el autor |
| Ling-3.0-tiny | no disponible | no disponible | GPQA Diamond 50,51 %; IMO-AnswerBench 15,25 % | no disponible | referenciado por el autor |
| Moon-Beam 2 (release final) | ≈ 8B totales, ≈ 1B activos | 3,1M con registro de sesión | no disponible | MIT (según el checkpoint) | GGUF en Hugging Face |

El checkpoint supera a Moon-Beam 1 y a Ling-3.0-tiny en 8 de 11 pruebas, aunque pierde frente a Moon-Beam 1 en HMMT Feb 2025 (42,50 % frente a 52,92 %). Los datos de Ling-3.0-tiny y Moon-Beam 1 proceden de la propia model card del checkpoint.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación, no un modelo final: el autor recomienda usar el release completo Moon-Beam 2 para cualquier uso real.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Riesgo de bucles de repetición en razonamientos largos si se usa decodificación voraz o temperaturas bajas; el autor lo advierte explícitamente.
- Los problemas difíciles pueden requerir al menos 32K tokens de salida; en GPQA Diamond, el 2,4 % de las respuestas no terminó dentro de ese límite.
- El modo de dos pasadas requiere una implementación específica (copia de 32 capas con las capas 12 a 19 duplicadas y routers propios), no disponible en llama.cpp estándar.
- Licencia MIT: permite uso comercial, pero al ser un checkpoint de investigación no hay garantías de calidad ni soporte.
- Riesgo de alucinación: no cuantificado en la información disponible; Humanity's Last Exam se sitúa en el 7,46 %, lo que indica margen amplio de mejora en conocimiento experto.
- Sesgos conocidos: no disponibles.
- El repositorio ocupa 39,9 GB por incluir múltiples cuantizaciones; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Hugging Face (checkpoint): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Release final Moon-Beam 2: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Primer experimento (Moon-Beam 2 Research): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
