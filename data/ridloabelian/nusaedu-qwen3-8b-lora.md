# ridloabelian/nusaedu-qwen3-8b-lora

## Resumen

NusaEdu-8B v1.0 LoRA es un adaptador PEFT (LoRA de rango 32) sobre el modelo base Qwen/Qwen3-8B de Alibaba, entrenado por Ridlo Abelian para razonamiento educativo en indonesio. El modelo está especializado en tareas de evaluación y oposición indonesias: UTBK-SNBT, CPNS/PPPK (TIU/TWK/TKP), currículo Merdeka STEM, fiscalidad para pymes y olimpiadas OSN, con un flujo de razonamiento en indonesio puro mediante etiquetas think y un formato estandarizado de respuesta final.

El adaptador resuelve un problema concreto: los modelos generalistas como Qwen3-8B derivan al inglés durante el razonamiento matemático y no siguen rúbricas de corrección del sistema educativo indonesio. Según la model card, el ajuste eleva la precisión exacta verificable del 42,78% al 69,72% en un conjunto de test no visto de 360 problemas, y la pureza de razonamiento en indonesio del 0% al 99,44%.

Es relevante porque demuestra un caso de ajuste fino pequeño (0,4 GB de adaptador, entrenado en una NVIDIA L4 de 22 GB durante 2 épocas) que mejora drásticamente el comportamiento lingüístico y de formato de un modelo de 8B, con datos de entrenamiento verificados con SymPy y sin fugas entre particiones. La licencia Apache-2.0 y la existencia de una versión GGUF para Ollama facilitan su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA (r=32) |
| Parametros totales | ~8B en el modelo base; adaptador LoRA de 0,4 GB en disco (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | Q4_K_M disponible en la versión GGUF publicada; el adaptador se distribuye en safetensors (PEFT) y lora-f16 para GGUF |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT/safetensors (adaptador); GGUF + lora-f16 en el repositorio ridloabelian/nusaedu-qwen3-8b-gguf |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 montado sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. El entrenamiento se realizó en una NVIDIA L4 con 22,0 GB de VRAM en precisión nativa bf16, durante 2 épocas, con 226 pasos de optimizador, tamaño de lote efectivo de 16 y tasa de aprendizaje de 0,00015, alcanzando una pérdida de validación de 1,3.

Los datos provienen del dataset ridloabelian/nusaedu-bench, compuesto por 2.340 problemas verificados con SymPy o Python exacto, con cero fugas entre particiones de entrenamiento y test. El ajuste enseña al modelo a razonar íntegramente en indonesio dentro de las etiquetas think y a emitir la respuesta con el formato "Jawaban Akhir: ...". La evaluación se realiza sobre un conjunto no visto de 360 problemas (60 por cada uno de 6 dominios).

## Capacidades

- Generación de texto y razonamiento paso a paso en indonesio, con etiquetas think y formato de respuesta final estandarizado.
- Resolución de problemas STEM verificables (matemáticas, física, química) con respuestas exactas comprobables.
- Preparación de exámenes indonesios: UTBK-SNBT, CPNS/PPPK (TIU, TWK, TKP) y olimpiadas OSN.
- Aplicación de rúbricas de corrección del currículo Merdeka, con completitud de pasos evaluada al 82,85%.
- Capacidad de abstención calibrada: el modelo reconoce cuándo no puede responder (76,67% de acierto en abstención sobre 60 casos).
- Razonamiento en indonesio puro con tasa de deriva a otros idiomas del 0,28%.
- Soporte de conversación multi-turno (pipeline conversational).
- Tool calling, function calling, agentes y visión: no disponibles en la información proporcionada (el adaptador se centra en razonamiento textual educativo).

## Casos de uso

- Preparación de UTBK-SNBT: el modelo genera explicaciones paso a paso en indonesio para preguntas de matemáticas, física y química, siguiendo el formato de rúbrica del examen; su 82,85% de completitud de pasos lo hace adecuado como tutor automático de repaso.
- Simulacros de CPNS/PPPK: puede resolver y justificar preguntas de TIU (razonamiento numérico y verbal), TWK y TKP con respuestas verificables, útil para plataformas de formación de funcionarios.
- Corrección automática de ejercicios STEM: con un 69,72% de precisión exacta en problemas no vistos y verificación SymPy en el dataset, sirve como primer filtro de corrección en plataformas educativas, derivando los casos dudosos a revisión humana.
- Asistente de fiscalidad para pymes: el ajuste cubre el dominio "Pajak UMKM" (impuestos para microempresas), permitiendo responder consultas sobre obligaciones fiscales indonesias con razonamiento trazable.
- Tutor con abstención responsable: en escenarios donde el modelo no tiene información suficiente, su 76,67% de precisión de abstención evita respuestas inventadas, algo crítico en contextos educativos donde un error se propaga al alumno.
- Despliegue local en aulas o dispositivos con recursos limitados: la versión GGUF Q4_K_M con lora-f16 permite ejecutar el modelo en Ollama sobre hardware modesto, sin depender de API externa ni conexión a internet.
- Generación de material didáctico en indonesio: redacción de soluciones modelo y explicaciones curriculares con pureza lingüística del 99,44%, evitando mezclas con inglés en el razonamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en NusaEdu-Bench Unseen Test (360 problemas, 60 por dominio, 6 dominios):

| Metrica (n = 360 no vistos) | Qwen/Qwen3-8B sin ajustar | NusaEdu-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Exact Verifiable Answer Accuracy | 42,78% | 69,72% | +26,94 pp |
| Bahasa Indonesia Reasoning Purity | 0,00% | 99,44% | +99,44 pp |
| Non-Indonesian Drift Rate (menor es mejor) | 56,94% | 0,28% | -56,66 pp |
| Rubric Step Completeness | 36,69% | 82,85% | +46,16 pp |
| Abstention Accuracy (n = 60) | 58,33% | 76,67% | +18,34 pp |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son declarados por el autor y figuran como no verificados en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade solo 0,4 GB en disco; el modelo base Qwen3-8B en bf16 requiere aproximadamente 16 GB de VRAM, y en cuantización Q4_K_M alrededor de 5-6 GB (estimación basada en el tamaño del modelo base, no en datos publicados del autor).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L4 de 22 GB; para inferencia en bf16 se recomienda A100 40 GB, H100 o L40S; en cuantización Q4_K_M cabe en RTX 4090 (24 GB) y GPUs consumer de 8-12 GB.
- Cabe en GPU consumer: sí, mediante la versión GGUF Q4_K_M con lora-f16.
- Opciones de despliegue: Ollama (versión GGUF publicada), llama.cpp con soporte de adaptadores LoRA, vLLM y TGI con el adaptador PEFT cargado sobre Qwen3-8B. El repositorio incluye un Space de playground.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaEdu-8B v1.0 LoRA | 8B (base) + LoRA r=32 | No disponible | 69,72% exactitud verificable; 99,44% pureza en indonesio | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3-8B (base) | 8B | No disponible | 42,78% exactitud verificable; 0% pureza en indonesio | Apache-2.0 | Hugging Face |
| Otros modelos de razonamiento educativo en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es contra el modelo base sin ajustar, que muestra una mejora de +26,94 puntos porcentuales en exactitud y +99,44 puntos en pureza lingüística. No se han identificado en la información proporcionada alternativas especializadas en educación indonesia para comparar.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados en el model-index; no hay evaluación independiente publicada.
- El modelo está especializado exclusivamente en indonesio y en dominios educativos indonesios; su rendimiento fuera de esos dominios o en otros idiomas no está caracterizado.
- La precisión exacta del 69,72% implica que aproximadamente 3 de cada 10 problemas no vistos se responden incorrectamente; no es apto para corrección automática sin supervisión humana.
- La tasa de abstención del 76,67% significa que en cerca de 1 de cada 4 casos en los que debería abstenerse, el modelo responde igualmente, con riesgo de alucinación en contenido educativo.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen/Qwen3-8B, lo que añade dependencia de versión y complejidad de despliegue frente a un modelo fusionado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene sus propias condiciones que deben revisarse.
- No hay información sobre sesgos demográficos, culturales o de género en la model card.
- El tamaño del adaptador (0,4 GB) sugiere que el ajuste se concentra en comportamiento de formato y dominio; capacidades generales del modelo base no evaluadas en la model card podrían haberse degradado.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-lora
- Versión GGUF para Ollama: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-gguf
- Dataset NusaEdu-Bench: https://huggingface.co/datasets/ridloabelian/nusaedu-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusaedu-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusaedu
- Informe técnico (arXiv): https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
