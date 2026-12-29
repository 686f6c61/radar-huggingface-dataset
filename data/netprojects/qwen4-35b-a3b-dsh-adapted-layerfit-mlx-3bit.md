# netprojects/Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-3bit

## Resumen

`netprojects/Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-3bit` es una cuantizacion de 3 bits en formato MLX del modelo Qwen4-35B-A3B con el adaptador `dsh` de Harness Hub ya fusionado en los pesos, pensada para ejecutarse en Apple Silicon. Lo publica NetProjects el 29 de diciembre de 2026, partiendo de `harness-hub/Qwen4-35B-A3B-dsh-adapted`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`. No requiere cargar un adaptador separado: los pesos ocupan 30,9 GB en el repositorio.

El adaptador original afina el modelo para funcionar como motor de DeepSeek Harness (`dsh`) en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`), reduciendo el numero de tokens de salida y de llamadas a herramientas por intento resuelto. Esta build mantiene las capacidades de texto, entrada de imagen, tool calling y la cabeza MTP del modelo base, y segun el autor reproduce el siguiente token del modelo BF16 fusionado en el 85,3 % de las posiciones de texto y codigo y en el 89,1 % de las respuestas de chat.

Su relevancia practica es que permite ejecutar un modelo MoE de 35B parametros (con 3B activos, segun el identificador) en Macs con memoria unificada, con una receta de cuantizacion que conserva en 8 bits las rutas siempre activas y degrada a 3 bits solo a los expertos enrutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer con atencion y atencion lineal, expertos compartidos, hyper-connections) |
| Parametros totales | 35B (segun identificador; recuento de parametros sin verificar) |
| Parametros activos | 3B (segun identificador; recuento de parametros sin verificar) |
| Longitud de contexto | 262.144 tokens (segun la configuracion de ejemplo de dsh); no hay ficha formal del contexto maximo |
| Tipos de cuantizacion | 3 bits en expertos enrutados; 4 a 8 bits en atencion y atencion lineal segun capa; 8 bits en expertos compartidos y hyper-connections; tabla n-gram de 12,8 GB en 4 bits (mapeable en memoria) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Qwen4 con rutas de atencion estandar y atencion lineal, expertos compartidos siempre activos y hyper-connections, mas una cabeza MTP (multi-token prediction) que se conserva en esta build. Sobre el modelo BF16 se fusiono el adaptador `dsh` de Harness Hub (revision `fba17da0`), entrenado para el harness DeepSeek (`dsh`) en los niveles `low`, `high` y `xhigh`, con la busqueda y descarga web desactivadas durante el entrenamiento. No se detalla la composicion del dataset de entrenamiento ni el numero de tokens, ni se menciona RLHF o DPO.

La cuantizacion usa la receta LayerFit de NetProjects: asigna mas bits a las rutas que la sensibilidad medida considera criticas (expertos compartidos y hyper-connections a 8 bits, atencion y atencion lineal a 4-8 bits por capa) y baja los expertos enrutados a 3 bits. La tabla n-gram de 12,8 GB se guarda a 4 bits y puede mapearse en memoria. Segun el autor, frente a los pesos BF16 fusionados mantiene el 85,3 % de siguiente token identico en 7.488 posiciones de texto y codigo (KL medio top-64 de 0,105) y el 89,1 % en 451 posiciones de chat (KL 0,135). En GSM8K con razonamiento desactivado acierta 48 de 50 preguntas.

## Capacidades

- Generacion de texto y codigo multilingue, con la limitacion de que la lista de idiomas no esta documentada.
- Entrada de imagen (pipeline `image-text-to-text`; el autor confirma que se probo una pregunta sobre imagen).
- Tool calling / function calling estructurado (se probo una llamada estructurada y el uso de su resultado en el servidor oMLX).
- Modo de razonamiento con esfuerzos `low`, `high` y `xhigh` seleccionables por peticion o como valor por defecto.
- Compatibilidad con el harness de agentes DeepSeek Harness (`dsh`) en modo headless, con contexto configurado de 262.144 tokens y salida maxima de 65.536.
- Cabeza MTP incluida en los pesos.
- Razonamiento matematico basico (48/50 en GSM8K sin modo thinking).

## Casos de uso

- Agentes de codigo sobre repositorios: usar el modelo como backend de `dsh headless` con `reasoning_effort: high` permite resolver tareas de edicion de codigo con menos tokens de salida y menos llamadas a herramientas que el modelo base, segun las mediciones de Harness Hub.
- Asistentes de terminal automatizados: la adaptacion reduce entre un 33 % y un 41 % los tokens de salida por intento resuelto a `low` y `high` en Terminal-Bench 2.1, lo que abarata tareas repetitivas de shell en un Mac.
- Desarrollo con contexto largo en local: con 262.144 tokens de ventana configurada se pueden cargar ficheros completos o historiales de conversacion extensos en una maquina Apple Silicon con memoria unificada suficiente.
- Asistente multimodal de documentacion tecnica: al aceptar imagen y texto, sirve para preguntar sobre capturas de pantalla de errores o diagramas de arquitectura junto con el codigo.
- Procesamiento por lotes sin conexion: el runner `run_qwen4.py` permite ejecuciones offline (`HF_HUB_OFFLINE=1`) para evaluar prompts o generar respuestas sin servidor.
- Prototipado de flujos con herramientas: la verificacion de tool calling y del uso del resultado permite montar pipelines de agente con una sola llamada y su respuesta en local.
- Maquetacion de respuestas estructuradas: la dependencia de `xgrammar` en el entorno de ejecucion indica soporte de generacion restringida por gramatica, util para salidas JSON o formatos fijos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo publica pruebas de fidelidad de la cuantizacion frente al BF16 fusionado:

| Test | Tamano | Resultado | KL medio (top-64) |
|---|---|---|---|
| Texto y codigo plano (24 ventanas) | 7.488 posiciones | 85,3 % mismo siguiente token | 0,105 |
| Respuestas de chat (12 prompts) | 451 posiciones | 89,1 % mismo siguiente token | 0,135 |
| Matematicas (GSM8K, thinking off) | 50 preguntas | 48 correctas | no disponible |

Resultados reportados por Harness Hub para el modelo **sin cuantizar**, no para esta build (medidos con dsh 0.2.2-rc.1):

| Metrica | `low` | `high` | `xhigh` |
|---|---|---|---|
| Reduccion de tokens de salida por intento resuelto (Terminal-Bench 2.1 y SWE-bench Pro, 51 tareas mas dificiles) | 33-41 % | 33-41 % | ~10 % |
| Reduccion de llamadas a herramientas por intento resuelto | 11-24 % | 11-24 % | 11-24 % |
| Variacion de exactitud en SWE-bench Pro | -7,3 puntos (IC 95 %: -14,7 a -0,7) | sin cambio significativo | sin cambio significativo |
| Variacion de exactitud en Terminal-Bench 2.1 | sin cambio significativo | sin cambio significativo | -6,1 puntos (IC 95 %: -11,3 a -0,8) |

## Requisitos de hardware

- Tamano de pesos: 30,9 GB en el repositorio; la tabla n-gram de 12,8 GB va a 4 bits y puede mapearse en memoria, lo que reduce la presion de RAM al cargar.
- Ejecucion en Apple Silicon mediante el runtime Qwen4 de la instalacion Homebrew de oMLX, probado con oMLX 0.8.7.
- No hay datos de VRAM para GPU NVIDIA ni de despliegue en vLLM, llama.cpp, Ollama o TGI; el formato MLX y las capas personalizadas de Qwen4 limitan en la practica el despliegue a Apple Silicon con oMLX.
- Para Macs con menos memoria unificada, el autor indica los ajustes `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled`, y recomienda reducir `contextWindow` (el ejemplo usa 262.144 tokens, que exige mas memoria).
- Dependencias del runner offline: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`; el cliente `dsh` requiere Node 24.9 o posterior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-3bit (esta build) | 35B totales / 3B activos (segun identificador) | 262.144 en configuracion dsh | LayerFit MLX 3 bits (mixta, 3-8 bits) | Apache 2.0 | safetensors MLX |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit | 35B totales / 3B activos (segun identificador) | no disponible | misma receta LayerFit MLX 3 bits | Apache 2.0 (segun origen del proyecto) | safetensors MLX |
| harness-hub/Qwen4-35B-A3B-dsh-adapted | 35B totales / 3B activos (segun identificador) | no disponible | BF16 con adaptador `dsh` | no disponible en la informacion | safetensors |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (segun identificador) | no disponible | BF16 | no disponible en la informacion | safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes salvo las pruebas de fidelidad del autor y las cifras de ahorro de tokens de Harness Hub citadas arriba.

## Limitaciones y advertencias

- Las cifras de ahorro de tokens y de variacion de exactitud son mediciones de Harness Hub sobre el modelo sin cuantizar con dsh 0.2.2-rc.1, no de esta build cuantizada; el autor lo advierte explicitamente.
- La cuantizacion de 3 bits introduce degradacion medible: el 14,7 % de las posiciones de texto y codigo y el 10,9 % de las de chat no coinciden con el siguiente token del BF16. El KL medio top-64 (0,105 y 0,135) no es comparable con el KL publicado en la pagina GGUF.
- El test de matematicas tiene solo 50 preguntas; el propio autor indica que una diferencia de una o dos no es significativa.
- La adaptacion empeora la exactitud en dos de los seis ajustes medidos: SWE-bench Pro a `low` (-7,3 puntos) y Terminal-Bench 2.1 a `xhigh` (-6,1 puntos), con intervalos que no incluyen cero.
- Durante el entrenamiento del adaptador la busqueda y descarga web estaban desactivadas; la guia de dsh tambien las desactiva (`search: false, fetch: false`). Activarlas sale de la distribucion de entrenamiento.
- La plantilla de chat de Qwen4 espera el prompt de sistema como mensaje `system`, de ahi `supportsDeveloperRole: false` en la configuracion de dsh.
- No hay informacion sobre sesgos, composicion del dataset ni idiomas soportados; la lista de idiomas aparece como no disponible en la ficha de Hugging Face.
- El modelo depende de un runtime especifico (runtime Qwen4 en oMLX), no del ecosistema MLX estandar de transformers; no se documenta compatibilidad con llama.cpp, vLLM u Ollama.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente fuera del autor.
- Licencia Apache 2.0 declarada; no se han documentado restricciones adicionales de uso comercial, pero conviene revisar el fichero `LICENSE` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-3bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted
- Resultados del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted#results
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build hermana sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Receta de cuantizacion LayerFit: https://github.com/internet-projects/layerfit
- Runtime oMLX: https://github.com/jundot/omlx
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Paquete DeepSeek Harness: https://www.npmjs.com/package/@deepseek-ai/dsh
- Sitio del autor: https://netprojects.com
