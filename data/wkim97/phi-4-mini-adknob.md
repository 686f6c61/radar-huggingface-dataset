# wkim97/Phi-4-mini-AdKnob

## Resumen

Phi-4-mini-AdKnob es un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base microsoft/Phi-4-mini-instruct. Lo desarrolla un equipo academico (Woo Jae Kim, Seongho Keum, Joonsung Jeon, Suhyeon Ha, Sooel Son y Sung-eui Yoon) en el contexto del trabajo AdKnob, presentado en NeurIPS 2026. Su proposito es controlar la intensidad publicitaria en respuestas generadas por un LLM y etiquetar que fragmentos de la respuesta constituyen contenido promocional, un problema propio de los sistemas de publicidad nativa integrada en asistentes conversacionales.

El modelo resuelve dos tareas complementarias: por un lado, condiciona la generacion para que el LLM introduzca mencion de marca y copy publicitario con un nivel de intensidad configurable (de 0 a 3 en el ejemplo de la model card); por otro, proporciona una funcion de etiquetado (`label_response`) que devuelve spans de texto y puntuaciones para identificar oraciones con carga publicitaria por encima de un umbral TAU. Esto permite auditar y medir la presencia de publicidad en la salida del modelo.

La relevancia actual radica en que aborda de forma explicita el control y la transparencia de la publicidad generada por LLM, un area con escasa cobertura tecnica. El adaptador es ligero (repo de 0,1 GB) y se distribuye bajo licencia MIT, lo que facilita su integracion sobre el modelo base Phi-4-mini-instruct. No se dispone de informacion sobre arquitectura interna del adaptador mas alla de que es LoRA, ni sobre el tamano exacto de parametros entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre microsoft/Phi-4-mini-instruct; entrenamiento con DPO |
| Parametros totales | no disponible (repo de 0,1 GB; el adaptador no declara numero de parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Phi-4-mini-instruct; no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | microsoft/Phi-4-mini-instruct |
| Dataset de entrenamiento | wkim97/MI-KnobSet |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se construye sobre microsoft/Phi-4-mini-instruct mediante Low-Rank Adaptation (LoRA), gestionado con la libreria PEFT. El entrenamiento utiliza DPO, una tecnica de optimizacion de preferencias que ajusta el modelo para favorecer respuestas con el nivel de intensidad publicitaria deseado frente a alternativas menos alineadas con el objetivo. El dataset empleado es wkim97/MI-KnobSet, aunque la model card no detalla su composicion, numero de ejemplos ni proceso de anotacion.

La innovacion principal del trabajo AdKnob no reside en la arquitectura del adaptador, sino en el diseno del mecanismo de control de intensidad y en el procedimiento de etiquetado de spans publicitarios. La funcion `label_response` devuelve pares (span, score) que permiten identificar oraciones con contenido promocional superando un umbral TAU, lo que habilita tanto la evaluacion como el filtrado posterior. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas adicionales de RLHF mas alla del DPO.

## Capacidades

- Generacion de texto condicionada por marca y copy publicitario, con un parametro de nivel de intensidad (por ejemplo, `level=3` en el ejemplo de uso).
- Insercion controlada de menciones de marca en respuestas a preguntas del usuario.
- Etiquetado de respuestas: identificacion de spans publicitarios y asignacion de puntuaciones por oracion.
- Clasificacion de oraciones como publicitarias o no publicitarias mediante umbral TAU.
- Control granular de intensidad publicitaria (distintos niveles configurables).
- Integracion con el ecosistema PEFT y con el modelo base Phi-4-mini-instruct.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Auditoria de publicidad nativa en asistentes conversacionales: la funcion `label_response` permite detectar y cuantificar que oraciones de una respuesta contienen carga promocional, util para equipos de compliance y transparencia que necesiten verificar que un LLM no introduce publicidad no declarada.
- Generacion controlada de respuestas patrocinadas: con el parametro de nivel de intensidad, un sistema de atencion al cliente puede insertar mencion de marca y copy promocional con una intensidad calibrada (por ejemplo, baja para consultas informativas, alta para campanas activas).
- Investigacion academica sobre publicidad en LLM: el adaptador y el dataset MI-KnobSet sirven como base reproducible para estudiar como los modelos integran contenido promocional y como medirlo con metricas objetivas.
- Construccion de filtros de contenido: el etiquetado por spans permite entrenar o validar clasificadores que eliminen respuestas excesivamente promocionales antes de mostrarlas al usuario final.
- Evaluacion de sesgo comercial en asistentes: comparar la intensidad publicitaria generada por distintos modelos o configuraciones sobre las mismas preguntas para detectar desequilibrios hacia determinadas marcas.
- Prototipado de sistemas de publicidad conversacional: el ejemplo de la model card (marca Wells Fargo, copy sobre banca digital, pregunta sobre servicios online) ilustra como integrar el adaptador en un pipeline de generacion y etiquetado con pocas lineas de codigo.
- Docencia y demostraciones: al ser un adaptador ligero (0,1 GB) sobre un modelo mini, es adecuado para talleres y entornos con recursos limitados donde se quiera ilustrar el control de contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de calidad publicitaria o de etiquetado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Phi-4-mini-instruct. El adaptador en si ocupa aproximadamente 0,1 GB.
- GPU recomendadas: no especificadas en la informacion disponible. Al tratarse de un modelo mini, es plausible su ejecucion en GPU consumer, pero no se confirma.
- Cabe en GPU consumer: no confirmado en la documentacion proporcionada.
- Opciones de despliegue: la model card usa PyTorch con las utilidades propias del paquete `adknob` (`load_model`, `encode_prompt`, `label_response`, `TAU`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-AdKnob | Adaptador LoRA sobre Phi-4-mini-instruct (tamano no disponible) | no disponible | Control de intensidad publicitaria y etiquetado | MIT | Hugging Face (23 descargas) |
| microsoft/Phi-4-mini-instruct | no disponible en la informacion | no disponible | LLM generalista mini | MIT | Hugging Face (modelo base) |
| Alternativas de control publicitario en LLM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables en la misma tarea (control y etiquetado de publicidad en LLM). La comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card, pero al entrenarse para insertar marcas y copy publicitario, puede favorecer determinadas marcas o categorias presentes en MI-KnobSet.
- Riesgo de alucinacion: el modelo puede generar afirmaciones sobre productos o servicios de la marca que no sean veraces, especialmente al aumentar el nivel de intensidad publicitaria.
- Limitaciones de contexto e idioma: no se especifican; dependen del modelo base Phi-4-mini-instruct y no se declaran idiomas soportados.
- Restricciones de licencia: licencia MIT, lo que permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset MI-KnobSet por si imponen restricciones adicionales.
- Caveat para produccion: el adaptador requiere el paquete `adknob` y funciones especificas (`encode_prompt`, `label_response`) que no forman parte del ecosistema estandar de PEFT; la integracion depende de ese codigo.
- El umbral TAU es un parametro critico que afecta directamente a la tasa de falsos positivos y negativos en el etiquetado; la model card no documenta como calibrarlo.
- El modelo esta disenado para un proposito muy especifico (publicidad nativa); su uso como LLM generalista puede degradar el rendimiento respecto al modelo base.
- Numero de descargas muy bajo (23) y ausencia de likes, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wkim97/Phi-4-mini-AdKnob
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Paper (arXiv): https://arxiv.org/abs/2611.00822
- Codigo: https://github.com/wkim97/AdKnob
- Dataset: https://huggingface.co/datasets/wkim97/MI-KnobSet
