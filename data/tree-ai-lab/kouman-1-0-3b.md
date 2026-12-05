# Tree-AI-lab/kouman-1.0-3B

## Resumen

Kouman 1.0 3B es un modelo de generacion de texto desarrollado por Tree-AI-lab, un laboratorio orientado a lenguas africanas, que parte del modelo base google/gemma-2-2b mediante fine-tuning. Su proposito principal es cubrir el baoule (bci) y el dioula (dyu), dos lenguas habladas en Costa de Marfil, junto con frances e ingles como idiomas de soporte. Se distribuye bajo la licencia propia kouman-license-1.0 y con acceso restringido en Hugging Face, lo que obliga a aceptar condiciones antes de descargarlo.

El modelo se presenta como un sistema conversacional de generacion de texto con codigo personalizado (tag custom_code), lo que implica que su cargador requiere dependencias especificas del repositorio y no funciona con un AutoModel estandar sin pasos adicionales. Aunque la nomenclatura del repositorio indica "3B", el recuento real de parametros en safetensors es de 2.614.341.888, coherente con un ajuste sobre Gemma 2 2B. El repositorio ocupa 5,3 GB, lo que sugiere pesos en precision bf16/fp16 sin cuantizaciones publicadas.

Su relevancia actual radica en la escasez de modelos abiertos con cobertura funcional de lenguas minoritarias de Africa Occidental y en la existencia de un ecosistema practicamente inexistente de evaluaciones y herramientas para bci y dyu. Para desarrolladores e investigadores que trabajen en localizacion, preservacion linguistica o asistentes conversacionales en Costa de Marfil, este modelo representa una de las pocas opciones publicas, aunque con un historico de adopcion muy bajo (237 descargas y 1 like en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tuning de google/gemma-2-2b), con codigo personalizado de carga |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (no se publican versiones GGUF, AWQ ni GPTQ en la informacion disponible) |
| Idiomas soportados | baoule (bci), dioula (dyu), frances (fr), ingles (en) |
| Licencia | kouman-license-1.0 (licencia propia, acceso restringido) |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-2-2b |
| Tamano del repositorio | 5,3 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 2 2B, un transformer decoder-only con atencion por ventanas alternada y atencion global, normalizacion RMSNorm y activaciones GeGLU, sobre el que Tree-AI-lab aplica un fine-tuning supervisado orientado a conversacion y a los idiomas bci y dyu. El repositorio declara la etiqueta custom_code, lo que indica que el modelo incorpora logica de carga o de generacion propia que debe importarse con trust_remote_code activado; no se especifica en la informacion disponible que innovacion tecnica concreta introduce ese codigo.

No se han publicado en la informacion disponible datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF, DPO o preferencias, ni la mezcla exacta entre datos de bci, dyu, frances e ingles. Tampoco se detalla si se aplico tokenizer extension para las lenguas objetivo o si se reutilizo el vocabulario original de Gemma 2. La ausencia de estos datos impide evaluar la calidad y la representatividad del corpus de ajuste, que es precisamente el factor critico en modelos de lenguas de bajos recursos.

## Capacidades

- Generacion de texto conversacional multi-turno en baoule, dioula, frances e ingles.
- Respuesta a instrucciones y mantenimiento de contexto dialogico, segun la etiqueta conversational del repositorio.
- Traduccion y reformulacion entre las cuatro lenguas declaradas, aunque sin garantias de calidad publicadas.
- Generacion de texto general y tareas de redaccion basica heredadas del modelo base Gemma 2.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible; no se mencionan etiquetas think en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible; el pipeline declarado es exclusivamente text-generation.

## Casos de uso

- Asistente conversacional en baoule y dioula para servicios publicos digitales en Costa de Marfil: el modelo puede gestionar dialogos multi-turno en lenguas locales donde practicamente no existen alternativas abiertas, siempre que se valide la calidad con hablantes nativos antes de desplegarlo.
- Localizacion de contenidos institucionales: traduccion de comunicados, formularios y avisos sanitarios del frances al baoule y al dioula, con revision humana obligatoria dado el bajo volumen de datos de entrenamiento declarado.
- Preservacion y documentacion linguistica: generacion de ejemplos, variantes ortograficas y material didactico para corpus de bci y dyu, util como herramienta de apoyo para linguistas y no como fuente de verdad.
- Prototipado de interfaces de voz o texto para ONG y administraciones: integracion del modelo en un backend de text-generation para responder consultas frecuentes en lenguas locales, con un pipeline de moderacion y fallback al frances.
- Investigacion en fine-tuning de lenguas de bajos recursos: uso del modelo como punto de partida o como baseline para comparar estrategias de adaptacion sobre Gemma 2 2B en bci y dyu.
- Educacion y alfabetizacion: generacion de ejercicios, cuentos cortos y dialogos de practica en baoule y dioula para plataformas de aprendizaje, con curaduria previa por parte de docentes.
- Chatbot de atencion al ciudadano en frances con derivacion a lenguas locales: el modelo puede mantener la conversacion en frances y cambiar a bci o dyu cuando el usuario lo solicite, aprovechando su condicion multilingue declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan evaluaciones en MMLU, HumanEval, GSM8K ni metricas especificas para bci o dyu (por ejemplo, BLEU o chrF en traduccion), ni comparaciones con otros modelos ajustados sobre Gemma 2 2B.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 5,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,6-3 GB de pesos; en 4 bits, alrededor de 1,5-2 GB, aunque no se publican versiones cuantizadas oficiales y habria que generarlas a partir de los safetensors.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para bf16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100, H100 o L40S para despliegues con concurrencia y contextos largos.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 y superiores, siempre en bf16 o con cuantizacion.
- Opciones de despliegue: transformers con trust_remote_code activado es el camino obligado por la etiqueta custom_code; vLLM y TGI solo si el codigo personalizado es compatible, lo cual no se confirma en la informacion disponible; llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Kouman 1.0 3B (Tree-AI-lab) | 2,61 B | no disponible | bci, dyu, fr, en | kouman-license-1.0 | Restringido (gated) |
| google/gemma-2-2b | 2,61 B | 8.192 tokens (modelo base) | multilingue, sin bci/dyu declarados | Gemma Terms of Use | Abierto con aceptacion de terminos |
| Modelos ajustados genericos sobre Gemma 2 2B | ~2,6 B | 8.192 tokens | segun ajuste | variable | variable |

No se dispone de datos de rendimiento comparado entre Kouman 1.0 3B y alternativas, por lo que la comparativa se limita a parametros, contexto declarado, idiomas y licencia. La principal diferencia frente al modelo base es la cobertura declarada de bci y dyu, a costa de una licencia propia y de un acceso restringido que anade friccion frente a Gemma 2 2B.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar la kouman-license-1.0 antes de descargar pesos, lo que puede bloquear pipelines automatizados y despliegues en produccion.
- Licencia propia no estandar: kouman-license-1.0 no es OSI ni Creative Commons; es imprescindible revisar sus terminos para uso comercial, redistribucion y derivados antes de integrar el modelo.
- Codigo personalizado: la etiqueta custom_code implica ejecutar codigo del autor con trust_remote_code, lo que supone un riesgo de seguridad y una dependencia de mantenimiento que puede romper la carga en futuras versiones de transformers.
- Riesgo de alucinacion elevado en bci y dyu: al tratarse de un fine-tuning sobre un modelo base con escasa presencia de estas lenguas, es probable la generacion de formas gramaticales incorrectas, mezcla de idiomas y ortografia inconsistente; se requiere validacion por hablantes nativos.
- Datos de entrenamiento no publicados: sin informacion sobre volumen, composicion y procedencia del corpus, no es posible evaluar sesgos, cobertura dialectal ni riesgo de contaminacion.
- Contexto no documentado: se desconoce si el fine-tuning preserva los 8.192 tokens de Gemma 2 2B o si se reduce; conviene verificar empiricamente antes de disenar aplicaciones con contexto largo.
- Adopcion muy baja: 237 descargas y 1 like indican ausencia de validacion comunitaria y de reportes independientes de calidad.
- Sin cuantizaciones oficiales: no hay GGUF, AWQ ni GPTQ publicados, lo que complica el despliegue en entornos con llama.cpp u Ollama.
- Idiomas limitados: solo bci, dyu, fr y en; no cubre otras lenguas de la region como el bete, el senufo o el agni, frecuentes en Costa de Marfil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tree-AI-lab/kouman-1.0-3B
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Repositorio de Gemma en GitHub: https://github.com/google-deepmind/gemma
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni repositorios adicionales especificos de Kouman 1.0 3B.
