# PleIAs/medibaguette-2b-chat

## Resumen

medibaguette-2b-chat es un modelo de lenguaje de 3,97 mil millones de parametros totales (1,97 mil millones activos) especializado en dominio medico, desarrollado por PleIAs. Se trata del ajuste conversacional del modelo base medibaguette-2b-base, obtenido mediante dos rondas cortas de aprendizaje por refuerzo (GRPO) sobre el checkpoint base. El modelo parte de una arquitectura hibrida al estilo de Qwen3.5 2B, con 32 capas que combinan 24 capas Gated DeltaNet y 8 capas de atencion completa, complementadas por tablas de memoria Engram de 2.000 millones de parametros.

El modelo resuelve el problema de la baja fiabilidad en respuestas medicas de modelos pequenos: el ajuste con RL mejora la puntuacion media en 9 benchmarks de MCQ medicos de 50,9 a 55,1 y la puntuacion de HealthBench de 34,7 a 38,8. Es relevante porque demuestra que un modelo de menos de 4.000 millones de parametros puede alcanzar un rendimiento competitivo en tareas medicas multilingues (ingles, frances, aleman, neerlandes e italiano) gracias al uso de memoria Engram, que permite almacenar conocimiento de dominio sin incrementar el coste de inferencia por token.

La ventana de contexto es de 4.096 tokens, la licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors con precision bfloat16. El modelo fue preentrenado desde cero sobre 92.000 millones de tokens en el NVIDIA Open Model Codefest.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 32 capas (24 Gated DeltaNet + 8 atencion completa, patron 3:1) con memoria Engram antes de las capas 1 y 19 |
| Parametros totales | 3.974.278.726 (3,97B) |
| Parametros activos | 1,97B (las tablas Engram de 2,0B no se cuentan como activos) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles, frances, aleman, neerlandes, italiano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue la forma de Qwen3.5 2B: 32 capas, tamano oculto de 2.048 y un patron 3:1 de capas Gated DeltaNet (24) y capas de atencion completa (8, una cada cuatro capas). La innovacion principal es la memoria Engram (DeepSeek, 2026): tablas de 2.000 millones de parametros donde, para cada token, se calculan 8 hashes de los ultimos 2 tokens y 8 hashes de los ultimos 3 tokens; cada hash selecciona una fila de una tabla, de modo que cada token lee 16 filas. Una compuerta compara esas filas con el estado oculto del token y las escala antes de sumarlas al flujo residual. El coste de una consulta es independiente del tamano de la tabla, por lo que las tablas solo ralentizan un 2% cada paso de entrenamiento. Esta diseno encaja con la tokenizacion medica, ya que muchos terminos medicos ocupan 2 o 3 tokens (por ejemplo, "acute myocardial infarction" son 3 tokens e "insuffisance cardiaque" son 2). El tokenizador es BPE con 65.536 tokens, entrenado por PleIAs con enfasis en terminos medicos.

El preentrenamiento se realizo desde cero con Megatron-LM y el plugin megatron-engram sobre hasta 8 GPU NVIDIA B300, con 87.600 pasos de 1,05 millones de tokens (2 epocas, 91,9 mil millones de tokens), tasa de aprendizaje de 3e-4 a 3e-5 con warmup-stable-decay y perdida de validacion final de 1,251. Los datos provienen del mix medical SYNTH (45,9 mil millones de tokens por epoca): 65,5% texto web medico filtrado de Ultra-FineWeb, 12,2% preguntas basadas en PubMed en ingles, frances, aleman y neerlandes, 9,7% Medical SYNTH, 3,2% MIRIAD QA, 3,8% conjuntos de razonamiento SFT (II-Medical-Reasoning y OpenMed-Reasoning), 2,0% documentos de autoridades sanitarias, 1,5% texto derivado de PubMed, 1,3% texto web medico de FineTranslations-edu y 0,8% matematicas basicas. Por filas, el mix es 80% ingles, 6,7% aleman, 6,7% neerlandes, 5,8% frances y 0,6% italiano; el 14% de los items incluye traza de razonamiento.

El ajuste conversacional consistio en dos rondas de GRPO con TRL 1.14 y vLLM colocados sobre 6 GPU B300 de un nodo, cada ronda en menos de 4 horas, con las tablas Engram congeladas. La ronda 1 uso 42.902 MCQ de los splits de entrenamiento de MedMCQA, MedQA-USMLE, PubMedQA, FrenchMedMCQA y MedExpQA, con recompensa binaria si la respuesta tras la etiqueta think termina con el formato correcto `ANSWER: X`; 400 pasos, 48 prompts x 8 muestras, perdida DAPO, tasa de aprendizaje 1e-6, sin termino KL y hasta 3.072 tokens nuevos. La ronda 2 uso 18.000 prompts (9.000 de 4.844 conversaciones sinteticas estilo HealthBench con rubricas y 9.000 de RaR-Medicine), con recompensa de rubrica evaluada por google/gemma-4-31B-it; 200 pasos con los mismos ajustes. Los pesos publicados son base + update 1 + 1,5 x update 2, la mejor de nueve combinaciones evaluadas.

## Capacidades

- Generacion de texto y respuesta a preguntas de dominio medico en cinco idiomas (ingles, frances, aleman, neerlandes e italiano).
- Razonamiento medico con trazas de pensamiento: el modelo puede emitir razonamiento interno antes de la respuesta final (etiquetas think).
- Resolucion de preguntas de opcion multiple (MCQ) medicas con formato de respuesta controlado.
- Conversacion multiturno en formato chat.
- Capacidad de seguir rubricas de evaluacion en respuestas abiertas de salud (entrenado con recompensa de rubrica estilo HealthBench).
- Conocimiento de terminologia medica multilingue gracias al tokenizador especializado y a las tablas Engram.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni otras capacidades especiales.

## Casos de uso

- Apoyo a la formacion medica (preparacion de examenes tipo MIR/USMLE): el modelo esta ajustado especificamente sobre MCQ de MedMCQA, MedQA-USMLE, FrenchMedMCQA y MedExpQA, por lo que puede generar explicaciones razonadas de preguntas de examen con el formato de respuesta esperado.
- Triage y orientacion sanitaria en centros de atencion primaria: con 4.096 tokens de contexto y entrenamiento en rubricas de salud, puede gestionar conversaciones breves de orientacion multilingue (por ejemplo, en aleman o neerlandes para pacientes migrantes) generando respuestas estructuradas y prudentes.
- Traduccion y normalizacion de terminologia clinica entre los cinco idiomas soportados: el tokenizador BPE con enfasis en terminos medicos y el entrenamiento con datos de PubMed en cuatro idiomas facilitan la equivalencia de terminos (por ejemplo, "insuffisance cardiaque" frente a "heart failure").
- Generacion de resumenes de documentos de autoridades sanitarias: el mix de preentrenamiento incluye un 2,0% de documentos y resumenes de autoridades sanitarias, lo que permite resumir guias y prospectos en un contexto acotado de 4.096 tokens.
- Asistente de documentacion clinica en entornos con recursos limitados: al tener 1,97B parametros activos y licencia Apache 2.0, es desplegable en una unica GPU consumer o en infraestructura modesta para tareas de extraccion y redaccion de notas clinicas breves.
- Evaluacion automatizada de respuestas medicas con rubricas: el modelo fue entrenado con recompensa de rubrica, por lo que puede usarse como generador de borradores de respuestas abiertas que luego se validan contra criterios clinicos.
- Filtrado y clasificacion de texto web medico: su preentrenamiento con un 65,5% de texto web medico filtrado lo hace util para tareas de clasificacion y depuracion de corpus biomedicos en pipelines de datos.

## Benchmarks y rendimiento

| Benchmark (items) | medibaguette-2b-chat | medibaguette-2b-base | Qwen3.5-2B |
|---|---:|---:|---:|
| Medical MCQ, 9 benchmarks (10.963) | 55,1 | 50,9 | no disponible (dato truncado en la model card) |
| HealthBench | 38,8 | 34,7 | no disponible |

Ablaciones del ajuste por refuerzo reportadas por el autor:

| Configuracion | MCQ | HealthBench |
|---|---:|---:|
| Base | 50,9 | 34,7 |
| Solo ronda 1 | 54,5 | 35,0 |
| Solo ronda 2 | 49,1 | 37,0 |
| Base + update 1 + 1,5 x update 2 (publicado) | 55,1 | 38,8 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni el valor completo de Qwen3.5-2B en la tabla de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16 los pesos ocupan aproximadamente 7,9 GB (tamano del repo); en cuantizacion de 8 bits rondaria los 4 GB y en 4 bits los 2-2,5 GB, aunque no se han publicado cuantizaciones oficiales ni cifras verificadas.
- GPU recomendadas: el preentrenamiento y el RL se realizaron sobre NVIDIA B300 (hasta 8 GPU para preentrenamiento, 6 para RL). Para inferencia no se especifican GPU recomendadas.
- Cabe en GPU consumer: con 1,97B parametros activos y 3,97B totales, es probable que quepa en GPU de 8-12 GB en bfloat16 o en GPU de 6-8 GB con cuantizacion, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: la libreria es transformers con codigo personalizado (tag custom_code) y arquitectura qwen3_5_engram, por lo que requiere cargar el codigo del repositorio. No se ha confirmado soporte en vLLM, llama.cpp, Ollama o TGI para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medibaguette-2b-chat | 3,97B totales / 1,97B activos | 4.096 | 55,1 MCQ / 38,8 HealthBench | Apache 2.0 | Hugging Face (PleIAs) |
| Qwen3.5-2B | ~2B | no disponible | dato no disponible en la informacion | no disponible | no disponible |
| medibaguette-2b-base | 3,97B totales / 1,97B activos | 4.096 | 50,9 MCQ / 34,7 HealthBench | Apache 2.0 | Hugging Face (PleIAs) |

La model card incluye una grafica que compara la puntuacion de MCQ medico y HealthBench frente a parametros activos con otros modelos pequenos, pero los nombres y valores de esos modelos no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4.096 tokens: insuficiente para historiales clinicos largos o conversaciones multiturno extensas.
- Cobertura idiomatica desigual: el mix de entrenamiento es 80% ingles y solo 0,6% italiano, por lo que el rendimiento en italiano sera previsiblemente inferior.
- Riesgo de alucinacion en dominio medico: el preentrenamiento incluye un 65,5% de texto web medico filtrado, y el modelo no dispone de mecanismos de verificacion factual; cualquier uso clinico requiere supervision humana.
- El modelo no esta destinado a diagnostico ni decision clinica; la licencia Apache 2.0 permite uso comercial, pero no exime de responsabilidad regulatoria sanitaria.
- La arquitectura requiere codigo personalizado (Engram y qwen3_5_engram), lo que puede complicar el despliegue en servidores de inferencia estandar.
- El ajuste RL congela las tablas Engram, de modo que el conocimiento de dominio no se actualiza durante la fase conversacional.
- No se han publicado datos de sesgos, evaluaciones de seguridad ni resultados en benchmarks generales fuera del dominio medico.
- El numero de descargas (17) y likes (2) es muy bajo, lo que indica una adopcion limitada y poca validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PleIAs/medibaguette-2b-chat
- Modelo base: https://huggingface.co/PleIAs/medibaguette-2b-base
- Dataset medical-synth-combined: https://huggingface.co/datasets/PleIAs/medical-synth-combined-dataset
- Dataset medical-synth: https://huggingface.co/datasets/PleIAs/medical-synth
- Dataset MIRIAD-translated: https://huggingface.co/datasets/PleIAs/MIRIAD-translated
- Repositorio Engram (DeepSeek): https://github.com/deepseek-ai/Engram
- Plugin megatron-engram: https://github.com/Pleias/megatron-engram
- Pipeline Pleias SYNTH: https://synth.pleias.ai
- Blog NVIDIA Open Model Codefest: https://blogs.nvidia.com/blog/european-public-sector-open-models/
