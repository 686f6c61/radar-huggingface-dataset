# netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit

## Resumen
Qwen3.8-27B-opencode-adapted-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo Qwen3.8-27B, sobre el que el autor harness-hub ha aplicado un adaptador LoRA entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) para funcionar como modelo de agente de codigo en OpenCode. La cuantizacion la publica el usuario netprojects, orientada a Apple Silicon, e incluye el codificador de vision y la capa MTP de Qwen, de modo que el pipeline es image-text-to-text. El repositorio ocupa 13,8 GB y esta pensado para Macs con 24 GB de memoria unificada. La relevancia actual reside en que permite ejecutar localmente un agente de programacion sobre tareas de ingenieria de software y terminal con una huella de memoria reducida, manteniendo el 93,4% de coincidencia en el siguiente token respecto a bf16 y una divergencia KL de 0,0812 frente a la referencia. El autor advierte de que existe una build posterior recomendada (LayerFit-MLX-3bit, 13,1 GB) mas fiel al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8) con capa MTP y codificador de vision; adaptador LoRA entrenado con RL |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (mayoria de capas lineales, afina, grupo 64) con capas sensibles en 4 bits (embedding, capa de salida y v_proj/down_proj de las 8 primeras y 8 ultimas capas y cada tercera capa intermedia); ~3,9 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), 13,8 GB |

## Arquitectura y entrenamiento
El modelo base es Qwen3.8-27B (revision 3756181) sobre el que se fusiona el adaptador harness-hub/Qwen3.8-27B-opencode-adapted (revision b4171c0). El adaptador se entreno con AsyncGRPO en TRL, un esquema de aprendizaje por refuerzo asincrono, con el objetivo de mejorar el desempeno como agente de codigo en OpenCode sobre tareas de ingenieria de software y terminal. La conversion a MLX se realizo con mlx-vlm e incluye el codificador de vision y la capa MTP (multi-token prediction) de Qwen.

La cuantizacion es mixta: la mayoria de capas lineales se cuantizan a 3 bits con cuantizacion afina y grupo de 64, mientras que el embedding de tokens, la capa de salida y las capas mas sensibles (v_proj y down_proj de las ocho primeras y ocho ultimas capas, y de cada tercera capa intermedia) se mantienen a 4 bits, resultando en aproximadamente 3,9 bits por peso. El autor publica metricas de fidelidad frente a bf16: 93,4% de coincidencia en el siguiente token y KL de 0,0812.

## Capacidades
- Generacion de texto y razonamiento en el contexto de tareas de programacion.
- Agente de codigo para OpenCode: resolucion de tareas de ingenieria de software y de terminal.
- Capacidades de vision (image-text-to-text) heredadas del modelo base y del codificador de vision incluido.
- Soporte de tool calling / function calling a traves del servidor compatible con OpenAI de mlx-lm.
- Razonamiento multi-paso orientado a agentes, con mejoras reportadas en SWE-bench Pro y Terminal-Bench 2.1.
- Modo de pensamiento (etiquetas think) disponible en el modelo base, aunque el adaptador fue entrenado y evaluado con el pensamiento desactivado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Agente de programacion local en OpenCode: el modelo se sirve con `mlx_lm.server` y se conecta como proveedor compatible con OpenAI en `opencode.json`, resolviendo tareas como localizar y corregir tests fallidos sin salir del Mac.
- Asistencia a la depuracion en terminal: el adaptador esta entrenado en tareas de terminal y mejora Terminal-Bench 2.1 de 46,4% a 52,4%, por lo que es adecuado para flujos de linea de comandos automatizados.
- Ejecucion de tareas SWE en entornos con poca memoria: con 13,8 GB de peso cabe en Macs de 24 GB, lo que permite usar un modelo de 27B en portatiles Apple Silicon sin depender de la nube.
- Integracion en pipelines de CI/CD locales: al exponer una API compatible con OpenAI, puede conectarse a herramientas de automatizacion que invoquen al modelo para revisar cambios o proponer parches.
- Analisis de capturas o diagramas en contexto de codigo: al incluir el codificador de vision, puede recibir imagenes junto con texto (por ejemplo, capturas de errores) y responder sobre ellas.
- Prototipado de agentes multi-paso: el modo de pensamiento desactivado mantiene el uso de tokens bajo (segun el autor, alrededor de una sexta parte de los tokens del modelo base con maximo esfuerzo) manteniendo resultados comparables, util para iteraciones rapidas.
- Evaluacion de cuantizaciones en investigacion: las metricas de coincidencia del siguiente token y KL frente a bf16 permiten estudiar el impacto de la cuantizacion a 3 bits en tareas de agente.

## Benchmarks y rendimiento
El autor del adaptador publica resultados bajo OpenCode con el pensamiento desactivado:

| Benchmark | Modelo base | Adaptador | Mejora |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 35,3% | 51,0% | +15,7 puntos |
| Terminal-Bench 2.1 | 46,4% | 52,4% | +6,0 puntos |

Ademas, se indica que con el pensamiento desactivado iguala al modelo base con pensamiento en su esfuerzo maximo generando aproximadamente una sexta parte de los tokens. Para la cuantizacion 3-bit frente a bf16: 93,4% de coincidencia en el siguiente token y KL de 0,0812. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 13,8 GB de pesos; el autor indica que encaja en Macs de 24 GB dejando margen para macOS y prompts largos (la descarga es como maximo ~60% de la memoria).
- GPU recomendadas: Apple Silicon con 24 GB o mas de memoria unificada es el objetivo declarado; no se proporcionan recomendaciones para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Macs de 24 GB; para 16 GB el autor sugiere la variante GGUF IQ2_M (10,2 GB) en lugar de esta build.
- Opciones de despliegue: mlx-lm (servidor compatible con OpenAI y uso desde Python), mlx-vlm, LM Studio (MLX) y OpenCode como cliente; el autor menciona tambien builds GGUF para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
El autor publica una tabla de builds equivalentes del mismo modelo con distinta cuantizacion:

| Build | Tamano | Coincidencia siguiente token vs bf16 | KL vs bf16 |
|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 98,7% | 0,0014 |
| MLX-8bit | 30,0 GB | 99,2% | 0,0004 |
| MLX-4bit | 16,3 GB | 96,7% | 0,0203 |
| MLX-3bit (esta) | 13,8 GB | 93,4% | 0,0812 |
| MLX-bf16 | 55,6 GB | referencia | referencia |
| MLX-adapter (solo LoRA) | 638 MB | no aplica | no aplica |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Build superada: el autor recomienda LayerFit-MLX-3bit (13,1 GB), mas pequena y mas fiel al original; esta build se mantiene solo por compatibilidad con configuraciones existentes.
- La cuantizacion a 3 bits degrada la fidelidad (93,4% de coincidencia y KL 0,0812 frente a bf16), lo que puede afectar a tareas sensibles a precision.
- El adaptador fue entrenado y evaluado con el pensamiento desactivado; activar las etiquetas think puede degradar el comportamiento esperado en OpenCode.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede garantizar un rendimiento multilingue concreto.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador original.
- Orientado exclusivamente a Apple Silicon con MLX; no es directamente utilizable en entornos CUDA sin convertir a otro formato.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir de los pesos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Build recomendada (LayerFit-MLX-3bit): https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- Build MLX-6bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build MLX-8bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build MLX-4bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build MLX-bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Build MLX-adapter (LoRA): https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Repositorio GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- OpenCode: https://opencode.ai
- Perfil del autor de las cuantizaciones: https://huggingface.co/netprojects
