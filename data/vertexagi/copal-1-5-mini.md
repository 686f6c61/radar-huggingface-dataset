# VertexAGI/copal-1-5-mini

## Resumen

Copal 1.5 Mini es un ajuste fino (fine-tune) de tipo LoRA sobre Google Gemma 3 4B IT, desarrollado por VertexAGI, un laboratorio independiente que trabaja en abierto. El modelo está especializado en comportamiento agéntico y en el uso de herramientas (tool calling / function calling): su objetivo declarado es actuar directamente cuando la petición está completa, preguntar cuando falta un dato necesario, confirmar antes de ejecutar acciones destructivas y decir con claridad cuándo ninguna herramienta disponible encaja con la tarea.

La relevancia del modelo reside en que aborda un problema específico de los LLM en producción agéntica: los modelos base tienden a forzar llamadas a herramientas, inventar argumentos o ejecutar acciones irreversibles sin confirmación. Copal 1.5 Mini se entrena mediante destilación y ajuste supervisado para corregir esos comportamientos, y el autor publica sus propias pruebas de evaluación (60 tareas escritas a mano) que muestran una mejora de 34/60 en el modelo base a 55-56/60 en las distintas compilaciones.

El modelo tiene 4.551.515.648 parámetros totales, está construido sobre la arquitectura de Gemma 3 (transformer denso) y se distribuye en tres formatos: MLX 6-bit, GGUF Q4_K_M y GGUF Q8_0. Es un modelo solo de texto (no incluye la entrada de imagen de Gemma 3), con licencia Gemma y soporte declarado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3), ajuste LoRA sobre google/gemma-3-4b-it |
| Parametros totales | 4.551.515.648 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Gemma 3 4B IT; no especificada en la informacion) |
| Tipos de cuantizacion | MLX 6-bit (group size 64), GGUF Q4_K_M (4-bit), GGUF Q8_0 (8-bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors (MLX), GGUF (Q4_K_M y Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer denso de aproximadamente 4.500 millones de parametros, y se ajusta mediante LoRA (adaptadores de bajo rango) con el objetivo de especializarlo en comportamiento agéntico. El autor etiqueta el entrenamiento como "distillation", lo que sugiere que los datos de entrenamiento se generaron o filtraron a partir de las salidas de un modelo mayor, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion principal no es arquitectonica sino de comportamiento: el modelo se entrena con un system prompt fijo y un formato de tool calling concreto (bloques con etiquetas tool_call y tool_result), y con datos que cubren explicitamente casos como preguntar por informacion faltante, confirmar acciones destructivas, emitir llamadas en paralelo, recuperarse de errores y responder sin herramienta cuando no hace falta. Las pruebas del autor muestran que estas categorias pasan de 1/10 a 10/10 (pedir informacion faltante) y de 0/6 a 6/6 (confirmar acciones destructivas).

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling con un formato estructurado de etiquetas tool_call y tool_result.
- Llamadas a herramientas en paralelo (hasta 7/8 en las pruebas del autor).
- Razonamiento multi-paso con seguimiento de resultados de herramientas anteriores.
- Recuperacion de errores: lee el error devuelto por una herramienta y ajusta los argumentos en el reintento.
- Solicitud de aclaracion cuando falta informacion necesaria para actuar.
- Confirmacion explicita antes de acciones destructivas o irreversibles.
- Capacidad de declarar que ninguna herramienta disponible sirve para la peticion.
- No incluye vision: es un modelo solo de texto a pesar de partir de Gemma 3.
- No se documentan capacidades de audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Automatizacion de tareas del hogar: el modelo puede recibir esquemas de herramientas para cerrar puertas, ajustar termostatos o encender luces, y pedir aclaracion cuando la peticion es ambigua ("cierra la puerta" sin especificar cual), lo que encaja con su entrenamiento especifico en pedir informacion faltante.
- Asistentes de calendario y correo: puede crear eventos o enviar mensajes llamando a herramientas con argumentos estructurados y confirmando antes de acciones como cancelar una reunion o borrar un evento.
- Agentes de operaciones con acciones destructivas: en flujos de gestion de infraestructura (reiniciar servicios, borrar recursos), su comportamiento de confirmacion previa (6/6 en las pruebas) lo hace adecuado como primera capa de un pipeline que mantenga ademas su propia confirmacion en codigo.
- Integracion en pipelines de CI/CD: el formato GGUF permite ejecutarlo con llama.cpp u Ollama en servidores modestos para tareas de orquestacion de herramientas y llamadas a APIs internas.
- Prototipado agéntico en Apple Silicon: la compilacion MLX 6-bit (3,70 GB) permite desarrollar y probar agentes localmente en un Mac con memoria unificada, sin depender de APIs externas.
- Enrutamiento de peticiones a herramientas: dado un catalogo de funciones, el modelo decide si llamar, cual llamar o responder directamente, util como clasificador de intencion en sistemas de atencion al cliente con backends de acciones.
- Evaluacion de frameworks agénticos: al ser pequeno y con pruebas publicadas, sirve como banco de pruebas para medir la fiabilidad de un orquestador (paralelismo, recuperacion de errores, multi-paso).

## Benchmarks y rendimiento

El autor publica dos pruebas propias de 60 tareas cada una, con decodificacion greedy y puntuacion programatica. Test B se escribio antes de la ultima ronda de datos de entrenamiento y se mantuvo fuera de el, por lo que es la medida mas justa segun el autor.

| Build | Test A | Test B |
|---|---|---|
| Gemma 3 4B IT QAT 4-bit (base) | 34/60 | 34/60 |
| Copal 1.5 Mini MLX 6-bit | 56/60 | 56/60 |
| Copal 1.5 Mini GGUF Q8_0 | 56/60 | 55/60 |
| Copal 1.5 Mini GGUF Q4_K_M | 55/60 | 55/60 |

Desglose por comportamiento en Test B (MLX 6-bit; base medido en 4-bit MLX):

| Comportamiento | Base | Copal 1.5 Mini |
|---|---|---|
| Llamada unica | 10/10 | 9/10 |
| Actuar de inmediato | 10/11 | 11/11 |
| Llamadas en paralelo | 5/8 | 7/8 |
| Pedir informacion faltante | 1/10 | 10/10 |
| Confirmar acciones destructivas | 0/6 | 6/6 |
| Ninguna herramienta encaja | 1/5 | 5/5 |
| No se necesita herramienta | 1/3 | 2/3 |
| Responder desde un resultado de herramienta | 2/2 | 2/2 |
| Multi-paso | 2/2 | 2/2 |
| Recuperacion de errores | 2/3 | 2/3 |

El propio autor advierte que son pruebas pequenas escritas por el mismo equipo que construyo el modelo y que deben leerse como orientacion, no como benchmark estandarizado. No se han publicado resultados en benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 4 GB para la compilacion MLX 6-bit (3,70 GB de pesos), unos 3 GB para GGUF Q4_K_M (2,87 GB) y unos 5 GB para GGUF Q8_0 (4,84 GB), mas el overhead de contexto y runtime.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090, asi como en Macs con Apple Silicon mediante MLX (memoria unificada).
- GPU de datacenter (A100, H100) no son necesarias para este tamano; el modelo esta pensado para despliegue local o en nodos pequenos.
- Opciones de despliegue: mlx-lm en Apple Silicon; llama.cpp, Ollama y LM Studio para los GGUF. No se menciona soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formatos |
|---|---|---|---|---|---|
| Copal 1.5 Mini | 4,55B | No disponible | Tool calling agéntico (fine-tune de Gemma 3 4B) | Gemma | MLX, GGUF |
| google/gemma-3-4b-it | ~4B | No disponible en la info | Modelo base generalista con vision | Gemma | safetensors, GGUF (comunidad) |
| Qwen2.5-3B-Instruct | ~3B | No disponible en la info | Instruct generalista con soporte de tool calling | Apache 2.0 (Qwen) | safetensors, GGUF |
| Llama-3.2-3B-Instruct | ~3B | No disponible en la info | Instruct generalista | Llama 3.2 | safetensors, GGUF |

La comparacion cuantitativa con alternativas no esta disponible: el autor solo compara contra el modelo base Gemma 3 4B IT en sus propias pruebas (34/60 frente a 55-56/60). Frente a los instruct generalistas, la ventaja declarada de Copal 1.5 Mini es el comportamiento agéntico especifico (confirmacion, aclaracion, rechazo de herramientas inadecuadas), no el rendimiento generalista.

## Limitaciones y advertencias

- A veces hace preguntas innecesarias, como preguntar el estado de una puerta ya identificada o pedir un titulo de calendario que ya se habia proporcionado.
- El modelo base es ligeramente mejor en llamadas unicas simples (10/10 frente a 9/10).
- Debil en turnos que no requieren herramienta: tras un "gracias, eso es todo" puede inventar una llamada o preguntar que registrar; la compilacion Q8_0 rechazo una pregunta de definicion simple.
- Tras rechazar un valor por estar fuera de rango, puede reintentar con el limite sin consultar al usuario.
- Puede generar una consulta de busqueda incorrecta cuando el tema se formula de forma indirecta.
- El autor advierte explicitamente de no usarlo como unica salvaguarda para acciones destructivas o irreversibles: hay que mantener una confirmacion en el codigo propio.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Es un modelo solo de texto: no procesa imagenes aunque herede la base de Gemma 3.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia de Google, que incluyen restricciones de uso aceptable.
- Las pruebas de rendimiento son internas, pequenas y no estandarizadas; no hay datos en benchmarks academicos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/VertexAGI/copal-1-5-mini
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
