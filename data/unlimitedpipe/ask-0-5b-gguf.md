# unlimitedpipe/ask-0.5b-GGUF

## Resumen

unlimitedpipe/ask-0.5b es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por unlimitedpipe, disenado especificamente para responder preguntas a partir de fuentes numeradas y citar las que utiliza con el formato `[1]`. Su proposito no es el razonamiento general, sino la generacion de respuestas extractivas y verificables en el contexto de la herramienta `ask` de UnlimitedPipe, evitando inventar datos y admitiendo explicitamente cuando las fuentes no cubren la pregunta. Se distribuye en formato GGUF para su uso con Ollama.

El modelo tiene 494 millones de parametros, hereda la licencia Apache 2.0 de su base y esta entrenado para funcionar en ingles y tailandes. Su principal atractivo es la relacion entre tamano y rendimiento en su tarea concreta: con 0,5B parametros supera en las evaluaciones del autor a modelos de 2B a 5B en la tarea de citar fuentes correctamente, lo que lo hace viable en CPU y en maquinas sin GPU dedicada.

Esta es la build 4 (27 de septiembre de 2026), que corrige las carencias de la build 3 priorizando el ingles y respondiendo con listas a preguntas de tema amplio. El modelo esta pensado para integrarse en un pipeline RAG concreto, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA (r=16, todas las capas lineales) |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de 8 bits (531 MB segun la model card); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) y tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros, y se ajusta con LoRA de rango 16 aplicado a todas las capas lineales. El entrenamiento consistio en una sola pasada sobre 17.785 ejemplos del dataset `unlimitedpipe/ask-sft-public`, compuesto por el prompt exacto que envia la herramienta `ask` y una respuesta redactada a partir de las fuentes mediante plantillas. El entrenamiento completo requirio 147 minutos en una unica GPU T4.

Las fuentes de entrenamiento son exclusivamente datos publicos: obras del gobierno federal de EE. UU. (SEC, Federal Register, OFAC, USGS, NOAA, NASA, CISA, FDA, DOJ, Federal Reserve, Casa Blanca, Departamento de Estado) y frases redactadas por UnlimitedPipe a partir de datos abiertos. No se incluyen articulos de prensa. La innovacion principal no es arquitectonica sino de comportamiento: el modelo aprende a responder con las palabras literales de las fuentes (titulares y resumenes), lo que limita la alucinacion a costa de renunciar a la explicacion y al razonamiento.

## Capacidades

- Generacion de respuestas extractivas a partir de fuentes numeradas, citando las utilizadas con el formato `[1]`.
- Enumeracion de todos los elementos coincidentes cuando la pregunta es de tema amplio (por ejemplo, "que hay de nuevo con X").
- Abtencion explicita: indica cuando las fuentes no cubren la pregunta en lugar de inventar.
- Respuesta en ingles y tailandes, manteniendo los titulares de fuentes en ingles dentro de las respuestas en tailandes.
- Integracion directa con Ollama y con la herramienta `ask` de UnlimitedPipe.
- No soporta tool calling ni function calling de forma nativa para fines generales.
- No dispone de modo de razonamiento (thinking) ni capacidades de vision o audio.
- Capacidad multilingue limitada a los dos idiomas de entrenamiento.

## Casos de uso

- Respuestas con citas en asistentes RAG: el modelo recibe un conjunto de fuentes numeradas y devuelve una respuesta que cita las relevantes, lo que permite verificar cada afirmacion contra el documento original.
- Resumen de novedades por tema: ante preguntas como "novedades de criptomonedas esta semana", enumera todos los elementos coincidentes de las fuentes en lugar de elegir uno solo.
- Despliegue en hardware modesto: con 531 MB en 8 bits funciona en CPU de dos nucleos, lo que permite ofrecer un asistente documental en entornos sin GPU.
- Filtrado de preguntas fuera de alcance: su capacidad de declarar que las fuentes no cubren la pregunta lo hace util como primera capa en un pipeline que deriva a un modelo mayor cuando no hay cobertura.
- Monitorizacion de fuentes regulatorias: con fuentes de la SEC, Federal Register, OFAC o FDA, puede responder consultas sobre publicaciones recientes citando el documento concreto.
- Integracion en herramientas CLI: el comando `unlimited ask` lo detecta automaticamente, lo que facilita su uso en flujos de linea de comandos para consultas sobre un catalogo publico.
- Base para ajustes especificos de dominio: al ser un LoRA sobre Qwen2.5-0.5B con licencia Apache 2.0, puede reentrenarse con otras fuentes manteniendo el formato de citas.

## Benchmarks y rendimiento

Evaluacion del autor sobre preguntas redactadas como las escribe la gente, pasadas por la busqueda de `ask` sobre el catalogo publico del 27 de septiembre de 2026, con decodificacion greedy (hasta 200 tokens nuevos, thinking desactivado). Criterios: citar una fuente que responde (tres para listas), no citar todas, admitir cuando no hay respuesta, no inventar numeros, no citar fuentes inexistentes y responder en tailandes cuando corresponde.

| Modelo | Parametros | Preguntas reales (70) | Mas ingles (45) |
|---|---|---|---|
| unlimitedpipe/ask-0.5b, build 4 (este modelo) | 0,5B | 67 (95%) | 45 (100%) |
| Qwen3.5 4B | 4,2B | 56 (80%) | 39 (86%) |
| unlimitedpipe/ask-0.5b, build 3 | 0,5B | 57 (81%) | 27 (60%) |
| Phi-4 mini | 3,8B | 42 (60%) | 34 (75%) |
| Qwen3.5 2B | 1,9B | 45 (64%) | 29 (64%) |
| Llama 3.2 3B | 3,2B | 37 (53%) | 29 (64%) |
| Gemma 4 E2B | 5,1B (2B activos) | 43 (61%) | no disponible |
| Granite 4.1 3B | 3,4B | 42 (60%) | no disponible |
| LFM2.5 1.2B | 1,2B | 37 (53%) | no disponible |
| unlimitedpipe/ask-0.5b, build 2 | 0,5B | 36 (51%) | no disponible |
| SmolLM3 3B | 3,1B | 35 (50%) | no disponible |
| Qwen3.5 0.8B | 0,8B | 22 (31%) | no disponible |
| Llama 3.2 1B | 1,2B | 21 (30%) | no disponible |
| Gemma 3 1B | 1,0B | 9 (13%) | no disponible |
| Qwen2.5 0.5B Instruct (base) | 0,5B | 0 (0%) | no disponible |

En 40 preguntas ciegas escritas despues de la build 4 y no usadas para ningun modelo, la build 4 acierta 35 (87%), igual que Qwen3.5 2B; Phi-4 mini obtiene 34 (85%), Qwen3.5 4B 31 (77%) y Llama 3.2 3B 25 (62%). El autor advierte que las preguntas de la tabla no son ciegas para la build 4: las 70 revelaron las carencias de la build 3 y las 45 se escribieron despues para cubrirlas, por lo que la build 4 se diseno para corregir exactamente esos casos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 531 MB para la cuantizacion de 8 bits indicada en la model card; suficiente para ejecucion en CPU.
- GPU recomendadas: no requiere GPU dedicada; el entrenamiento se realizo en una T4. Para inferencia, cualquier GPU con al menos 1 GB de VRAM libre es suficiente.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, GTX 1650, etc.) y en iGPU con memoria compartida.
- Opciones de despliegue: Ollama (`ollama pull hf.co/unlimitedpipe/ask-0.5b-GGUF`), llama.cpp y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI.
- Latencia: aproximadamente 15 a 20 segundos por respuesta con listas en una CPU de dos nucleos, frente a unos 9 segundos cuando la respuesta es de un solo elemento. No se proporcionan datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea de citas (70 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unlimitedpipe/ask-0.5b build 4 | 0,5B | no disponible | 67/70 (95%) | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen2.5 0.5B Instruct (base) | 0,5B | no disponible | 0/70 (0%) | Apache 2.0 | safetensors y GGUF |
| Qwen3.5 2B | 1,9B | no disponible | 45/70 (64%) | no disponible | no disponible |
| Phi-4 mini | 3,8B | no disponible | 42/70 (60%) | no disponible | no disponible |
| Llama 3.2 3B | 3,2B | no disponible | 37/70 (53%) | no disponible | no disponible |

La comparacion se limita a la tarea especifica de citacion de fuentes evaluada por el autor; no hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Limitaciones y advertencias

- Responde con las palabras literales de las fuentes (titulares y resumenes): no explica ni razona, por lo que un modelo general de mayor tamano ofrece mejores explicaciones.
- Tiende a enumerar en exceso: una pregunta sobre un unico elemento que varias fuentes mencionan puede devolver una lista.
- Las listas alargan las respuestas y aumentan la latencia (15-20 s en CPU de dos nucleos frente a 9 s para un solo elemento).
- Entrenado con un unico formato de prompt, el de `ask`; con otros prompts se comporta como el Qwen 0.5B original.
- En tailandes mantiene los titulares de fuentes en ingles sin traducir.
- Errores documentados por el autor: "nasa image of the day" devuelve una lista cuando se esperaba un solo elemento, y en dos ocasiones respondio cuando debia indicar que las fuentes no cubrian la pregunta ("python 4 release date", "kaspa price").
- Las preguntas de la evaluacion principal no son ciegas para la build 4, lo que puede inflar los resultados; la evaluacion ciega de 40 preguntas arroja un 87%.
- Riesgo de alucinacion reducido por diseno, pero no eliminado: el modelo podria citar fuentes inexistentes o inventar numeros en casos limite no cubiertos por el entrenamiento.
- Licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, igual que el modelo base.
- El dataset de entrenamiento se limita a fuentes gubernamentales estadounidenses y datos abiertos, lo que puede introducir sesgo de cobertura geografica y tematica.
- No apto para tareas generales de generacion, codigo, matematicas o razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unlimitedpipe/ask-0.5b-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/unlimitedpipe/ask-sft-public
- Repositorio de UnlimitedPipe: https://github.com/Fuyuki0/unlimitedpipe
- Codigo y evaluaciones de `ask`: https://github.com/Fuyuki0/unlimitedpipe/tree/main/research/ask
- Modelo sucesor: https://huggingface.co/unlimitedpipe/decide-0.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
