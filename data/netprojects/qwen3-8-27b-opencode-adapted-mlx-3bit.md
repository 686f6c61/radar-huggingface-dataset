# netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit

## Resumen

Qwen3.8-27B-opencode-adapted-MLX-3bit es una cuantizacion en formato MLX de 3 bits del adaptador LoRA `harness-hub/Qwen3.8-27B-opencode-adapted`, fusionado sobre el modelo base `Qwen/Qwen3.8-27B`. Lo publica el usuario `netprojects` con el objetivo de hacer viable en Macs de 24 GB de memoria unificado un modelo de 27 000 millones de parametros especializado en tareas de agente de programacion (software engineering y terminal), con capacidades de vision integradas en el encoder. El modelo pesa 13,8 GB, lo que permite cargarlo en Apple Silicon de gama media-alta sin recurrir a cuantizaciones GGUF de llama.cpp.

El interes practico reside en que el adaptador original fue entrenado con aprendizaje por refuerzo (AsyncGRPO sobre TRL) para ser el motor del agente de codigo OpenCode, con mejoras publicadas de SWE-bench Pro (hard 51) del 35,3 % al 51,0 % y de Terminal-Bench 2.1 del 46,4 % al 52,4 % respecto al modelo base, manteniendo el modo de razonamiento desactivado. Esta build concreta es la mas pequena de la familia MLX publicada por el autor y esta marcada como superada por una build posterior con asignacion de bits por capa (LayerFit).

La relevancia actual es doble: por un lado, demuestra que un modelo de 27B con adaptacion por RL para agentes de codigo puede ejecutarse localmente en hardware de consumo Apple; por otro, ilustra el coste de fidelidad de una cuantizacion agresiva, con una tasa de coincidencia del 93,4 % en el siguiente token respecto a bf16 y una divergencia KL de 0,0812, muy superior a las builds de 6 y 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capa MTP, familia Qwen3.5; adaptador LoRA fusionado |
| Parametros totales | 28 489 216 752 (28,49 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 3 bits (afin, grupo 64) en la mayoria de capas lineales; 4 bits en embedding de tokens, capa de salida y capas v_proj/down_proj sensibles (primeras y ultimas ocho capas y cada tercera intermedia); ~3,9 bits por peso en promedio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto. Sobre el se aplico un adaptador LoRA entrenado por `harness-hub` mediante aprendizaje por refuerzo con AsyncGRPO en la libreria TRL, orientado especificamente a tareas de ingenieria de software y uso de terminal dentro del agente OpenCode. La fusion del adaptador y la conversion a MLX se realizaron con mlx-vlm, incluyendo el encoder de vision y la capa MTP (multi-token prediction) de Qwen.

La cuantizacion es mixta: la mayoria de capas lineales usan 3 bits con cuantizacion afin y tamano de grupo 64, mientras que el embedding de tokens, la capa de salida y las proyecciones mas sensibles (v_proj y down_proj de las primeras y ultimas ocho capas, mas cada tercera capa intermedia) se mantienen en 4 bits. El resultado es una media de aproximadamente 3,9 bits por peso. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion exacta del dataset de RL del adaptador.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.8-27B.
- Generacion y edicion de codigo en tareas de ingenieria de software, con especializacion via RL en resolucion de bugs y parches.
- Ejecucion de tareas de terminal y linea de comandos (Terminal-Bench), incluyendo interpretacion de salidas y encadenamiento de comandos.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de vision incluido en la conversion MLX.
- Uso como motor de agente de codigo en OpenCode mediante API compatible con OpenAI servida por mlx-lm.
- Soporte de modo de razonamiento (thinking) del modelo base, aunque el adaptador fue entrenado y evaluado con thinking desactivado y se recomienda mantenerlo apagado.
- Compatibilidad con LM Studio en su variante MLX y con mlx-vlm para entradas multimodales.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Reparacion de tests fallidos en local: el modelo esta entrenado para diagnosticar y corregir fallos en suites de pruebas (por ejemplo, `tests/test_parser.py`) usando el flujo de OpenCode con thinking off, sin enviar codigo a la nube.
- Automatizacion de tareas de terminal en Mac: interpretacion de salidas de comandos, encadenamiento de utilidades Unix y resolucion de errores de entorno, aprovechando el entrenamiento especifico en Terminal-Bench 2.1.
- Agente de codigo en estaciones de trabajo Apple Silicon de 24 GB: al ocupar 13,8 GB, deja margen para macOS y prompts largos, permitiendo ejecutar un agente de 27B en un MacBook Pro o Mac mini de gama media.
- Asistente de refactorizacion en proyectos privados: al ejecutarse localmente y con licencia Apache 2.0, es apto para codigo propietario que no puede salir de la red corporativa.
- Analisis de capturas de pantalla o diagramas tecnicos: la pipeline image-text-to-text permite pasar imagenes (por ejemplo, errores en pantalla o esquemas de arquitectura) junto con instrucciones de codigo.
- Prototipado de flujos agente multi-paso: integrable via servidor OpenAI-compatible de mlx-lm en herramientas que esperen esa API, util para validar pipelines de agentes antes de migrar a infraestructura GPU.
- Evaluacion comparativa de cuantizaciones: sirve como referencia de baja fidelidad frente a las builds de 4, 6 y 8 bits del mismo autor para medir el impacto de la cuantizacion en tareas de codigo.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador (OpenCode, thinking off) y metricas de fidelidad de cuantizacion frente a bf16:

| Metrica | Base Qwen3.8-27B | Adaptador opencode | Esta build (3 bits) |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 35,3 % | 51,0 % | No disponible |
| Terminal-Bench 2.1 | 46,4 % | 52,4 % | No disponible |
| Coincidencia siguiente token vs bf16 | Referencia | Referencia | 93,4 % |
| KL vs bf16 | 0 | 0 | 0,0812 |

Comparativa de fidelidad entre builds MLX del mismo autor:

| Build | Tamano | Coincidencia siguiente token | KL vs bf16 |
|---|---|---|---|
| 8 bits | 30,0 GB | 99,2 % | 0,0004 |
| 6 bits (recomendada) | 23,1 GB | 98,7 % | 0,0014 |
| 4 bits | 16,3 GB | 96,7 % | 0,0203 |
| 3 bits (esta build) | 13,8 GB | 93,4 % | 0,0812 |
| bf16 | 55,6 GB | Referencia | Referencia |

No se han publicado resultados de benchmarks de tareas (SWE-bench, Terminal-Bench) especificos para esta cuantizacion de 3 bits en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,8 GB de pesos mas overhead de contexto y KV cache; el autor la situa en Macs de 24 GB dejando margen para macOS y prompts largos.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el framework MLX; no es ejecutable en CUDA sin reconversion.
- Cabe en GPU de consumo: si, en Macs de 24 GB o mas. Para 16 GB existe una build GGUF IQ2_M de 10,2 GB del mismo autor, no esta MLX de 3 bits.
- Opciones de despliegue: mlx-lm (servidor OpenAI-compatible con `mlx_lm.server`), mlx-vlm para entradas multimodales, LM Studio en su backend MLX. No compatible con vLLM, TGI ni llama.cpp en este formato.
- Throughput y latencia: no disponibles en la informacion proporcionada.
- Ajuste opcional: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el limite de memoria de GPU en Macs de 16 GB (no aplica a esta build de 24 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Esta build (3 bits MLX) | 28,49 B | No disponible | MLX safetensors | Apache 2.0 | 13,8 GB, 93,4 % coincidencia vs bf16 |
| Misma familia, 6 bits MLX | 28,49 B | No disponible | MLX safetensors | Apache 2.0 | 23,1 GB, 98,7 % coincidencia, recomendada por el autor |
| Misma familia, GGUF Q3_K_M | 28,49 B | No disponible | GGUF | Apache 2.0 | 13,5 GB, para llama.cpp/Ollama/LM Studio |
| Qwen/Qwen3.8-27B base | 27 B (nominal) | No disponible | safetensors | Apache 2.0 | Sin adaptacion a agentes de codigo; SWE-bench Pro 35,3 % |

No se dispone de datos de otros modelos de la misma categoria (por ejemplo, alternativas de 27-32B especializadas en agentes de codigo) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad de forma notable: solo el 93,4 % de coincidencia en el siguiente token y KL de 0,0812 frente a bf16, ordenes de magnitud peor que las builds de 6 y 8 bits. El propio autor recomienda la de 6 bits como equilibrio.
- Build marcada como superada por `Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit`, que asigna bits por capa; se mantiene solo por compatibilidad con instalaciones existentes.
- El adaptador fue entrenado y evaluado con thinking desactivado; usarlo con thinking activado puede degradar el rendimiento respecto a los resultados publicados.
- Riesgo de alucinacion en generacion de codigo y comandos de terminal: no hay datos publicados sobre tasas de error especificas de esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen3.8-27B.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue equivalente al del modelo base.
- Longitud de contexto: no disponible; el autor menciona "prompts largos" pero sin cifra concreta.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador deben verificarse por separado en sus respectivas cards.
- Dependencia exclusiva de Apple Silicon y MLX: no hay ruta de despliegue en CUDA, ROCm ni TPU para esta build.
- La model card incluye una tabla de seleccion de build por memoria de Mac; respetar esa guia evita fallos por falta de memoria unificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build recomendada de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Build LayerFit de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- Build LayerFit de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Perfil del autor: https://huggingface.co/netprojects
- Agente OpenCode: https://opencode.ai
- Configuracion de OpenCode: https://opencode.ai/config.json
