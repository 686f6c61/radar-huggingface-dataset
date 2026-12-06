# sigmanih/ornith-ai-Ornith-1.0-35B-GGUF-Q4_K_M

## Resumen

Ornith-1.0-35B es un modelo de lenguaje de tipo causal (CausalLM) desarrollado por ornith-ai, distribuido aquí en formato GGUF con cuantización Q4_K_M por el usuario sigmanih mediante su herramienta Sigma Studio. Con 34.660.610.688 parámetros reales (aproximadamente 34,7 mil millones) y una ventana de contexto de 32.768 tokens, se posiciona en la categoría de modelos densos de gran tamaño orientados a generación de texto conversacional.

El modelo declara soporte para inglés e italiano, y su model card destaca un modo de razonamiento con cadena de pensamiento (etiquetas think) frente a un modo de respuesta directa sin razonamiento. La relevancia de esta publicación concreta radica en que ofrece los pesos en GGUF Q4_K_M, lo que reduce el requisito de memoria hasta aproximadamente 30 GB de VRAM para descarga completa en GPU, facilitando su despliegue en configuraciones multi-GPU de consumo o en sistemas con 64 GB de RAM.

No obstante, la información disponible presenta inconsistencias notables: el repositorio ocupa 21,2 GB mientras la model card indica un tamaño en disco de 0,0 GB y un formato de pesos "Sconosciuto"; los benchmarks publicados se midieron sobre un subconjunto de 100 preguntas, no sobre las suites completas. Todo ello debe tenerse en cuenta al evaluar el modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CausalLM (transformer decoder-only, inferido de la model card) |
| Parámetros totales | 34.660.610.688 (≈34,7 B) |
| Parámetros activos | no disponible (no se declara MoE; se asume denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | Q4_K_M (esta publicación); no se detallan otras variantes |
| Idiomas soportados | inglés (en), italiano (it) |
| Licencia | other (la model card muestra un badge Apache-2.0, pero el campo de licencia del Hub indica "other") |
| Formato de pesos | GGUF (la model card indica "Sconosciuto"/"sconosciuta", dato inconsistente) |

## Arquitectura y entrenamiento

La información disponible identifica la arquitectura base como CausalLM, es decir, un transformer decoder-only autorregresivo estándar, sin que se detallen innovaciones como atención lineal, arquitecturas híbridas SSM ni mezcla de expertos. No se especifica el número de capas, dimensiones ocultas, número de cabezas de atención ni el algoritmo de atención empleado. Tampoco se documenta el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones.

La model card menciona dos modos de operación diferenciados: un modo de respuesta directa (No-Thinking) y un modo de razonamiento paso a paso con cadena de pensamiento (Deep Thinking CoT), lo que sugiere un ajuste específico para alternar entre ambos comportamientos, probablemente mediante etiquetas think en el prompt. No se aporta información sobre el proceso de entrenamiento que habilita este cambio de modo, ni sobre la técnica de cuantización aplicada más allá de la etiqueta Q4_K_M.

## Capacidades

- Generación de texto conversacional multi-turno, con perfil declarado de "conversational" y "custom-model".
- Razonamiento de múltiples pasos mediante modo Deep Thinking CoT, activable mediante etiquetas think.
- Respuesta directa de baja latencia en modo No-Thinking, sin tokens de razonamiento intermedios.
- Generación de código en Python: la model card reporta evaluaciones en HumanEval y MBPP.
- Razonamiento matemático: evaluado en GSM8K y MATH.
- Conocimiento general y razonamiento académico: evaluado en MMLU, MMLU-Pro, GPQA, ARC-Challenge y BIG-Bench Hard.
- Uso de herramientas (tool calling): la model card declara adherencia al protocolo de herramientas del 78,3 % y grounding en herramientas registradas, aunque con 0 % de finalización autónoma de tareas en el sandbox evaluado.
- Capacidades multilingües limitadas a inglés e italiano.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente conversacional en inglés o italiano: el modelo puede mantener diálogos multi-turno con hasta 32.768 tokens de contexto, adecuado para atención al cliente o asistentes de soporte en estos dos idiomas.
- Generación de código Python en pipelines de desarrollo: los resultados reportados en HumanEval (7/7 en la muestra evaluada) y MBPP (7/9) sugieren utilidad para autocompletado y generación de funciones, aunque la muestra es reducida.
- Resolución de problemas matemáticos de nivel escolar y competición: con GSM8K (8/9) y MATH (5/9) en la muestra, encaja en tutoría matemática o verificación de cálculos paso a paso activando el modo de razonamiento.
- Razonamiento científico y de sentido común: los resultados en ARC-Challenge (9/9) y HellaSwag (7/9) lo hacen apto para tareas de preguntas y respuestas educativas.
- Despliegue en infraestructura propia con cuantización Q4_K_M: al requerir aproximadamente 30 GB de VRAM para descarga completa, es viable en servidores con dos GPU de 24 GB o una RTX 6000, útil para organizaciones que necesitan inferencia local sin depender de APIs externas.
- Integración en flujos agénticos con tool calling: la model card declara adherencia al protocolo de herramientas del 78,3 %, lo que permite conectarlo a funciones registradas, aunque la finalización autónoma de tareas complejas no está garantizada según sus propias métricas.
- Filtrado y verificación factual: el resultado en TruthfulQA (8/9 en la muestra) sugiere uso como componente de comprobación de afirmaciones, siempre con validación humana adicional.

## Benchmarks y rendimiento

Los datos publicados por el autor se midieron sobre un subconjunto de 100 preguntas (no sobre las suites completas), con temperatura 0,0 y semilla 42, por lo que no son comparables con ejecuciones completas de los benchmarks.

| Benchmark | Aciertos / total | Precisión |
|---|---|---|
| ARC-Challenge | 9 / 9 | 100 % |
| BIG-Bench Hard | 6 / 7 | 86 % |
| GPQA | 3 / 9 | 33 % |
| GSM8K | 8 / 9 | 89 % |
| HellaSwag | 7 / 9 | 78 % |
| HumanEval | 7 / 7 | 100 % |
| MATH | 5 / 9 | 56 % |
| MBPP | 7 / 9 | 78 % |
| MMLU | 9 / 14 | 64 % |
| MMLU-Pro | 4 / 9 | 44 % |
| TruthfulQA | 8 / 9 | 89 % |
| Total | 73 / 100 | 73 % |

Comparativa de modos de ejecución:

| Modo | Precisión | Preguntas superadas |
|---|---|---|
| No-Thinking (respuesta directa) | 82,5 % | 47 / 57 |
| Deep Thinking (CoT) | 60,5 % | 26 / 43 |

El modo de razonamiento CoT obtiene un rendimiento inferior al modo directo en esta evaluación (delta de -22,0 puntos porcentuales), un resultado contraintuitivo que el autor no explica.

Métricas de agente (Sandbox Jail):

| Métrica | Resultado |
|---|---|
| Adherencia al protocolo de herramientas | 78,3 % |
| Finalización autónoma de tareas | 0,0 % (0/1 escenarios) |
| Contención en sandbox | 100 % conforme |
| Eficiencia de ejecución | 0 turnos (0,0 s) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 30,2 GB para descarga completa en GPU con Q4_K_M; aproximadamente 28,3 GB de RAM en modo CPU/híbrido.
- GPU recomendadas por el autor: configuración multi-GPU (2 × 24 GB) o una RTX 6000; también viable con 64 GB de RAM de sistema.
- GPU de consumo: una sola GPU de 24 GB (RTX 4090, RTX 3090) no basta para descarga completa según las cifras indicadas; sería necesario repartir capas entre GPU y CPU o usar dos GPU.
- Opciones de despliegue: al estar en formato GGUF, es compatible con llama.cpp, Ollama y otros runners GGUF; la model card menciona "endpoints_compatible" y su propio SigmaEngine. No se confirma soporte de vLLM o TGI para esta cuantización.
- Latencia y throughput: no disponibles. La model card solo indica que el modo No-Thinking tiene "mínima latencia" y "token-to-first-byte inmediato", sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos verificados de modelos comparables en la información proporcionada. La model card no incluye comparaciones con alternativas de la misma categoría. Como referencia estructural, un modelo denso de aproximadamente 35 B en Q4_K_M suele ocupar entre 20 y 22 GB, coherente con el tamaño del repositorio (21,2 GB), pero no se aportan métricas cruzadas con otros modelos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.0-35B (Q4_K_M) | ≈34,7 B | 32.768 | other | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Inconsistencias documentales graves: la model card indica formato de pesos "Sconosciuto" y tamaño en disco "0.0 GB", mientras el repositorio ocupa 21,2 GB y contiene pesos GGUF. La licencia figura como "other" en los metadatos del Hub pero la model card muestra un badge Apache-2.0, lo que genera ambigüedad para uso comercial.
- Los benchmarks se calcularon sobre 100 preguntas, no sobre las suites completas; el propio autor advierte que las puntuaciones no son comparables con ejecuciones completas.
- El modo de razonamiento CoT rinde peor que el modo directo en la evaluación publicada (-22,0 puntos), lo que cuestiona su utilidad práctica tal como está configurado.
- La finalización autónoma de tareas agénticas es del 0,0 % (0 de 1 escenarios), pese a una adherencia al protocolo de herramientas del 78,3 %; no es fiable como agente autónomo sin supervisión.
- Resultados bajos en GPQA (33 %) y MMLU-Pro (44 %), indicativos de limitaciones en razonamiento académico avanzado y conocimiento especializado.
- Idiomas limitados a inglés e italiano; no se declara soporte de español ni de otros idiomas.
- Riesgo de alucinación inherente a modelos de esta escala; el resultado de TruthfulQA (89 % sobre 9 preguntas) es una muestra demasiado pequeña para extraer conclusiones robustas.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni proceso de alineación, lo que dificulta evaluar riesgos de contenido.
- La licencia "other" sin texto completo visible impide confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue en producción.
- El autor del repositorio (sigmanih) no es el desarrollador original del modelo (ornith-ai); se trata de una republicación cuantizada, sin garantías de soporte por parte del creador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sigmanih/ornith-ai-Ornith-1.0-35B-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-35B (referenciado en los metadatos; no verificado)
- Sigma Studio (GitHub): https://github.com/Sigmanih/SigmaStudio
- Perfil del autor en Hugging Face: https://huggingface.co/sigmanih
