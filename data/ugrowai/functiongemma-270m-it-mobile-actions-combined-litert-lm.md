# UGrowAI/FunctionGemma-270M-it-Mobile-Actions-Combined-litert-lm

## Resumen

FunctionGemma-270M-it-Mobile-Actions-Combined-litert-lm es un ajuste fino del modelo FunctionGemma de Google, un transformer ligero de 270 millones de parametros disenado especificamente para la invocacion de funciones (function calling) en entornos de movil. Lo publica el usuario UGrowAI en Hugging Face y su proposito es mapear instrucciones en lenguaje natural a acciones ejecutables en un dispositivo movil, siguiendo el paradigma de los modelos "on-device" de la familia Gemma.

El modelo parte de google/functiongemma-270m-it-270M y se ha entrenado sobre un conjunto combinado de acciones moviles, con un proceso de ajuste supervisado de dos epocas, learning rate de 1e-5 y precision bfloat16 sobre una GPU A100 de Google Colab. El resultado se distribuye en formato LiteRT-LM, el runtime de Google para inferencia en el borde (edge), lo que lo hace apto para despliegue en telefonos y dispositivos con recursos limitados.

Su relevancia actual radica en la tendencia hacia agentes locales que ejecutan acciones sin depender de la nube: con solo 270M de parametros y una ventana de contexto reducida, el modelo prioriza latencia y huella de memoria sobre capacidades generativas generales. Es una pieza de infraestructura para asistentes moviles, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma), ajustado para function calling |
| Parametros totales | 270 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en formato LiteRT-LM) |
| Idiomas soportados | Ingles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LiteRT-LM (repo de 2,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de FunctionGemma-270M-it, una variante de la familia Gemma de Google orientada a la generacion de llamadas a funciones estructuradas. El ajuste fino se realizo con entrenamiento supervisado (SFT) sobre un dataset combinado de acciones moviles, con perdida calculada solo sobre las salidas del modelo (completion only loss), lo que evita que el modelo aprenda a reproducir los prompts de entrada.

La configuracion de entrenamiento fue de 2 epocas, batch size de 4 por dispositivo con 8 pasos de acumulacion de gradientes (batch efectivo de 32), optimizador AdamW fusionado, scheduler coseno, learning rate de 1e-5 y gradient checkpointing activado. El entrenamiento completo duro aproximadamente 24 minutos en una A100 de Colab, lo que refleja el caracter ligero del ajuste. No se documentan innovaciones arquitectonicas adicionales ni tecnicas de decodificacion especulativa; la innovacion principal es el empaquetado en LiteRT-LM para ejecucion on-device.

## Capacidades

- Generacion de llamadas a funciones (function calling) a partir de instrucciones en lenguaje natural.
- Mapeo de intenciones de usuario a acciones ejecutables en un dispositivo movil (acciones del sistema, apps, ajustes).
- Salida estructurada orientada a la invocacion de herramientas, adecuada para parseo programatico.
- Capacidad de razonamiento multi-paso limitada, orientada a encadenar acciones simples.
- Soporte multilingue restringido al ingles.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).
- No se documenta soporte explicito de agentes autonomos ni de tool calling generico fuera del dominio de acciones moviles.

## Casos de uso

- Asistente de voz en el movil: el modelo traduce la transcripcion del usuario a una llamada de funcion concreta (por ejemplo, "pon el despertador a las 7") y la ejecuta localmente sin enviar datos a la nube, gracias a su tamano de 270M.
- Automatizacion de ajustes del sistema: interpretar peticiones como "activa el modo avion" o "sube el brillo" y mapearlas a la API correspondiente del sistema operativo, con latencia baja en el dispositivo.
- Control de aplicaciones de terceros: generar invocaciones a intents o deep links de apps instaladas a partir de lenguaje natural, usando el esquema de funciones definido por el desarrollador.
- Acciones en el coche o wearables: desplegar el modelo en dispositivos con poca memoria gracias a LiteRT-LM, para comandos de navegacion o reproduccion de musica sin conexion.
- Prototipado rapido de agentes moviles: servir como base para ajustes finos adicionales sobre dominios especificos de acciones, dado el bajo coste de entrenamiento (menos de 30 minutos en una A100).
- Filtrado y enrutado de intenciones: usar el modelo como clasificador ligero que decide que funcion invocar antes de pasar a un modelo mayor, reduciendo costes de inferencia en arquitecturas hibridas edge-cloud.
- Privacidad por diseno: procesar comandos sensibles (mensajes, contactos) integramente en el dispositivo, cumpliendo requisitos de residencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano de 270M de parametros, la inferencia en bfloat16 requeriria del orden de 0,5-0,6 GB de memoria, y en cuantizacion de 8 bits alrededor de 0,3 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el modelo esta pensado para ejecucion en CPU/NPU de moviles mediante LiteRT-LM; en escritorio puede ejecutarse en cualquier GPU consumer moderna (RTX 3060 o superior) sin problemas de memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: LiteRT-LM (runtime oficial de Google para edge), con instrucciones en ai.google.dev/edge/litert-lm/python. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento de 2 epocas en A100 duro aproximadamente 24 minutos, lo que sugiere una carga computacional muy baja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| UGrowAI/FunctionGemma-270M-it-Mobile-Actions-Combined-litert-lm | 270M | no disponible | Function calling movil | Gemma Terms of Use | LiteRT-LM |
| google/functiongemma-270m-it-270M | 270M | no disponible | Function calling base | Gemma Terms of Use | safetensors (no confirmado) |
| litert-community/FunctionGemma_270M_Mobile_Actions | 270M | no disponible | Function calling movil (dataset google/mobile-actions) | Gemma Terms of Use | LiteRT-LM |

La comparativa con modelos de mayor tamano (por ejemplo, familias de 1B-3B orientadas a tool calling) no resulta directamente aplicable, ya que este modelo esta optimizado para ejecucion on-device con restricciones severas de memoria y latencia. Los datos de rendimiento comparativo no estan disponibles.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Al ser un ajuste fino sobre un dataset especifico de acciones moviles, puede generalizar mal a funciones fuera de ese dominio y producir llamadas a funciones inexistentes o con parametros incorrectos.
- Riesgo de alucinacion en la seleccion de funciones y en la generacion de argumentos, especialmente con instrucciones ambiguas.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones multi-turno largas.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos antes de integrarlo en un producto.
- El repositorio tiene un unico descarga y cero likes, y no hay evidencia de validacion externa ni de evaluacion de calidad; debe tratarse como un artefacto experimental.
- El formato LiteRT-LM limita la portabilidad a otros runtimes de inferencia habituales en servidores.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado mayoritariamente en ingles puede heredar sesgos culturales y linguisticos de esa distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UGrowAI/FunctionGemma-270M-it-Mobile-Actions-Combined-litert-lm
- Modelo base: https://huggingface.co/google/functiongemma-270m-it-270M
- Variante oficial de Google para acciones moviles: https://huggingface.co/litert-community/FunctionGemma_270M_Mobile_Actions
- Dataset google/mobile-actions: https://huggingface.co/datasets/google/mobile-actions
- Dataset extendido AliRGHZ/Mobile-Actions: https://huggingface.co/datasets/AliRGHZ/Mobile-Actions
- Documentacion de despliegue LiteRT-LM: https://ai.google.dev/edge/litert-lm/python
- Notebook de ajuste fino de FunctionGemma: https://colab.research.google.com/github/google-gemini/gemma-cookbook/blob/main/FunctionGemma/%5BFunctionGemma%5DFinetune_FunctionGemma_270M_for_Mobile_Actions_with_Hugging_Face.ipynb
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
