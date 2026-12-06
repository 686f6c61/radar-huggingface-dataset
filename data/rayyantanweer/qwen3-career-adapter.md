# rayyantanweer/qwen3-career-adapter

## Resumen

Qwen3-career-adapter es un adaptador LoRA (Low-Rank Adaptation) desarrollado por rayyantanweer sobre el modelo base Qwen/Qwen3-1.7B, un transformer denso de 1.700 millones de parametros. El adaptador especializa al modelo en tareas de empleabilidad: emparejamiento entre curriculum y oferta de trabajo, extraccion de competencias, generacion y mejora de curriculos, y respuestas a preguntas de orientacion profesional. Fue producido como parte de una tesis de master sobre emparejamiento laboral basado en aprendizaje automatico.

El adaptador no modifica la arquitectura del modelo base: se aplica mediante PEFT sobre las proyecciones de atencion y de la MLP, con rango 16 y alpha 32. El resultado es un artefacto de investigacion de apenas 0,1 GB que conserva las capacidades generales del Qwen3-1.7B mientras mejora de forma medible las tareas especificas de carrera profesional.

Su relevancia radica en que demuestra que un ajuste fino ligero sobre un modelo pequeno puede reducir drasticamente la invencion de datos en la generacion de curriculos (del 100 % de perfiles con hechos inventados en el modelo base al 3 % en el ajustado) y mejorar la exactitud en tareas de clasificacion de competencias, con un coste de entrenamiento y despliegue muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer denso (Qwen3-1.7B) |
| Parametros totales | 1.700 millones (modelo base) + adaptador LoRA de rango 16 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del Qwen3-1.7B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base admite cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA de rango 16, alpha 32 y dropout 0,05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del Qwen3-1.7B. El modelo base se mantiene en fp16 y los pesos del adaptador en fp32. Se usa un optimizador con tasa de aprendizaje 2e-4, schedule coseno y un 3 % de warmup, durante 597 pasos (una epoca) con batch efectivo de 32. La perdida se calcula unicamente sobre los tokens de respuesta y el marcador de fin.

El conjunto de entrenamiento consta de 19.101 ejemplos: 15.181 procedentes de datasets publicos (con un maximo de 3.000 por tarea) y 3.920 ejemplos sinteticos de curriculos generados por Qwen3-8B y verificados contra sus perfiles de origen. Las fuentes incluyen `datasetmaster/resumes` (MIT), `nonameee12233/job-resume-matching` (MIT), `lang-uk/recruitment-dataset-job-descriptions-english` (MIT), `lang-uk/recruitment-dataset-candidate-profiles-english` (MIT), `jjzha/skillspan` (CC BY 4.0), `Pradeep016/career-guidance-qa-dataset` (CC BY 4.0) y `VamshiSurya/Career-Guidance` (MIT). No se menciona RLHF ni DPO; el ajuste es supervisado sobre respuestas.

## Capacidades

- Emparejamiento entre curriculum y oferta de trabajo con tres etiquetas de ajuste y clasificacion binaria apto/no apto.
- Extraccion de competencias (skills) a partir de texto libre, medida con F1 de frase.
- Derivacion de competencias principales a partir de una descripcion de puesto.
- Clasificacion de un curriculum en un area de competencia principal.
- Generacion de un perfil estructurado a partir de un curriculum.
- Generacion de resumenes profesionales y mejora de curriculos con control de fidelidad a los datos de entrada.
- Respuestas a preguntas de orientacion profesional.
- Conserva capacidades generales del base: codigo, aritmetica, traduccion y explicacion (verificadas en 12 prompts generales).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en agente.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Triaje de candidatos: el adaptador clasifica un curriculum frente a una oferta en apto/no apto con una exactitud de 0,850, lo que permite filtrar grandes volumenes de candidaturas antes de la revision humana.
- Extraccion estructurada de competencias: a partir de descripciones de puesto o curriculos, el modelo identifica competencias con F1 de frase de 0,589, util para construir taxonomias y motores de busqueda de talento.
- Generacion de resumenes de perfil: con una exactitud de respuesta completa de 0,985 en la tarea de curriculum a perfil, sirve para crear fichas de candidato normalizadas a partir de curriculos en texto libre.
- Mejora de curriculos con control de fidelidad: al reducir la invencion de hechos del 100 % al 3 % en perfiles no vistos, es adecuado para reescribir y dar formato a curriculos sin introducir datos falsos, siempre con revision humana.
- Orientacion profesional automatizada: responde preguntas de carrera apoyandose en el dataset de orientacion, como asistente de primer nivel en portales de empleo.
- Clasificacion por area de competencia: asigna un curriculum a un area principal con exactitud de 0,805, util para enrutar candidaturas a equipos o bolsas de empleo especializadas.
- Prototipado de bajo coste: al ser un adaptador de 0,1 GB sobre un modelo de 1.700 millones de parametros, permite experimentar en una sola GPU de consumo sin infraestructura dedicada.

## Benchmarks y rendimiento

Evaluacion en un split de test reservado, 200 ejemplos por tarea, decodificacion greedy, comparado con el Qwen3-1.7B sin ajustar.

| Tarea | Metrica | Base | Ajustado |
|---|---|---|---|
| Emparejamiento curriculum-oferta | exactitud, 3 etiquetas | 0,495 | 0,630 |
| Emparejamiento curriculum-oferta | exactitud apto/no apto | 0,735 | 0,850 |
| Extraccion de competencias | F1 de frase | 0,318 | 0,589 |
| Puesto a competencias | competencia principal exacta | 0,000 | 0,754 |
| Curriculum a area de competencia | competencia principal exacta | 0,025 | 0,805 |
| Curriculum a perfil | respuesta completa exacta | 0,660 | 0,985 |

En 60 perfiles no vistos, el modelo base inventa hechos en todos los curriculos generados y el ajustado en el 3 %. Doce prompts generales (codigo, aritmetica, traduccion, explicacion) siguen respondiendose correctamente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en fp16 ocupa aproximadamente 3,4 GB de pesos; con overhead de activaciones y cache KV conviene reservar entre 4 y 6 GB. El adaptador anade un coste marginal minimo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. No requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion de 4 bits; en fp16 cabe en 6-8 GB.
- Opciones de despliegue: transformers con PEFT, vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama tras fusionar o convertir los pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-career-adapter | 1,7 B + LoRA | no disponible | Adaptador especializado en empleabilidad | apache-2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,7 B | no disponible | Modelo general | apache-2.0 | Hugging Face |
| Adaptadores LoRA especializados de la comunidad | variable | variable | Dominio especifico | variable | Hugging Face |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con alternativas especializadas en empleabilidad; la unica comparacion documentada es contra su propio modelo base.

## Limitaciones y advertencias

- Alrededor del 95 % de los perfiles del dataset de curriculos son plantillas, por lo que las tareas de curriculum describen esos datos y no curriculos reales no vistos.
- La mejora de curriculos cambia sobre todo el formato; el modelo base ya conserva los hechos en esa tarea.
- El emparejamiento con tres etiquetas tiene un margen de aproximadamente 0,06 sobre 200 ejemplos, por lo que las diferencias pequenas no son significativas.
- Las respuestas son mas cortas y planas que las del modelo base.
- Es un artefacto de investigacion: las salidas sobre personas y empleos requieren revision humana.
- Solo soporta ingles; no se documenta capacidad multilingue.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integracion en pipelines automatizados complejos.
- Licencia apache-2.0: permite uso comercial, pero debe respetarse la licencia del modelo base y de los datasets de origen.

## Enlaces

- Hugging Face: https://huggingface.co/rayyantanweer/qwen3-career-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset `datasetmaster/resumes`: https://huggingface.co/datasets/datasetmaster/resumes
- Dataset `nonameee12233/job-resume-matching`: https://huggingface.co/datasets/nonameee12233/job-resume-matching
- Dataset `lang-uk/recruitment-dataset-job-descriptions-english`: https://huggingface.co/datasets/lang-uk/recruitment-dataset-job-descriptions-english
- Dataset `lang-uk/recruitment-dataset-candidate-profiles-english`: https://huggingface.co/datasets/lang-uk/recruitment-dataset-candidate-profiles-english
- Dataset `jjzha/skillspan`: https://huggingface.co/datasets/jjzha/skillspan
- Dataset `Pradeep016/career-guidance-qa-dataset`: https://huggingface.co/datasets/Pradeep016/career-guidance-qa-dataset
- Dataset `VamshiSurya/Career-Guidance`: https://huggingface.co/datasets/VamshiSurya/Career-Guidance
