# ssshier/VoxDock-Polish-Qwen3-1.7B-GGUF

## Resumen

VoxDock-Polish-Qwen3-1.7B-GGUF (v3) es un ajuste fino del modelo Qwen/Qwen3-1.7B desarrollado por el usuario ssshier, disenado especificamente para la correccion posterior de transcripciones ASR y el pulido de dictado por voz en chino y en contextos bilingues chino-ingles dentro de la aplicacion VoxDock. El modelo se distribuye unicamente en formato GGUF (cuantizacion Q6_K), lo que facilita su despliegue en entornos locales y sin conexion.

El modelo resuelve problemas tipicos de la salida de sistemas de reconocimiento automatico del habla: eliminacion de muletillas y repeticiones, resolucion de autocorrecciones habladas a mitad de frase, restauracion de puntuacion y recuperacion de terminos tecnicos y homofonos en vocabulario de desarrollo de software. Su principal rasgo diferenciador es un comportamiento estricto de no-chatbot: preserva literalmente numeros, unidades, identificadores de codigo y entradas ya limpias, con una fidelidad de no-operacion del 99,8 % sobre texto limpio.

Con 1.720.574.976 parametros y un tamano de repositorio de 1,4 GB, el modelo es lo bastante ligero para ejecutarse en portatiles con Apple Silicon mediante Metal y `llama-server`, con una latencia P50 en caliente de aproximadamente 249 ms. Se publica bajo licencia Apache-2.0, heredada del modelo base Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (GGUF) |
| Idiomas soportados | chino (zh), ingles (en), con soporte bilingue zh/en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con `tokenizer.json` incluido en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1.720 millones de parametros. El ajuste fino se ha orientado a una tarea concreta de post-procesamiento del habla: correccion de transcripciones ASR y pulido de dictado. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Las innovaciones documentadas se centran en el comportamiento de inferencia y en la calidad de la correccion: resolucion de autocorrecciones habladas (fechas, numeros y elecciones tecnicas), recuperacion de vocabulario tecnico bilingue de desarrollador (`TypeScript`, `MySQL`, `Redis`, `LoRA`, `Nginx`, `Prometheus`, `Kubernetes`, `gRPC`, entre otros), restauracion de puntuacion y una fidelidad de no-operacion del 99,8 % sobre texto limpio. El autor recomienda desactivar el modo de razonamiento de Qwen3 mediante el prefijo de asistente con etiquetas think vacias, usar decodificacion determinista (`temperature = 0.0`, `top_k = 1`) y habilitar reutilizacion de prefijo KV y busqueda n-grama simple en `llama-server`.

## Capacidades

- Eliminacion de muletillas densas, tartamudeos y repeticiones del habla, preservando el significado y el tono originales.
- Resolucion de autocorrecciones habladas a mitad de frase, incluyendo fechas, numeros y elecciones tecnicas.
- Recuperacion de alta precision de terminos tecnicos y homofonos bilingues zh/en en vocabulario de desarrollo (`TypeScript`, `MySQL`, `Redis`, `LoRA`, `Nginx`, `Prometheus`, `Kubernetes`, `gRPC`, etc.).
- Restauracion de puntuacion en texto dictado.
- Comportamiento estricto de no-chatbot: preservacion literal de numeros, unidades, identificadores de codigo y entradas ya limpias (99,8 % de fidelidad de no-operacion).
- Soporte bilingue chino-ingles para dictado y transcripcion.
- Generacion de texto conversacional (pipeline `text-generation`), aunque orientada al post-procesamiento del habla.
- No se documenta soporte explicito de tool calling, function calling, agentes o multi-step reasoning.
- No se documenta soporte de vision ni audio directo: el modelo opera sobre texto transcrito.

## Casos de uso

- Post-procesamiento de dictado por voz en chino: integrar el modelo como etapa final del pipeline ASR en una aplicacion de escritorio para eliminar muletillas, corregir puntuacion y resolver autocorrecciones habladas antes de mostrar el texto al usuario.
- Entornos de desarrollo sin conexion: al distribuirse en GGUF y con `tokenizer.json` incluido, permite correccion de transcripciones en maquinas sin acceso a la nube, con una latencia P50 de unos 249 ms en Apple Silicon.
- Dictado de documentacion tecnica bilingue zh/en: la recuperacion de vocabulario de desarrollador (`Kubernetes`, `gRPC`, `Redis`, etc.) reduce errores de transcripcion en notas de arquitectura e issues.
- Correccion de actas y reuniones transcritas: eliminar tartamudeos y resolver autocorrecciones sobre fechas y cifras antes de almacenar o indexar la transcripcion.
- Pipelines de accesibilidad: aplicar el modelo a la salida de sistemas de reconocimiento de voz para usuarios con habla disfluente, limpiando repeticiones sin alterar numeros ni unidades.
- Evaluacion de calidad ASR: utilizarlo como capa de guardrail para medir y reducir el CER de un sistema ASR (el autor reporta una reduccion relativa del 75,6 % en CER protegido sobre su conjunto de prueba).

## Benchmarks y rendimiento

| Metrica | Resultado (v3 Q6_K) | Conjunto / notas |
|---|---|---|
| CER protegido (Guarded CER) | 3,38 % | Conjunto de prueba retenido V3 de 1.500 filas, con guardrail de VoxDock; -75,6 % relativo frente a ASR bruto |
| Precision en autocorreccion | 100,0 % | Conjunto de prueba retenido V3 |
| Preservacion en texto limpio (no-op) | 99,8 % | Conjunto de prueba retenido V3 |
| Tiempo de carga del modelo | ~350 ms | Apple Silicon, Metal, `llama-server` con FlashAttention, reutilizacion de prefijo KV y busqueda n-grama |
| Latencia P50 en caliente | ~249 ms (primera llamada ~318 ms) | Apple Silicon, Metal, `llama-server` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para el fichero Q6_K (el repositorio completo ocupa 1,4 GB); la memoria real dependera de la longitud de contexto y del backend.
- GPU recomendadas: no se especifican GPU de servidor; el autor reporta pruebas en Apple Silicon con Metal.
- Cabe en GPU de consumo: si, dado el tamano de ~1,3 GB en Q6_K, es apto para GPU de consumo y para ejecucion en CPU; no se detallan modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: `llama-server` (mencionado por el autor con FlashAttention, reutilizacion de prefijo KV y busqueda n-grama simple); al ser GGUF, es compatible con backends GGUF como llama.cpp. No se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput estimados: carga ~350 ms y latencia P50 en caliente ~249 ms en Apple Silicon con Metal; no se reporta throughput (tokens/s).
- Parametros de inferencia recomendados: `temperature = 0.0`, `top_k = 1`, `cache_prompt = true`, `--cache-reuse 32` y `--spec-type ngram-simple`.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada mas alla del modelo base.

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| VoxDock-Polish-Qwen3-1.7B-GGUF | 1.720.574.976 | no disponible | Apache-2.0 | Post-procesamiento ASR y dictado zh/en | Hugging Face (GGUF) |
| Qwen/Qwen3-1.7B | 1.720.574.976 | no disponible | Apache-2.0 | Modelo base generalista | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en chino e ingles; no se documenta soporte para otros idiomas, incluido el espanol.
- No se documenta la longitud de contexto soportada, lo que impide planificar entradas largas sin pruebas previas.
- El comportamiento deseado depende de una configuracion de inferencia concreta (decodificacion determinista y desactivacion del modo de razonamiento de Qwen3); usar otros parametros puede degradar la fidelidad de no-operacion.
- Los resultados reportados (CER 3,38 %, 100 % de autocorreccion, 99,8 % de no-op) provienen del conjunto de prueba del propio autor; no hay validacion independiente.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo de generacion de texto, conviene aplicar guardrails propios en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin adopcion publica registrada.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-1.7B.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/ssshier/VoxDock-Polish-Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
