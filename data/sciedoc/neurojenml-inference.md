# sciedoc/neurojenml-inference

## Resumen

neurojenml-inference es un modelo multimodal de generacion de texto e imagen a texto derivado de google/medgemma-4b-it, el modelo medico de Google basado en la arquitectura Gemma 3. Lo publica el usuario sciedoc en Hugging Face como un merge del modelo base con su adaptador LoRA `sciedoc/neurojenml`, orientado a dominios de Alzheimer, demencia sistemica y contexto clinico especializado. El modelo esta pensado para ser servido directamente mediante la infraestructura de inferencia de Hugging Face (HF Router) o convertido a GGUF para uso local con Ollama.

El problema que aborda es la adaptacion de un modelo medico generalista de 4.300 millones de parametros a un subdominio concreto mediante ajuste fino ligero (LoRA), y su posterior fusion en un checkpoint unico listo para produccion. La relevancia actual radica en que los modelos medicos pequenos y ajustables son una alternativa practica para despliegues con recursos limitados, donde los modelos de cientos de miles de millones de parametros resultan inviables tecnicamente o regulatoriamente. El adaptador se entreno sobre 950 ejemplos con una perdida final de 0,8266, sin que se documenten mas detalles sobre el conjunto de datos.

La informacion publica sobre el modelo es muy escasa: no se detallan licencia, idiomas soportados, datos de entrenamiento ni resultados de benchmarks. El repositorio ocupa 120,4 GB, lo que sugiere la presencia de multiples checkpoints o artefactos intermedios ademas de los pesos principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de google/medgemma-4b-it (familia Gemma 3) |
| Parametros totales | 4.300.079.472 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors; se menciona conversion local a GGUF para Ollama) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 120,4 GB; conversion manual a GGUF para Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a google/medgemma-4b-it, un modelo multimodal de la familia Gemma 3 orientado a aplicaciones medicas, que procesa entradas de texto e imagen y genera texto. Sobre esta base se aplico un adaptador LoRA del proyecto `sciedoc/neurojenml`, entrenado para el dominio de Alzheimer y demencia sistemica. El adaptador se fusiono posteriormente con los pesos base para producir el checkpoint publicado aqui.

Los unicos datos de entrenamiento disponibles son: 950 ejemplos y una perdida de entrenamiento final de 0,8266. No se documentan el volumen de tokens, la composicion del dataset, las tecnicas de alineacion (RLHF, DPO u otras), ni las hiperparametros del LoRA. Tampoco se especifica si hubo ajuste multimodal (imagen-texto) o solo de texto. La ausencia de esta informacion impide evaluar la calidad y el alcance real del ajuste.

## Capacidades

- Generacion de texto conversacional en el dominio medico y clinico, heredada de MedGemma 4B IT.
- Procesamiento de imagen a texto (pipeline image-text-to-text), lo que permite analizar imagenes medicas junto con texto.
- Razonamiento conversacional multi-turno, segun el tag `conversational`.
- Especializacion declarada en Alzheimer y demencia sistemica (`alzheimers`, `systemic-ad`).
- Soporte de inferencia mediante transformers y text-generation-inference.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, modo de razonamiento con etiquetas think, audio ni otros idiomas distintos del implicito en el modelo base.

## Casos de uso

- Asistencia clínica en consulta sobre deterioro cognitivo: el modelo puede mantener conversaciones con historial de paciente para orientar preguntas de cribado y explicar escalas o criterios diagnósticos relacionados con demencia.
- Apoyo a la interpretacion de imagenes medicas: al heredar el pipeline image-text-to-text de MedGemma, puede describir hallazgos en imagenes junto con contexto clinico textual, aunque con la cautela de no sustituir diagnostico profesional.
- Formacion y divulgacion sanitaria: generacion de material explicativo en castellano o en el idioma del prompt sobre Alzheimer para pacientes, cuidadores y estudiantes, con capacidad conversacional para resolver dudas.
- Clasificacion y resumen de registros clinicos: extraer y resumir informacion relevante de notas medicas conversacionales en un contexto de investigacion o triaje administrativo.
- Prototipado rapido de asistentes especializados: al ser un checkpoint fusionado, puede desplegarse directamente con TGI o convertirse a GGUF y ejecutarse en portatiles via Ollama, lo que facilita entornos de prueba sin infraestructura GPU dedicada.
- Investigacion en ajuste fino medico: sirve como referencia de partida o modelo base para nuevas rondas de LoRA en subdominios clinicos concretos, dado su tamano de 4.300 millones de parametros y su formato standard safetensors.
- Evaluacion de pipelines de inferencia: por su compatibilidad con HF Router y endpoints, resulta util como caso de prueba para integracion con APIs de inferencia gestionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico metrica reportada por el autor es la perdida de entrenamiento del adaptador LoRA: 0,8266 sobre 950 ejemplos. No se ofrecen resultados de MMLU, HumanEval, GSM8K, benchmarks clinicos (MedQA, PubMedQA) ni comparaciones con el modelo base o con otros modelos medicos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): alrededor de 8,6 GB solo para pesos, mas sobrecarga de activaciones y KV cache, por lo que se recomienda un minimo de 12-16 GB.
- En cuantizacion de 8 bits: aproximadamente 4,3 GB de pesos, viable en GPU de 8 GB con margen reducido.
- En cuantizacion de 4 bits (GGUF Q4): aproximadamente 2,5-3 GB de pesos, viable en GPU consumer de 6 GB o incluso CPU con suficiente RAM.
- GPU recomendadas: NVIDIA A100, H100, L40S o RTX 4090 para produccion; RTX 3090/4080 para pruebas; RTX 3060 12 GB o similar para cuantizacion 4/8 bits.
- Caben en GPU consumer si se usa cuantizacion; en fp16 se requiere al menos una RTX 4080/4090 o equivalente.
- Opciones de despliegue: transformers, text-generation-inference (TGI), Hugging Face Router/endpoints, llama.cpp y Ollama (previa conversion a GGUF), vLLM si se dispone de soporte actualizado para Gemma 3.
- Latencia y throughput: no disponibles. El modelo base Gemma 3 de ~4B suele ofrecer decenas de tokens por segundo en RTX 4090 en cuantizacion, pero no hay datos especificos para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sciedoc/neurojenml-inference | 4.300 M | no disponible | texto + imagen | no disponible | Hugging Face |
| google/medgemma-4b-it | ~4.000 M | no disponible | texto + imagen | no disponible | Hugging Face |
| google/medgemma-27b-text-it | ~27.000 M | no disponible | texto | no disponible | Hugging Face |
| google/gemma-3-4b-it | ~4.000 M | no disponible | texto + imagen | no disponible | Hugging Face |

La comparativa directa natural es con su propio modelo base google/medgemma-4b-it, del que hereda arquitectura, contexto y licencia (no documentados), con la diferencia de que neurojenml-inference incorpora un ajuste LoRA especializado en Alzheimer. Frente a google/gemma-3-4b-it, la diferencia principal es el enfoque medico. No hay datos de benchmarks que permitan afirmar si el ajuste mejora o empeora el rendimiento del base.

## Limitaciones y advertencias

- La model card no documenta licencia ni idiomas soportados, lo que es un bloqueo critico para cualquier uso comercial o productivo hasta aclararlo con el autor y con las condiciones del modelo base MedGemma.
- El ajuste se realizo con solo 950 ejemplos y sin documentacion del dataset: existe un riesgo alto de sobreajuste y de sesgos derivados de una muestra pequena.
- No hay benchmarks publicados que validen el rendimiento clinico; el modelo no debe usarse como herramienta diagnostica sin evaluacion exhaustiva y supervision profesional.
- Riesgo de alucinacion elevado en un dominio medico donde las salidas incorrectas tienen consecuencias graves; cualquier uso en atencion al paciente requiere validacion humana.
- No se especifica la longitud de contexto, lo que impide planificar aplicaciones con historiales largos.
- El repo de 120,4 GB sugiere multiplicidad de archivos; conviene revisar las variantes antes de descargar todo el contenido.
- La ausencia de licencia explicita impide asumir permisos de uso, redistribucion o modificacion.
- El modelo base MedGemma esta sujeto a las condiciones de Google; el merge no elimina esas obligaciones.
- No se documenta si el LoRA se entreno con datos reales de pacientes o sinteticos, un punto relevante para cumplimiento de normativa de proteccion de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sciedoc/neurojenml-inference
- Adaptador LoRA de origen (referenciado en la model card): https://huggingface.co/sciedoc/neurojenml
- Modelo base: https://huggingface.co/google/medgemma-4b-it
