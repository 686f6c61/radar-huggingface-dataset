# stealth-model/crouton-alpha

## Resumen

Crouton Alpha es el nombre en clave de un modelo de lenguaje multimodal y de razonamiento desarrollado por Meta, que la compania identifico publicamente el 10 de noviembre de 2026 como una version temprana de Muse Ember, su modelo mas pequeno de la familia Muse. El modelo se detecto por primera vez el 3 de noviembre de 2026 como un endpoint anonimo y gratuito en OpenRouter y OpenCode, sin desarrollador declarado y bloqueado para peticiones procedentes de Europa, lo que motivo la investigacion de Stealth Models que dio lugar a esta ficha.

Tecnicamente, Crouton Alpha destaca por una ventana de contexto de 1.048.576 tokens, entrada multimodal (texto, imagenes, audio, video y ficheros), soporte de tool calling y seis niveles de razonamiento configurables, segun el analisis de Stealth Models. La velocidad medida en sus pruebas ronda los 175 tokens por segundo. Se trata de un modelo cerrado: Meta no publica los pesos y comercializa el acceso unicamente a traves de su propia API de pago.

Su relevancia radica en dos factores. Por un lado, documenta el patron de despliegue sigiloso de modelos en endpoints anonimos de agregadores antes de su anuncio oficial, una practica cada vez mas habitual en la industria. Por otro lado, las caracteristicas atribuidas a esta version temprana (contexto de un millon de tokens, entrada de audio y video, niveles de razonamiento) sirven como referencia para evaluar la familia Muse de Meta, aunque no deben confundirse con las del Muse Ember finalmente distribuido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (modelo cerrado, sin pesos publicados) |
| Idiomas soportados | no disponible (la tarjeta no detalla idiomas; la interfaz del endpoint detectado estaba bloqueada en Europa) |
| Licencia | cc-by-4.0 (segun la model card de la reproduccion, aplicable al contenido y las imagenes de la ficha; los pesos del original no se distribuyen) |
| Formato de pesos | no disponible (los pesos no estan publicados; el acceso es via API) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura del modelo: la model card recogida no especifica si se trata de un transformer denso, un MoE, una arquitectura hibrida o un modelo multimodal con encoder independiente. Tampoco hay datos sobre numero de parametros, composicion del dataset, volumen de tokens de entrenamiento ni sobre el uso de tecnicas de alineacion como RLHF o DPO.

La unica pista tecnica relevante es la estructura de seis niveles de razonamiento observada por Stealth Models, que, segun su analisis, solo compartia con los modelos Muse de Meta. Esta estructura de niveles de esfuerzo de razonamiento es un indicador de que el modelo incorpora un modo de razonamiento ajustable (equivalente a etiquetas think internas), aunque ni el mecanismo ni su implementacion estan documentados publicamente. Tampoco se conoce el proceso de entrenamiento de la modalidad de audio, video e imagenes, mas alla de que el modelo acepta esos formatos como entrada.

## Capacidades

- Generacion de texto y razonamiento con seis niveles de esfuerzo configurables, segun el analisis de Stealth Models.
- Entrada multimodal: texto, imagenes, audio, video y ficheros.
- Tool calling y uso de funciones, confirmado en la ficha de hallazgos del modelo.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos extensos y flujos multi-turno largos.
- Capacidades de agentes y razonamiento multi-paso, deduce de la combinacion de tool calling y niveles de razonamiento (no confirmado explicitamente por Meta).
- Capacidades multilingues: no disponibles; no hay datos sobre idiomas soportados.
- Rendimiento destacado en tareas de composicion de escenas visuales segun StealthMark (ver seccion de benchmarks).

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros tecnicos completos, expedientes legales o bases de codigo enteras y responder preguntas cruzadas sin fragmentar el material.
- Revision de codigo y asistencia en desarrollo: el soporte de tool calling permite integrarlo en asistentes de IDE o pipelines de CI/CD que invocan linters, compiladores o ejecutores de tests como herramientas externas.
- Atencion al cliente automatizada: la combinacion de contexto de un millon de tokens y tool calling facilita conversaciones multi-turno con historial largo, consultas a sistemas internos y escalado a agentes humanos.
- Analisis de reuniones y contenido audiovisual: la entrada de audio y video permite transcribir, resumir y responder preguntas sobre grabaciones sin preprocesar el material en una cadena externa.
- Agentes autonomos multi-paso: los niveles de razonamiento ajustables permiten moderar el coste computacional segun la dificultad de la tarea, desde consultas simples hasta planificacion en varios pasos.
- Procesamiento de formularios y ficheros mixtos: la entrada de ficheros junto con imagenes y texto sirve para extraer y validar informacion de documentos escaneados y tablas en flujos de back-office.
- Evaluacion de escenas visuales y tareas de percepcion compleja: los resultados de StealthMark muestran un rendimiento relativamente alto en tareas de composicion de escenas (60,7 en Beach), lo que lo hace adecuado para prototipos de analisis de imagen.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de StealthMark 1.10.3, la evaluacion de Stealth Models, aplicada a la version temprana detectada como Crouton Alpha (no al Muse Ember finalmente distribuido). No hay resultados publicados de MMLU, HumanEval, GSM8K ni de benchmarks academicos estandar.

| Prueba StealthMark | Puntuacion |
|---|---|
| Beach | 60,7 |
| Selfie | 60,0 |
| Latch | 59,5 |
| Raccoon | 57,9 |
| Ground Truth | 50,5 |
| Mona Lisa | 44,9 |
| Newton's Mirror | 35,2 |
| Last Hour | 34,0 |
| Foresight | 32,3 |
| Stitchlight | no probado |

| Metrica agregada | Puntuacion |
|---|---|
| StealthMark total | 45,5 |
| General Intelligence | 41,5 |
| Visual Intelligence | 53,5 |

Adicionalmente, el modelo supero 4 de los 5 niveles de Latch, el puzle de dos robots de StealthMark. La velocidad medida por Stealth Models fue de aproximadamente 175 tokens por segundo. No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo es cerrado y no se distribuyen pesos, por lo que no hay requisitos de hardware publicos.
- GPU recomendadas: no disponible. El acceso es unicamente a traves de la API de pago de Meta (Muse Ember).
- Ejecucion en GPU consumer: no es posible, ya que no existen pesos descargables ni ficheros GGUF.
- Opciones de despliegue: exclusivamente API gestionada de Meta. No hay soporte conocido para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 175 tokens por segundo medidos por Stealth Models en sus pruebas, frente a un endpoint anonimo en OpenRouter/OpenCode.
- Coste de referencia (Muse Ember, sucesor comercial): 0,10 USD por millon de tokens de entrada y 0,50 USD por millon de tokens de salida.

## Comparativa con modelos similares

| Modelo | Desarrollador | Contexto | Entrada | Acceso | Notas |
|---|---|---|---|---|---|
| Crouton Alpha | Meta | 1.048.576 tokens | Texto, imagenes, audio, video, ficheros | Detectado en OpenRouter/OpenCode (retirado el 9 de noviembre de 2026) | Version temprana de Muse Ember; StealthMark total 45,5 |
| Muse Ember | Meta | no disponible en la informacion | no disponible | API de pago de Meta | Sucesor comercial del modelo; responde desde Europa |
| Muse Ember 1.1 (Tinsel Alpha) | Meta | no disponible en la informacion | no disponible | API de Meta (no detallado) | Version posterior; enlace de comparativa disponible |
| Muse Wonder | Meta | no disponible en la informacion | no disponible | no disponible | Modelo Muse de mayor tamano; enlace de comparativa disponible |

No se dispone de datos comparativos detallados (parametros, benchmarks academicos, licencia de uso de los modelos Muse) en la informacion proporcionada. Las comparativas enlazadas por Stealth Models (crouton-alpha-vs-muse-wonder y crouton-alpha-vs-tinsel-alpha) son la unica fuente disponible para contraste.

## Limitaciones y advertencias

- El modelo original no es distribuible: Meta mantiene los pesos en secreto y solo vende acceso mediante API. Cualquier uso debe asumir dependencia de un proveedor cerrado.
- La caracterizacion como version temprana de Muse Ember corresponde a la identificacion de Meta del 10 de noviembre de 2026; los datos de esta ficha son de la version temprana y no reflejan necesariamente el comportamiento del Muse Ember distribuido.
- El endpoint detectado rechazaba peticiones desde Europa, lo que sugiere restricciones geograficas o de disponibilidad desconocidas; no hay confirmacion de cobertura regional para el modelo definitivo.
- Riesgo de alucinacion: no evaluado; no hay resultados de benchmarks de verificacion factual ni de tasas de error.
- Sesgos conocidos: no disponibles; no hay estudios publicados ni documentacion de Meta al respecto.
- Idiomas soportados: no disponibles. La ausencia de datos impide asumir cobertura multilingue mas alla de lo observado.
- Resultados de benchmarks limitados: solo existen datos de StealthMark, un conjunto propio de Stealth Models sin validacion externa; no hay resultados en MMLU, HumanEval, GSM8K ni otros estandares.
- El resultado de Stitchlight no se ha publicado, por lo que la evaluacion de StealthMark esta incompleta.
- La licencia cc-by-4.0 de la model card de la reproduccion aplica al contenido de la ficha (texto e imagenes de stealthmodels.com), no a los pesos ni a la API del modelo original.
- El precio de referencia corresponde a Muse Ember y puede cambiar; los costes operativos a escala no estan documentados.

## Enlaces

- Repositorio de la ficha en Hugging Face: https://huggingface.co/stealth-model/crouton-alpha
- Guia de Crouton Alpha (Stealth Models): https://stealthmodels.com/crouton-alpha
- Resultados de benchmarks: https://stealthmodels.com/benchmarks/models/crouton-alpha
- Caso de investigacion e identidad: https://stealthmodels.com/crouton-alpha?hf_crouton#identity
- Acceso y costes: https://stealthmodels.com/crouton-alpha?hf_crouton#access
- Comparativa con Muse Wonder: https://stealthmodels.com/compare/crouton-alpha-vs-muse-wonder
- Comparativa con Tinsel Alpha (Muse Ember 1.1): https://stealthmodels.com/compare/crouton-alpha-vs-tinsel-alpha
- StealthMark (web): https://stealthmark.ai/
- StealthMark, jugar contra Crouton Alpha: https://stealthmark.ai/models/crouton-alpha
- Leaderboard de StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Sitio de Stealth Models: https://stealthmodels.com/
