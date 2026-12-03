# netprojects/gemma-4-12B-it-LayerFit-MLX-4bit

## Resumen

Gemma-4-12B-it-LayerFit-MLX-4bit es una cuantizacion en 4 bits del modelo multimodal google/gemma-4-12B-it de Google, empaquetada en formato MLX para su ejecucion en Apple Silicon. La desarrolla netprojects (Paris Michalas) aplicando LayerFit, una tecnica de cuantizacion de precision mixta que asigna bits de forma no uniforme por capa segun la sensibilidad medida de cada bloque (atencion, MLP y embeddings), en lugar de aplicar el mismo esquema de 4 bits a toda la red. El resultado ocupa 6,8 GB en disco e incluye la torre de vision en bf16.

El modelo base es un transformer denso de aproximadamente 12 000 millones de parametros con entrada de imagen y texto (pipeline image-text-to-text), orientado a conversacion, razonamiento y generacion de codigo. Esta version cuantizada mantiene el tokenizador, la plantilla de chat y el modo thinking del original, y se distribuye bajo licencia Apache-2.0.

Su relevancia practica es que permite ejecutar un modelo de 12B con vision en un Mac de 16 GB de memoria unificada, con una fidelidad frente al bf16 superior a la de las cuantizaciones estandar de 4 bits del mismo tamano segun las mediciones del autor (90,2% frente a 87,3% de acuerdo top-1 en su harness). La model card esta fechada en noviembre de 2026 y el autor declara no tener afiliacion con Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + imagen); arquitectura MLX `gemma4_unified` |
| Parametros totales | 11 959 730 224 (aprox. 12B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (remite a la model card original de Google) |
| Tipos de cuantizacion | 4 bits con precision mixta por capa (LayerFit); torre de vision y embeddings en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`); no incluye GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de unos 12B parametros con capacidad de entrada de imagen y texto, disenado por Google para conversacion e instrucciones. Esta version no ha sido reentrenada: es una conversion cuantizada del checkpoint google/gemma-4-12B-it. La innovacion tecnica reside en el proceso de cuantizacion LayerFit, que mide la degradacion de cada componente (atencion, MLP y embeddings de cada capa) al reducir bits y distribuye un presupuesto fijo de tamano alli donde el impacto es menor. La receta exacta se publica en `layerfit-recipe.json` dentro del repositorio.

El autor indica que la torre de vision y los embeddings se mantienen en bf16, lo que explica que la descarga (6,8 GB) sea mayor que el peso de los pesos de lenguaje (6,7 GB). Las mediciones de fidelidad se hicieron contra una conversion propia a bf16 en MLX, con texto de plantilla de chat, midiendo acuerdo top-1 y divergencia KL sobre los tokens de respuesta, y con GSM8K en modo thinking desactivado. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que se remite a la model card de Google.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat del modelo original.
- Entrada de imagen (image-text-to-text): descripcion, respuesta a preguntas visuales y razonamiento sobre imagenes, mediante `--image` en mlx-vlm.
- Razonamiento y matematicas: el autor verifica GSM8K (48/50 en el conjunto retenido) con thinking desactivado; el modo thinking del modelo base esta disponible segun su card original.
- Generacion de codigo: la model card incluye un ejemplo de funcion Python para comprobar palindromos.
- Modo thinking: soportado por el modelo base; esta ficha no reproduce las etiquetas literales, consultese la card original para su uso.
- Tool calling / function calling: no confirmado de forma explicita en la informacion proporcionada; depende de las capacidades del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: con 6,8 GB en disco y 16 GB de memoria unificada recomendados, permite desplegar un chat multi-turno privado en un portatil Apple Silicon sin conexion a la nube, usando el servidor compatible con OpenAI de mlx-vlm.
- Analisis de imagenes en local: gracias a la torre de vision en bf16, se puede usar para responder preguntas sobre capturas, diagramas o fotos en flujos de trabajo personales o de investigacion donde no se quieren enviar imagenes a servicios externos.
- Prototipado de aplicaciones con API compatible con OpenAI: `mlx_vlm.server` expone un endpoint que permite sustituir un backend remoto por este modelo en herramientas que ya hablan el protocolo OpenAI, util para desarrollo y pruebas de integracion.
- Generacion de codigo asistida en el editor: el modelo base esta orientado a instrucciones y el ejemplo de la card demuestra generacion de funciones; encaja en asistentes locales de autocompletado o explicacion de codigo en entornos de desarrollo sobre macOS.
- Evaluacion de tecnicas de cuantizacion: al publicar la receta LayerFit y las metricas de fidelidad (top-1, KL), sirve como referencia reproducible para investigadores que comparan esquemas de cuantizacion de 4 bits en MLX.
- Razonamiento matematico basico en entornos educativos o de analisis: los resultados de GSM8K (48/50) indican utilidad para resolver problemas aritmeticos de varios pasos en local, con thinking desactivado para latencia baja.
- Tareas de investigacion con requisitos de privacidad: al ejecutarse integramente en el dispositivo, es adecuado para procesar documentos o imagenes sensibles sin salida de datos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (harness propio, MacBook Pro M5 Max, 29 de noviembre de 2026). "Text weights" se refiere al peso de los pesos de lenguaje; el tamano de descarga es mayor por incluir vision y embeddings en bf16.

Conjunto de prueba interno (respuestas de chat):

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (esta build) | 6,7 GB | 90,2% | 0,1246 | 20/20 |
| Cuantizacion estandar 4-bit | 6,7 GB | 87,3% | 0,1976 | 20/20 |
| lmstudio-community/gemma-4-12B-it-MLX-4bit | 6,7 GB | 87,2% | 0,2000 | 20/20 |
| mlx-community/gemma-4-12B-it-4bit | 6,7 GB | 87,3% | 0,1976 | 20/20 |
| mlx-community/gemma-4-12B-it-qat-4bit | 10,9 GB | 93,0% | 0,0702 | 20/20 |

Conjunto retenido (chats nuevos de ultrachat test_sft y GSM8K items 20-69):

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (esta build) | 6,7 GB | 91,2% | 0,0710 | 48/50 |
| lmstudio-community/gemma-4-12B-it-MLX-4bit | 6,7 GB | 86,7% | 0,1605 | 48/50 |
| mlx-community/gemma-4-12B-it-4bit | 6,7 GB | 86,7% | 0,1580 | 48/50 |
| mlx-community/gemma-4-12B-it-qat-4bit | 10,9 GB | 93,2% | 0,0454 | 48/50 |
| bf16 original (referencia) | — | 100% | 0 | 48/50 |

No se incluyen en la informacion disponible resultados de benchmarks publicos del modelo base (MMLU, HumanEval, etc.); estos se remiten a la model card original de Google.

## Requisitos de hardware

- Memoria recomendada por el autor: 16 GB de memoria unificada en Mac (build probada en MacBook Pro M5 Max).
- Tamano en disco: 6,8 GB de descarga (6,7 GB de pesos de lenguaje mas vision y embeddings en bf16).
- GPU: orientado exclusivamente a Apple Silicon (M1/M2/M3/M4/M5); no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en Mac consumer con 16 GB o mas de memoria unificada; en equipos de 8 GB el margen es muy ajustado para contexto largo.
- Despliegue: mlx-vlm 0.7.11 o superior para inferencia (`python -m mlx_vlm.generate`) y servidor compatible con OpenAI (`python -m mlx_vlm.server`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no ejecutan pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Fidelidad vs bf16 (top-1, retenido) |
|---|---|---|---|---|---|---|
| netprojects/gemma-4-12B-it-LayerFit-MLX-4bit | ~12B | no disponible | MLX safetensors | 6,8 GB | Apache-2.0 | 91,2% |
| mlx-community/gemma-4-12B-it-4bit | ~12B | no disponible | MLX safetensors | 6,7 GB | Apache-2.0 (heredada) | 86,7% |
| lmstudio-community/gemma-4-12B-it-MLX-4bit | ~12B | no disponible | MLX safetensors | 6,7 GB | Apache-2.0 (heredada) | 86,7% |
| mlx-community/gemma-4-12B-it-qat-4bit | ~12B | no disponible | MLX safetensors | 10,9 GB | Apache-2.0 (heredada) | 93,2% |

La comparativa se limita a otras cuantizaciones del mismo modelo base porque la informacion proporcionada no incluye modelos de categoria equivalente de otros fabricantes. La build QAT de mlx-community obtiene mayor fidelidad pero ocupa 10,9 GB, frente a los 6,8 GB de esta build.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: la fidelidad frente al bf16 original no es total (91,2% de acuerdo top-1 en el conjunto retenido del autor), por lo que puede degradar tareas sensibles a precision.
- Las metricas de fidelidad proceden del harness del propio autor y no de una evaluacion independiente; deben interpretarse con cautela.
- No se han publicado en la informacion disponible datos sobre sesgos, idiomas soportados ni tasas de alucinacion; se remite a la card del modelo base y a la documentacion de Google.
- La longitud de contexto no se especifica en la informacion proporcionada; conviene consultar la card original antes de disenar flujos con contexto largo.
- Exclusivo para Apple Silicon: no se puede desplegar en infraestructura NVIDIA/CUDA ni en la mayoria de plataformas cloud de GPU.
- El modo thinking del modelo base puede incrementar latencia y consumo de tokens; el autor evalua GSM8K con thinking desactivado.
- Licencia Apache-2.0 heredada del modelo base; el autor declara no tener afiliacion con Google. LayerFit es una marca registrada de NetProjects, lo que puede afectar al uso del nombre en derivados.
- Repositorio con muy poca traccion (75 descargas, 0 likes) y creado recientemente: menor validacion comunitaria que las builds de mlx-community o lmstudio-community.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/gemma-4-12B-it-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Build de referencia lmstudio-community: https://huggingface.co/lmstudio-community/gemma-4-12B-it-MLX-4bit
- Build de referencia mlx-community 4-bit: https://huggingface.co/mlx-community/gemma-4-12B-it-4bit
- Build de referencia mlx-community QAT 4-bit: https://huggingface.co/mlx-community/gemma-4-12B-it-qat-4bit
- Sitio del autor: https://netprojects.com
