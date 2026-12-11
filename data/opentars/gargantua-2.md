# OpenTARS/Gargantua-2

## Resumen

Gargantua 2 es un modelo de lenguaje de 2B parametros derivado de Qwen/Qwen3.5-2B mediante fine-tuning supervisado por MastLLM para el asistente de escritorio openTARS. Su proposito no es la generacion de texto generalista, sino actuar como nucleo de control de un agente local capaz de abrir programas, escribir, hacer clic, buscar en la web, ejecutar comandos y leer capturas de pantalla. Se distribuye exclusivamente en formato GGUF cuantizado (Q4_0 para el modelo principal, Q8_0 para el proyector de vision), lo que lo orienta a inferencia en hardware de consumo.

El modelo parte de una base densa de 1.881.825.088 parametros con licencia Apache-2.0 y anade un proyector multimodal para entrada de imagen. La model card declara soporte de tool calling, uso de acciones de texto y vision, con idiomas portugues e ingles. No se publican especificaciones de arquitectura interna, ventana de contexto nativa ni composicion del dataset de entrenamiento mas alla de la mencion generica a datos propios de tool-use, acciones de texto y pantalla.

Su relevancia actual radica en el nicho: modelos pequenos, cuantizados y ejecutables en GPU de gama baja (RTX 3050 de 6 GB) que sirven como capa de orquestacion de agentes de escritorio. La model card reporta resultados de pruebas internas, no benchmarks publicos, por lo que la evaluacion debe tomarse como indicativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-2B), con proyector multimodal para vision |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de despliegue de la model card) |
| Tipos de cuantizacion | Q4_0 (modelo principal), Q8_0 (proyector de vision mmproj) |
| Idiomas soportados | Portugues (pt), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien disponible en Ollama |

## Arquitectura y entrenamiento

La informacion disponible indica que Gargantua 2 es un fine-tuning de Qwen/Qwen3.5-2B, un transformer denso de aproximadamente 1.88 mil millones de parametros. Sobre esa base se anade un proyector multimodal (`mmproj-gargantua-qwen3.5-2b-Q8_0.gguf`, 0.36 GB) que habilita la entrada de imagenes, presumiblemente capturas de pantalla, en el pipeline de llama.cpp. No se detalla el tipo exacto de proyector, la resolucion de imagen soportada ni si la torre visual procede de Qwen3.5 o es propia.

El entrenamiento consistio en fine-tuning por parte de MastLLM sobre datos propios de tool-use, acciones de texto y pantalla, incluyendo ejemplos de codigo. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preferencias. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card indica que la aplicacion openTARS envia `think=false` para este modelo, lo que sugiere que la base Qwen3.5 incorpora etiquetas think y que en este fine-tuning se desactivan por defecto.

## Capacidades

- Generacion de texto y acciones de texto: reescritura, resumen, traduccion y respuesta a preguntas sobre un texto dado.
- Resistencia a inyeccion de instrucciones ocultas en el texto de entrada (segun pruebas internas del autor).
- Tool calling / function calling: seleccion de herramienta entre un conjunto definido de acciones (segun la prueba de 21 casos).
- Control de escritorio: apertura de programas, escritura, clics y ejecucion de comandos.
- Busqueda web integrada en el flujo del agente.
- Vision: lectura de capturas de pantalla para interpretar el estado de la interfaz.
- Generacion de codigo a partir de ejemplos incluidos en el entrenamiento.
- Reconocimiento de ignorancia: el autor reporta que responde "no lo se" ante personas y cosas inexistentes en el contexto de la app.
- Capacidades multilingues limitadas a portugues e ingles.

## Casos de uso

- Automatizacion de escritorio guiada por lenguaje natural: el modelo traduce una peticion del usuario en una secuencia de acciones (abrir aplicacion, escribir texto, hacer clic) y puede verificar el resultado leyendo una captura de pantalla, gracias a su proyector multimodal.
- Asistente local de productividad: reescritura, resumen y traduccion de textos seleccionados dentro de un editor, con la ventaja de que el modelo corre en local y no requiere enviar contenido a la nube.
- Agente de busqueda web con verificacion: el modelo decide cuando invocar la herramienta de busqueda y sintetiza resultados, adecuado para flujos donde el autor anade comprobaciones web para mitigar alucinaciones.
- Automatizacion de tareas repetitivas en terminal: ejecucion de comandos encadenados a partir de instrucciones en lenguaje natural, con el modelo eligiendo la herramienta correcta en cada paso.
- Prototipado de agentes en hardware de consumo: con 1.2 GB en Q4_0 y 0.36 GB de proyector, cabe en una RTX 3050 de 6 GB, lo que permite iterar en portatiles o equipos de gama baja sin infraestructura dedicada.
- Filtrado y saneado de instrucciones: su capacidad declarada de ignorar instrucciones ocultas en el texto lo hace util como capa de preprocesado en pipelines que ingieren contenido no confiable antes de pasarlo a un modelo mayor.
- Base para fine-tunes de dominio en portugues: al ser Apache-2.0 y derivar de Qwen3.5-2B, sirve como punto de partida para ajustes especificos en portugues con presupuesto de computo reducido.

## Benchmarks y rendimiento

La model card no presenta benchmarks publicos estandar (MMLU, HumanEval, GSM8K). Solo incluye pruebas internas del autor ejecutadas con la aplicacion openTARS en una RTX 3050 de 6 GB el 9 de noviembre de 2026:

| Prueba | Resultado |
|---|---|
| Acciones de texto (reescribir, resumir, traducir, preguntar sobre el texto, ignorar instrucciones ocultas) | 76/76 |
| Eleccion de tool-call (21 casos) | 21/21; 0,4 s por peticion en GPU |
| Preguntas sobre personas y cosas inexistentes (en la app) | 16/16 responden que no lo saben |
| Correccion de premisa falsa en la pregunta (modelo base, 6 casos) | 4/6 |

No se han publicado resultados de benchmarks estandar en la informacion disponible. Los datos anteriores son pruebas propietarias no reproducibles de forma independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB para el modelo Q4_0 y 0,36 GB para el proyector Q8_0, mas la memoria de contexto (8192 tokens) y el overhead de llama.cpp; en la practica, por debajo de 3 GB en total.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el autor valida explicitamente una RTX 3050 de 6 GB.
- Cabe en GPU de consumo: si, en RTX 3050, RTX 3060, RTX 4060 y equivalentes; tambien puede ejecutarse en CPU con llama.cpp, con latencia mayor.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`), Ollama (`ProjectOpenTARS/Gargantua-2:latest`). No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: 0,4 s por peticion de tool-call en RTX 3050 6 GB segun el autor; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|---|
| Gargantua 2 | 1,88 B | 8192 (uso documentado) | Si (proyector mmproj) | Si | Apache-2.0 | GGUF |
| Qwen3.5-2B (base) | ~2 B | no disponible | no disponible | no disponible | Apache-2.0 | safetensors, GGUF |
| Qwen2.5-VL-3B | ~3 B | no disponible | Si | Si | Apache-2.0 | safetensors, GGUF |
| Llama 3.2 3B Instruct | ~3 B | 128k | No | Si | Llama 3.2 Community | GGUF |

La comparacion con Qwen2.5-VL-3B y Llama 3.2 3B es orientativa por categoria (modelos pequenos con soporte de agentes); no se dispone de datos de rendimiento comparables publicados para Gargantua 2. El modelo base Qwen3.5-2B no esta documentado en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: el propio autor reconoce que el modelo puede equivocarse en hechos; la aplicacion anade avisos y comprobaciones web como mitigacion, lo que implica que el modelo por si solo no es fiable en factualidad.
- Vision debil en texto pequeno: la lectura de texto de tamano reducido en capturas de pantalla es un punto debil declarado.
- Contexto limitado: el ejemplo de despliegue usa 8192 tokens; no se documenta una ventana nativa mayor, lo que restringe conversaciones largas y documentos extensos.
- Idiomas: solo portugues e ingles declarados; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Evaluacion no independiente: los resultados reportados son pruebas internas del autor, no benchmarks publicos ni replicables, y no deben extrapolarse a produccion sin validacion propia.
- Formato unico: solo se distribuye GGUF cuantizado (Q4_0/Q8_0); no hay safetensors ni pesos sin cuantizar, lo que limita el reentrenamiento y la inspeccion de pesos.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la base Qwen3.5-2B y los posibles terminos del proyector visual deben verificarse por separado; la model card no detalla la procedencia del componente de vision.
- Discrepancia de autoría: el ID de Hugging Face es OpenTARS, mientras que la model card atribuye el fine-tuning a MastLLM; conviene confirmar la entidad responsable antes de integrarlo.
- Metadatos incompletos: la model card no documenta arquitectura interna, dataset, tokens de entrenamiento ni pipeline, lo que dificulta la auditoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenTARS/Gargantua-2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Organizacion MastLLM: https://huggingface.co/Mast-LLM
- Web de MastLLM: https://mastllm.com
- Documentacion de openTARS: https://mastllm.github.io/OpenTARS/
- Modelo en Ollama: `ProjectOpenTARS/Gargantua-2:latest` (no se proporciona URL directa)
