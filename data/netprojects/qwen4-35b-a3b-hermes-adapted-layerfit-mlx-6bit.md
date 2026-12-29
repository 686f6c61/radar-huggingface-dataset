# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit

## Resumen

Qwen4 35B A3B Hermes adapted · LayerFit MLX 6-bit es una cuantización de 6 bits en formato MLX del modelo Qwen4 35B A3B con el adaptador Hermes de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 22 de diciembre de 2026 y está orientado a Apple Silicon, de modo que no hace falta cargar un adaptador aparte ni recurrir a GPU NVIDIA para ejecutarlo. El resultado ocupa 48,7 GB e incluye texto, entrada de imagen, tool calling y la cabeza MTP del modelo base.

El modelo subyacente es un MoE de Qwen (familia Qwen4, 35B de parámetros totales y 3B activos según el identificador) afinado por Harness Hub para funcionar como cerebro del Hermes Agent en los tres niveles de esfuerzo de razonamiento (low, high y xhigh). La cuantización aplica la receta LayerFit de NetProjects: mantiene las rutas siempre activas (atención, atención lineal, expertos compartidos y hyper-connections) en 8 bits y degrada a 6 bits los expertos enrutados y la tabla n-gram de 17,9 GB, que además puede mapearse en memoria.

Su interés práctico es que permite ejecutar localmente en un Mac un modelo que, según los autores del adaptador, reduce entre un 24 % y un 29 % los tokens de salida por intento resuelto en SWE-bench Pro y entre un 12 % y un 38 % en Terminal-Bench 2.1, con cambios de precisión de unos pocos puntos respecto al modelo base. La ficha recoge cifras oficiales del autor y del adaptador; no hay benchmarks propios publicados para esta build cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, con atención lineal, expertos compartidos, hyper-connections y cabeza MTP); cuantización selectiva LayerFit |
| Parametros totales | 35B (según identificador del modelo; no verificados) |
| Parametros activos | 3B (según identificador "A3B"; no verificados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits en expertos enrutados y tabla n-gram; 8 bits en rutas siempre activas (atención, atención lineal, expertos compartidos, hyper-connections) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors; tamaño de repositorio 48,7 GB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de la familia Qwen4, con atención clásica y atención lineal, expertos compartidos, hyper-connections y una cabeza MTP (multi-token prediction). Sobre los pesos BF16 de Qwen4 (revisión `e45bb952`, con los pesos MTP actualizados) se fusionó el adaptador de Harness Hub (`0f0d0679`) como W + (alpha/r)·B·A en float32 en las 40 proyecciones de atención que entrena el adaptador. Después se aplicó la receta LayerFit de NetProjects, que asigna más bits donde la sensibilidad medida es mayor y menos donde no lo es.

No se detalles en la información disponible el volumen de tokens, la composición del dataset ni si hubo RLHF o DPO en el entrenamiento del modelo base o del adaptador. La cuantización LayerFit se presenta como una técnica de asignación de precisión guiada por sensibilidad medida, con las mismas configuraciones usadas en la build Qwen4 LayerFit MLX 6-bit sin adaptador.

Como referencia de fidelidad, el autor publica comparativas de esta build frente al modelo BF16 fusionado con los mismos token ids: 92,5 % de acuerdo top-1 y KL medio (top-64) de 0,021 en 7.488 posiciones de texto plano y código (24 ventanas), y 94,5 % de acuerdo top-1 con KL medio de 0,040 en 451 posiciones de respuestas de chat (12 prompts).

## Capacidades

- Generación de texto conversacional y de código, con el adaptador Hermes orientado a agentes de software.
- Entrada de imagen (pipeline `image-text-to-text`); el autor confirma que la build pasa una pregunta sobre imagen.
- Tool calling estructurado: el autor confirma que la build ha pasado un tool call estructurado y el uso del resultado devuelto por la herramienta.
- Soporte de razonamiento en tres niveles de esfuerzo: `low`, `high` y `xhigh`, para los que el adaptador fue entrenado.
- Uso como motor del Hermes Agent de Nous Research en tareas de ingeniería y terminal.
- Cabeza MTP incluida para decodificación multi-token.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de audio o visión avanzada: no disponibles.

## Casos de uso

- Agente de programación local en un Mac: el adaptador Hermes está entrenado para el bucle del Hermes Agent y el autor reporta una reducción del 24–29 % de tokens por intento resuelto en SWE-bench Pro, lo que abarata y acelera iteraciones sobre repositorios reales.
- Automatización de tareas en terminal: en Terminal-Bench 2.1 el adaptador reduce los tokens de salida un 12–38 % frente al modelo base, útil para agentes que ejecutan comandos y leen salida de shell en sesiones largas.
- Orquestación de herramientas en pipelines de CI: el soporte de tool calling estructurado permite que el modelo invoque comandos, APIs o scripts y use los resultados, integrándose en flujos de verificación automática.
- Asistente con entrada de imagen en escritorio: el pipeline `image-text-to-text` permite adjuntar capturas de pantalla o diagramas en conversaciones de depuración, sin salir de un entorno Apple Silicon.
- Despliegue con offload en Macs con menos memoria: el autor indica que los ajustes de oMLX `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` funcionan con esta build en equipos pequeños, lo que abre la ejecución en máquinas por debajo de los 48,7 GB de pesos.
- Evaluación e investigación de cuantización: las métricas de acuerdo top-1 y KL publicadas frente al BF16 fusionado permiten reproducir estudios sobre pérdida de precisión con adaptadores fusionados.
- Servicio local de chat y código: con el runtime Qwen4 de oMLX 0.8.5 o el runner `run_qwen4.py`, se puede servir desde un Mac sin dependencia de nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de esta build cuantizada en la información disponible. El autor atribuye las siguientes cifras a Harness Hub y las mide sobre el modelo sin cuantizar; se incluyen como referencia con esa advertencia.

| Benchmark | Nivel de esfuerzo | Cambio de precisión | Reducción de tokens de salida |
|---|---|---|---|
| SWE-bench Pro | low | +2,6 puntos | 24–29 % menos tokens por intento resuelto |
| SWE-bench Pro | high | +2,6 puntos | 24–29 % menos tokens por intento resuelto |
| SWE-bench Pro | xhigh | −0,7 puntos | 24–29 % menos tokens por intento resuelto |
| Terminal-Bench 2.1 | low | −1,0 puntos | 12–38 % menos tokens |
| Terminal-Bench 2.1 | high | −5,0 puntos | 12–38 % menos tokens |
| Terminal-Bench 2.1 | xhigh | −1,5 puntos | 12–38 % menos tokens |

Fidelidad de la cuantización frente al BF16 fusionado (medición del autor, mismos token ids):

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 92,5 % | 0,021 |
| Respuestas de chat (12 prompts) | 451 | 94,5 % | 0,040 |

## Requisitos de hardware

- Repositorio de pesos de 48,7 GB; la memoria necesaria en inferencia no se indica en la información disponible.
- Orientado a Apple Silicon con el runtime Qwen4 de oMLX 0.8.5 (instalación vía Homebrew) o el runner offline `run_qwen4.py`.
- Funciona en Macs pequeños con los ajustes `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled`, que descargan a SSD y a memoria del sistema partes del modelo.
- La tabla n-gram de 17,9 GB en 6 bits puede mapearse en memoria.
- Dependencias citadas por el autor para el runner: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2` en el intérprete de oMLX.
- GPU recomendadas (A100, H100, RTX 4090): no disponible; el formato MLX está pensado para Apple Silicon.
- Latencia y throughput: no disponibles.
- Alternativa para llama.cpp: build GGUF del mismo modelo publicada por NetProjects, con archivo de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4 35B A3B Hermes adapted LayerFit MLX 6-bit (esta build) | 35B totales / 3B activos (según identificador) | No disponible | Acuerdo top-1 92,5 % texto/código y 94,5 % chat frente al BF16; benchmarks del adaptador en SWE-bench Pro y Terminal-Bench 2.1 citados arriba | Apache 2.0 | Hugging Face, runtime oMLX |
| Qwen4 35B A3B Hermes adapted (BF16, Harness Hub) | 35B totales / 3B activos (según identificador) | No disponible | Modelo de referencia sin cuantizar; sobre él se miden las cifras del adaptador | Apache 2.0 | Hugging Face |
| Qwen4 35B A3B LayerFit MLX 6-bit (sin adaptador) | 35B totales / 3B activos (según identificador) | No disponible | Misma receta de cuantización; sin datos comparativos de benchmarks | Apache 2.0 | Hugging Face |
| Hermes adapted LayerFit MLX 2.5, 3, 4, 5 y 8 bits (NetProjects) | Mismo modelo base | No disponible | Distintos compromisos tamaño/fidelidad; la tarjeta solo ofrece métricas de la build de 6 bits | Apache 2.0 | Hugging Face |
| Hermes adapted GGUF (NetProjects) | Mismo modelo base | No disponible | Pensado para llama.cpp; sin métricas | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Las cifras de SWE-bench Pro y Terminal-Bench 2.1 corresponden al modelo sin cuantizar según Harness Hub; el autor de la build indica explícitamente que no ha medido la versión cuantizada en esos benchmarks.
- La cuantización introduce desviación respecto al BF16: un 7,5 % de desacuerdo top-1 en texto plano y código y un 5,5 % en respuestas de chat, por lo que conviene validar tareas sensibles antes de producción.
- Los parámetros (35B totales, 3B activos) provienen del identificador y no están verificados por el autor; no se deben inferir requisitos de VRAM a partir de ellos.
- La longitud de contexto y los idiomas soportados no están disponibles, lo que impide evaluar casos de contexto largo o uso multilingüe sin pruebas propias.
- El modelo está empaquetado en MLX y depende del runtime Qwen4 de oMLX 0.8.5; no es directamente compatible con vLLM, TGI u otros servidores sin reconvertir los pesos.
- Como build con adaptador fusionado, está ajustada al bucle del Hermes Agent; otros agentes o formatos de prompt pueden degradar el rendimiento.
- Sesgos conocidos y riesgo de alucinación del modelo base: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial; los términos y los avisos de atribución deben mantenerse según el archivo `LICENSE` del repositorio.
- Número de descargas (115) y de likes (0) en el momento de la consulta: build reciente y poco validada por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build sin adaptador LayerFit MLX 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Builds alternativas: [MLX 2.5-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit), [MLX 3-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit), [MLX 4-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit), [MLX 5-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit), [MLX 8-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit), [GGUF](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF)
- Adaptadores OpenCode y pi del mismo modelo: [OpenCode MLX 4-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit), [OpenCode GGUF](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF), [pi MLX 4-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit), [pi GGUF](https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF)
- NetProjects: https://netprojects.com
