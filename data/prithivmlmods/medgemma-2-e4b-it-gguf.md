# prithivMLmods/medgemma-2-E4B-it-GGUF

## Resumen

MedGemma 2 E4B it es un modelo multimodal medico de Google, publicado el 3 de diciembre de 2026 y ajustado por instrucciones sobre la arquitectura densa Gemma 4 E4B. Esta ficha cubre la cuantizacion GGUF publicada por prithivMLmods, que permite ejecutar el modelo en llama.cpp y entornos de inferencia local. El modelo integra un codificador de vision de aproximadamente 150 millones de parametros y un codificador de audio de unos 300 millones, y esta disenado para despliegues sanitarios en el borde, en movil y en local con una ventana de contexto de 128.000 tokens.

El modelo aborda tareas clinicas multimodales: interpretacion de radiologia, histopatologia, dermatologia, oftalmologia, cortes volumetricos de CT/MRI, video quirurgico, registros EHR en formato FHIR, documentos medicos y dictado clinico. Su principal novedad frente a MedGemma 1.5 4B es la incorporacion nativa de transcripcion de audio medico, el razonamiento conmutables mediante etiquetas think, el tool calling nativo (FHIR, SQL, Python) y el grounding clinico.

La relevancia actual reside en que ofrece estas capacidades en un tamano efectivo de 4.500 millones de parametros (unos 7.500 millones totales contando embeddings por capa), lo que lo hace viable en hardware de consumo y en despliegues de borde. La cuantizacion GGUF en formato IQ4 permite reducir el peso a poco mas de 5 GB manteniendo una calidad alta, lo que facilita su uso en estaciones de trabajo sin GPU de datacenter. La licencia es la Health AI Developer Foundations (HAI-DEF) de Google, con restricciones especificas para uso sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Gemma 4 E4B con codificador de vision (~150M) y codificador de audio (~300M) |
| Parametros totales | 7.518.069.290 (pesos safetensors); ~4.5B efectivos segun model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | BF16, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S, Q6_K, Q8_0, mmproj-bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Health AI Developer Foundations (HAI-DEF) de Google, licencia "other" |
| Formato de pesos | GGUF (llama.cpp); modelo base original en safetensors via Transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 42 capas basado en Gemma 4 E4B. El modelo incorpora embeddings por capa para alcanzar los aproximadamente 7.500 millones de parametros totales, aunque el computo efectivo se situa en unos 4.500 millones. A esto se suman un codificador de vision de aproximadamente 150 millones de parametros y un codificador de audio de unos 300 millones, lo que confiere al modelo capacidad any-to-any (texto, imagen y audio). La ventana de contexto alcanza los 128.000 tokens, adecuada para historiales clinicos extensos y series de imagenes.

El post-entrenamiento se realizo sobre un conjunto diverso de datos clinicos desidentificados, licenciados y sinteticos que abarcan radiologia, histopatologia, dermatologia, oftalmologia, cortes volumetricos de CT/MRI, video quirurgico, registros EHR en FHIR, documentos medicos y dictado clinico. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset, por lo que esos datos no estan disponibles. El modelo incorpora razonamiento conmutable mediante etiquetas think, tool calling nativo y grounding clinico, y admite presupuestos de tokens visuales configurables entre 70 y 1.120 por imagen.

## Capacidades

- Generacion de texto clinico y razonamiento medico con modo de pensamiento conmutable mediante etiquetas think.
- Procesamiento de imagenes medicas con presupuesto de tokens visuales configurable (70 a 1.120 tokens por imagen).
- Transcripcion de audio medico nativo (dictado clinico) gracias al codificador de audio.
- Tool calling nativo para FHIR, SQL y Python, orientado a la consulta de registros EHR y la ejecucion de calculos clinicos.
- Grounding clinico: capacidad de anclar respuestas a evidencia documental o de imagen.
- Razonamiento multi-paso para tareas de diagnostico asistido.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de conversacion multi-turno con contexto largo de 128.000 tokens.

## Casos de uso

- Asistencia radiologica: el modelo puede analizar radiografias y cortes de CT/MRI con deteccion de cajas delimitadoras (Chest ImaGenome) y generar informes estructurados, aprovechando el codificador de vision y el presupuesto configurable de tokens visuales.
- Dictado clinico y transcripcion: la incorporacion de un codificador de audio permite transcribir notas de voz del facultativo y estructurarlas directamente en el EHR sin pipeline externo de ASR.
- Consulta de registros EHR en FHIR: mediante tool calling nativo, el modelo puede emitir consultas FHIR o SQL para recuperar antecedentes del paciente y fundamentar la respuesta en datos reales (EHRQA FHIR 95,6%).
- Triaje y atencion primaria asistida: con 128.000 tokens de contexto puede mantener conversaciones multi-turno con historiales extensos y derivar casos complejos, ejecutandose en local por sus requisitos moderados de hardware.
- Analisis de histopatologia y dermatologia: clasificacion y descripcion de laminas o imagenes dermatologicas con grounding sobre la evidencia visual, util en entornos con conectividad limitada.
- Despliegue en borde y movil: la cuantizacion IQ4 (5,07-5,19 GB) permite ejecutar el modelo en estaciones de trabajo y dispositivos con 8 GB de RAM/VRAM, habilitando asistencia clinica offline en zonas sin infraestructura cloud.
- Educacion medica y simulacion: generacion de casos clinicos y explicaciones razonadas con modo think activable para entrenamiento de residentes.

## Benchmarks y rendimiento

Resultados publicados en la model card frente a MedGemma 1.5 4B:

| Benchmark | MedGemma 2 E4B | MedGemma 1.5 4B |
|---|---|---|
| MedQA | 82,3% | 69,1% |
| PubMedQA | 78,6% | 67,6% |
| MMLU Med | 81,6% | 69,6% |
| Grounded Clinical QA | 94,8% | 13,1% |
| EHRQA FHIR | 95,6% | 58,0% |
| Chest ImaGenome (IoU) | 53,7 | 38,0 |

No se han publicado en la informacion disponible resultados de benchmarks para las versiones cuantizadas GGUF especificas de este repositorio.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: BF16 ~15,1 GB; Q8_0 ~8,0 GB; Q6_K ~6,2 GB; Q5_K_M ~5,75 GB; Q4_K_M ~5,33 GB; IQ4_NL ~5,19 GB; IQ4_XS ~5,07 GB; Q3_K_M ~4,85 GB. Anadir ~992 MB para el proyector multimodal mmproj-bf16 si se usa vision.
- GPU recomendadas: A100 o H100 para BF16 con contexto completo de 128K; RTX 4090 (24 GB) para BF16 o Q8_0 con margen; RTX 3090/4080 (16-24 GB) para Q6_K y Q8_0.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando IQ4_XS, IQ4_NL o Q4_K_M; en 6 GB con Q3_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, text-generation-inference (tags del repo), Transformers con el modelo base original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B it (esta ficha) | ~7,5B totales / ~4,5B efectivos | 128K | 82,3% | HAI-DEF | GGUF en HF, Transformers, Google Cloud Model Garden |
| MedGemma 1.5 4B | 4B | no disponible | 69,1% | HAI-DEF | HF |
| Gemma 4 E4B (base) | ~7,5B totales | no disponible | no disponible | Gemma Terms | HF |

No se dispone de datos de benchmarks de terceros (por ejemplo, modelos medicos de otros proveedores) en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos clinicos desidentificados puede heredar sesgos de poblacion y de practica clinica.
- Riesgo de alucinacion: presente como en cualquier LLM; el grounding clinico mitiga pero no elimina el riesgo, especialmente en respuestas sin evidencia visual o documental.
- Limitacion de idioma: solo ingles segun la model card, lo que restringe su uso directo en castellano sin traduccion previa.
- Restricciones de licencia: la licencia HAI-DEF de Google impone condiciones especificas para uso sanitario y comercial; es imprescindible revisar los terminos antes de un despliegue en produccion.
- Uso clinico: no sustituye el juicio de un profesional sanitario; cualquier salida debe validarse por personal cualificado antes de tomar decisiones clinicas.
- Las cuantizaciones Q3_K reducen la calidad de forma notable; para uso clinico se recomienda IQ4_XS o superior.
- El repositorio GGUF tiene 0 descargas y 1 like en el momento de la consulta, por lo que no cuenta con validacion comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/medgemma-2-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- llama.cpp: https://github.com/ggml-org/llama.cpp
