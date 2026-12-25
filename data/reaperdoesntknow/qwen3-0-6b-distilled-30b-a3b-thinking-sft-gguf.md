# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF es la version cuantizada en formato GGUF de un modelo de lenguaje de 0,6B de parametros destilado a partir de Qwen3-30B-A3B-Thinking-2507, desarrollado por Reaperdoesntrun / Convergent Intelligence LLC: Research Division. El objetivo es comprimir un modelo de razonamiento de 30B de parametros (con 3B activos) en uno de 0,6B —una reduccion de 50x en parametros, aproximadamente 75x con la cuantizacion Q4_K_M— que pueda ejecutarse en moviles, sistemas embebidos e incluso relojes inteligentes mediante llama.cpp y runtimes compatibles.

El modelo se construye en dos etapas: una destilacion de conocimiento desde el teacher Thinking con 6.122 muestras de chain-of-thought STEM, seguida de un SFT especifico sobre razonamiento legal. El resultado es un modelo de texto en ingles orientado a derivaciones matematicas, fisica, STEM y conceptos juridicos generales, con licencia Apache 2.0 y disponible en cuatro cuantizaciones (F16, Q8_0, Q5_K_M, Q4_K_M) que van desde 1,3 GB hasta 400 MB. Su relevancia actual radica en ofrecer capacidades de razonamiento deliberativo en el rango de dispositivos de borde, donde modelos de este tamano suelen sacrificar capacidad de deduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3-0.6B (no disponible el detalle exacto de capas ni dimensiones) |
| Parametros totales | 751.632.384 (~0,75B segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso; el teacher Qwen3-30B-A3B si es MoE con 3B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos usan n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (formato GGUF/K-quant) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura densa de Qwen3-0.6B (~751M de parametros, transformer) y aplica un proceso de destilacion de conocimiento en dos fases. En la primera fase, el student Qwen3-0.6B se destila a partir del teacher Qwen3-30B-A3B-Thinking-2507 sobre 6.122 muestras de chain-of-thought STEM. La perdida combina cross-entropy ponderada por derivaciones (factor 2,5x decreciente hasta 1,5x sobre los tokens de derivacion) y divergencia KL con temperatura T=2,0. Segun el autor, el teacher variante Thinking produce trazas de razonamiento extendidas con distribuciones de mayor entropia, lo que transfiere al student una estructura de deliberacion mas rica de la que se obtendria con un teacher no thinking.

En la segunda fase se aplica SFT sobre el dataset Alignment-Lab-AI/Lawyer-Instruct con una tasa de aprendizaje conservadora (5e-6), de modo que se anade razonamiento legal sin sobreescribir la base STEM adquirida en la fase 1. El autor menciona además fundamentos matematicos del pipeline (Discrepancy Calculus, Topological Knowledge Distillation, operador de discrepancia Df(x) y descomposicion BV) que se conservan en los pesos tras la cuantizacion. Esta variante concreta es la cuantizacion GGUF del modelo fuente; no se ha vuelto a entrenar, solo se han generado los ficheros cuantizados.

## Capacidades

- Generacion de texto en ingles con modo conversacional e instrucciones.
- Razonamiento con trazas de tipo chain-of-thought: derivaciones matematicas, pruebas y argumentaciones paso a paso.
- Resolucion de problemas STEM: matematicas, fisica y contenido tecnico derivado de la destilacion del teacher Thinking.
- Razonamiento legal a nivel conceptual general (diferencia entre tipos delictivos, tecnicas como el promissory estoppel, etc.) gracias al SFT en Lawyer-Instruct.
- Formato dual de prompting: derivacion STEM ("Solve the following problem carefully...") e instruction-following ("### Instruction: / ### Response:").
- Despliegue en llama.cpp, Ollama, LM Studio y runtimes compatibles con GGUF.
- Ejecucion en dispositivos de borde sin GPU dedicada (movil, IoT, smartwatch con la cuantizacion Q4_K_M).
- No se documenta soporte de tool calling, function calling, vision, audio ni arquitectura de agentes.

## Casos de uso

- Tutoria STEM en movil sin conexion: un asistente offline en un telefono o tableta puede resolver derivaciones matematicas y fisicas paso a paso con la cuantizacion Q5_K_M (~500 MB) y ejecucion via llama.cpp o Ollama, sin depender de API en la nube.
- Asistencia de razonamiento en sistemas embebidos: con Q4_K_M (~400 MB) puede integrarse en dispositivos IoT o wearables para ofrecer explicaciones guiadas de problemas tecnicos basicos, donde el compromiso de tamano pesa mas que la profundidad del razonamiento.
- Generacion de explicaciones legales introductorias: el SFT sobre Lawyer-Instruct permite generar definiciones, comparaciones (felony vs misdemeanor) y preguntas tipo FAQ para materiales educativos o filtros iniciales de consulta, siempre con verificacion por un profesional.
- Prototipado rapido de pipelines de razonamiento: desarrolladores que quieran evaluar tecnicas de prompting STEM o destilacion pueden probar el efecto del teacher Thinking en 0,6B con descarga de ~400 MB y sin GPU, antes de pasar a modelos mayores.
- Aplicaciones de notebook o escritorio con LM Studio: un modelo local de ~700 MB (Q8_0) puede servir como asistente ligero para estudiar pruebas matematicas o resumir conceptos academicos en equipos con poca memoria.
- Integracion en aplicaciones conversacionales de bajo coste: el formato instruction-following ("### Instruction / ### Response") permite incrustar el modelo en un chatbot sencillo orientado a preguntas de derecho basico o STEM para contextos donde no se requiere precision critica.
- Filtros previos o delegacion en cascada: usar este modelo como primera capa de un pipeline que solo recurre a un modelo mayor cuando el problema supera ~8 pasos de derivacion, reduciendo coste computacional en consultas simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: segun el propio repo, F16 ~1,3 GB, Q8_0 ~700 MB, Q5_K_M ~500 MB, Q4_K_M ~400 MB. A estos valores hay que sumar espacio para el contexto KV, que con n_ctx=1024 es pequeno pero crece con la ventana efectiva.
- GPU recomendadas: no disponible; el modelo esta pensado para CPU (llama.cpp) y despliegue en borde. En cualquier GPU consumer (RTX 3050, RTX 4060, RTX 4090) el modelo cabe sobradamente incluso en cuantizacion F16.
- Cabe en consumer GPU y en dispositivos de gama baja: si, incluso en telefonos y smartwatches segun el autor (Q4_K_M). Cabe en CPU con 1 GB de RAM libre.
- Opciones de despliegue: llama.cpp (CLI y bindings Python `llama_cpp`), Ollama (Modelfile a partir del GGUF), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF (este) | ~0,75B denso | No disponible | Destilado de 30B Thinking + SFT legal | Apache 2.0 | Hugging Face, GGUF |
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT (modelo fuente) | ~0,75B | No disponible | Igual, precision completa | Apache 2.0 | Hugging Face (safetensors) |
| Qwen3-0.6B-STEM-Proof-Distilled-Thinking | ~0,75B | No disponible | Solo fase 1 STEM, sin SFT legal | No disponible en la informacion | Hugging Face |
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | ~1,7B | No disponible | Variante mayor del linaje | No disponible en la informacion | Hugging Face, GGUF |
| Qwen/Qwen3-0.6B (base) | ~0,75B | No disponible | Base sin destilacion Thinking | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Capacidad limitada por el tamano: el propio autor reconoce que 0,6B es una restriccion dura; el modelo comete errores que modelos mayores evitan.
- Las derivaciones de mas de ~8 pasos degradan en calidad; no es fiable para pruebas largas o formalmente exigentes.
- El razonamiento legal cubre conceptos generales pero carece de matiz; no sustituye asesoramiento legal con licencia.
- Riesgo de alucinacion en contenidos STEM y legales; el autor recomienda verificar siempre las salidas y no usar el modelo como sustituto de una verificacion formal de pruebas.
- Idioma: soporta unicamente ingles; no se documenta capacidad multilingue.
- Contexto: no se especifica la longitud de contexto nativa; los ejemplos usan n_ctx=1024, por lo que ventanas mas amplias no estan garantizadas.
- Licencia Apache 2.0 permitida para uso comercial, pero la responsabilidad sobre exactitud recae en el usuario.
- El pipeline de entrenamiento (DISC, Discrepancy Calculus) descrito en la model card no cuenta con evaluacion externa publicada; conviene tratarlo como reivindicacion del autor, no como dato verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Modelo fuente (precision completa): https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Variante solo STEM: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking
- Variante 1.7B GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Teacher: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Autor / Convergent Intelligence LLC: https://huggingface.co/reaperdoesntknow y https://convergentintel.com
