# netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit

## Resumen

`netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit` es una cuantizacion en formato MLX a 3 bits del modelo `harness-hub/Qwen3.8-27B-pi-adapted`, un Qwen3.8-27B de 27.000 millones de parametros al que se le ha fusionado un adaptador LoRA entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) para operar como cerebro del agente de programacion pi en tareas de ingenieria de software y terminal. El autor de esta build es `netprojects`, que publica una familia completa de cuantizaciones MLX (2.5, 3, 4, 6, 8 bits y bf16) junto con un adaptador LoRA independiente.

La relevancia de esta build concreta es de despliegue: con 13,8 GB de pesos, es la opcion pensada para Macs de 24 GB de memoria unificada, manteniendo el encoder de vision y la capa MTP (multi-token prediction) de Qwen. Es una cuantizacion mixta: la mayoria de capas lineales a 3 bits (afina, grupo 64) y las capas mas sensibles (`v_proj`, `down_proj`, embeddings y capa de salida) a 4 bits, con una media de unos 3,9 bits por peso.

El propio autor advierte de que esta build esta superada por `Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit` (13,1 GB, mas fiel al original), y recomienda la build de 6 bits (23,1 GB) como equilibrio entre tamano y fidelidad. La licencia es Apache 2.0 y el pipeline declarado es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.8 con encoder de vision y capa MTP (multi-token prediction); no se detalla si es denso o MoE |
| Parametros totales | 27B (segun el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit mixto (mayoria de lineales a 3 bits, afina, grupo 64; embeddings, capa de salida y `v_proj`/`down_proj` de capas sensibles a 4 bits; ~3,9 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors para MLX (libreria `mlx`; tambien hay builds GGUF del mismo autor) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B` (revision `3756181`) y le fusiona el adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted` (revision `e786f84`). Sobre esa base, `netprojects` convierte los pesos a MLX con `mlx-vlm`, incluyendo el encoder de vision y la capa MTP de Qwen, y aplica una cuantizacion mixta por capas: 3 bits para la mayoria de proyecciones lineales y 4 bits para el token embedding, la capa de salida y las capas `v_proj`/`down_proj` mas sensibles (las ocho primeras, las ocho ultimas y cada tercera capa intermedia).

El adaptador original fue entrenado por `harness-hub` mediante aprendizaje por refuerzo con AsyncGRPO en TRL, con el objetivo de convertirse en el modelo que ejecuta el agente de programacion pi en tareas de ingenieria de software y de terminal. Los resultados publicados por el autor del adaptador, con el modo de razonamiento desactivado (etiquetas think desactivadas), son Terminal-Bench 2.1 de 39,5% a 55,8% y SWE-bench Pro (hard 51) de 29,4% a 62,7% frente al modelo base, con un 55-64% menos de llamadas a herramientas por tarea. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Entrada de imagen y texto (`image-text-to-text`), con el encoder de vision incluido en la build.
- Razonamiento orientado a agentes de programacion: edicion de codigo, uso de terminal y resolucion de bugs en repositorios.
- Uso de herramientas (tool calling) a traves de la API Chat Completions de OpenAI, que es el formato con el que se entreno y evaluo el adaptador.
- Ejecucion de tareas de varios pasos dentro del bucle del agente pi, con reduccion del numero de llamadas a herramientas frente al modelo base.
- Capa MTP de Qwen conservada, util para decodificacion especulativa en MLX.
- Modo de razonamiento (etiquetas think) disponible en el modelo subyacente, pero el adaptador se entreno y evaluo con ese modo desactivado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a pi mediante `~/.pi/agent/models.json` con `"api": "openai-completions"`, para que resuelva tareas de terminal y depuracion de tests sin salir del portatil.
- Correccion de bugs en repositorios: el adaptador se entreno especificamente para SWE-bench Pro, de modo que puede recibir un fallo reproducible, inspeccionar el codigo y proponer un parche con menos iteraciones de herramienta.
- Automatizacion de tareas de terminal: ejecutar comandos, interpretar su salida y encadenar pasos dentro de un bucle de agente, aprovechando la mejora en Terminal-Bench 2.1.
- Asistente de CI/CD en local: integrar el endpoint OpenAI-compatible en scripts que analizan fallos de build o de tests antes de abrir un pull request.
- Analisis de capturas y diagramas tecnicos: al conservar el encoder de vision, puede recibir una captura de error o un diagrama y combinarlo con texto para diagnosticar problemas.
- Prototipado en Python con `mlx_lm`: cargar el modelo con `load()` y `generate()` para tareas de generacion de codigo en cuadernos o scripts sin depender de la nube.
- Evaluacion de agentes en memoria limitada: usar esta build de 13,8 GB en un Mac de 24 GB para reproducir experimentos de agentes de codigo con un coste de memoria acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de esta cuantizacion en la informacion disponible. Los datos siguientes son los del adaptador original (modelo base frente a adaptado) y las metricas de fidelidad de la cuantizacion frente a bf16 publicadas por el autor de la build.

| Metrica | Valor |
|---|---|
| Terminal-Bench 2.1 (base, thinking off) | 39,5% |
| Terminal-Bench 2.1 (adaptado, thinking off) | 55,8% |
| SWE-bench Pro hard 51 (base, thinking off) | 29,4% |
| SWE-bench Pro hard 51 (adaptado, thinking off) | 62,7% |
| Reduccion de llamadas a herramientas por tarea | 55-64% |

| Build MLX | Tamano | Mismo siguiente token que bf16 | KL frente a bf16 |
|---|---|---|---|
| 6-bit (recomendada) | 23,1 GB | 99,0% | 0,0015 |
| 8-bit | 30,0 GB | 99,1% | 0,0004 |
| 4-bit | 16,3 GB | 95,6% | 0,0201 |
| 3-bit (esta build) | 13,8 GB | 91,4% | 0,0884 |
| 2.5-bit | 11,8 GB | 85,5% | 0,2363 |
| bf16 | 55,6 GB | referencia | referencia |

## Requisitos de hardware

- VRAM/memoria unificada: 13,8 GB de pesos; el autor recomienda que la descarga no supere aproximadamente el 60% de la memoria del equipo, por lo que esta build encaja en Macs de 24 GB dejando margen para macOS y prompts largos.
- Mac de 16 GB: solo como uso forzado (stretch), cerrando aplicaciones, con prompts de pocos miles de tokens y `sudo sysctl iogpu.wired_limit_mb=12800`; el autor recomienda en ese caso la build de 2.5 bits (11,5 GB) o el GGUF IQ2_M (10,2 GB).
- Mac de 32 GB: el autor recomienda la build de 4 bits (16,5 GB) o GGUF Q4_K_M (16,8 GB).
- Mac de 48 GB: build de 6 bits (23,1 GB), recomendada por el autor.
- Mac de 64 GB o mas: build de 8 bits (30,0 GB).
- Mac de 128 GB: build bf16 (55,6 GB) como referencia.
- GPU NVIDIA: no disponible; esta build es especifica de Apple Silicon (MLX). Para CUDA existen builds GGUF del mismo autor.
- Despliegue: `mlx-lm` (servidor OpenAI-compatible, `mlx_lm.server`), `mlx-vlm`, LM Studio en modo MLX, y pi como cliente del endpoint. Para llama.cpp, Ollama o LM Studio en modo GGUF, usar la build GGUF del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (MLX 3-bit) | 13,8 GB | no disponible | 91,4% mismo siguiente token que bf16; KL 0,0884 | apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-pi-adapted-MLX-6bit | 23,1 GB | no disponible | 99,0% mismo siguiente token; KL 0,0015 | apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-pi-adapted-MLX-4bit | 16,3 GB | no disponible | 95,6% mismo siguiente token; KL 0,0201 | apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-pi-adapted-MLX-2.5bit | 11,8 GB | no disponible | 85,5% mismo siguiente token; KL 0,2363 | apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit | 13,1 GB | no disponible | mas fiel al original que esta build (sin cifras publicadas) | apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-pi-adapted-GGUF (Q3_K_M) | 13,5 GB | no disponible | no disponible | apache-2.0 | Hugging Face, llama.cpp/Ollama |

## Limitaciones y advertencias

- Build superada: el propio autor indica que `Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit` (13,1 GB) es mas pequena y mas fiel al modelo original; esta se mantiene solo por compatibilidad con configuraciones existentes.
- Perdida de fidelidad notable: solo el 91,4% de los siguientes tokens coinciden con bf16 y la divergencia KL es de 0,0884, muy superior a la de las builds de 4, 6 y 8 bits. En tareas de agente con muchos pasos, el error puede acumularse.
- Modo de razonamiento: el adaptador se entreno y evaluo con las etiquetas think desactivadas; usarlo con razonamiento activo puede degradar el comportamiento esperado.
- API: debe usarse la API Chat Completions (`"api": "openai-completions"`), no la Responses API; el adaptador se entreno con la primera.
- Dependencia de plataforma: los pesos son MLX y estan pensados para Apple Silicon; en NVIDIA o CPU hay que usar las builds GGUF.
- Memoria: en Macs de 24 GB hay que vigilar el consumo con prompts largos; el autor recomienda limitar la descarga a ~60% de la RAM.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingue del adaptador.
- Riesgo de alucinacion y sesgos: no hay informacion especifica sobre sesgos del adaptador; como modelo de codigo con tool calling debe supervisarse en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los modelos base y del adaptador original.
- Recuento de parametros sin verificar: el tamano de 27B proviene del nombre del modelo, no de un recuento confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build recomendada (6 bits): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build 2.5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Build LayerFit 3 bits (sucesora): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil del autor con el selector de builds por Mac: https://huggingface.co/netprojects
