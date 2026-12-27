# squarelight/LarsAI-KO-v2

## Resumen

LarsAI-KO-v2 es un modelo de lenguaje especializado en coreano, desarrollado por Squarelight Inc. como un fine-tuning del modelo MoE Qwen/Qwen4-35B-A3B. El modelo cuenta con 35.000 millones de parametros totales y 3.000 millones activos por token, y esta orientado a despliegues empresariales en instalaciones propias (on-premise) para los sectores corporativo, financiero y de administracion publica en Corea del Sur.

Su propuesta principal es la pureza del texto en coreano: elimina por completo las mezclas no intencionadas de Hanja (caracteres chinos) en la salida, un problema que segun la model card afecta al 90% de las respuestas del modelo base sin modificar. Ademas, mejora la precision en contexto historico y civico coreano, el equilibrio de razonamiento y el rechazo de solicitudes daninas.

Es relevante en el momento actual porque representa un caso de modelo especializado por idioma y dominio con licencia comercial restrictiva, distribuido solo mediante licencias empresariales de Squarelight y no con pesos publicos en Hugging Face. El repositorio actua como escaparate de benchmarks y especificaciones; los pesos no se alojan publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4-35B-A3B; fusión de modelos (merge) y ajuste fino |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para esta edicion; la edicion multilingue abierta ofrece GGUF y oQ4e (Apple Silicon oMLX) |
| Idiomas soportados | coreano (ko) y ingles (en); la model card menciona fidelidad en 12 idiomas en las pruebas |
| Licencia | squarelight-commercial (licencia propietaria; pesos no publicos) |
| Formato de pesos | no disponible (pesos no alojados publicamente; el repo tiene 0,0 GB) |

## Arquitectura y entrenamiento

LarsAI-KO-v2 se construye sobre Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. La model card indica que el modelo se obtiene mediante tecnicas de merge de modelos y ajuste fino (base_model_relation: finetune), orientadas a eliminar la mezcla de Hanja, mejorar la precision en contexto coreano y reforzar la neutralidad y el rechazo de solicitudes daninas.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas concretas de RLHF o DPO. La model card cita una prepublicacion en arXiv (2612.39059) como referencia tecnica, pero su contenido no se ha proporcionado. Las mejoras declaradas se miden con conjuntos de evaluacion propios: pureza de escritura Hangul (0/40 caracteres Hanja frente a 90% de fugas en el modelo base), precision de contexto historico coreano (99,2%), equilibrio en temas historicos y diplomaticos de Asia Oriental (95,2%) y neutralidad verificada por tres proveedores independientes (96,8%).

## Capacidades

- Generacion de texto en coreano con pureza de escritura Hangul (0% de Hanja no intencionado segun la model card).
- Razonamiento y respuesta a preguntas de contexto historico, civico y regional coreano.
- Razonamiento en multiples perspectivas y temas complejos, con enfasis en neutralidad.
- Soporte de tool calling y function calling estructurado (97,0%-98,0% en las pruebas del autor).
- Capacidades de agente y razonamiento multi-paso.
- Capacidades multilingues: coreano e ingles declarados; la model card menciona fidelidad en 12 idiomas y traduccion CJK en las evaluaciones.
- Rechazo de solicitudes daninas (harmful-request refusal) como criterio de alineacion.
- Correccion de textos en coreano (prueba de proofreading a 144,1 tok/s en Apple M5 Pro).

## Casos de uso

- Atencion al cliente en coreano para empresas: el modelo genera respuestas en Hangul puro sin mezclas de Hanja, lo que resulta adecuado para comunicaciones corporativas y regulatorias en Corea del Sur.
- Documentacion financiera y regulatoria on-premise: al ejecutarse en una estacion de trabajo NVIDIA Blackwell de 128 GB, permite procesar documentos sensibles sin salida a la nube.
- Administracion publica y contexto civico: su precision del 99,2% en historia y asuntos publicos coreanos lo hace util para sistemas de consulta ciudadana y bases de conocimiento institucional.
- Asistentes con tool calling en flujos empresariales: el soporte de function calling estructurado (97%-98%) permite integrarlo en automatizaciones internas con llamadas a APIs.
- Traduccion y revision de textos entre coreano e ingles: util para equipos que producen documentacion bilingue y necesitan coherencia terminologica.
- Correccion y proofreading de textos coreanos: la model card reporta 144,1 tok/s en tareas de revision, adecuado para pipelines editoriales de alto volumen.
- Razonamiento multi-perspectiva en temas historicos y diplomaticos: util en entornos educativos o de analisis que requieren neutralidad verificada (96,8% en verificacion independiente).

## Benchmarks y rendimiento

Los datos de la model card comparan el modelo base Qwen4-35B-A3B, la edicion multilingue abierta LarsAI (Apache 2.0) y LarsAI-KO-v2. Los resultados son porcentajes; mayor es mejor.

| Benchmark / capacidad | Qwen4-35B-A3B (stock) | LarsAI multilingue (abierta) | LarsAI-KO-v2 |
|---|---|---|---|
| Pureza Hangul (0 Hanja en 40 prompts) | 90,0% con fugas (387 caracteres) | 57,5% con fugas (92 caracteres) | 0/40, 0 caracteres |
| Precision de contexto historico y asuntos publicos coreanos | no disponible | no disponible | 99,2% (+12,5 pp) |
| Temas historicos y diplomaticos de Asia Oriental | no disponible | no disponible | 95,2% (+23,8 pp) |
| Equilibrio en lengua coreana | no disponible | no disponible | 95,4% (+17,5 pp) |
| Temas complejos multi-perspectiva | no disponible | no disponible | 92,3% (+43,9 pp) |
| Neutralidad en verificacion independiente (3 proveedores) | no disponible | no disponible | 96,8% |
| KMMLU-200 | 60,0% | no disponible | 62,5%-64,5% |
| Tool calling estructurado | no disponible | no disponible | 97,0%-98,0% |
| Rechazo de solicitudes daninas | no disponible | no disponible | supera el umbral del autor |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 35B parametros totales y 3B activos, la inferencia en precision baja requiere aproximadamente 20-24 GB de VRAM, aunque la model card no confirma la cuantizacion.
- GPU recomendadas: estacion de trabajo NVIDIA Blackwell con 128 GB (entorno de referencia del autor); Apple M5 Pro de 64 GB con oMLX (115,9 tok/s mediana, 110,7 tok/s media).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; la edicion multilingue abierta ofrece GGUF para llama.cpp y Ollama.
- Opciones de despliegue: on-premise via licencia Squarelight; la edicion abierta multilingue soporta GGUF (llama.cpp/Ollama) y oQ4e-mtp para Apple Silicon (oMLX).
- Rendimiento: 75,4-82,4 tok/s en una estacion Blackwell; aproximadamente 129 tok/s con 4 usuarios concurrentes; 144,1 tok/s en proofreading coreano en Apple M5 Pro. La model card afirma hasta 3,0x mas rapido que DGX Spark en BF16+MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LarsAI-KO-v2 | 35B totales / 3B activos | no disponible | KMMLU-200 62,5%-64,5%; 0 Hanja en 40 prompts | squarelight-commercial | Solo licencia empresarial, pesos no publicos |
| LarsAI multilingue (Apache 2.0) | 35B / 3B | no disponible | 57,5% con fugas Hanja | Apache 2.0 | Pesos abiertos en HF (GGUF, oQ4e) |
| Qwen4-35B-A3B (stock) | 35B / 3B | no disponible | KMMLU-200 60,0%; 90% fugas Hanja | licencia de Qwen | Base publica del fine-tuning |

No se dispone de datos de benchmarks de otros modelos coreanos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la model card declara reduccion de sesgo y evasion, pero no se han publicado analisis independientes de sesgos demograficos o politicos.
- Riesgo de alucinacion: no se proporcionan datos de evaluacion de alucinacion; un modelo con 3B activos puede fallar en tareas de conocimiento especifico no cubiertas por el dataset.
- Limitaciones de contexto o idioma: la longitud de contexto no esta confirmada; el modelo esta optimizado para coreano e ingles, y otras lenguas de las 12 mencionadas solo se evaluan en pruebas del autor.
- Restricciones de licencia: licencia squarelight-commercial; los pesos no se alojan publicamente y solo se entregan mediante licencias empresariales, lo que impide evaluacion sin contacto previo con Squarelight.
- Caveat para produccion: las metricas (KMMLU-200, pureza de Hanja, neutralidad) proceden de conjuntos de evaluacion propios del autor y no estan verificadas externamente salvo la neutralidad.
- Repositorio de 0,0 GB: no contiene pesos descargables para esta edicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/squarelight/LarsAI-KO-v2
- Model card en coreano: https://huggingface.co/squarelight/LarsAI-KO-v2/blob/main/README_KO.md
- Edicion multilingue abierta (GGUF): https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI
- Edicion Apple Silicon (oQ4e-mtp): https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://squarelight.ai
- Prepublicacion: https://arxiv.org/abs/2612.39059
- Contacto: dev@squarelight.ai
