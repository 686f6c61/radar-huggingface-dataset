# VaibhavRaina/Tuna-7.3B

## Resumen
Tuna 7.3B es un modelo de lenguaje de 7.298 millones de parámetros (7.298.011.136 exactamente) desarrollado por DreamTuneLabs para investigación en escritura y revisión. No obstante, el repositorio de Hugging Face únicamente publica resultados de evaluación: los pesos y las respuestas en bruto permanecen privados, por lo que no es posible descargar ni ejecutar el modelo.

La ficha técnica disponible es muy limitada: la arquitectura, los datos de entrenamiento, los idiomas o la licencia no están documentados en la model card. La evaluación reportada por el autor cubre WritingBench (1.000 tareas, media de 3,7876 sobre 10 con un critic Qwen 7B) e IFBench (75/300 en scoring laxo, 25,00%), ejecutada el 23 de diciembre de 2026 en BF16 con vLLM 0.35.0 sobre una NVIDIA L40S.

Su relevancia es metodológica más que práctica: sirve como ejemplo de transparencia parcial en evaluación (publicación de CSV por ítem y condiciones de decodificación) mientras el modelo en sí no está disponible para la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 7.298.011.136 (7,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (espacio máximo usado en la evaluación de IFBench) |
| Tipos de cuantización | no disponible (solo se documenta evaluación en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos privados, no publicados; solo resultados de evaluación en CSV |

## Arquitectura y entrenamiento
La model card no describe la arquitectura del modelo ni los datos de entrenamiento. Se conoce únicamente el tamaño del checkpoint utilizado en la evaluación (`92538edb01c5e8593c8d93ee3cfc17980f08d874`, 7.298.011.136 parámetros), evaluado en BF16 con vLLM 0.35.0 y la plantilla de chat del checkpoint con un mensaje de usuario por prompt y stop IDs 100265 y 100257.

Tampoco se indica si hubo RLHF, DPO u otras fases de ajuste, ni innovaciones técnicas como decodificación especulativa o atención lineal. El autor declara explícitamente que los resultados son autoinformados y que el acceso al modelo es necesario para reproducir la generación.

## Capacidades
- Generación de texto orientada a tareas de escritura y revisión, según la descripción del autor ("research on writing and revision").
- Cumplimiento de instrucciones con restricciones complejas, evaluado mediante IFBench (300 prompts de un solo turno).
- Procesamiento de salidas largas: en WritingBench se fijó un límite de 16.000 tokens de salida y en IFBench se permitió usar el espacio restante de un contexto de 65.536 tokens.
- No consta soporte de tool calling, agentes, visión, audio, modo de razonamiento ni capacidades multilingües específicas; no disponible.
- No consta la existencia de etiquetas think ni de modo thinking.

## Casos de uso
- Evaluación reproducible de escritura: el modelo se ha usado con las 1.000 tareas de WritingBench en 100 subdominios, lo que permite analizar por qué el critic puntúa peor en Literatura y Artes (3.385) que en Educación (4.213).
- Investigación sobre críticos automáticos: la evaluación emplea el critic Qwen 7B de los autores de WritingBench, sirviendo como caso práctico de comparación frente al juez Claude Sonnet 4.5 del leaderboard oficial.
- Estudio de fallos por longitud: 43 respuestas por debajo de 50 tokens promediaron 1,29 frente a 3,99 del resto, lo que permite investigar modos de fallo en generación truncada.
- Análisis de adherencia a instrucciones: los CSV de IFBench por ítem permiten estudiar la brecha entre scoring laxo (25,00%) y estricto (21,33%) y el fallo de instrucciones individuales (92/344 frente a 77/344).
- Reproducción de pipelines con vLLM: las condiciones documentadas (vLLM 0.35.0, BF16, L40S, stop IDs concretos) sirven como referencia para replicar el entorno de inferencia si se obtuviera acceso.
- Auditoría de evaluación autoinformada: el repositorio puede usarse como ejemplo de buena práctica al publicar los datos por ítem y las condiciones de decodificación junto con los resultados agregados.

## Benchmarks y rendimiento

WritingBench (1.000 tareas, critic Qwen 7B, media global 3,7876/10):

| Campo | Tareas | Media sobre 10 |
|---|---:|---:|
| Education | 111 | 4.213 |
| Academic & Engineering | 167 | 4.202 |
| Advertising & Marketing | 128 | 4.125 |
| Finance & Business | 210 | 3.773 |
| Literature & Arts | 183 | 3.385 |
| Politics & Law | 201 | 3.375 |

Grupos descriptivos por longitud de respuesta en WritingBench: 43 respuestas <50 tokens (media 1,29), 37 respuestas que alcanzaron el límite de 16.000 tokens (media 1,54) y 920 restantes (media 3,99).

IFBench (300 prompts, decodificación greedy, contexto de 65.536 tokens):

| Unidad | Laxo | Estricto |
|---|---:|---:|
| Prompts | 75/300 (25,00%) | 64/300 (21,33%) |
| Instrucciones individuales | 92/344 | 77/344 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware
- Inferencia en BF16: el checkpoint tiene 7.298.011.136 parámetros; en BF16 requiere aproximadamente 14,6 GB solo para pesos, más KV cache según la longitud de contexto (hasta 65.536 tokens en la evaluación de IFBench).
- GPU utilizada en la evaluación: una NVIDIA L40S por ejecución (48 GB de VRAM).
- No se han publicado datos de VRAM en otras cuantizaciones ni de si cabe en GPU de consumo; no disponible.
- Motor de despliegue documentado: vLLM 0.35.0. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay datos suficientes para una comparativa fiable: el modelo no publica arquitectura, licencia ni pesos, y la única referencia en la model card es el critic Qwen 7B empleado para puntuar WritingBench, del que no se ofrecen métricas propias comparativas.

| Aspecto | Tuna 7.3B | Critic Qwen 7B (WritingBench) |
|---|---|---|
| Parámetros | 7.298.011.136 | no disponible |
| Contexto | 65.536 tokens (en IFBench) | no disponible |
| Pesos públicos | No | Sí (repositorio enlazado) |
| Licencia | no disponible | no disponible |
| Resultado documentado | 3,7876/10 en WritingBench | No aplica (es el evaluador) |

## Limitaciones y advertencias
- Los pesos y las respuestas en bruto no se publican: el modelo no se puede descargar, ejecutar ni auditar de forma independiente.
- Licencia no disponible; no se puede determinar si permite uso comercial.
- Arquitectura, datos de entrenamiento e idiomas no están documentados, lo que impide evaluar sesgos, cobertura lingüística o seguridad.
- Los resultados son autoinformados por el autor y las condiciones (decodificación, critic, plantilla) pueden cambiar las puntuaciones.
- El resultado de WritingBench no es comparable con el leaderboard oficial, que usa Claude Sonnet 4.5 como juez en lugar del critic Qwen 7B.
- El rendimiento absoluto es bajo: 3,7876/10 de media y 25,00% en IFBench laxo indican una adherencia limitada a instrucciones.
- Señales de fallo en generación: respuestas muy cortas (<50 tokens) promedian 1,29 y respuestas que agotan el límite de longitud promedian 1,54.
- Ocho respuestas de IFBench alcanzaron el límite de longitud y permanecen incluidas en las puntuaciones; once evaluaciones iniciales necesitaron un segundo intento para producir puntuaciones válidas.
- El modelo se presenta para investigación en escritura y revisión; no debe extrapolarse su uso a producción sin datos adicionales.

## Enlaces
- Hugging Face: https://huggingface.co/VaibhavRaina/Tuna-7.3B
- WritingBench (repositorio): https://github.com/Tongyi-Zhiwen/WritingBench
- Critic Qwen 7B: https://huggingface.co/AQuarterMile/WritingBench-Critic-Model-Qwen-7B
- Leaderboard WritingBench: https://huggingface.co/spaces/WritingBench/WritingBench
- IFBench (dataset): https://huggingface.co/datasets/allenai/IFBench_test
- IFBench (scorer): https://github.com/allenai/IFBench
- CSV por ítem de WritingBench: ./writingbench.csv (relativo al repositorio)
- CSV por ítem de IFBench: ./ifbench.csv (relativo al repositorio)
