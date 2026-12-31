# netprojects/Ornith-1.5-9B-LayerFit-MLX-3bit

## Resumen

Ornith-1.5-9B-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo ornith-ai/Ornith-1.5-9B, un modelo de 9.000 millones de parametros orientado a tareas de codigo y agentes, publicado por netprojects (Paris Michalas, NetProjects). El modelo base es multimodal: acepta texto e imagenes como entrada y devuelve texto, con una arquitectura de tipo qwen3_5 que combina atencion estandar con bloques de atencion lineal, segun la model card.

La relevancia de esta version concreta radica en el metodo de cuantizacion LayerFit, que en lugar de asignar el mismo numero de bits a todas las capas, realiza una busqueda por capa (atencion, bloques de atencion lineal, MLP, embeddings y cabeza de salida) para repartir el presupuesto de bits donde mas reduce el error. El resultado ocupa 4,8 GB en disco y esta pensado para ejecutarse en Apple Silicon, incluyendo Mac con 8 GB de memoria unificada (ajustado) o 16 GB.

El modelo base publica resultados notables en tareas de agentes de codigo (SWE-bench Verified 70,6 con OpenHands; Terminal-Bench 2.1 46,2 con Terminus-2), lo que convierte a esta cuantizacion en una opcion practica para ejecutar agentes de codigo localmente en portatiles Mac. La licencia es MIT tanto en el modelo base como en la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques de atencion lineal (familia qwen3_5, segun etiquetas del repo) |
| Parametros totales | 9B (segun el nombre y el modelo base; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits mediante LayerFit (precision mixta por capa); existe tambien una build de 4 bits |
| Idiomas soportados | no disponible (la model card menciona "held-out passages in several languages" para el harness, sin listar idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors para MLX (libreria mlx, mlx-vlm) |

## Arquitectura y entrenamiento

La model card indica que el modelo base pertenece a la familia qwen3_5 y que la cuantizacion LayerFit mide el dano que sufre cada componente del modelo a pocos bits (atencion, bloques de atencion lineal, MLP de cada capa, embeddings y cabeza de salida) y distribuye el presupuesto de bits en funcion de esa sensibilidad. La receta exacta de asignacion de bits esta disponible en el archivo `layerfit-recipe.json` del repositorio. La build resultante ocupa 4,8 GB en disco con precision mixta de 3 bits.

No se dispone de informacion detallada sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas adicionales mas alla de la propia cuantizacion LayerFit. La model card indica que el modelo usa un modo de razonamiento previo a la respuesta (con etiquetas think) activado por defecto, y recomienda para codigo una temperatura de 0,6, top_p de 0,95 y top_k de 20.

## Capacidades

- Generacion de texto y razonamiento previo activado por defecto (etiquetas think).
- Generacion de codigo orientada a tareas de agente (tags coding y agent).
- Entrada de imagenes junto con texto (pipeline image-text-to-text; se usa con `--image` en mlx_vlm.generate).
- Conversacion multiturno (tag conversational).
- Uso como servidor compatible con OpenAI (`python -m mlx_vlm.server`), pensado para integrarse en agentes de codigo.
- Capacidades multilingues: no disponibles (no se detalla la cobertura de idiomas).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de audio o vision avanzada: no disponible (solo se confirma entrada de imagen).

## Casos de uso

- Agente de codigo local en macOS: el modelo esta pensado para ejecutarse via mlx-vlm con un servidor compatible con OpenAI, de modo que herramientas de agente de codigo pueden conectarse a localhost y operar sobre repositorios sin salir a la nube, gracias a los resultados del modelo base en SWE-bench Verified (70,6) y Terminal-Bench 2.1 (46,2).
- Asistente de programacion en el portatil: con 4,8 GB de disco cabe en Mac con 16 GB de memoria unificada (o 8 GB ajustado), permitiendo generar y revisar funciones de codigo en local cuando no hay conexion o no se quieren enviar datos a terceros.
- Automatizacion de tareas de terminal: el modelo base obtiene 46,2 en Terminal-Bench 2.1 con Terminus-2, por lo que es adecuado para agentes que interpretan comandos de shell y operan de forma secuencial.
- Generacion de codigo a partir de capturas o diagramas: la entrada de imagen permite pasarle una captura de interfaz o un diagrama y pedir la implementacion correspondiente en codigo.
- Prototipado de funcionalidades desde descripciones en lenguaje natural: el modelo original obtiene 32,4 en NL2Repo, lo que lo hace util para tareas de generar pequenos repositorios o proyectos a partir de una especificacion.
- Evaluacion y pruebas locales de modelos cuantizados: la receta LayerFit y las metricas publicadas (acuerdo top-1 del 80,7 % frente a bf16, KL 0,2301, GSM8K 18/20) facilitan reproducir comparaciones de cuantizacion en Apple Silicon.
- Integracion con LM Studio: el tag lm-studio indica compatibilidad con ese entorno, util para pruebas rapidas de chat y prompts sin escribir codigo.

## Benchmarks y rendimiento

Resultados publicados en la model card para el modelo base a precision completa (ornith-ai/Ornith-1.5-9B):

| Benchmark | Resultado | Entorno |
|---|---|---|
| SWE-bench Verified | 70,6 | OpenHands |
| Terminal-Bench 2.1 | 46,2 | Terminus-2 |
| SWE-bench Pro | 47,5 | no disponible |
| NL2Repo | 32,4 | no disponible |

Comparacion de cuantizacion publicada por el autor de la build (medido en un MacBook Pro M5 Max el 28 de noviembre de 2026, con el pensamiento desactivado en GSM8K):

| Prueba | 3-bit estandar | LayerFit 3-bit |
|---|---|---|
| Acuerdo top-1 con bf16 | 72,5 % | 80,7 % |
| Error (KL) | 0,5210 | 0,2301 (56 % menor) |
| GSM8K (20) | 14/20 | 18/20 |

No se han publicado en la informacion disponible resultados de benchmarks del modelo cuantizado (3 bits LayerFit) en SWE-bench, Terminal-Bench o HumanEval.

## Requisitos de hardware

- Tamano en disco: 4,8 GB para la build de 3 bits; la build de 4 bits ocupa 5,9 GB.
- Memoria recomendada segun el autor: 8 GB en Mac (ajustado) o 16 GB; para la build de 4 bits, 16 GB.
- Plataforma: Apple Silicon; la model card cita pruebas en MacBook Pro M5 Max con mlx-vlm 0.7.11.
- GPU NVIDIA (A100, H100, RTX 4090): esta build es MLX, exclusiva de Apple Silicon; no se indica compatibilidad con CUDA.
- Opciones de despliegue: mlx-vlm (generacion) y el servidor OpenAI-compatible de mlx-vlm; tags que mencionan mlx-lm y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-LayerFit-MLX-3bit (esta build) | 9B (sin verificar) | no disponible | SWE-bench Verified 70,6 (base); GSM8K 18/20 (cuantizado, 20 muestras) | MIT | Hugging Face, requiere Apple Silicon |
| ornith-ai/Ornith-1.5-9B (base, precision completa) | 9B | no disponible | SWE-bench Verified 70,6; Terminal-Bench 2.1 46,2; SWE-bench Pro 47,5; NL2Repo 32,4 | MIT | Hugging Face |
| Ornith-1.5-9B-LayerFit-MLX-4bit | 9B | no disponible | no disponible (5,9 GB, 16 GB de memoria recomendada) | MIT | Hugging Face |
| 3-bit estandar del mismo modelo | 9B | no disponible | Acuerdo top-1 72,5 %; KL 0,5210; GSM8K 14/20 | no disponible | comparacion interna del autor |

No se dispone de datos sobre otros modelos de 9B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de calidad medible: el acuerdo top-1 con bf16 es del 80,7 %, frente al 100 % del modelo en precision completa; 2 de cada 20 preguntas de GSM8K fallan en la prueba del autor.
- Los benchmarks de SWE-bench y Terminal-Bench corresponden al modelo base en precision completa, no a esta build; el rendimiento real en tareas de agente con 3 bits no esta publicado.
- La build es exclusiva de MLX y de Apple Silicon; no se puede ejecutar en GPUs NVIDIA ni en servidores Linux estandar.
- Longitud de contexto e idiomas soportados no estan disponibles, por lo que no se puede garantizar el comportamiento en conversaciones largas o en idiomas distintos del ingles.
- Riesgo de alucinacion propio de modelos de 9B: no se han publicado evaluaciones especificas de sesgo o de tasa de alucinacion en la informacion disponible.
- El modelo usa razonamiento previo activado por defecto (etiquetas think), lo que incrementa tokens generados y latencia si no se controla el presupuesto de salida.
- Recuento de parametros no verificado por el autor de la ficha; el tamano de 9B procede del nombre del modelo y del modelo base.
- La licencia MIT permite uso comercial, pero NetProjects declara no estar afiliada al equipo de Ornith ni a DeepReinforce; la marca LayerFit es de NetProjects.
- El modelo base se publica a fecha de noviembre de 2026 con solo 130 descargas y 0 likes en esta build, por lo que el ecosistema y las pruebas de la comunidad son limitados.

## Enlaces

- Hugging Face de esta build: https://huggingface.co/netprojects/Ornith-1.5-9B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Build de 4 bits: https://huggingface.co/netprojects/Ornith-1.5-9B-LayerFit-MLX-4bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- NetProjects: https://netprojects.com
- Receta de cuantizacion: archivo `layerfit-recipe.json` en el repositorio de la build.
