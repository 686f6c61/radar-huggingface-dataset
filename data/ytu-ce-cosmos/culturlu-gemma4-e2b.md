# ytu-ce-cosmos/CulTURLU-Gemma4-E2B

## Resumen

CulTURLU-Gemma4-E2B es un ajuste fino del modelo base google/gemma-4-E2B, desarrollado por el grupo ytu-ce-cosmos (autores H. Toprak Kesgin y M. Fatih Amasyali) en el marco del proyecto CulTURLU: Learning Turkish Culture, Keeping General Skills. Su objetivo es reforzar el conocimiento de la cultura turca manteniendo las capacidades generales del modelo original, con un tamano lo bastante reducido como para ejecutarse en hardware local.

El modelo parte del checkpoint pretrained de gemma-4-E2B y aplica una receta en varias fases: entrenamiento continuado y SFT con ponderacion cultural (CPT+SFT), GRPO durante 200 rondas, una fusion lineal con gemma-4-E2B-it (lambda = 0.05), destilacion on-policy desde gemma-4-E2B-it con recompensa basada en un verificador (20 rondas) y una fusion 50/50 con el paso anterior. Los datos provienen del corpus CulTURLU-Corpus, mezclado con datos generales en turco e ingles.

Es relevante porque demuestra que es posible especializar un modelo pequeno en un dominio cultural concreto sin degradar de forma severa el rendimiento general: mejora CulTURLU-Bench de 0.498 (base) y 0.497 (it) a 0.588, mientras conserva cifras cercanas al modelo instructivo en GSM8K, ARC y HellaSwag. El repositorio ocupa 10.2 GB y los metadatos del Hub indican 5.104.297.539 parametros en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4); no se detalla la configuracion interna en la informacion disponible |
| Parametros totales | 5.104.297.539 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | other (la model card indica "TODO: Gemma 4 lisansini dogrula" y no incluye el texto de licencia) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 en su variante E2B (aproximadamente 5.100 millones de parametros segun los metadatos del Hub), aunque la model card no describe en detalle la configuracion de capas, atencion ni mecanismos internos. Se trata de un ajuste fino sobre el checkpoint pretrained google/gemma-4-E2B, no de un entrenamiento desde cero.

La receta de entrenamiento combina varias etapas: CPT+SFT con ponderacion hacia contenido cultural, GRPO durante 200 rondas, una fusion lineal con el modelo instructivo gemma-4-E2B-it con lambda = 0.05, destilacion on-policy desde gemma-4-E2B-it sobre prompts de instruccion con una recompensa de verificador durante 20 rondas, y finalmente una fusion 50/50 con el paso previo. Los datos de entrenamiento son el CulTURLU-Corpus (datos de cultura turca verificados y anclados a fuentes), mezclados con datos generales en turco e ingles. La model card advierte que parte de los datos se genero automaticamente a partir de textos web y salidas de modelos Gemini.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con soporte de plantilla de chat (apply_chat_template) y formato de mensajes por roles.
- Conocimiento reforzado de cultura turca: el modelo mejora de forma clara en CulTURLU-Bench (0.588 frente a 0.498 de la base y 0.497 del instructivo).
- Razonamiento matematico basico: GSM8K en ingles 0.529 y GSM8K-TR 0.329, en linea con el modelo instructivo de referencia.
- Comprension lectora y sentido comun: ARC-Challenge 0.543, ARC-TR 0.451, HellaSwag 0.701 y HellaSwag-TR 0.484.
- Seguimiento de instrucciones: 47 de 60 items superados, por debajo del instructivo (57 de 60).
- Capacidades multilingues limitadas a turco e ingles.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito, aunque el tag del Hub incluye image-text-to-text.

## Casos de uso

- Asistente cultural turco en local: el modelo puede responder preguntas sobre historia, tradiciones, gastronomia o literatura turca en un equipo domestico gracias a su tamano de aproximadamente 5.100 millones de parametros, con un rendimiento especifico superior al del modelo base en preguntas culturales.
- Chatbot educativo para estudiantes de turco: puede gestionar conversaciones multi-turno mediante la plantilla de chat, explicando conceptos culturales y respondiendo en turco o ingles segun el idioma del usuario.
- Generacion aumentada por recuperacion (RAG) sobre corpus culturales: integrar el modelo como generador final en pipelines que recuperan fragmentos de enciclopedias o archivos turcos, aprovechando su conocimiento reforzado en el dominio.
- Prototipado de aplicaciones conversacionales en turco: es adecuado para desarrolladores que quieran validar interfaces de chat o asistentes en turco sin depender de APIs externas, dado su formato safetensors compatible con transformers.
- Evaluacion academica de ajuste fino cultural: sirve como referencia reproducible para investigaciones sobre especializacion cultural de modelos pequenos, con benchmarks publicados (CulTURLU-Bench, TurkishMMLU, MMLU-TR, GSM8K-TR) y corpus asociados.
- Tareas de resolucion de problemas matematicos sencillos en turco o ingles: con resultados de 0.529 en GSM8K y 0.329 en GSM8K-TR, puede emplearse en asistentes de apoyo escolar para problemas aritmeticos de nivel basico, verificando siempre las respuestas.
- Clasificacion o respuesta a preguntas de opcion multiple en turco: el modelo se evaluo con log-probabilidades de la letra de respuesta, por lo que puede usarse en tareas de QA de seleccion multiple sobre tematica cultural o general.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo con el base y el instructivo de la misma familia:

| Benchmark | gemma-4-E2B (base) | gemma-4-E2B-it | CulTURLU-Gemma4-E2B |
|---|---:|---:|---:|
| CulTURLU-Bench (cultura turca, 1.000 preguntas, 5-shot) | 0.498 | 0.497 | **0.588** |
| TurkishMMLU (5-shot) | 0.421 | **0.449** | 0.413 |
| MMLU-TR (4-shot) | 0.455 | **0.458** | 0.419 |
| Seguimiento de instrucciones (items superados / 60) | – | **57** | 47 |
| GSM8K (5-shot) | 0.232 | **0.537** | 0.529 |
| GSM8K-TR (5-shot) | 0.156 | **0.333** | 0.329 |
| ARC-Challenge (25-shot) | **0.582** | 0.573 | 0.543 |
| ARC-TR (25-shot) | 0.440 | **0.487** | 0.451 |
| HellaSwag (10-shot) | **0.753** | 0.561 | 0.701 |
| HellaSwag-TR (10-shot) | **0.517** | 0.415 | 0.484 |

La evaluacion de cultura emplea la plantilla de chat y log-probabilidades de la letra de respuesta, con cinco ejemplos de un conjunto de desarrollo separado como turnos previos de conversacion. El resto de benchmarks usa lm-evaluation-harness con token de inicio de secuencia anadido; ARC y HellaSwag reportan exactitud normalizada por longitud.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.104 millones de parametros, en bfloat16 se requieren aproximadamente 10-11 GB de VRAM solo para pesos, mas memoria para el contexto y las activaciones (no se publican cifras oficiales).
- GPU recomendadas: no se especifican en la model card; por tamano, encajan GPUs con 16 GB o mas, como RTX 4080/4090, A10, L4 o A100/H100 para despliegues con mayor concurrencia.
- GPU de consumo: el modelo cabe en GPUs consumer de gama alta (RTX 4090 con 24 GB) en bfloat16; en GPUs de 8-12 GB seria necesario cuantizar, aunque no se documentan formatos de cuantizacion en la informacion disponible.
- Opciones de despliegue: la model card solo muestra uso con transformers (AutoModelForCausalLM, torch_dtype="bfloat16", device_map="auto"). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el repositorio no incluye pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CulTURLU-Bench | GSM8K | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| CulTURLU-Gemma4-E2B | 5.104 M | No disponible | 0.588 | 0.529 | 0.701 | other (texto no incluido) | Hugging Face (ytu-ce-cosmos) |
| gemma-4-E2B (base) | ~5.100 M (mismo checkpoint) | No disponible | 0.498 | 0.232 | 0.753 | Gemma (no verificada en la ficha) | Hugging Face (google) |
| gemma-4-E2B-it | ~5.100 M (mismo checkpoint) | No disponible | 0.497 | 0.537 | 0.561 | Gemma (no verificada en la ficha) | Hugging Face (google) |

No se dispone de datos de otros modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo puede producir hechos incorrectos y recomienda verificar la informacion importante.
- Datos de entrenamiento generados automaticamente a partir de textos web y respuestas de modelos Gemini, lo que puede introducir errores, informacion incorrecta y sesgos.
- Evaluacion principalmente mediante pruebas de opcion multiple; el rendimiento en generacion abierta y conversacion real no esta medido en la informacion disponible.
- Caida en seguimiento de instrucciones respecto al instructivo de referencia: 47 de 60 frente a 57 de 60.
- Ligeros retrocesos en TurkishMMLU (0.413 frente a 0.449) y MMLU-TR (0.419 frente a 0.458) respecto a gemma-4-E2B-it.
- Idiomas limitados a turco e ingles; no hay datos de rendimiento en castellano.
- Licencia marcada como "other" con una nota TODO en la model card que indica que la licencia de Gemma 4 no ha sido verificada y que el texto de licencia no esta incluido; antes de uso comercial es imprescindible consultar los terminos de Gemma.
- Longitud de contexto no documentada, lo que impide garantizar el comportamiento en conversaciones largas.
- El tag del Hub incluye image-text-to-text, pero la model card no documenta capacidades de vision; debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma4-E2B
- Dataset CulTURLU-Corpus: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Corpus
- Dataset CulTURLU-Bench: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Bench
- Modelo base: google/gemma-4-E2B (referenciado en los metadatos del Hub; no se proporciona URL directa en la informacion disponible)
- Cita: Kesgin, H. Toprak y Amasyali, M. Fatih (2026), "CulTURLU: Learning Turkish Culture, Keeping General Skills" (sin URL de publicacion en la informacion disponible)
