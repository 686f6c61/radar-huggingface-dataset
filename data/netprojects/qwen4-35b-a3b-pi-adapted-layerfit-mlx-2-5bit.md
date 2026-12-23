# netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits en formato MLX del modelo Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos, al que se ha fusionado el adaptador pi de Harness Hub. Lo publica NetProjects (22 de diciembre de 2026) y esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX y el runtime Qwen4 de oMLX 0.8.5. El adaptador pi ajusta el modelo base para operar como motor del agente de programacion pi en todos los niveles de esfuerzo de razonamiento (low, high y xhigh), sin necesitar un adaptador separado tras la fusion.

La relevancia practica de esta build es que comprime los pesos a 27,8 GB (frente a los 57,0 GB del repositorio completo, que incluye la tabla n-gram de 12,8 GB en 4 bits) manteniendo las rutas siempre activas en 8 bits y los expertos enrutados en 2,5 bits. Segun el autor, la fidelidad frente al modelo BF16 fusionado es del 77,3 % de coincidencia top-1 en texto y codigo y del 81,8 % en respuestas de chat, con una KL media de 0,267 y 0,328 respectivamente. Incluye entrada de imagen, tool calling y la cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con atencion lineal, expertos compartidos y hyper-connections |
| Parametros totales | 35B (segun el nombre del modelo; no verificado en la informacion disponible) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit MLX 2,5 bits (rutas activas a 8 bits, expertos enrutados a 2,5 bits, tabla n-gram a 4 bits); existen builds de 3, 4, 5, 6 y 8 bits y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); existe build GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con atencion lineal, expertos compartidos y hyper-connections, y dispone de una cabeza MTP (multi-token prediction). Sobre el se aplica el adaptador pi de Harness Hub, que entrena 40 proyecciones de atencion y se fusiona como W + (alpha/r)·B·A en float32 sobre los pesos BF16 de Qwen4 (revision `e45bb952`, con los pesos MTP actualizados). El adaptador se corresponde con la revision `a611deb0` de `harness-hub/Qwen4-35B-A3B-pi-adapted`.

La cuantizacion LayerFit, receta propia de NetProjects, asigna mas bits donde la sensibilidad medida es mayor y menos donde no lo es: atencion, atencion lineal, expertos compartidos y hyper-connections permanecen en 8 bits, mientras que los expertos enrutados bajan a 2,5 bits. La tabla n-gram de 12,8 GB se cuantiza a 4 bits y puede mapearse en memoria. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada de imagen (pipeline image-text-to-text).
- Tool calling y function calling estructurado; el autor indica que la build paso una llamada a herramienta estructurada y el uso del resultado.
- Operacion como agente de programacion pi en niveles de esfuerzo low, high y xhigh.
- Cabeza MTP para decodificacion especulativa.
- Razonamiento y generacion de codigo (capacidades heredadas de Qwen4-35B-A3B).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de programacion en local sobre Mac: el modelo esta ajustado para pi en todos los niveles de esfuerzo y, segun Harness Hub, reduce entre un 9 y un 11 % los tokens de salida en Terminal-Bench 2.1 y entre un 19 y un 33 % en SWE-bench Pro, lo que abarata tareas de edicion de codigo de varios pasos.
- Automatizacion de tareas de terminal y shell: el adaptador pi reduce el numero de llamadas a herramienta por intento resuelto, adecuado para pipelines donde cada invocacion tiene coste de latencia.
- Asistente de codigo con imagenes: al soportar image-text-to-text, puede analizar capturas de pantalla de errores o diagramas junto con el codigo del repositorio.
- Ejecucion en portatiles Apple Silicon con memoria limitada: los 27,8 GB de pesos y las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten cargar el modelo en Macs de gama alta con menos RAM unificada.
- Prototipado offline: el runner `run_qwen4.py` funciona con `HF_HUB_OFFLINE=1`, util para entornos sin red o con requisitos de privacidad.
- Evaluacion de cuantizacion: la fidelidad medida frente al BF16 (77,3 % top-1 en texto y codigo) sirve para decidir si 2,5 bits es suficiente frente a las builds de 3, 4 o 5 bits del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la informacion disponible. El autor aporta metricas de fidelidad frente al BF16 fusionado y cifras del adaptador pi medidas por Harness Hub sobre el modelo sin cuantizar:

| Metrica | Valor |
|---|---|
| Coincidencia top-1, texto y codigo (24 ventanas, 7.488 posiciones) | 77,3 % |
| KL media top-64, texto y codigo | 0,267 |
| Coincidencia top-1, respuestas de chat (12 prompts, 451 posiciones) | 81,8 % |
| KL media top-64, respuestas de chat | 0,328 |
| Reduccion de tokens de salida en Terminal-Bench 2.1 (adaptador pi, BF16) | 9-11 % |
| Reduccion de tokens de salida en SWE-bench Pro (adaptador pi, BF16) | 19-33 % |

## Requisitos de hardware

- Pesos de 27,8 GB en disco (repositorio completo de 57,0 GB, incluida la tabla n-gram de 12,8 GB en 4 bits).
- VRAM o memoria unificada estimada: no disponible de forma explicita; por tamano de pesos, requiere al menos unos 28 GB de memoria para carga completa, mas overhead de contexto y runtime.
- Plataforma objetivo: Apple Silicon con MLX y runtime Qwen4 de oMLX 0.8.5 (instalacion via Homebrew `jundot/omlx/omlx`).
- En Macs mas pequenos, el autor indica que funcionan las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled`.
- Despliegue: oMLX o el runner offline incluido `run_qwen4.py`; existe build GGUF para llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit | 35B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | MLX safetensors | Build de 2,5 bits, 27,8 GB, fidelidad 77,3 % top-1 |
| Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit | 35B / 3B (segun nombre) | no disponible | Apache 2.0 | MLX safetensors | Misma receta LayerFit, mas bits |
| Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit | 35B / 3B (segun nombre) | no disponible | Apache 2.0 | MLX safetensors | Misma receta LayerFit, mas bits |
| Qwen4-35B-A3B-pi-adapted-MLX-8bit | 35B / 3B (segun nombre) | no disponible | Apache 2.0 | MLX safetensors | Cuantizacion MLX de 8 bits |
| Qwen4-35B-A3B-pi-adapted-GGUF | 35B / 3B (segun nombre) | no disponible | Apache 2.0 | GGUF | Para llama.cpp, incluye archivo de imagen |

No se dispone de datos de benchmarks que permitan comparar rendimiento con modelos de otros autores.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits degrada la fidelidad: solo el 77,3 % de coincidencia top-1 en texto y codigo frente al BF16 fusionado, con KL media de 0,267.
- Los datos de reduccion de tokens del adaptador pi son del autor (Harness Hub) y se midieron sobre el modelo sin cuantizar; NetProjects no ha evaluado la build cuantizada.
- El recuento de parametros no esta verificado; el tamano de pesos y los requisitos de memoria no deben inferirse solo del nombre.
- Requiere Apple Silicon y MLX; no es ejecutable en GPU NVIDIA sin convertir a otro formato (existe build GGUF).
- Dependencias de version fijadas (`transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`) en el entorno offline.
- Idiomas soportados no disponibles; riesgo de alucinacion no cuantificado en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero NetProjects no esta afiliado a Alibaba, Qwen, Harness Hub ni Earendil.
- LayerFit es marca registrada de NetProjects.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit
- Modelo base con adaptador pi: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build sin adaptador pi (LayerFit MLX 2.5-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Build LayerFit MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit
- Build LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Build LayerFit MLX 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit
- Build MLX 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Adaptador OpenCode (LayerFit MLX 4-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Adaptador OpenCode (GGUF): https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Adaptador Hermes (LayerFit MLX 4-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Adaptador Hermes (GGUF): https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Agente pi: https://github.com/earendil-works/pi
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- NetProjects: https://netprojects.com
