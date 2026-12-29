# netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit

## Resumen

netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen4-35B-A3B, con el adaptador LoRA de Harness Hub para el agente de codigos oh-my-pi (`omp`) ya fusionado en los pesos. Lo publica NetProjects el 25 de diciembre de 2026 y esta pensado exclusivamente para Apple Silicon: el repositorio ocupa 35,2 GB y no necesita cargar ningun adaptador por separado. Se distribuye bajo licencia Apache 2.0.

El modelo hereda del base Qwen4-35B-A3B un diseno MoE (35B de parametros totales, A3B de activos), vision (pipeline image-text-to-text), tool calling y una cabeza MTP, con una ventana de contexto que el autor configura en 131.072 tokens en el ejemplo de despliegue con omp. El adaptador de Harness Hub ajusta el comportamiento como agente de programacion en tres niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`) y reduce el numero de tokens de salida por intento resuelto entre un 21 % y un 42 % en SWE-bench Pro, a costa de perder entre 5,2 y 5,7 puntos en dos de las seis configuraciones evaluadas.

La relevancia practica esta en la receta LayerFit de NetProjects: aplica 8 bits a los caminos siempre activos (atencion, atencion lineal, expertos compartidos y hyper-connections) y 4 bits a los expertos enrutados y a la tabla de n-gramas de 12,8 GB, que puede mapearse en memoria. Esta publicacion concreta (67 descargas, 0 likes) solo se ejecuta con el runtime Qwen4 de oMLX y un runner offline incluido, no con llama.cpp ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal, expertos compartidos, hyper-connections, cabeza MTP y n-gramas; modalidad texto e imagen |
| Parametros totales | 35B segun el identificador del modelo (recuento no verificado) |
| Parametros activos | 3B segun el identificador del modelo (A3B); no disponible detalle oficial |
| Longitud de contexto | 131.072 tokens (valor configurado en `models.yml` de omp) |
| Tipos de cuantizacion | MLX 4 bits con LayerFit: 8 bits en atencion, atencion lineal, expertos compartidos y hyper-connections; 4 bits en expertos enrutados y tabla de n-gramas (12,8 GB, mapeable); otras builds del autor en 2,5, 3, 5, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 35,2 GB |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo MoE con atencion estandar y atencion lineal, expertos compartidos, hyper-connections, una cabeza MTP (multi-token prediction) y una tabla de n-gramas de 12,8 GB que se puede mapear en memoria. La cuantizacion LayerFit de NetProjects mantiene en 8 bits los modulos siempre activos (lo que afecta a todos los tokens por capa) y baja a 4 bits los expertos enrutados y la tabla de n-gramas, donde la sensibilidad medida es menor, para reducir el peso final sin degradar atencion ni expertos compartidos.

Sobre los pesos BF16 de Qwen4 (revision `e45bb952`, con los pesos MTP actualizados) se fusiono el adaptador LoRA de Harness Hub (revision `7a7e860f`) mediante `W + (alpha/r)·B·A` en float32, en las 40 proyecciones de atencion que entrena. El adaptador se entreno para el agente omp en esfuerzos `low`, `high` y `xhigh`. La evaluacion de fidelidad reportada por el autor frente al modelo fusionado BF16 es: 90,1 % de acuerdo top-1 y KL media de 0,043 (top-64) en texto y codigo (7.488 posiciones, 24 ventanas), y 92,9 % de acuerdo top-1 y KL media de 0,075 en respuestas de chat (451 posiciones, 12 prompts). No se detalla el volumen ni la composicion del dataset de entrenamiento del adaptador ni el del modelo base.

## Capacidades

- Generacion de texto, razonamiento y codigo en un agente de programacion (omp) con niveles de esfuerzo `low`, `high` y `xhigh`.
- Entrada de imagen junto con texto (pipeline image-text-to-text), verificado por el autor con una pregunta sobre una imagen.
- Tool calling y uso del resultado de la herramienta, verificado en el servidor oMLX; el autor indica que el paquete soporta la llamada estructurada y la posterior utilizacion de la salida.
- Ejecucion de herramientas de agente: el ejemplo con omp activa `read`, `bash`, `edit`, `write`, `grep` y `glob`.
- Etiquetas think: el adaptador se entreno con reenvio del contenido de razonamiento entre turnos (`replayReasoningContent: true`) y el servidor propaga los niveles de esfuerzo al chat template.
- Cabeza MTP incluida en los pesos.
- Multilingue: no disponible (los idiomas del modelo no estan indicados).

## Casos de uso

- Asistente de programacion local en Mac: configurar `omlx serve` con el modelo y `omp --provider local` permite usar un agente de codigo sin conexion a la nube, con las herramientas de edicion de ficheros y bash del agente y el adaptador ya calibrado para ese bucle.
- Reparacion de incidencias en repositorios: el adaptador reduce entre un 21 % y un 42 % los tokens de salida por intento resuelto en SWE-bench Pro, lo que abarata y acelera cada bucle de edicion y test en un runner de CI local.
- Automatizacion de terminal: el modelo esta ajustado para Terminal-Bench 2.1 con las herramientas `read` y `bash`, lo que permite cadenas de comandos verificables y con menos tokens por tarea en esfuerzo `low`.
- Revision de capturas y diagramas: al aceptar imagen como entrada, sirve para consultas de codigo a partir de pantallazos de error, salidas de consola o esquemas de arquitectura.
- Generacion estructurada con tool calling: la integracion de `xgrammar` en las dependencias del runner habilita salidas con esquema fijo para pipelines que consumen JSON o llamadas a herramientas.
- Despliegue en equipos de memoria reducida: la tabla de n-gramas es mapeable y oMLX ofrece `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` para Macs con menos memoria, manteniendo el mismo modelo adaptado.
- Prototipado de agentes con razonamiento en tres niveles: al poder fijar `reasoning_effort` por defecto o por peticion, se puede medir coste y precision entre `low`, `high` y `xhigh` dentro de un mismo servidor local.

## Benchmarks y rendimiento

El autor reproduce los resultados de Harness Hub medidos sobre el modelo sin cuantizar con omp 19.3.0 (no son mediciones de esta build de 4 bits). No se describen en la informacion proporcionada los resultados completos ni los valores absolutos de accuracy y pasos; solo las diferencias y el ahorro de tokens.

| Evaluacion | Configuracion | Resultado frente al modelo base |
|---|---|---|
| SWE-bench Pro (51 tareas mas duras) | no especificada | 21 % a 42 % menos tokens de salida por intento resuelto |
| SWE-bench Pro | `xhigh` | -5,2 puntos de accuracy (intervalo 95 %: -11,1 a 0,0) |
| Terminal-Bench 2.1 | `low` | 39 % menos tokens de salida |
| Terminal-Bench 2.1 | `high` | 49 % menos tokens de salida; -5,7 puntos de accuracy (intervalo 95 %: -11,0 a -0,2) |
| Terminal-Bench 2.1 | `xhigh` | Ahorro de tokens aproximadamente igual al del modelo base |
| Resto de configuraciones (4 de 6) | - | Dentro de 3 puntos del modelo base |

Fidelidad de la cuantizacion frente al modelo fusionado BF16 (mismos token ids):

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 90,1 % | 0,043 |
| Respuestas de chat (12 prompts) | 451 | 92,9 % | 0,075 |

## Requisitos de hardware

- Solo Apple Silicon: el modelo usa el runtime MLX y el runtime Qwen4 de la instalacion de oMLX por Homebrew; se probo con oMLX 0.8.7.
- El repositorio ocupa 35,2 GB en disco; las builds alternativas del autor van de 2,5 a 8 bits, por lo que la de 4 bits es una opcion intermedia.
- Memoria unificada: no se indica un minimo oficial. Las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar parte de la tabla de n-gramas y de los expertos para Macs con menos memoria.
- No cabe en GPUs de escritorio convencionales: no hay soporte documentado para CUDA, vLLM, TGI ni llama.cpp con estos pesos MLX. Para llama.cpp el autor publica una build GGUF separada.
- Despliegue: `omlx serve` o el runner offline `run_qwen4.py` incluido en el repositorio, con dependencias `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`, ejecutandose con `HF_HUB_OFFLINE=1`.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad de esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit | 35B totales, 3B activos | 131.072 (configurado en omp) | No disponible especifico de esta build; acuerdo top-1 del 90,1 % (texto/codigo) y 92,9 % (chat) frente al BF16 fusionado | Apache 2.0 | safetensors MLX, oMLX / Apple Silicon |
| harness-hub/Qwen4-35B-A3B-omp-adapted | 35B totales, 3B activos (modelo base del anterior) | No disponible | Sus cifras son las citadas arriba: hasta 49 % menos tokens en Terminal-Bench 2.1 a `high`; -5,7 puntos ahi y -5,2 en SWE-bench Pro `xhigh` | no disponible en la informacion proporcionada | no disponible; es referenciado como BF16 fusionado |
| netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-2.5bit / 3bit / 5bit / 6bit / 8bit | Mismos 35B/3B activos | Misma arquitectura | No disponible en la informacion proporcionada | Apache 2.0 | safetensors MLX, distintas tasas de bits |
| netprojects/Qwen4-35B-A3B-omp-adapted-GGUF | Mismos 35B/3B activos | Misma arquitectura | No disponible en la informacion proporcionada | Apache 2.0 | GGUF para llama.cpp, con fichero de imagen |

No se dispone de datos para comparar esta build con otros modelos MoE de tamano equivalente fuera de la familia Qwen4.

## Limitaciones y advertencias

- El adaptador empeora la accuracy frente al modelo base en dos de las seis configuraciones medidas: Terminal-Bench 2.1 a `high` (-5,7 puntos) y SWE-bench Pro a `xhigh` (-5,2 puntos); el intervalo de confianza de esta ultima llega a cero, por lo que la degradacion en ese punto es marginal.
- La cuantizacion a 4 bits introduce divergencia frente al BF16 fusionado: un 9,9 % de discrepancias top-1 en texto y codigo y un 7,1 % en chat; en tareas sensibles a exactitud conviene probar las builds de 5, 6 u 8 bits.
- El modelo esta ajustado especificamente al agente omp con su conjunto de herramientas y configuracion (`supportsReasoningEffort: false`, `replayReasoningContent: true`, `--thinking off`); fuera de ese patron de uso, el comportamiento puede degradarse.
- Dependencia estricta de Apple Silicon y del runtime Qwen4 de oMLX (probado en 0.8.7) o del runner `run_qwen4.py`; no hay via de despliegue GPU documentada para estos pesos.
- Los idiomas soportados y los sesgos del modelo base no estan documentados en la informacion disponible.
- Riesgo de alucinacion y calidad de tool calling en produccion: no hay evaluacion independiente publicada; solo las pruebas descritas por el autor.
- Licencia Apache 2.0, que permite uso comercial; debe verificarse si los terminos del modelo base y del adaptador anaden condiciones no reflejadas en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit
- Adaptador de Harness Hub (modelo base): https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted
- Resultados del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted#results
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Agente oh-my-pi: https://github.com/can1357/oh-my-pi
- Runtime oMLX: https://github.com/jundot/omlx
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build MLX 2,5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-2.5bit
- Build MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit
- Build MLX 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-5bit
- Build MLX 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF
- MLX 4-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Web de NetProjects: https://netprojects.com
