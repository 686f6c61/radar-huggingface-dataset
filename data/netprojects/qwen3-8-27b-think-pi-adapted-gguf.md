# netprojects/Qwen3.8-27B-think-pi-adapted-GGUF

## Resumen
Qwen3.8-27B-think-pi-adapted-GGUF es una coleccion de cuantizaciones en formato GGUF de un adaptador LoRA fusionado sobre Qwen3.8-27B, preparada por el usuario netprojects a partir del checkpoint publicado por harness-hub. El adaptador original se entreno mediante aprendizaje por refuerzo (AsyncGRPO con TRL) dentro del agente de programacion pi, con el modo de razonamiento activado, esfuerzo xhigh y un limite de salida de 32.768 tokens. El resultado es un modelo orientado a flujos de trabajo de agentes de codigo que mantiene la capa MTP (multi-token prediction) de Qwen y admite entrada de imagenes mediante un proyector mmproj. La relevancia de esta publicacion radica en que ofrece archivos listos para ejecutar en llama.cpp, LM Studio y Ollama sin necesidad de aplicar el adaptador en tiempo de carga, segmentados por memoria disponible (32 GB, 48 GB, etc.) y acompanados de metricas de divergencia KL frente a los pesos BF16 originales.

Las variantes GGUF mantienen el rango de parametros de ~27.320.697.856 del modelo base (unos 27,3 mil millones de parametros totales) y estan etiquetadas como `image-text-to-text`, conservando capacidades de razonamiento y decodificacion especulativa via la capa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con soporte de capa MTP (multi-token prediction) y proyector multimodal; arquitectura exacta no detallada en la ficha |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada por el fabricante; el ejemplo de despliegue usa `-c 131072` (128K) |
| Tipos de cuantizacion | GGUF: Q6_K (22,4 GB, recomendada), Q5_K_S (19,0 GB), Q4_K_M (16,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien hay builds MLX 4/6/8-bit en repositorios separados |

## Arquitectura y entrenamiento
El adaptador `think-pi` fue entrenado por harness-hub con aprendizaje por refuerzo (AsyncGRPO en TRL) dentro del agente pi de earendil-works, con el razonamiento activado a esfuerzo xhigh y un tope de 32.768 tokens de salida. Se publico el checkpoint del paso 90 seleccionado entre los pasos 70, 90, 120 y 150. Esta variante corresponde al hermano "thinking-on" de `Qwen3.8-27B-pi-adapted`. Posteriormente, netprojects fusiono el adaptador sobre Qwen3.8-27B (revision 3756181 + adaptador revision c85fad6) y lo convirtio a GGUF mediante llama-quantize. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

Cada archivo GGUF conserva la capa MTP del modelo Qwen, habilitada en llama-server con `--spec-type draft-mtp` para decodificacion especulativa. El proyector multimodal `mmproj-Qwen3.8-27B-think-pi-F16.gguf` (0,9 GB) anade entrada de imagen. Las cuantizaciones se midieron con KL divergence frente a BF16 en 12 prompts cortos de chat (ventana de 5×256 tokens): Q6_K con KLD 0,0070 (98,6% same-next-token), Q5_K_S con 0,0074 (97,3%) y Q4_K_M con 0,0391 (94,2%).

## Capacidades
- Generacion de texto, razonamiento y codigo orientado a agentes (etiquetas think soportadas por el modelo original, entrenado con thinking on).
- Entrada de imagenes via proyector mmproj (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling a traves de la API compatible con OpenAI Chat Completions que expone llama-server.
- Flujos agente multi-paso (coding agent) integrados con pi; el ejemplo oficial muestra la resolucion de bugs en tests.
- Decodificacion especulativa mediante capa MTP (multi-token prediction).
- No se documentan capacidades de audio.

## Casos de uso
- Agentes de programacion locales: llama-server en modo `--jinja` con `enable_thinking` y pi como frontend permite resolver tareas de depuracion y pruebas de forma autonoma, con un tope de 32.768 tokens de salida adecuado para razonamientos largos.
- Reparacion de codigo en CI/CD: integracion a traves de la API OpenAI-compatible de llama-server para ejecutar tareas de SWE-bench-style en pipelines locales, con opcion de desactivar imagenes si solo se procesa codigo.
- Asistentes de terminal (Terminal-Bench): con 128K de contexto configurado y decodificacion MTP, el modelo puede gestionar tareas largas en entornos de shell de forma local en equipos de 48 GB.
- Analisis de capturas de pantalla e imagenes en tareas de programacion: el proyector mmproj F16 (0,9 GB) permite pasar capturas de UI o diagramas junto a las instrucciones de codigo.
- Despliegue en estaciones de trabajo modestas: la variante Q4_K_M (16,8 GB) y Q5_K_S (19,0 GB) encajan en GPUs consumer con 24 GB de VRAM para uso off-line con privacidad de datos.
- Evaluacion y comparacion de adaptadores de agentes: las metricas KL frente a BF16 permiten decidir el nivel de cuantizacion segun tolerancia a perdida de calidad en entornos de investigacion.
- Portabilidad entre plataformas: los archivos GGUF funcionan en llama.cpp, LM Studio y Ollama; para macOS existe ademas builds MLX 4/6/8-bit.

## Benchmarks y rendimiento
Los resultados publicados por harness-hub para el adaptador original (pi, thinking on, un intento por tarea) son:

| Benchmark | Qwen3.8-27B (thinking) | pi-adapted (thinking) | think-pi |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 74,5% | 74,5% | 76,5% |
| Terminal-Bench 2.1 (87 tareas) | 60,9% | 59,8% | 57,5% |

Segun harness-hub, las diferencias de puntuacion no son significativas y los tres modelos estan al mismo nivel; la mejora del adaptador think-pi se refleja en una reduccion de aproximadamente el 42% en tokens de salida (media) en SWE-bench Pro y del 35% (mediana) en Terminal-Bench 2.1 respecto a pi-adapted con thinking on. No hay benchmarks publicados especificamente para los archivos GGUF cuantizados.

## Requisitos de hardware
- Recomendaciones oficiales por memoria (RAM unificada en Mac o VRAM en PC): 32 GB para Q5_K_S (19,0 GB); 48 GB para Q6_K (22,4 GB, recomendada); Q4_K_M (16,8 GB) permite configuraciones mas ajustadas aunque el autor no da un objetivo de memoria explicito.
- Proyector de imagen adicional: mmproj-Qwen3.8-27B-think-pi-F16.gguf (0,9 GB) a sumar si se requiere vision.
- Contexto: el ejemplo usa `-c 131072`; reducir `-c` para ahorrar memoria.
- Opciones de despliegue: llama-server (con `--jinja` y `--spec-type draft-mtp`), LM Studio, Ollama y builds MLX 4/6/8-bit para macOS.
- No se han publicado cifras de latencia ni throughput en la informacion disponible.
- En GPUs consumer de 24 GB solo cabe con cuantizaciones Q4_K_M/Q5_K_S y contextos reducidos; no hay datos oficiales de encaje para GPUs concretas (A100, H100, RTX 4090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27,3B | no disponible | SWE-bench Pro 74,5%; Terminal-Bench 2.1 60,9% | apache-2.0 | HF |
| Qwen3.8-27B-pi-adapted | 27,3B (adaptador sobre base) | no disponible | SWE-bench Pro 74,5%; Terminal-Bench 2.1 59,8% | apache-2.0 | HF |
| Qwen3.8-27B-think-pi-adapted (este) | 27,3B | no disponible (ejemplo con 128K) | SWE-bench Pro 76,5%; Terminal-Bench 2.1 57,5% | apache-2.0 | HF + GGUF + MLX |

## Limitaciones y advertencias
- El adaptador se entreno y evaluo a traves de la API Chat Completions, no de la Responses API; usar `"api": "openai-completions"` en la configuracion de pi.
- Mantener el modo de razonamiento activado y un `maxTokens` de 32768 para no truncar razonamientos largos.
- Las diferencias de puntuacion entre los tres modelos publicados no son estadisticamente significativas segun harness-hub, por lo que la principal ventaja es la eficiencia en tokens de salida, no el rendimiento bruto.
- Las mediciones de KL de las cuantizaciones son de muestra pequena (12 prompts cortos, 5 ventanas de 256 tokens) y no garantizan el comportamiento en contextos largos o tareas complejas.
- No se detallan idiomas soportados ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion no evaluado especificamente para el adaptador; el modelo base Qwen puede presentar los sesgos propios de los LLM.
- Licencia Apache 2.0, compatible con uso comercial, aunque se recomienda verificar los terminos del proyecto pi y del modelo base.
- El despliegue con MTP y contexto 128K exige memoria considerable; sin `--spec-type draft-mtp` la decodificacion es mas lenta.

## Enlaces
- Hugging Face GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de pi: https://github.com/earendil-works/pi
- Archivo Q6_K: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF/blob/main/Qwen3.8-27B-think-pi-Q6_K.gguf
- Archivo Q5_K_S: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF/blob/main/Qwen3.8-27B-think-pi-Q5_K_S.gguf
- Archivo Q4_K_M: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF/blob/main/Qwen3.8-27B-think-pi-Q4_K_M.gguf
- Proyector mmproj F16: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF/blob/main/mmproj-Qwen3.8-27B-think-pi-F16.gguf
- MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit
- MLX 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- MLX 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
