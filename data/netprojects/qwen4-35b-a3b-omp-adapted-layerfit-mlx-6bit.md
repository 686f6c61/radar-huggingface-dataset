# netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-6bit

## Resumen

Este repositorio contiene una cuantizacion 6-bit en formato MLX del modelo Qwen4 35B A3B, una variante MoE de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos, a la que se ha fusionado el adaptador omp de Harness Hub. Lo publica NetProjects el 25 de diciembre de 2026 y esta destinado a la inferencia en Apple Silicon mediante el runtime de oMLX. El adaptador especializa el modelo como backend del agente de programacion oh-my-pi (omp) en los tres niveles de esfuerzo de razonamiento (low, high y xhigh).

La cuantizacion sigue la receta propia LayerFit, que asigna 8 bits a las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections) y 6 bits a los expertos enrutados, incluida la tabla de n-gramas de 17,9 GB que puede mapearse en memoria. Frente a los pesos BF16 fusionados, el build mantiene un 92,5 % de acuerdo top-1 en texto y codigo y un 95,1 % en respuestas de chat, con una divergencia KL media de 0,021 y 0,032 respectivamente.

El modelo conserva entrada de texto e imagen, tool calling y la cabeza MTP (multi-token prediction), y esta orientado a flujos de agentes de programacion con ventana de contexto de 131.072 tokens. Su relevancia inmediata radica en que permite ejecutar un MoE de 35B adaptado a agentes en Macs de gama alta sin adaptador separado, a cambio de una perdida de precision respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal, hyper-connections y cabeza MTP; inferencia en MLX |
| Parametros totales | 35B (denominacion oficial del modelo; el recuento de parametros del repo figura sin verificar) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 131.072 tokens (configuracion recomendada en el servidor oMLX); maxTokens 65.536 |
| Tipos de cuantizacion | LayerFit 6-bit mixto: 8 bits en rutas siempre activas y 6 bits en expertos enrutados y tabla de n-gramas; existen builds de 2,5, 3, 4, 5 y 8 bits |
| Idiomas soportados | No disponible en la ficha del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 48,7 GB; existe variante GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la serie Qwen4 con 35B parametros totales y 3B activos por token. Incorpora atencion lineal, expertos compartidos, hyper-connections y una cabeza MTP que permite decodificacion especulativa. Sobre los pesos BF16 de Qwen4 (revision e45bb952) se ha fusionado el adaptador de harness-hub/Qwen4-35B-A3B-omp-adapted (revision 7a7e860f) mediante W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atencion que entrena, de modo que no se necesita adaptador externo. El adaptador se entreno para trabajar con oh-my-pi en esfuerzo de razonamiento low, high y xhigh, con reenvio del contenido de razonamiento entre turnos.

Posteriormente se aplico la cuantizacion LayerFit sobre el modelo fusionado, manteniendo las rutas criticas en 8 bits y comprimiendo a 6 bits los expertos enrutados y la tabla de n-gramas. Los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card solo indica que el adaptador fue entrenado y evaluado por Harness Hub con el modelo sin cuantizar.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, xhigh) mediante chat_template_kwargs.
- Entrada de imagen (pipeline image-text-to-text) junto con texto.
- Tool calling estructurado y uso del resultado de la herramienta (verificado con xgrammar y con el servidor oMLX).
- Modo de razonamiento con reenvio del contenido de razonamiento entre turnos (replayReasoningContent).
- Cabeza MTP para decodificacion especulativa en el runtime Qwen4 de oMLX.
- Integracion nativa como proveedor de oh-my-pi (omp) con el conjunto de herramientas read, bash, edit, write, grep y glob.
- Cuantizacion con tabla de n-gramas memory-mappable, que reduce la huella residente en memoria unificada.

## Casos de uso

- Agente de programacion en workspace local: el modelo esta afinado con las herramientas de omp (read, bash, edit, write, grep, glob) y evaluado contra SWE-bench Pro y Terminal-Bench 2.1, por lo que puede resolver tareas de edicion de codigo y ejecucion de comandos en un repositorio sin infraestructura en la nube.
- Desarrollo en Mac con Apple Silicon: al estar en formato MLX y existir variantes de 2,5 a 8 bits, permite ejecutar un MoE de 35B en memoria unificada de equipos Apple de gama alta en modo offline (HF_HUB_OFFLINE=1 con el runner incluido run_qwen4.py).
- Analisis de capturas y diagramas: con entrada de imagen y contexto de 131.072 tokens puede describir interfaces, errores en pantalla o diagramas tecnicos y generar codigo asociado en la misma conversacion.
- Integracion como proveedor local compatible con la API de OpenAI completions: el README detalla la configuracion de omlx serve y un bloque providers/models.yml con baseUrl http://localhost:8000/v1, lo que permite sustituir modelos remotos en clientes compatibles.
- Reduccion de coste por tarea en pipelines de agentes: Harness Hub reporta entre un 21 % y un 42 % menos tokens de salida por intento resuelto en las 51 tareas mas dificiles de SWE-bench Pro y hasta un 49 % menos en Terminal-Bench 2.1 en esfuerzo high.
- Pruebas comparativas de cuantizacion: las metricas top-1 y KL frente al BF16 fusionado permiten a investigadores medir el impacto de 6 bits frente a los builds de 2,5 a 8 bits en tareas de texto y chat.
- Experimentacion con esfuerzo de razonamiento: el adaptador expone low/high/xhigh como parametros del chat template, util para comparar calidad y longitud de respuesta en tareas de codigo.

## Benchmarks y rendimiento

Resultados del adaptador (modelo sin cuantizar, medidos por Harness Hub bajo omp 19.3.0; no son mediciones de este build):

| Benchmark | Resultado del adaptador | Notas |
|---|---|---|
| SWE-bench Pro (51 tareas mas dificiles) | 21 a 42 % menos tokens de salida por intento resuelto | Reduccion respecto al modelo base |
| SWE-bench Pro en xhigh | −5,2 puntos de precision (IC 95 %: −11,1 a 0,0) | Inferior al base |
| Terminal-Bench 2.1 en low | 39 % menos tokens de salida | Respecto al base |
| Terminal-Bench 2.1 en high | 49 % menos tokens de salida y −5,7 puntos de precision (IC 95 %: −11,0 a −0,2) | Inferior al base |
| Terminal-Bench 2.1 en xhigh | Tokens de salida aproximadamente iguales al base | Sin mejora en coste |
| Resto de configuraciones (cuatro de seis) | Dentro de 3 puntos del modelo base | Sin dato desglosado |

Fidelidad de esta cuantizacion frente al BF16 fusionado (mismos token ids):

| Conjunto de prueba | Posiciones evaluadas | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo plano (24 ventanas) | 7.488 | 92,5 % | 0,021 |
| Respuestas de chat (12 prompts) | 451 | 95,1 % | 0,032 |

## Requisitos de hardware

- El repositorio pesa 48,7 GB en safetensors, dato que no debe interpretarse como VRAM ni como tamano de pesos deducido. La model card no publica cifras verificadas de VRAM.
- Entorno objetivo: Apple Silicon con oMLX (probado con oMLX 0.8.7 y el runtime Qwen4 de la instalacion Homebrew). Existen ajustes qwen4_ple_ssd_offload y moe_expert_offload_enabled para Macs con menos memoria unificada.
- La tabla de n-gramas de 17,9 GB puede mapearse en memoria, lo que reduce la presion residente.
- Valores de latencia y throughput: no disponibles.
- Opciones de despliegue: oMLX (servidor y runner offline run_qwen4.py), oh-my-pi como cliente, y GGUF mediante llama.cpp para el build hermano (netprojects/Qwen4-35B-A3B-omp-adapted-GGUF).
- Dependencias declaradas para el runner offline: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0 y torchvision 0.29.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-6bit | 35B totales / 3B activos | 131.072 (configuracion oMLX) | Apache 2.0 | MLX safetensors, 6 bits mixtos | Adaptador omp fusionado; fidelidad 92,5 % top-1 frente a BF16 |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit | 35B totales / 3B activos | No disponible | Apache 2.0 | MLX safetensors, 6 bits mixtos | Sin adaptador omp; misma receta LayerFit |
| netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-2.5bit (y 3, 4, 5, 8 bits) | 35B totales / 3B activos | No disponible | Apache 2.0 | MLX safetensors | Misma base con mayor o menor compresion |
| netprojects/Qwen4-35B-A3B-omp-adapted-GGUF | 35B totales / 3B activos | No disponible | Apache 2.0 | GGUF | Para llama.cpp, con archivo de imagen |
| harness-hub/Qwen4-35B-A3B-omp-adapted | 35B totales / 3B activos | No disponible | No disponible en la informacion proporcionada | BF16 | Adaptador sin cuantizar; fuente de los benchmarks |

## Limitaciones y advertencias

- La cuantizacion introduce deriva numerica: un 7,5 % de desacuerdo top-1 en texto y codigo y un 4,9 % en chat frente al BF16 fusionado, lo que puede degradar tareas de precision.
- El adaptador reduce la precision en dos de las seis configuraciones evaluadas (Terminal-Bench 2.1 en high y SWE-bench Pro en xhigh); los benchmarks citados son del modelo sin cuantizar, no de este build.
- Uso muy restringido a la configuracion oMLX recomendada: esfuerzo de razonamiento en el chat template, supportsReasoningEffort en false y replayReasoningContent en true; otras combinaciones no han sido validadas en la model card.
- Licencia Apache 2.0 en el repositorio, pero la licencia del modelo base Qwen/Qwen4-35B-A3B y del adaptador no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Idiomas soportados y sesgos conocidos: no disponibles.
- Riesgo de alucinacion en tareas abiertas: no cuantificado en la informacion disponible.
- Creado el 25 de diciembre de 2026 con 0 descargas y 0 likes: no hay validacion de la comunidad ni reportes independientes.
- El recuento de parametros del repositorio figura sin verificar; no se debe inferir VRAM del tamano del repo (48,7 GB).
- Ejecucion offline con HF_HUB_OFFLINE=1 requiere instalar dependencias en un directorio separado; sin ellas el runner no arranca.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-6bit
- Adaptador base: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted
- Resultados del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted#results
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Patron de cuantizacion (LayerFit): https://github.com/internet-projects/layerfit
- Runtime oMLX: https://github.com/jundot/omlx
- Agente oh-my-pi (omp): https://github.com/can1357/oh-my-pi
- Guia de ejecucion Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build LayerFit MLX 6-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Builds hermanos 2.5, 3, 4, 5 y 8 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-2.5bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-5bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF
- Sitio del autor: https://netprojects.com
