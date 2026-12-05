# Virg1n/LectureNotes-Qwen3-4B-GRPO

## Resumen

LectureNotes-Qwen3-4B-GRPO es un ajuste fino del modelo Qwen3-4B-Instruct orientado a la generacion automatica de apuntes de clase en LaTeX, figuras y hojas de referencia (cheat sheets) a partir de un tema y, opcionalmente, unas diapositivas de partida. Lo desarrolla el autor independiente Virg1n y se publica bajo licencia Apache 2.0. No es un modelo de chat general: esta disenado para actuar como la politica dentro de un agente llamado LectureNotes, que le pide pasos cortos y verificables (un plan en JSON, una seccion de LaTeX, una figura en matplotlib o TikZ, reparaciones SEARCH/REPLACE a partir del feedback del compilador) y que despues valida, compila, renderiza y puntua cada paso de forma determinista.

El modelo parte de un SFT previo (LectureNotes-Qwen3-4B-SFT), que a su vez se construyo con dos etapas de LoRA sobre Qwen3-4B, y se entrena despues con GRPO usando como recompensa la puntuacion del propio harness. Los pesos liberados son el adaptador de la ronda 20 fusionado en pesos fp16 completos. Con 4.022.468.096 parametros y un contexto de servicio de 16.384 tokens, es un modelo pequeno pensado para ejecutarse en una unica GPU y para un dominio muy acotado: la generacion de material docente en LaTeX.

Su relevancia esta en el enfoque: en lugar de perseguir un chatbot generalista, optimiza una tarea concreta con recompensas objetivas y verificables (compilacion, lint, cobertura de puntos clave, longitud). Los resultados reportados muestran mejoras claras frente al Qwen3-4B base en compilacion a la primera (100% frente a 80%) y en figuras limpias (87% frente a 44%), aunque con limitaciones notables en la calidad de las figuras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA + GRPO |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de servicio con vLLM indicada en la model card); contexto nativo de Qwen3-4B no disponible en la informacion |
| Tipos de cuantizacion | no disponible (pesos liberados en fp16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B-Instruct y se entrena en dos fases. La primera es un SFT con dos etapas de LoRA (r64, α128, todas las proyecciones, fp16 sobre V100) fusionadas en los pesos. Los datos de SFT incluyen secciones de apuntes de arXiv verificadas por el harness y con licencias permisivas, tareas de caption→TikZ de DaTikZ, reparaciones sinteticas con inyeccion de errores (LaTeX y figuras) y trayectorias completas de agente generadas por un profesor Qwen3-14B. La etapa 1 cubre 43.500 ejemplos de todos los tipos de tarea; la etapa 2 usa 5.500 ejemplos en el estilo objetivo de apuntes.

La segunda fase es GRPO con un nuevo LoRA sobre el modelo SFT fusionado. La recompensa es la puntuacion del harness: (0,25·figuras + 0,2·longitud + 0,25·cobertura + 0,3·estructura) × sustancia, menos penalizaciones por reparaciones, cajas desbordadas, repeticion y relleno. Se usa KL β = 0,02 frente a la politica SFT, grupos de 8 rollouts y 64 prompts por ronda. La recompensa alcanzo su maximo alrededor de la ronda 20 y degrado despues, por lo que se libera el adaptador de esa ronda. La innovacion tecnica destacable no esta en la arquitectura sino en el bucle de entrenamiento: recompensas deterministas y verificables obtenidas de la compilacion y el lint del LaTeX generado.

## Capacidades

- Generacion de apuntes de clase en LaTeX a partir de un tema y, opcionalmente, diapositivas de partida.
- Generacion de figuras en matplotlib o TikZ a partir de una descripcion.
- Generacion de hojas de referencia (cheat sheets).
- Planificacion estructurada: produce un plan en JSON con pasos verificables.
- Reparacion de errores de compilacion mediante parches SEARCH/REPLACE guiados por el feedback del compilador.
- Generacion de consultas de imagenes para el agente.
- Formato de prompt especifico: espera exactamente las plantillas de `prompts/templates.py` del repositorio del harness; fuera de ese formato se comporta como Qwen3-4B-Instruct.
- Capacidades multilingues limitadas al ingles.
- No se documentan tool calling generico, modo thinking explicito ni capacidades de vision o audio.

## Casos de uso

- Generacion de apuntes docentes en LaTeX: el modelo recibe un tema y produce secciones compilables; el harness valida y repara, y el resultado es un PDF listo para revisar. Es adecuado porque el 100% de los primeros borradores compilan segun los resultados del autor.
- Produccion de material de apoyo a partir de diapositivas: dado un PDF de slides, el agente pide al modelo secciones y figuras coherentes con el contenido, con una cobertura de puntos clave del 95,6%.
- Creacion de figuras tecnicas en TikZ o matplotlib: util para diagramas de conceptos (por ejemplo, un perceptron) integrados directamente en el documento LaTeX; el 87% de las figuras se renderizan y pasan el lint.
- Hojas de referencia para asignaturas: el agente solicita una cheat sheet compacta con los conceptos clave, aprovechando la penalizacion por relleno del entrenamiento para evitar prosa vacia.
- Reparacion automatica de documentos LaTeX rotos: el modelo genera parches SEARCH/REPLACE a partir de errores de compilacion, con una media de 0,92 llamadas de reparacion por seccion.
- Pipeline de generacion masiva de material docente: al ejecutarse en una sola GPU con vLLM y contexto de 16k, permite procesar lotes de temas en un servidor modesto; util para departamentos que preparan guiones de clase.
- Prototipado de agentes con recompensas verificables: sirve como ejemplo de politica entrenada con GRPO sobre un harness determinista, replicable para otros dominios con validacion automatica.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 30 temas reservados, con el mismo harness:

| Metrica | Qwen3-4B base | SFT | GRPO (ronda 20) |
|---|---|---|---|
| Primeros borradores que compilan | 80% | 100% | 100% |
| Figuras renderizadas y limpias de lint | 44% | 82% | 87% |
| Error de longitud | 16% | 9% | 7% |
| Cobertura de puntos clave | 94,0% | 94,6% | 95,6% |
| Recompensa media por seccion | 0,74 | 0,80 | 0,82 |
| Llamadas de reparacion por seccion | 1,77 | 0,89 | 0,92 |
| Unidades eliminadas tras reparaciones fallidas (por clase) | 0,9 | 0 | 0 |
| Juez VLM: figuras relevantes / irrelevantes | ≈98% / 0% | 88% / 6% | 89% / 6% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, los 4,02 B de parametros ocupan aproximadamente 8 GB, mas overhead de KV cache; con contexto de 16k se recomienda al menos 16-24 GB. En cuantizacion de 8 bits o 4 bits cabria en GPUs de 8-12 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: una V100 (usada en el entrenamiento), A100, H100 o RTX 4090 son suficientes; el modelo cabe en una unica GPU consumer de gama alta.
- Cabe en GPU consumer: si, en RTX 3090, RTX 4090 o equivalentes con 24 GB en fp16; en 8-12 GB requeriria cuantizacion no oficial.
- Opciones de despliegue: vLLM es la opcion documentada (`vllm serve ... --dtype half --max-model-len 16384`); llama.cpp u Ollama serian viables solo si se generan pesos GGUF, no publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LectureNotes-Qwen3-4B-GRPO | 4,02 B | 16.384 (servicio) | Agente LaTeX para apuntes docentes | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct (base) | ~4 B | no disponible en la informacion | Chat generalista | Apache 2.0 | Hugging Face |
| LectureNotes-Qwen3-4B-SFT | ~4 B | no disponible | Etapa SFT del mismo agente | Apache 2.0 | Hugging Face |

La comparacion con alternativas de la misma categoria (modelos especializados en generacion de LaTeX o material docente) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las figuras son la parte mas debil: algunos diagramas son incorrectos, tienen etiquetas solapadas o las imagenes web recuperadas son irrelevantes (6% de figuras irrelevantes segun el juez VLM).
- El modelo a veces copia el contenido de las diapositivas de forma inexacta y escribe prosa de relleno.
- Riesgo de errores factuales en los apuntes generados: el autor recomienda revisar siempre el resultado.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El modelo espera exactamente los formatos de prompt del harness; fuera de ellos se comporta como Qwen3-4B-Instruct y pierde las ventajas del ajuste.
- No se documentan sesgos especificos, pero al derivar de Qwen3-4B hereda los sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna sobre la exactitud del contenido generado.
- No hay pesos cuantizados oficiales ni benchmarks estandar publicados, lo que dificulta la comparacion con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Virg1n/LectureNotes-Qwen3-4B-GRPO
- Modelo base SFT: https://huggingface.co/Virg1n/LectureNotes-Qwen3-4B-SFT
- Codigo del harness: https://huggingface.co/Virg1n/LectureNotes-harness
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Instruct
