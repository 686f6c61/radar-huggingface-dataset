# tablinum/Moon-Beam-8B-A1B-FP8-Preview

## Resumen

Moon-Beam-8B-A1B-FP8-Preview es la version cuantizada en FP8 del modelo Moon-Beam-8B-A1B, desarrollado por Tablinum. Se trata de un modelo de mezcla de expertos (MoE) de 7.893.392.800 parametros totales, de los cuales aproximadamente 1.000 millones se activan por token, con una ventana de contexto de 131.072 tokens. El modelo parte de inclusionAI Ling-3.0-tiny y se afina con QLoRA sobre pasajes recuperados, problemas matematicos, llamadas a herramientas y conversaciones multiturno.

La propuesta central del modelo es el emparejamiento con una biblioteca de conocimiento consultable denominada *engram*: el modelo esta entrenado para responder a partir de pasajes recuperados en un formato concreto, y su rendimiento depende en gran medida del arnes de servicio (terrabeam) que inyecta esos pasajes. Esta version FP8 block-wise (128x128, escalas ue8m0) ocupa 7,9 GB y replica el layout del repositorio FP8 de Ling-3.0-tiny.

Es relevante ahora porque demuestra que un MoE de ~8B totales y ~1B activos puede alcanzar resultados notables en tareas de conocimiento con recuperacion (86,5% en EngramBench, 60,1% en SimpleQA con pasajes) manteniendo un coste de inferencia bajo. La cuantizacion FP8 reduce el peso a menos de 8 GB, lo que facilita su despliegue en vLLM y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia bailing_hybrid, basada en inclusionAI Ling-3.0-tiny |
| Parametros totales | 7.893.392.800 |
| Parametros activos | Aproximadamente 1.000 millones por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 block-wise (128x128, escalas ue8m0); BF16, GGUF y MLX disponibles en repositorios hermanos |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8); GGUF y MLX en repositorios separados |
| Tamano del repositorio | 8,4 GB |
| Libreria | transformers (custom_code) |
| Modelo base | tablinum/Moon-Beam-8B-A1B |

## Arquitectura y entrenamiento

Moon-Beam emplea una arquitectura de mezcla de expertos heredada de inclusionAI Ling-3.0-tiny, con unos 8B parametros totales y aproximadamente 1B activos por token. La ventana de contexto alcanza los 131.072 tokens. El afinamiento de la ronda 1b se realizo con QLoRA sobre un conjunto compuesto por pasajes recuperados, problemas matematicos, llamadas a herramientas y conversaciones multiturno, en el formato exacto que el arnes terrabeam reproduce en produccion.

Una innovacion destacable es el diseno orientado a la recuperacion: el modelo esta entrenado para responder a partir de pasajes inyectados, y su rendimiento en tareas de conocimiento depende criticamente del arnes de servicio. La model card documenta que la ronda 2 no supero a los pesos de la ronda 1b en las puertas de validacion held-out, por lo que la release publicada corresponde a la ronda 1b. El modelo soporta modo thinking y llamadas a herramientas, incluyendo una herramienta `search_library` que le permite formular sus propias consultas de busqueda.

## Capacidades

- Generacion de texto conversacional multiturno con contexto de hasta 131.072 tokens.
- Razonamiento matematico con modo thinking activado (95,5% en 400 preguntas de GSM8K).
- Respuesta aumentada por recuperacion sobre bibliotecas de conocimiento estructuradas (tablas Tablinum-3).
- Llamadas a herramientas (tool calling / function calling), incluida `search_library` para busqueda autonoma.
- Razonamiento multi-paso: las preguntas de dos pasos mejoran del 9,1% al 63,6% con el arnes terrabeam 0.3.
- Memoria de conversaciones anteriores: recupera hechos personales contados en chats previos (89,6% de acierto en tareas de memoria con terrabeam 0.3).
- Capacidades de agente de soporte en dominios de aerolinea, retail y telecom (tau2-bench).
- Multilingue: solo ingles declarado.

## Casos de uso

- Agente de soporte al cliente en aerolineas: el modelo obtiene una recompensa media de 0,71 en tau2-bench airline cuando se conserva el razonamiento entre turnos (0,711 conservado frente a 0,045 descartado), por lo que es adecuado para gestionar conversaciones multiturno con historial de razonamiento persistente.
- Asistente de retail y telecom: con recompensas de 0,80 y 0,62 en tau2-bench, puede gestionar consultas de pedidos, devoluciones y facturacion apoyandose en la biblioteca de conocimiento inyectada.
- Base de conocimiento empresarial consultable: con terrabeam en modo `--library-tool`, el modelo formula sus propias consultas `search_library` sobre bibliotecas de decenas de tablas, lo que permite responder preguntas de dos pasos que un RAG clasico no resuelve.
- Resolucion de problemas matematicos: con thinking activado alcanza 95,5% en GSM8K sobre 400 preguntas, util para tutoria automatica o verificacion de calculos en pipelines internos.
- Memoria de usuario a largo plazo: el arnes conserva notas de conversaciones previas y las empareja por palabras distintivas (nombres, lugares), lo que sirve para asistentes personalizados que recuerdan preferencias del usuario.
- Despliegue de bajo coste en produccion: al ocupar 7,9 GB en FP8 y activar ~1B parametros por token, puede servirse en una unica GPU para cargas de inferencia con contexto largo (hasta 131K tokens).
- Evaluacion de recuperacion y benchmarking interno: sus resultados documentados en EngramBench, SimpleQA y AA-Omniscience permiten usarlo como referencia para medir la calidad de pipelines RAG propios.

## Benchmarks y rendimiento

Resultados publicados en la model card (protocolo de model card: temperatura 1.0, top_p 0.95, top_k 20, hasta 32K tokens nuevos, ventana completa de 131K):

| Benchmark | Modo thinking | Sin recuperacion | Con recuperacion |
|---|---:|---:|---:|
| EngramBench (503) | on | 12,1% | 86,5% |
| EngramBench (503) | off | 8,5% | 87,9% |
| SimpleQA (1000) | on | 3,0% | 60,1% |
| SimpleQA (1000) | off | 3,0% | 58,1% |
| AA-Omniscience dev (200) | on | 10,5% | 28,0% |
| AA-Omniscience dev (200) | off | 7,5% | 27,0% |

Otros resultados:

| Evaluacion | Resultado |
|---|---|
| GSM8K (400 preguntas, thinking on) | 95,5% |
| EngramBench (436 de 503, thinking on, pasajes de la propia tabla) | 86,5% |
| tau2-bench airline (recompensa media) | 0,71 |
| tau2-bench retail (recompensa media) | 0,80 |
| tau2-bench telecom (recompensa media) | 0,62 |
| Base Ling sin afinar, SimpleQA con pasajes y thinking on | 59,2% |

Comparativa del arnes (154 tareas held-out, mismos pesos):

| Tipo de tarea | terrabeam 0.2 | terrabeam 0.3 |
|---|---:|---:|
| Hechos (108 tareas) | 59,7% | 91,7% |
| Preguntas de dos pasos (22) | 9,1% | 63,6% |
| Memoria de chats anteriores (24) | 64,6% | 89,6% |
| Todas las tareas (correctas / incorrectas) | 53,2% / 14,6% | 83,4% / 12,0% |

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 7,9 GB solo para pesos, mas overhead de activaciones y cache KV para contextos largos.
- Con contexto completo de 131.072 tokens la cache KV crece de forma significativa; se recomienda reservar VRAM adicional o reducir `--max-model-len`.
- GPU recomendadas: A100 40/80 GB, H100, L40S para contexto completo; RTX 4090 (24 GB) puede alojar los pesos FP8 pero limita la longitud de contexto efectiva.
- Cabe en GPU de consumo con 16-24 GB si se reduce la ventana de contexto; el repositorio GGUF permite cuantizaciones aun mas agresivas para GPUs pequenas o CPU.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 131072`), SGLang (`python -m sglang.launch_server ... --trust-remote-code`), llama.cpp/Ollama via GGUF y MLX en Apple Silicon.
- El autor indica que la version FP8 no ha sido probada en vLLM por su parte ("not yet smoke-tested"), aunque el layout coincide con el repositorio FP8 de Ling-3.0-tiny que vLLM y SGLang sirven.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Moon-Beam-8B-A1B-FP8 | 7,89B / ~1B | 131.072 | MIT | safetensors FP8, GGUF, MLX, BF16 |
| inclusionAI Ling-3.0-tiny | no disponible en la informacion | no disponible | no disponible | safetensors (incluye FP8) |
| Moon-Beam-8B-A1B (BF16) | 7,89B / ~1B | 131.072 | MIT | safetensors BF16 |

La informacion disponible no incluye datos de benchmarks de Ling-3.0-tiny ni de otros modelos comparables de la misma categoria, por lo que la comparacion de rendimiento con alternativas externas no esta disponible.

## Limitaciones y advertencias

- El modelo esta entrenado para responder a partir de pasajes recuperados; sin el arnes terrabeam y la biblioteca inyectada, su rendimiento en conocimiento cae drasticamente (SimpleQA del 60,1% al 3,0%).
- Solo declara soporte de ingles; no se documenta calidad en otros idiomas.
- El rendimiento depende criticamente de conservar el razonamiento entre turnos: en tau2-bench airline la recompensa pasa de 0,711 a 0,045 si se descarta.
- La version FP8 no ha sido probada en vLLM por el autor; puede requerir ajustes o abrir una discusion si no carga.
- La ronda 2 de entrenamiento no supero las puertas de validacion held-out, lo que sugiere margen de mejora limitado con el enfoque actual.
- Riesgo de alucinacion en preguntas fuera de la biblioteca o cuando la recuperacion falla; la model card reporta tasas de respuestas incorrectas del 12,0% incluso con el mejor arnes.
- La licencia MIT permite uso comercial, pero el modelo se apoya en `custom_code` y requiere `--trust-remote-code`, lo que implica ejecutar codigo del repositorio.
- El grading de los benchmarks usa una plantilla de AA-Omniscience con juez LLM, con respuestas parciales y abstenciones contadas por separado; los numeros no son directamente comparables con evaluaciones de zero-shot estandar.
- El modelo base Ling-3.0-tiny alcanzo 59,2% en SimpleQA con los mismos pasajes, muy cerca del 60,1% de Moon-Beam, lo que sugiere que parte del beneficio proviene del arnes mas que del afinamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-FP8-Preview
- Modelo base BF16: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Version GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Version MLX: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX
- Notas de modelo y evaluacion: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/blob/main/stats/README.md
- Decision de puerta de la ronda 2: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/blob/main/stats/round2_gate_decision.txt
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release terrabeam 0.3.0: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.3.0
