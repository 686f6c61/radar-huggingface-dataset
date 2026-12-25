# netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit

## Resumen

Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen4 35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos) con el adaptador omp de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 25 de diciembre de 2026, orientado a Apple Silicon y al agente de programación oh-my-pi (omp). El adaptador ajusta el modelo base para funcionar como motor de omp en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`), de modo que no hace falta cargar un adaptador separado.

La receta LayerFit asigna precisión de forma no uniforme según la sensibilidad medida por capa: los expertos enrutados quedan en 3 bits, las rutas siempre activas (expertos compartidos e hiperconexiones) en 8 bits, la atención y la atención lineal entre 4 y 8 bits según la capa, y la tabla n-gram de 12,8 GB en 4 bits con posibilidad de mapeo en memoria. El repositorio ocupa 30,9 GB. Incluye entrada de texto e imagen, tool calling y la cabeza MTP.

Es relevante porque demuestra una vía práctica para ejecutar un MoE de 35B con adaptación a agente en Macs de memoria unificada, manteniendo una fidelidad razonable frente a los pesos BF16 fusionados (85,6 % de coincidencia top-1 en texto y código, 88,5 % en respuestas de chat). No obstante, se trata de un build de terceros con 0 descargas y 0 likes en el momento de la consulta, y sus cifras de rendimiento proceden del modelo sin cuantizar, no de este artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, `qwen4_moe`), con atención, atención lineal, expertos compartidos, hiperconexiones y cabeza MTP |
| Parametros totales | 35B (según el nombre del modelo; el recuento no está verificado) |
| Parametros activos | 3B (denominación A3B; no verificado) |
| Longitud de contexto | 131.072 tokens (según la configuración recomendada de omp); 65.536 tokens de salida máximos |
| Tipos de cuantizacion | 3 bits en expertos enrutados; 4 a 8 bits en atención y atención lineal por capa; 8 bits en expertos compartidos e hiperconexiones; 4 bits en la tabla n-gram |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), 30,9 GB en total |

## Arquitectura y entrenamiento

El modelo base es Qwen4 35B A3B, un transformer disperso de tipo mezcla de expertos con rutas de atención estándar y atención lineal, expertos compartidos siempre activos e hiperconexiones, más una cabeza de predicción multi-token (MTP). El adaptador omp de Harness Hub (revisión `7a7e860f`) se fusionó sobre los pesos BF16 de Qwen4 (revisión `e45bb952`, con pesos MTP actualizados) mediante W + (alpha/r)·B·A en float32 en las 40 proyecciones de atención que entrena.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cuantización LayerFit es la innovación técnica principal: selecciona el número de bits por capa según su sensibilidad medida, reservando 3 bits para los expertos enrutados (mayor volumen de parámetros) y 8 bits para las rutas siempre activas, lo que prioriza la fidelidad en las componentes que se ejecutan en cada token. La tabla n-gram de 12,8 GB en 4 bits puede mapearse en memoria.

## Capacidades

- Generación de texto y razonamiento en tres niveles de esfuerzo configurable (`low`, `high`, `xhigh`) mediante `chat_template_kwargs.reasoning_effort`.
- Entrada de imagen (pipeline `image-text-to-text`; el autor confirma que se ha probado una pregunta sobre imagen).
- Tool calling y uso del resultado de la herramienta, con conjunto de herramientas read, bash, edit, write, grep y glob.
- Uso como agente de programación multi-paso dentro de oh-my-pi (omp), con reproducción del contenido de razonamiento entre turnos (`replayReasoningContent: true`).
- Cabeza MTP incluida, apta para decodificación especulativa.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ahorro de tokens de salida por intento resuelto: 21 a 42 % menos en SWE-bench Pro y hasta un 49 % menos en Terminal-Bench 2.1 (cifras del modelo sin cuantizar, según Harness Hub).

## Casos de uso

- Agente de programación local en Mac: servir el modelo con oMLX y conectarlo a omp con `contextWindow: 131072` y `maxTokens: 65536` para tareas de lectura, edición y ejecución de código en el repositorio local sin salida a la nube.
- Reparación de errores y tareas de SWE-bench Pro en local: el adaptador reduce un 21-42 % los tokens de salida por intento resuelto en las 51 tareas más difíciles, lo que abarata y acelera iteraciones de agente sobre repositorios reales.
- Automatización de terminal (Terminal-Bench 2.1): con esfuerzo `low` o `high` se obtiene hasta un 49 % menos de tokens de salida en tareas de línea de comandos, adecuado para scripts de administración y pipelines de shell.
- Asistencia sobre capturas o diagramas de arquitectura: la entrada de imagen permite pasar diagramas de flujo o capturas de error a un agente que después ejecuta comandos o edita ficheros.
- Ejecución de agentes con herramientas en equipos pequeños: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX vuelcan parte de los pesos a SSD para Macs con menos memoria unificada.
- Evaluación y benchmarking de adaptadores de agente: al estar disponibles builds equivalentes en 4 bits MLX y GGUF (y con adaptadores pi y OpenCode), sirve para comparar recetas de cuantización y adaptación con la misma base.

## Benchmarks y rendimiento

Resultados del adaptador sobre el modelo sin cuantizar, reportados por Harness Hub (no son mediciones de este build):

| Benchmark | Esfuerzo | Resultado frente al base |
|---|---|---|
| SWE-bench Pro (51 tareas más difíciles) | Todos | 21-42 % menos tokens de salida por intento resuelto |
| Terminal-Bench 2.1 | low | 39 % menos tokens de salida |
| Terminal-Bench 2.1 | high | 49 % menos tokens de salida; -5,7 puntos de precisión (IC 95 %: -11,0 a -0,2) |
| Terminal-Bench 2.1 | xhigh | Aproximadamente igual en tokens de salida |
| SWE-bench Pro | xhigh | -5,2 puntos de precisión (IC 95 %: -11,1 a 0,0) |

Fidelidad de esta cuantización de 3 bits frente a los pesos BF16 fusionados (mismos token ids):

| Conjunto de prueba | Posiciones | Coincidencia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 85,6 % | 0,104 |
| Respuestas de chat (12 prompts) | 451 | 88,5 % | 0,146 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada estimada: 30,9 GB de pesos; con el runtime y la caché KV para 131.072 tokens la cifra real será superior, por lo que se necesita un Mac con al menos 64 GB de memoria unificada para contexto largo.
- GPU: Apple Silicon exclusivamente (el formato MLX no se ejecuta en GPU NVIDIA). No se han probado en A100, H100 ni RTX 4090.
- En Macs con menos memoria: oMLX admite `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` para descargar parte de los pesos a SSD.
- Despliegue: runtime Qwen4 de la instalación de oMLX vía Homebrew (probado con oMLX 0.8.7), servidor `omlx serve` con API compatible OpenAI, o el runner offline incluido `run_qwen4.py`. No hay build GGUF en este repositorio; el autor publica uno aparte (`netprojects/Qwen4-35B-A3B-omp-adapted-GGUF`) para llama.cpp.
- Dependencias del runner offline: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit (este) | 35B totales / 3B activos | 131.072 (config. omp) | 3 bits mixto MLX, 30,9 GB | Apache 2.0 | HF, 0 descargas |
| Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit | 35B totales / 3B activos | No disponible | 4 bits mixto MLX | Apache 2.0 | Enlace del autor |
| Qwen4-35B-A3B-omp-adapted-GGUF | 35B totales / 3B activos | No disponible | GGUF | Apache 2.0 | Enlace del autor, para llama.cpp |
| Qwen4-35B-A3B-omp-adapted (BF16, sin cuantizar) | 35B totales / 3B activos | No disponible | BF16 | Apache 2.0 | harness-hub |

No se han proporcionado datos de modelos comparables de otros fabricantes.

## Limitaciones y advertencias

- La cuantización de 3 bits introduce degradación medible: 85,6 % de coincidencia top-1 en texto y código y 88,5 % en chat frente al BF16 fusionado; el riesgo de alucinación y de errores de formato en tool calling aumenta respecto a los builds de 4 bits o BF16.
- El adaptador reduce la precisión en dos de los seis ajustes evaluados: Terminal-Bench 2.1 en `high` (-5,7 puntos) y SWE-bench Pro en `xhigh` (-5,2 puntos). No es una mejora uniforme.
- Las cifras de rendimiento del adaptador se midieron con omp 19.3.0 sobre el modelo sin cuantizar; no hay mediciones de este build de 3 bits.
- Formato MLX: solo Apple Silicon. No es desplegable en GPU NVIDIA ni con vLLM, TGI o llama.cpp.
- Requiere la versión de runtime con soporte de Qwen4 de oMLX (probado con 0.8.7); versiones más antiguas pueden no cargar el modelo.
- El repositorio no declara idiomas soportados, por lo que el rendimiento multilingüe no está verificado.
- El alcance del recuento de parámetros no está verificado y la ficha procede de un autor con 0 descargas y 0 likes; conviene validar el artefacto antes de usarlo en producción.
- Las capacidades de imagen se han probado con una sola pregunta en el build, no de forma exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente oh-my-pi: https://github.com/can1357/oh-my-pi
- Runtime oMLX: https://github.com/jundot/omlx
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF
- Build pi adapted MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Build pi adapted GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Build OpenCode adapted MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Build OpenCode adapted GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Web del autor: https://netprojects.com
