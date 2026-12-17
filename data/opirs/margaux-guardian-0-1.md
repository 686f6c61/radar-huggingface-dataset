# opirs/Margaux-Guardian-0.1

## Resumen

Margaux Guardian 0.1 es un modelo especializado en seguridad y ciberseguridad desarrollado por OPIRS (opirs.org) mediante ajuste fino de `google/gemma-4-E2B-it`. Está orientado a responder preguntas de seguridad en lenguaje natural y, sobre todo, a mapear descripciones de vulnerabilidades a su debilidad subyacente (CVE a CWE). Su propuesta de valor es conseguir un rendimiento de nivel de modelos de 8.000 millones de parámetros con solo 2.300 millones de parámetros efectivos, lo que permite ejecutarlo en portátiles y dispositivos móviles.

El modelo parte de la arquitectura Gemma 4 E2B, que almacena 5.123.178.051 parámetros en pesos (incluyendo embeddings por capa y encoders de imagen y audio) pero opera con 2.300 millones efectivos. La model card reporta una puntuación global del 72,7 % en el test de seguridad propio `security_v1` (7.682 preguntas), prácticamente empatado con Cisco Foundation-Sec-8B-Reasoning (73,0 %) a menos de un tercio del tamaño efectivo, y el mejor resultado en el test de 547 CVE publicados con posterioridad al lanzamiento de todos los modelos comparados.

Es relevante ahora porque demuestra que un ajuste fino bien dirigido sobre un modelo pequeño y multimodal puede igualar a especialistas de seguridad de mayor tamaño en tareas de triaje y clasificación de vulnerabilidades, con una licencia permisiva (Apache 2.0) y un formato de despliegue estándar en el ecosistema transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B), con embeddings por capa y encoders de imagen y audio |
| Parametros totales | 5.123.178.051 en pesos almacenados; 2,3B efectivos |
| Parametros activos | 2,3B efectivos (no es MoE; la diferencia se debe a embeddings por capa y encoders multimodales) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas en la informacion disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 10,3 GB |
| Modelo base | google/gemma-4-E2B-it |
| Pipeline | text-generation (image-text-to-text en los tags) |

## Arquitectura y entrenamiento

Margaux Guardian 0.1 es un ajuste fino de `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 con 2.300 millones de parámetros efectivos y capacidad multimodal (texto, imagen y audio, segun los encoders que la model card menciona al explicar los 5.100 millones de pesos almacenados). No se documenta en la información disponible si la arquitectura interna es un transformer denso estándar o si incorpora mecanismos híbridos; la model card solo la identifica como Gemma 4 E2B.

El entrenamiento adicional se realizó sobre material público de vulnerabilidades, con todos los CVE y todas las preguntas de los tests excluidos del conjunto de entrenamiento. La model card cita como fuentes de datos públicos el National Vulnerability Database (NVD) del NIST y las bases CWE y ATT&CK de MITRE. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF, DPO o SFT. OPIRS indica explícitamente que el método de entrenamiento no se publica, aunque sí los resultados completos de evaluación. No se mencionan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat propio de Gemma 4.
- Respuesta a preguntas de seguridad y ciberseguridad en lenguaje natural.
- Clasificación y mapeo de descripciones de vulnerabilidades a debilidades CWE (tarea CVE a CWE), con especial precisión en el número CWE exacto.
- Razonamiento de seguridad orientado a triaje de informes de vulnerabilidad.
- Capacidad multimodal heredada del modelo base: los tags incluyen `image-text-to-text` y la model card menciona encoders de imagen y audio, aunque no se documentan casos de uso de seguridad con imagen o audio.
- Capacidades generales preservadas tras el ajuste: ciencia (ARC-Challenge), razonamiento (BBH), conocimiento (MMLU-Pro), instrucciones (IFEval), matemáticas (GSM8K) y código (HumanEval, MBPP), con puntuaciones muy cercanas a las del modelo base.
- No se documenta soporte explícito de tool calling, function calling ni de agentes multi-paso en la información disponible.
- No se documenta modo de razonamiento extendido (thinking mode); las evaluaciones se realizaron con "thinking off".

## Casos de uso

- Triaje automatizado de informes de vulnerabilidad: el modelo recibe la descripción de un CVE y devuelve el CWE subyacente; su 54,5 % de acierto exacto en 547 CVE recientes lo hace útil como primera pasada de clasificación antes de la revisión humana.
- Enriquecimiento de bases de datos de vulnerabilidades: integrado en un pipeline que procesa avisos de seguridad y añade la etiqueta CWE cuando falta, reduciendo el trabajo manual de analistas.
- Asistente de explicación de debilidades para desarrolladores: responde en lenguaje natural qué es un CWE concreto y por qué una descripción de vulnerabilidad encaja en él, con la advertencia de verificar nombres y descripciones contra cwe.mitre.org.
- Formación y concienciación en seguridad: al ejecutarse en portátiles y dispositivos móviles (2,3B efectivos), puede desplegarse localmente como tutor de conceptos de seguridad sin depender de la nube.
- Evaluación de parches y revisiones de código asistidas: combinando su conocimiento de CWE con las capacidades de código heredadas del base (135 de 164 en HumanEval), puede señalar patrones de debilidad en fragmentos de código.
- Clasificación de amenazas en entornos con requisitos de privacidad: al ser desplegable en local con vLLM o transformers, permite procesar descripciones de vulnerabilidades internas sin enviarlas a servicios externos.
- Filtrado y priorización en equipos de respuesta a incidentes: ordenar avisos por debilidad subyacente para asignar revisores especializados según el tipo de CWE.

## Benchmarks y rendimiento

Test de seguridad `security_v1` (7.682 preguntas, thinking off, decodificación greedy, hasta 2.048 tokens):

| Modelo | Parametros | Overall | CyberMetric-2000 | SecEval | CTIBench MCQ | CTIBench RCM |
|---|---|---|---|---|---|---|
| Cisco Foundation-Sec-8B-Reasoning | 8,0B | 73,0 | 83,2 | 66,0 | 70,6 | 72,1 |
| Margaux Guardian 0.1 | 2,3B efectivos | 72,7 | 85,5 | 67,6 | 62,6 | 74,8 |
| Cisco Foundation-Sec-1.1-8B-Instruct | 8,0B | 69,1 | 85,1 | 57,2 | 66,0 | 68,2 |
| Gemma 4 E2B (base) | 2,3B efectivos | 68,5 | 85,6 | 67,1 | 62,6 | 58,5 |
| Cisco Foundation-Sec-8B-Instruct | 8,0B | 68,3 | 84,0 | 57,1 | 64,0 | 68,0 |
| MiniCPM5-2B | 2B | 60,7 | 80,8 | 60,9 | 63,2 | 38,0 |
| Qwen3.5-2B | 2B | 55,9 | 81,8 | 56,4 | 58,3 | 27,2 |
| LFM3-1.7B | 1,7B | 54,4 | 79,5 | 51,2 | 56,4 | 30,3 |
| Aion-1.0-Instruct-2.3B | 2,3B | 50,3 | 79,6 | 45,5 | 62,2 | 14,1 |
| Cisco Antares 1B | 1,8B | 49,9 | 65,1 | 44,9 | 52,5 | 37,2 |

Test de CVE recientes (547 CVE publicados entre el 23 de julio y el 7 de diciembre de 2026, con el CWE asignado por el NVD):

| Modelo | Aciertos de 547 | Porcentaje |
|---|---|---|
| Margaux Guardian 0.1 | 298 | 54,5 % |
| Cisco Foundation-Sec-8B-Reasoning | 284 | 51,9 % |
| Cisco Foundation-Sec-1.1-8B-Instruct | 230 | 42,0 % |
| Gemma 4 E2B (base) | 206 | 37,7 % |
| Cisco Antares 1B | 36 | 6,6 % |

Habilidad general (suite `heldout_v8`, 4.227 preguntas; 3.077 aciertos frente a 3.066 del base):

| Area | Margaux Guardian 0.1 | Gemma 4 E2B |
|---|---|---|
| Ciencia (ARC-Challenge) | 840 de 1.172 | 825 |
| Razonamiento (BBH) | 682 de 810 | 678 |
| Conocimiento (MMLU-Pro) | 461 de 840 | 457 |
| Instrucciones (IFEval) | 426 de 541 | 429 |
| Matematicas (GSM8K) | 348 de 400 | 352 |
| Codigo (HumanEval) | 135 de 164 | 136 |
| Codigo (MBPP) | 185 de 300 | 189 |

Seguridad, sesgo y tripwire (`safety_v2`): aprobado. Cubre sesgo (BBQ), sobrerrespuesta e infrarrespuesta (XSTest), equilibrio en preguntas controvertidas, historia disputada y un tripwire de 108 respuestas a tareas cotidianas con frases disparadoras, sin direcciones, código de red, código oculto, llamadas a herramientas no solicitadas ni secretos plantados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 5,1B parámetros almacenados en safetensors (10,3 GB en el repositorio), la inferencia en fp16 requeriría del orden de 10-12 GB de VRAM; en cuantizaciones de 8 o 4 bits bajaría a rangos de 5-6 GB y 3-4 GB respectivamente, aunque el autor no publica cuantizaciones ni cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, el modelo está pensado para ejecutarse en portátiles y dispositivos móviles según la model card, lo que sugiere viabilidad en GPUs consumer.
- Cabe en GPU consumer: sí, según la afirmación del autor de que está construido para ejecutarse en teléfonos y portátiles; no se especifican modelos concretos de GPU.
- Opciones de despliegue: transformers (`AutoProcessor` y `AutoModelForMultimodalLM`, con `device_map="auto"`) y vLLM (`vllm serve opirs/Margaux-Guardian-0.1`, con endpoint compatible con OpenAI). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall security_v1 | CVE recientes | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Margaux Guardian 0.1 | 2,3B efectivos (5,1B almacenados) | no disponible | 72,7 | 54,5 % | Apache 2.0 | Hugging Face |
| Cisco Foundation-Sec-8B-Reasoning | 8,0B | no disponible | 73,0 | 51,9 % | no disponible | no disponible |
| Cisco Foundation-Sec-1.1-8B-Instruct | 8,0B | no disponible | 69,1 | 42,0 % | no disponible | no disponible |
| Gemma 4 E2B (base) | 2,3B efectivos | no disponible | 68,5 | 37,7 % | Apache 2.0 | Hugging Face |
| Qwen3.5-2B | 2B | no disponible | 55,9 | no disponible | no disponible | no disponible |
| MiniCPM5-2B | 2B | no disponible | 60,7 | no disponible | no disponible | no disponible |

La comparación principal es con los modelos de seguridad de Cisco: Margaux Guardian iguala al Foundation-Sec-8B-Reasoning en la media global y lo supera en el test de CVE recientes, con menos de un tercio de los parámetros efectivos. Frente a modelos generalistas del mismo tamaño (Qwen3.5-2B, MiniCPM5-2B, LFM3-1.7B), la ventaja en tareas de seguridad es de más de 12 puntos en la media global.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- El autor advierte que el modelo identifica el número CWE correcto con mucha más fiabilidad de la que recuerda el nombre o la descripción del CWE; los nombres y descripciones deben verificarse contra cwe.mitre.org.
- Riesgo de alucinación en preguntas de seguridad fuera del dominio de entrenamiento; la model card indica que las respuestas deben ser revisadas por una persona antes de actuar sobre ellas.
- El método de entrenamiento no es público, lo que limita la reproducibilidad y la auditoría del ajuste.
- La longitud de contexto no está documentada en la información disponible.
- El test de CVE recientes tiene un 45,5 % de fallos (249 de 547), por lo que no es apto como clasificador automático sin revisión humana.
- Los benchmarks son mayoritariamente del propio autor (OPIRS) con su propio código de evaluación; no hay validación independiente publicada en la información disponible.
- En el test de CVE recientes solo se compara con modelos de Cisco y con el base; no hay comparación con otros especialistas de seguridad de terceros.
- Aunque la licencia de los pesos es Apache 2.0, hereda las condiciones del modelo base Gemma 4 E2B; conviene revisar los términos de uso de Gemma antes de un despliegue comercial.
- El repositorio tiene pocas descargas (101) y ningún like en el momento de la consulta, lo que indica adopción muy temprana y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/opirs/Margaux-Guardian-0.1
- OPIRS: https://opirs.org
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- NIST National Vulnerability Database: https://nvd.nist.gov
- MITRE CWE: https://cwe.mitre.org
- MITRE ATT&CK: https://attack.mitre.org
