# PleIAs/medibaguette-2b-base

## Resumen

medibaguette-2b-base es un modelo de lenguaje especializado en dominio médico desarrollado por PleIAs, entrenado desde cero sobre 92.000 millones de tokens (dos épocas de 45,9B) en el NVIDIA Open Model Codefest. Combina una arquitectura híbrida tipo Qwen3.5 2B (32 capas, hidden size 2.048, 24 capas Gated DeltaNet y 8 capas de atención completa) con un mecanismo de memoria Engram de 2.000 millones de parámetros en tablas, inspirado en DeepSeek (2026), que se consulta mediante hashes de los últimos 2 y 3 token IDs.

El modelo tiene 1,97B parámetros activos y 3,97B en total, con una ventana de contexto de 4.096 tokens y un tokenizador BPE propio de 65.536 tokens entrenado con foco en terminología médica. Está pensado para generar una traza de razonamiento antes de responder (modo thinking) y se distribuye bajo licencia Apache 2.0, lo que lo hace relevante para aplicaciones clínicas y de investigación sanitaria en Europa.

Los datos de entrenamiento son mayoritariamente médicos (80% en inglés, con alemán, neerlandés, francés e italiano), incluyendo 17,4 millones de preguntas sintéticas con traza de razonamiento generadas con el pipeline SYNTH de PleIAs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida tipo Qwen3.5 2B: 32 capas, hidden size 2.048, 24 capas Gated DeltaNet + 8 capas de atención completa (cada cuarta capa), con memoria Engram antes de las capas 1 y 19 |
| Parametros totales | 3.974.278.726 (3,97B) |
| Parametros activos | 1,97B (las tablas Engram de 2,0B no se cuentan como activas: cada token lee 16 de 15,6M filas por capa) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en bfloat16) |
| Idiomas soportados | Inglés, francés, alemán, neerlandés, italiano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

La arquitectura replica la forma de Qwen3.5 2B: 32 capas con hidden size de 2.048, donde 24 capas son Gated DeltaNet y 8 son de atención completa intercaladas cada cuatro capas. La innovación principal es Engram, una memoria de 2.000 millones de parámetros en tablas: para cada token se calculan 8 hashes de los últimos 2 tokens y 8 hashes de los últimos 3, cada hash selecciona una fila de tabla (16 filas por token), una compuerta compara esas filas con el estado oculto y escala el resultado antes de sumarlo al residual stream. Como el coste de lookup es independiente del tamaño de la tabla, el paso de entrenamiento solo es un 2% más lento. Los términos médicos suelen ocupar 2 o 3 tokens (por ejemplo, "acute myocardial infarction" son 3 tokens, "insuffisance cardiaque" son 2), lo que encaja con las longitudes de clave que usa Engram.

El entrenamiento se hizo desde cero con Megatron-LM y el plugin megatron-engram de PleIAs en hasta 8 GPU NVIDIA B300. El dataset medical SYNTH combinado tiene 45,9B tokens por época: 65,5% texto médico web filtrado de Ultra-FineWeb, 12,2% preguntas basadas en PubMed en inglés, francés, alemán y neerlandés, 9,7% Medical SYNTH, 3,2% MIRIAD QA, 3,8% conjuntos de razonamiento SFT (II-Medical-Reasoning y OpenMed-Reasoning), 2,0% documentos de autoridades sanitarias, 1,5% otro texto derivado de PubMed, 1,3% texto médico web de FineTranslations-edu y 0,8% matemáticas básicas. Por filas: 80% inglés, 6,7% alemán, 6,7% neerlandés, 5,8% francés, 0,6% italiano; el 14% incluye traza de razonamiento. El schedule fueron 87.600 pasos de 1,05M tokens (2 épocas, 91,9B tokens), learning rate de 3e-4 a 3e-5 con warmup-stable-decay y decaimiento en los últimos 17.520 pasos, con pérdida de validación final de 1,251.

## Capacidades

- Generación de texto en dominio médico con traza de razonamiento previa a la respuesta (etiquetas think en la plantilla ChatML).
- Razonamiento médico multi-paso, entrenado sobre conjuntos de razonamiento como II-Medical-Reasoning y OpenMed-Reasoning.
- Responde preguntas de opción múltiple médica, casos clínicos tipo USMLE y preguntas farmacológicas.
- Capacidad multilingüe en inglés, francés, alemán, neerlandés e italiano, con especial foco en inglés (80% de los datos).
- Memoria Engram para términos médicos de 2 y 3 tokens, lo que mejora el manejo de terminología compuesta.
- No se documenta soporte de tool calling, function calling ni uso de agentes en la información disponible.
- No se documenta soporte de visión ni audio.
- La variante chat (PleIAs/medibaguette-2b-chat) añade ajuste por refuerzo (RL) sobre esta base.

## Casos de uso

- Asistente de consulta clínica en atención primaria: el modelo puede responder preguntas médicas de opción múltiple y casos clínicos con traza de razonamiento, útil como apoyo a profesionales que necesitan justificar la respuesta paso a paso.
- Búsqueda semántica sobre literatura médica: con contexto de 4.096 tokens puede resumir y responder preguntas sobre pasajes de PubMed y documentos de autoridades sanitarias, que constituyen una parte significativa de su entrenamiento.
- Generación de preguntas y material formativo para estudiantes de medicina: entrenado sobre 17,4M de preguntas sintéticas con razonamiento, puede generar bancos de preguntas de refuerzo en inglés, francés, alemán y neerlandés.
- Documentación clínica en Europa multilingüe: su cobertura de cinco idiomas permite redactar resúmenes y explicaciones de fármacos en alemán, neerlandés, francés e italiano, aunque con menor calidad que en inglés.
- Asistencia a farmacéuticos: el benchmark MedMCQA pharmacology (62,1% en base, 65,8% tras RL) indica capacidad para preguntas de farmacología, útil en sistemas de consulta sobre prospectos y hojas de medicamentos.
- Investigación sobre modelos pequeños con memoria externa: el mecanismo Engram lo convierte en una referencia práctica para estudiar memorias de tablas hasheadas en modelos de menos de 4B parámetros.
- Despliegue en entornos con recursos limitados: al tener 1,97B parámetros activos y pesos en bfloat16, es viable en una GPU de consumo para prototipos de asistencia médica offline.

## Benchmarks y rendimiento

| Benchmark (items) | Base | + RL | Qwen3.5-2B |
|---|---:|---:|---:|
| Medical MCQ, 9 benchmarks (10.963) | 50,9 | 55,1 | 59,4 |
| HealthBench (5.000) | 34,7 | 38,8 | 34,2 |
| MedMCQA (4.183) | 48,1 | 51,9 | 52,0 |
| MedMCQA pharmacology (243) | 62,1 | 65,8 | 68,3 |
| PubMedQA (1.000) | 68,2 | 68,7 | 73,4 |
| FrenchMedMCQA (622) | 27,0 | 27,2 | 46,3 |
| MMLU medical (1.089) | 59,6 | 64,9 | 74,1 |
| Global-MMLU medical FR (1.089) | 49,8 | 56,0 | 65,4 |
| Global-MMLU medical DE (1.089) | 50,1 | 54,5 | 64,6 |
| MedQA-USMLE (1.273) | 50,9 | 60,0 | 57,3 |
| MedExpQA (375) | 48,5 | 49,6 | 53,3 |

Las puntuaciones son porcentajes de la suite de evaluación del autor. Los benchmarks MCQ usan splits de validación o test; la fila "Medical MCQ" es la media sobre las 10.963 preguntas. HealthBench usa las 5.000 conversaciones y el prompt del grader de HealthBench, pero con google/gemma-4-31B-it como juez en lugar de GPT-4.1, por lo que las puntuaciones no son comparables con resultados publicados de HealthBench. El modelo corre en modo razonamiento; Qwen3.5-2B (2,27B parámetros) se muestra como referencia con razonamiento desactivado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en bfloat16 para los 3,97B parámetros totales; alrededor de 4-5 GB si se cuantiza a 8 bits (estimación basada en el tamaño de parámetros, no publicada por el autor).
- GPU recomendadas: NVIDIA B300 (usadas en entrenamiento); para inferencia son suficientes GPU con 8-16 GB de VRAM.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura, y en GPUs de 12-16 GB en bfloat16 o cuantizado.
- Opciones de despliegue: transformers con trust_remote_code (método documentado); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Medical MCQ (media) | HealthBench | Licencia |
|---|---|---|---|---|---|
| medibaguette-2b-base | 1,97B activos / 3,97B totales | 4.096 | 50,9 | 34,7 | Apache 2.0 |
| medibaguette-2b-chat (+ RL) | 1,97B activos / 3,97B totales | 4.096 | 55,1 | 38,8 | Apache 2.0 |
| Qwen3.5-2B | 2,27B | No disponible | 59,4 | 34,2 | No disponible en la información |

Qwen3.5-2B supera al modelo base en la mayoría de benchmarks MCQ (MMLU medical 74,1 frente a 59,6; FrenchMedMCQA 46,3 frente a 27,0), pero medibaguette-2b-chat iguala o supera a Qwen3.5-2B en HealthBench (38,8 frente a 34,2) y en MedQA-USMLE tras RL (60,0 frente a 57,3). No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: es un modelo de 2B parámetros entrenado sobre datos médicos sintéticos; no debe usarse como sustituto del juicio clínico ni para diagnóstico sin supervisión profesional.
- Sesgos conocidos: el 80% de los datos de entrenamiento está en inglés, lo que explica el bajo rendimiento en FrenchMedMCQA (27,0) y en Global-MMLU medical FR/DE (49,8/50,1 frente a 59,6 en inglés).
- Limitación de contexto: 4.096 tokens, insuficiente para historiales clínicos largos o documentos extensos sin troceado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre idoneidad clínica.
- HealthBench no es comparable con resultados publicados porque se usó un juez distinto (gemma-4-31B-it en lugar de GPT-4.1).
- El modelo base no está ajustado con RL; para uso conversacional se recomienda la variante chat.
- Requiere trust_remote_code en transformers, lo que implica ejecutar código personalizado del repositorio.
- No se documentan mecanismos de tool calling ni de seguridad adicionales; en producción sanitaria habría que añadir filtros y validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PleIAs/medibaguette-2b-base
- Variante chat: https://huggingface.co/PleIAs/medibaguette-2b-chat
- Dataset medical SYNTH combinado: https://huggingface.co/datasets/PleIAs/medical-synth-combined-dataset
- Dataset Medical SYNTH: https://huggingface.co/datasets/PleIAs/medical-synth
- Dataset MIRIAD traducido: https://huggingface.co/datasets/PleIAs/MIRIAD-translated
- Pipeline SYNTH: https://synth.pleias.ai
- Repositorio megatron-engram: https://github.com/Pleias/megatron-engram
- Engram (DeepSeek): https://github.com/deepseek-ai/Engram
- Blog de NVIDIA sobre el Open Model Codefest: https://blogs.nvidia.com/blog/european-public-sector-open-models/
