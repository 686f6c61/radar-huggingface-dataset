# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF es la version cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT, un modelo de 0,6B parametros derivado de Qwen/Qwen3-0.6B mediante un pipeline de destilacion de conocimiento en dos etapas. Lo desarrolla Reaperdoesntrun / Convergent Intelligence LLC: Research Division y esta pensado para despliegue local, movil y en dispositivos de borde mediante llama.cpp y runtimes compatibles.

El modelo destila el comportamiento de Qwen/Qwen3-30B-A3B-Thinking-2507 sobre 6.122 muestras de chain-of-thought de ambito STEM y anade posteriormente un ajuste supervisado (SFT) sobre el dataset Alignment-Lab-AI/Lawyer-Instruct para incorporar razonamiento legal. La propuesta central es una compresion de aproximadamente 50x en parametros (hasta unas 75x con cuantizacion Q4_K_M), con archivos que van desde ~1,3 GB en F16 hasta ~400 MB en Q4_K_M, lo que permite ejecutar inferencia en un smartwatch o en hardware IoT.

Es relevante ahora porque demuestra un patron de destilacion de modelos "thinking" de gran tamano hacia estudiantes muy pequenos con cuantizacion agresiva, un enfoque util para escenarios de borde donde no hay acceso a GPU. El repositorio acumula 7.041 descargas y se distribuye bajo licencia Apache 2.0, con soporte exclusivo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-0.6B) |
| Parametros totales | 751.632.384 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso emplean n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only denso de 0,6B parametros, y se construye en dos etapas. La primera etapa consiste en destilacion del profesor Qwen/Qwen3-30B-A3B-Thinking-2507 sobre 6.122 muestras de chain-of-thought STEM. El autor indica que la variante Thinking del profesor genera trazas de razonamiento extendidas con distribuciones de mayor entropia, lo que transfiere una estructura de deliberacion mas rica al estudiante. La funcion de perdida combina cross-entropy ponderada por pruebas (con peso 2,5x que decae a 1,5x en los tokens de derivacion) y divergencia KL con temperatura T=2.0.

La segunda etapa aplica SFT sobre Alignment-Lab-AI/Lawyer-Instruct con una tasa de aprendizaje conservadora de 5e-6, con el objetivo de anadir razonamiento legal sobre la base STEM sin sobrescribirla. La model card menciona fundamentos matematicos propios del autor (Discrepancy Calculus, Topological Knowledge Distillation, operador de discrepancia Df(x) y descomposicion BV) que supuestamente informan el pipeline de entrenamiento; estos conceptos no estan estandarizados en la literatura y no se aportan detalles verificables en la informacion disponible. El autor afirma que la cuantizacion preserva las fronteras estructurales detectadas durante el entrenamiento.

## Capacidades

- Generacion de texto en ingles con modo conversacional e instrucciones.
- Razonamiento tipo chain-of-thought orientado a problemas STEM (matematicas, fisica) con derivaciones paso a paso.
- Razonamiento legal de caracter general (conceptos como promissory estoppel, distincion entre felony y misdemeanor).
- Soporte de formatos de prompt diferenciados: derivacion STEM ("Solve the following problem carefully and show a rigorous derivation") e instruccion ("### Instruction: ... ### Response:").
- Compatible con llama.cpp, Ollama y LM Studio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito con etiquetas think en la informacion proporcionada.

## Casos de uso

- Asistente STEM en dispositivos de borde: el modelo puede resolver derivaciones matematicas y fisicas sencillas en un smartwatch o placa IoT con el archivo Q4_K_M (~400 MB), sin conexion a red ni GPU.
- Tutoria educativa offline en movil: integrado en una app Android o iOS mediante llama.cpp, puede explicar conceptos y pasos intermedios de problemas de matematicas o fisica para estudiantes, con la advertencia de verificar resultados.
- Primer nivel de triaje legal informativo: con el SFT sobre Lawyer-Instruct, puede responder preguntas generales sobre conceptos juridicos (diferencias entre tipos de delito, figuras contractuales basicas) en un chatbot de orientacion, siempre con derivacion a un profesional.
- Clasificacion y resumen de texto en entornos con recursos limitados: su tamano permite ejecutar resumenes o extraccion de entidades en un portatil sin GPU usando Q8_0 (~700 MB) y llama.cpp.
- Prototipado rapido de pipelines de razonamiento: investigadores pueden usar el modelo como baseline barato para comparar tecnicas de destilacion o prompting chain-of-thought antes de escalar a modelos mayores.
- Filtrado previo en pipelines de datos: el modelo puede actuar como pre-clasificador de problemas STEM o legales en un corpus, descartando consultas triviales antes de enviarlas a un modelo grande.
- Demostraciones y pruebas de concepto de destilacion: util para validar en local el efecto de la destilacion de un profesor thinking de 30B a un estudiante de 0,6B, con la referencia F16 (~1,3 GB) para comparar efectos de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,3 GB en F16, ~700 MB en Q8_0, ~500 MB en Q5_K_M y ~400 MB en Q4_K_M (tamano de archivo; el consumo real anade overhead del runtime y la cache KV).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) ejecuta el modelo con holgura, y tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM; el autor lo orienta a movil, IoT y smartwatch, lo que implica ejecucion en CPU/SoC.
- Opciones de despliegue: llama.cpp (CLI y binding Python llama-cpp-python), Ollama (via Modelfile), LM Studio; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo Hugging Face Inference.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Los ejemplos usan n_ctx=1024 y max_tokens=512 con temperature=0.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF (este) | 0,6B (751.632.384) | No disponible | Destilacion de thinking 30B + SFT legal, GGUF | Apache 2.0 | Hugging Face, llama.cpp, Ollama, LM Studio |
| Qwen3-0.6B-STEM-Proof-Distilled-Thinking | 0,6B | No disponible | Solo etapa 1 (STEM puro) | No disponible en la info | Hugging Face |
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | 1,7B | No disponible | Variante mayor del mismo pipeline | No disponible en la info | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible | Modelo base sin destilacion | Apache 2.0 (segun el ecosistema Qwen3) | Hugging Face |

## Limitaciones y advertencias

- Capacidad muy limitada: el propio autor advierte que 0,6B es una restriccion dura de capacidad y que el modelo comete errores que modelos mayores evitan.
- Razonamiento multi-paso degradado: las demostraciones de mas de ~8 pasos pierden calidad.
- Razonamiento legal superficial: cubre conceptos generales pero carece de matiz; no sustituye asesoramiento legal profesional.
- Riesgo de alucinacion en derivaciones matematicas y fisicas: no es un sustituto de verificacion formal de pruebas.
- Idioma: solo ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Contexto: no se documenta la longitud de contexto nativa; los ejemplos usan 1024 tokens, lo que limita conversaciones largas y documentos extensos.
- Cuantizacion agresiva: Q4_K_M (~400 MB) puede degradar la precision en derivaciones largas; el autor recomienda Q5_K_M para movil y F16 como referencia.
- Fundamentos matematicos no estandarizados: las referencias a Discrepancy Calculus y Topological Knowledge Distillation no son verificables en la informacion disponible; conviene tratarlas con cautela.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks publicados impide evaluar el rendimiento real frente a alternativas.
- El modelo base y el profesor son de terceros (Qwen); conviene revisar tambien las condiciones de los datasets de destilacion y SFT empleados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Modelo fuente (full precision): https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Variante solo STEM: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking
- Variante 1.7B GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset de SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
