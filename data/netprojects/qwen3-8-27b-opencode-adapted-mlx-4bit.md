# netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit

## Resumen

Qwen3.8-27B-opencode-adapted-MLX-4bit es una cuantizacion a 4 bits en formato MLX del adaptador LoRA publicado por harness-hub sobre el modelo base Qwen/Qwen3.8-27B. El adaptador original fue entrenado con aprendizaje por refuerzo (AsyncGRPO mediante TRL) para convertir al modelo en el motor del agente de programacion OpenCode, especializado en tareas de ingenieria de software y operaciones de terminal. Esta build, mantenida por el usuario netprojects, fusiona el adaptador con el modelo base, incluye el codificador de vision y la capa MTP de Qwen, y lo convierte a MLX con mlx-vlm para su ejecucion en Apple Silicon.

El modelo resuelve el problema de desplegar un agente de codigo de 27.800 millones de parametros en un Mac con memoria unificada limitada: con 16,3 GB de pesos cuantizados cabe en equipos de 32 GB de RAM. La cuantizacion es afin (affine, grupo 64) sobre las capas lineales, y el autor reporta que conserva el 96,7% de coincidencia en el siguiente token respecto a bf16, con una divergencia KL de 0,0203.

Es relevante ahora porque el adaptador base mejora de forma medible el rendimiento del modelo en tareas de agente: segun los datos publicados por harness-hub, SWE-bench Pro (hard 51) pasa del 35,3% al 51,0% y Terminal-Bench 2.1 del 46,4% al 52,4% frente al modelo base, con el modo thinking desactivado. Esta build esta marcada como "superseded" por una version posterior con cuantizacion por capas (LayerFit), pero se mantiene disponible para configuraciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con capa MTP; adaptador LoRA fusionado, cuantizado a MLX |
| Parametros totales | 27.781.427.952 (27,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits affine, grupo 64 (esta build); existen builds 3, 6, 8 bits y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); existe variante GGUF del mismo autor |
| Tamano del repo | 16,3 GB |
| Entrada | Texto e imagen (pipeline image-text-to-text) |
| Modelo base | harness-hub/Qwen3.8-27B-opencode-adapted (revision b4171c0) sobre Qwen/Qwen3.8-27B (revision 3756181) |
| Fidelidad vs bf16 | 96,7% mismo siguiente token; KL 0,0203 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal de la familia Qwen3.5 que incluye un codificador de vision y una capa MTP (multi-token prediction). Sobre el se aplico un adaptador LoRA entrenado por harness-hub mediante aprendizaje por refuerzo con AsyncGRPO en la libreria TRL, orientado a tareas de ingenieria de software y terminal dentro del agente OpenCode. Esta build fusiona el adaptador con el modelo base, conserva el codificador de vision y la capa MTP, y convierte el conjunto a MLX con mlx-vlm.

La cuantizacion aplicada es de 4 bits en modo affine con grupo de 64 sobre las capas lineales. El autor documenta la fidelidad de cada build frente a bf16: 4 bits retiene el 96,7% de coincidencia en el siguiente token con KL de 0,0203, frente al 98,7% (KL 0,0014) de 6 bits y el 99,2% (KL 0,0004) de 8 bits. El adaptador fue entrenado y evaluado con el modo thinking desactivado, y en esa configuracion iguala al modelo base con thinking a maximo esfuerzo generando aproximadamente una sexta parte de los tokens.

## Capacidades

- Generacion de texto y razonamiento en el dominio de ingenieria de software.
- Agente de codigo: resolucion de bugs, edicion multiarchivo y ejecucion de comandos de terminal (entrenado para OpenCode).
- Tool calling y function calling, necesario para la integracion con el harness del agente.
- Razonamiento multi-paso orientado a tareas de agente (SWE-bench Pro, Terminal-Bench).
- Procesamiento de imagenes (pipeline image-text-to-text, codificador de vision incluido); la inferencia con imagenes se realiza con mlx-vlm.
- Modo thinking opcional, aunque el adaptador fue entrenado con thinking desactivado y se recomienda mantenerlo apagado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion local en OpenCode: servir el modelo con mlx_lm.server en el puerto 8000, registrar el endpoint OpenAI-compatible en opencode.json y lanzar tareas como diagnosticar y corregir tests fallidos sin salir del Mac.
- Reparacion de bugs en repositorios reales: el adaptador fue entrenado con RL sobre tareas de SWE-bench Pro, por lo que esta optimizado para localizar la causa de un fallo, editar los archivos implicados y verificar el resultado con la suite de tests.
- Automatizacion de terminal y operaciones: Terminal-Bench 2.1 mide tareas de shell; el modelo es adecuado para scripts de mantenimiento, diagnostico de entornos y ejecucion de comandos encadenados con verificacion.
- Asistente de codigo dentro de LM Studio: la build es compatible con LM Studio en modo MLX, lo que permite usarla como chat de programacion con contexto de proyecto en un equipo de 32 GB.
- Analisis de capturas y diagramas de codigo: al incluir codificador de vision, puede recibir imagenes (por ejemplo, una captura de un error de compilacion o un diagrama de arquitectura) y razonar sobre ellas con mlx-vlm.
- Prototipado offline en Apple Silicon: al no requerir GPU dedicada ni conexion, sirve para entornos con requisitos de privacidad donde el codigo no puede salir del equipo.
- Evaluacion de adaptadores LoRA: el repo incluye la variante adapter (638 MB) para aplicar el LoRA sobre cualquier build MLX de Qwen3.8-27B, util para comparar comportamiento con y sin el ajuste.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador, evaluados bajo OpenCode con thinking desactivado:

| Benchmark | Modelo base | Con adaptador |
|---|---|---|
| SWE-bench Pro (hard 51) | 35,3% | 51,0% |
| Terminal-Bench 2.1 | 46,4% | 52,4% |

Fidelidad de cuantizacion frente a bf16 (datos del autor de la build):

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 |
|---|---|---|---|
| MLX-8bit | 30,0 GB | 99,2% | 0,0004 |
| MLX-6bit | 23,1 GB | 98,7% | 0,0014 |
| MLX-4bit (esta build) | 16,3 GB | 96,7% | 0,0203 |
| MLX-3bit | 13,8 GB | 93,4% | 0,0812 |

No se han publicado resultados de benchmarks de la build MLX-4bit concreta frente a otras cuantizaciones en terminos de tareas; los datos disponibles son los de fidelidad de tokens y los del adaptador original.

## Requisitos de hardware

- VRAM/RAM unificada: 16,3 GB de pesos; el autor recomienda que la descarga no supere el 60% de la memoria del equipo, por lo que encaja en Macs de 32 GB.
- Macs de 24 GB: el autor sugiere la build de 3 bits (13,1 GB LayerFit) o GGUF Q3_K_M (13,5 GB) en lugar de esta.
- Macs de 16 GB: solo viable como "stretch" con GGUF IQ2_M (10,2 GB) y `sudo sysctl iogpu.wired_limit_mb=12800`.
- Macs de 48 GB o mas: el autor recomienda la build de 6 bits (23,1 GB) por mejor fidelidad.
- GPU dedicadas: no aplica; el modelo esta empaquetado para MLX y Apple Silicon. Para CUDA habria que usar el modelo base o el adaptador en otro formato.
- Despliegue: mlx-lm (servidor OpenAI-compatible con `mlx_lm.server`), mlx-vlm para entrada de imagen, LM Studio en modo MLX. Existe variante GGUF para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Qwen3.8-27B-opencode-adapted MLX-4bit) | 27,8 mil millones | no disponible | Agente de codigo, multimodal, MLX 4 bits | Apache 2.0 | Hugging Face, 1522 descargas |
| Qwen/Qwen3.8-27B (base) | 27,8 mil millones | no disponible | Modelo general multimodal | no disponible | Hugging Face |
| harness-hub/Qwen3.8-27B-opencode-adapted (adaptador) | 27,8 mil millones + LoRA | no disponible | Agente de codigo via RL | no disponible | Hugging Face |
| netprojects/...-LayerFit-MLX-4bit | 27,8 mil millones | no disponible | Misma base, cuantizacion por capas | Apache 2.0 | Hugging Face (build sucesora) |

La alternativa directa es la build LayerFit del mismo autor, que sustituye a esta con bits elegidos por capa al mismo tamano. Frente al modelo base, el adaptador mejora SWE-bench Pro en 15,7 puntos y Terminal-Bench 2.1 en 6 puntos, segun los datos del autor.

## Limitaciones y advertencias

- Build marcada como "superseded": el autor recomienda la LayerFit-MLX-4bit para nuevas instalaciones; esta se mantiene solo por compatibilidad.
- Entrenada con thinking desactivado: usarla con thinking activado puede degradar el comportamiento esperado; hay que pasar `enable_thinking: false` en la plantilla de chat.
- Perdida de fidelidad: el 3,3% de tokens distintos respecto a bf16 y una KL de 0,0203 implican degradacion medible frente a la version de 8 bits o bf16, especialmente en tareas largas de agente.
- Riesgo de alucinacion: no se documentan tasas; como todo modelo de codigo, puede inventar APIs o rutas de archivo, por lo que conviene validar con tests.
- Sesgos: no se documentan sesgos conocidos ni composicion del dataset de entrenamiento en la informacion disponible.
- Idiomas: no se especifican los idiomas soportados; el entrenamiento del adaptador se centra en tareas de codigo y terminal, no en cobertura multilingue general.
- Contexto: la longitud de contexto no se indica en la model card; para prompts largos el autor advierte que hay que dejar margen de memoria.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.8-27B y del adaptador deben verificarse por separado.
- Exclusiva de Apple Silicon: no es desplegable en CUDA sin reconvertir; para produccion en servidores GPU hay que recurrir al modelo base o a la variante GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Modelo base (adaptador): https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build sucesora LayerFit 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Build 6 bits (recomendada por el autor): https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Variante GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- OpenCode: https://opencode.ai
