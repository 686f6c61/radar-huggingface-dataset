# netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-3bit

## Resumen

`netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-3bit` es una cuantizacion a 3 bits realizada con la tecnica propietaria LayerFit sobre `google/gemma-4-26B-A4B-it`, el modelo mixtura de expertos (MoE) de Google de 26.000 millones de parametros totales y 3.800 millones activos con capacidad de entrada de imagen. La cuantizacion se ha optimizado especificamente para Apple Silicon mediante el formato MLX y la libreria `mlx-vlm`, con busqueda por capas que asigna mas bits a las componentes mas sensibles (atencion, expertos, MLP y embeddings).

El resultado ocupa 12,2 GB en disco (11,1 GB correspondientes a los pesos del modelo de lenguaje) e incluye la torre de vision en bf16 sin cuantizar. Frente a una cuantizacion homogenea a 3 bits del mismo tamano, el autor reporta una mejora sustancial en fidelidad al modelo original: 88,6% de acuerdo top-1 frente a 75,4%, y una reduccion de la divergencia KL de 0,8438 a 0,1885 en el arnes de prueba del autor.

Es relevante ahora porque permite ejecutar un MoE multimodal de 26B en Macs con 24 GB de memoria unificada, un escenario que con cuantizaciones estandar a 4 bits resulta ajustado. Esta ficha se centra en la build de 3 bits; el autor publica tambien builds de 4, 2,5 bits y variantes TCQ en la misma coleccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con torre de vision; cuantizacion MLX por capas (LayerFit) |
| Parametros totales | 26B (segun denominacion del modelo base) |
| Parametros activos | 3,8B (segun la model card) |
| Longitud de contexto | no disponible (consultar la model card de `google/gemma-4-26B-A4B-it`) |
| Tipos de cuantizacion | MLX 3 bits con precision mixta por capas (LayerFit); torre de vision y embeddings en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (biblioteca `mlx`, `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, un modelo de mezcla de expertos con 26.000 millones de parametros totales de los cuales 3.800 millones estan activos por token, con soporte de entrada de imagen mediante una torre de vision separada. La model card del derivado no detalla los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, si hubo RLHF o DPO) ni innovaciones como decodificacion especulativa o atencion lineal; esa informacion debe consultarse en la model card original de Google.

La aportacion especifica de esta build es el proceso LayerFit, descrito como una busqueda por capas que mide cuanto sufre cada componente del modelo a baja precision (atencion, expertos y MLP de cada capa, embeddings) y luego distribuye el mismo presupuesto de bits donde produce mayor beneficio. El resultado es una cuantizacion heterogenea de 3 bits nominales: el autor reporta que con 11,1 GB de pesos de lenguaje obtiene 88,6% de acuerdo top-1 contra su conversion bf16 MLX y KL de 0,1885 en su arnes, frente a 75,4% y 0,8438 para una cuantizacion estandar a 3 bits del mismo tamano. La receta exacta se publica en `layerfit-recipe.json`. No se documentan datos de entrenamiento adicionales (fine-tuning o ajuste de cuantizacion); el proceso se describe como una busca de configuracion sin entrenamiento.

## Capacidades

- Generacion de texto conversacional (pipeline `conversational`, modelo instruct `-it`).
- Entrada multimodal imagen-texto (`pipeline_tag: image-text-to-text`); la torre de vision se mantiene en bf16 para preservar calidad visual.
- Razonamiento y matematicas: el autor evalua con GSM8K (47/50 en el conjunto held-out con thinking desactivado).
- Generacion de codigo: la model card incluye ejemplo de generacion de una funcion Python.
- Modo de razonamiento (thinking mode) del modelo base, mencionado de forma generica en la model card ("see the original card for thinking mode").
- Online de servidor compatible con OpenAI via `mlx_vlm.server --port 8080`.
- Capacidades adicionales (tool calling, agentes, idiomas) no documentadas en la model card del derivado; deben verificarse en la model card de `google/gemma-4-26B-A4B-it`.

## Casos de uso

- Asistentes conversacionales locales en Mac: con 12,2 GB en disco y 24 GB de memoria unificada recomendados, el modelo corre de forma privada en un MacBook Pro M5 Max o equipos de gama similar, sin enviar datos a un servidor externo.
- Analisis de imagenes en escritorio: la torre de vision en bf16 permite tareas de descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion desde capturas o fotografias usando `mlx_vlm.generate --image`.
- Generacion de codigo asistida en editor o CLI: el modelo puede resolver tareas de programacion (el autor cita un ejemplo de generacion de una funcion Python) y servir a traves de la API compatible con OpenAI para integrarse en flujos de desarrollo.
- Prototipado rapido de aplicaciones multimodales en Apple Silicon: el servidor `mlx_vlm.server` expone una API compatible con OpenAI, lo que permite conectar el modelo a frameworks existentes sin reescribir codigo.
- Evaluacion de cuantizacion y recuperacion de calidad bajo compresion agresiva: los datos comparativos frente a cuantizacion estandar a 3 bits (KL 0,1885 frente a 0,8438) hacen de esta build un objeto de estudio para investigadores de compresion y cuantizacion.
- Servicio de inferencia privado en red local: la API local permite desplegar un asistente en un portatil o Mac Studio dentro de una oficina sin dependencia de la nube, con latencia de red minima.
- Razonamiento matematico basico en local: la evaluacion GSM8K muestra resultados competitivos (47/50 en held-out) a baja precision, adecuado para tareas de problemas escolares o planteamiento guiado sin conexacion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (arnes propio del autor; la comparacion con `unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit` se hace sobre los mismos tokens y la referencia es la conversion bf16 MLX del autor):

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K (20 items) |
|---|---|---|---|---|
| **LayerFit 3-bit (esta build)** | **11,1 GB** | **88,6%** | **0,1885** | 20/20 |
| Cuantizacion estandar 3-bit (mismo tamano) | 11,1 GB | 75,4% | 0,8438 | 11/20 |
| unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit | 12,0 GB | 86,6% | 0,2660 | 19/20 |

Conjunto held-out no visto durante la busqueda (respuestas de chat reales de ultrachat test_sft y GSM8K items 20–69):

| Test held-out (chats nuevos + GSM8K 50) | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| **LayerFit 3-bit (esta build)** | **11,1 GB** | **88,8%** | **0,1135** | 47/50 |
| unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit | 12,0 GB | 87,3% | 0,1459 | 48/50 |
| bf16 original (referencia) | — | 100% | 0 | 48/50 |

Notas: los pesos de texto se miden solo sobre los pesos del modelo de lenguaje; la descarga (12,2 GB) es mayor porque incluye la torre de vision y embeddings en bf16. Los benchmarks publicos del modelo base (MMLU, HumanEval, etc.) no se reproducen en la model card del derivado; se remite a la model card de `google/gemma-4-26B-A4B-it`.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon exclusivamente (formato MLX; requiere `mlx` / `mlx-vlm`).
- Memoria recomendada por el autor: 24 GB de memoria unificada (tambien 24 GB para la build de 4 bits; la build de 2,5 bits reduce la recomendacion a 16 GB).
- Tamano en disco: 12,2 GB (11,1 GB de pesos de texto).
- GPU: no aplica a GPUs NVIDIA/AMD; la ejecucion depende de Apple Silicon. El autor probo con `mlx-vlm 0.7.11` en un MacBook Pro M5 Max (29 de noviembre de 2026).
- No cabe en GPUs de consumo con 8–12 GB como las RTX 4090/4080 en el formato actual, porque los pesos estan en formato MLX y no en GGUF; para GPUs de consumo seria necesario un formato alternativo.
- Despliegue: `python -m mlx_vlm.generate`, servidor compatible con OpenAI via `python -m mlx_vlm.server`, y `mlx_vlm` como biblioteca. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no se reportan mediciones de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 vs bf16 (arnes del autor) | KL | GSM8K held-out | Licencia | Plataforma |
|---|---|---|---|---|---|---|---|
| **LayerFit 3-bit (esta build)** | 26B MoE (3,8B activos) | no disponible | 88,8% | 0,1135 | 47/50 | Apache 2.0 | Apple Silicon (MLX) |
| LayerFit 4-bit | 26B MoE | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | Apple Silicon (MLX), 15,4 GB, 24 GB |
| unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit | 26B MoE | no disponible | 87,3% | 0,1459 | 48/50 | no disponible | Apple Silicon (MLX), 12,0 GB |
| Variantes LayerFit TCQ 3-bit | 26B MoE | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | Apple Silicon (MLX), 11,1 GB, requiere `--trust-remote-code` |
| google/gemma-4-26B-A4B-it | 26B MoE | no disponible | 100% (referencia) | 0 | 48/50 | Apache 2.0 | Multiplataforma |

La build de 3 bits compite directamente con la build 4-bit del mismo autor (mas calidad, mas espacio) y con la build UD-MLX-3bit de unsloth (12,0 GB, top-1 86,6%). En el arnes del autor, LayerFit 3-bit queda por delante en top-1 y KL pero ligeramente por detras en GSM8K held-out (47/50 frente a 48/50).

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion frente al modelo bf16 original (top-1 88,8% en el arnes del autor); no es equivalente al modelo de Google en tareas sensibles.
- Todos los benchmarks y metricas de comparacion proceden del arnes del autor y estan autopublicados; no hay evaluacion independiente.
- La build solo funciona en Apple Silicon con `mlx` / `mlx-vlm`; no es portable a GPUs NVIDIA/TensorRT ni a GGUF/llama.cpp sin reconversion.
- La torre de vision y los embeddings se mantienen en bf16; eso incrementa el tamano de descarga y no se beneficia de la reduccion de memoria tan agresiva de los pesos de texto.
- No se detallan sesgos, idiomas soportados, restricciones de contexto ni caveats de uso comercial especificos del derivado; la licencia Apache 2.0 viene heredada del modelo base, pero conviene revisar los terminos de uso del modelo original de Google.
- No hay mediciones de latencia ni throughput publicadas.
- La build LayerFit TCQ requiere `--trust-remote-code`; esta build (LayerFit simple) no lo indica, pero conviene revisar el codigo del cargador antes de ejecutarlo en entornos restringidos.
- El autor declara no estar afiliado a Google y "LayerFit" es marca registrada de NetProjects.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Build 4 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-4bit
- Build 2,5 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit
- Variante TCQ 4 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-4bit
- Variante TCQ 3,5 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3.5bit
- Variante TCQ 3 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3bit
- Variante TCQ 2,5 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-2.5bit
- Comparativa externa: https://huggingface.co/unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit
- Coleccion LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Sitio del autor: https://netprojects.com
- Receta de cuantizacion: `layerfit-recipe.json` en el repositorio del modelo.
