# veenemfaso/VeenemFaso-IA-v1

## Resumen

VeenemFaso-IA-v1 es un adaptador LoRA publicado por el usuario veenemfaso sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Segun la model card, el objetivo es ofrecer un modelo pluridisciplinar orientado al acompanamiento academico, la ensenanza superior, la investigacion cientifica y la productividad profesional en disciplinas como ciencias humanas y sociales, metodologia de la investigacion, ciencias exactas, economia, derecho, informatica e idiomas.

El modelo no es un entrenamiento desde cero, sino un ajuste fino mediante PEFT (LoRA) sobre un transformer decoder-only de 1.500 millones de parametros de la familia Qwen2.5. Esto implica que hereda la arquitectura, el tokenizador y las capacidades del modelo base, y que para utilizarlo es necesario cargar primero Qwen2.5-1.5B-Instruct y aplicar despues el adaptador.

La relevancia actual del modelo es limitada pero concreta: se trata de un adaptador ligero (el repositorio ocupa 0,0 GB segun Hugging Face) pensado para despliegues con pocos recursos, ya que el modelo base de 1,5B puede ejecutarse en GPUs de consumo. La informacion publicada es escasa: no hay detalle sobre el dataset de entrenamiento, hiperparametros, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct); adaptador LoRA/PEFT |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma que el adaptador lo preserve |
| Tipos de cuantizacion | no disponible; al ser un adaptador PEFT, la cuantizacion depende del modelo base (posibles GGUF/AWQ/GPTQ del base, no del adaptador) |
| Idiomas soportados | fr, en (segun los tags de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal, RoPE y normalizacion RMSNorm propio de la familia Qwen2.5. El adaptador modifica un subconjunto de matrices del modelo base mediante descomposiciones de bajo rango, lo que reduce drasticamente el numero de parametros entrenados y el tamano del artefacto publicado.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado adicional. La model card no documenta hiperparametros de LoRA (rango, alpha, capas objetivo), ni el procedimiento de evaluacion. Tampoco se indica si el adaptador fue entrenado con datos multilingues frances-ingles o solo en una de las dos lenguas.

## Capacidades

- Generacion de texto y respuesta conversacional, heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Orientacion declarada a contenido academico y pluridisciplinar: ciencias humanas, metodologia de investigacion, ciencias exactas, economia, derecho, informatica e idiomas.
- Soporte de conversaciones multi-turno mediante la plantilla de chat del modelo base (Qwen2.5).
- Capacidades multilingues limitadas a frances e ingles segun los tags; el modelo base soporta mas idiomas, pero el adaptador no documenta su comportamiento en otros.
- Soporte de tool calling y function calling: no documentado en la model card, aunque el modelo base Qwen2.5-1.5B-Instruct lo soporta de forma nativa; no se confirma que el adaptador lo preserve.
- Razonamiento multi-paso y modo thinking: no documentado; el modelo base no dispone de modo thinking explicito.
- Vision y audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Asistencia a estudiantes universitarios: el modelo puede redactar explicaciones, resumenes y esquemas sobre temas de grado en frances o ingles, aprovechando el ajuste declarado hacia contenido academico. Adecuado por su bajo coste de inferencia y su enfoque disciplinar.
- Apoyo a la redaccion de trabajos de investigacion: generacion de borradores de introducciones, estados del arte o discusiones metodologicas, con la advertencia de que el contenido debe verificarse por el riesgo de alucinacion en un modelo de 1,5B.
- Tutorizacion de metodologia de la investigacion: respuesta a preguntas sobre diseno de estudios, tecnicas de muestreo o analisis cualitativo, ambito explicitamente cubierto por la model card.
- Generacion de material docente: creacion de preguntas de examen, guiones de clase o resumenes de temario para asignaturas de ciencias sociales, derecho o economia.
- Prototipado rapido de asistentes conversacionales en frances: al ser un adaptador ligero sobre un modelo de 1,5B, permite desplegar un chatbot especializado en una GPU de consumo o incluso en CPU con cuantizacion del base.
- Investigacion sobre fine-tuning eficiente: el adaptador sirve como ejemplo reproducible de aplicacion de LoRA sobre Qwen2.5 para experimentos academicos de ajuste con pocos recursos.
- Traduccion y asistencia bilingue frances-ingles: el modelo declara ambos idiomas y puede emplearse en tareas de reformulacion o traduccion sencilla, aunque sin garantias de calidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en FP16 requiere aproximadamente 3 GB de VRAM; en cuantizacion de 8 bits, unos 1,5-2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (GTX 1650, RTX 3050, RTX 4060); para mayor throughput, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo con 4 GB o mas; tambien puede ejecutarse en CPU con llama.cpp u Ollama si se convierte el modelo fusionado a GGUF.
- Opciones de despliegue: transformers + peft (ruta oficial documentada), vLLM y TGI tras fusionar el adaptador con el modelo base, llama.cpp/Ollama tras conversion a GGUF del modelo fusionado. El adaptador por si solo no es compatible con motores que no soporten PEFT.
- Latencia y throughput estimados: no disponibles. Para un modelo de 1,5B en una RTX 4090 se puede esperar un throughput del orden de cientos a miles de tokens por segundo en FP16, pero no hay mediciones publicadas para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VeenemFaso-IA-v1 | 1,5B (base) + LoRA | no disponible (base: 32.768) | no disponible | Hugging Face (57 descargas) | Adaptador academico fr/en |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 (modelo base) | Hugging Face, muy extendido | Modelo base sin ajuste; capacidades generales |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente adoptado | Alternativa generalista de tamano similar |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face, Google | Alternativa de Google con contexto menor |

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, los hiperparametros de LoRA ni el proceso de evaluacion, lo que impide reproducir el ajuste o verificar su calidad.
- Riesgo de alucinacion elevado: al tratarse de un modelo de 1,5B, la generacion de referencias bibliograficas, datos juridicos o cifras economicas puede ser incorrecta con frecuencia; es imprescindible la verificacion humana en contextos academicos y profesionales.
- Idiomas limitados a frances e ingles segun los tags; no hay evidencia de buen rendimiento en castellano ni en otras lenguas.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido. El modelo base Qwen2.5-1.5B-Instruct es Apache 2.0, pero el adaptador no declara licencia propia, lo que genera incertidumbre legal.
- Contexto no confirmado: aunque el modelo base soporta 32.768 tokens, no se garantiza que el adaptador mantenga ese rendimiento en contextos largos.
- El repositorio ocupa 0,0 GB, lo que sugiere que el adaptador es muy pequeno; conviene verificar que los pesos se han subido correctamente antes de usarlo en produccion.
- Sin soporte documentado de tool calling, agentes o modos de razonamiento extendido; no debe asumirse que estas capacidades del base se conservan tras el ajuste.
- El modelo se presenta como pluridisciplinar, pero no hay evaluacion que respalde esa cobertura; el rendimiento real en derecho, economia o ciencias exactas es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/veenemfaso/VeenemFaso-IA-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Aplicacion web declarada por el autor: https://veenemfaso-ia.vercel.app
- Libreria PEFT: https://github.com/huggingface/peft
