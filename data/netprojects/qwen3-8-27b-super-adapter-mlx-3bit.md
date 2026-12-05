# netprojects/Qwen3.8-27B-super-adapter-MLX-3bit

## Resumen

Qwen3.8-27B-super-adapter-MLX-3bit es una cuantizacion en formato MLX de 3 bits del modelo harness-hub/Qwen3.8-27B-super-adapter, publicada por el usuario netprojects. Se trata de un merge del adaptador LoRA super-adapter de harness-hub sobre el modelo base Qwen/Qwen3.8-27B, convertido a MLX mediante mlx-vlm e incluyendo el codificador de vision y la capa MTP (multi-token prediction) de Qwen. El resultado es un modelo multimodal image-text-to-text de aproximadamente 28.500 millones de parametros, pensado para ejecutarse en Apple Silicon.

El interes principal del modelo reside en el adaptador de origen: harness-hub combina en un unico LoRA tres especialistas de reinforcement learning entrenados para tres agentes de programacion distintos (pi, Hermes Agent y OpenCode), fusionados a peso 1/2 cada uno sin entrenamiento adicional. Segun los resultados publicados por harness-hub, el adaptador mejora el rendimiento del modelo base en tareas de agente de codificacion (SWE-bench Pro hard 51 y Terminal-Bench 2.1), con un incremento medio de pass@1 del 55,5% al 63,5% con thinking activado, y reduce el numero de llamadas a herramientas por tarea entre un 19% y un 48%.

Esta build concreta cuantiza la mayoria de las capas lineales a 3 bits (afin afin, grupo 64), manteniendo a 4 bits el embedding de tokens, la capa de salida y las capas mas sensibles v_proj y down_proj (las ocho primeras y ocho ultimas capas y cada tercera capa intermedia), con un promedio de aproximadamente 3,91 bits por peso. El resultado ocupa 13,8 GB y esta pensado para Macs de 24 GB de memoria unificada. El autor indica que existe una build mas reciente (LayerFit-MLX-3bit) y que esta se mantiene en linea por compatibilidad con configuraciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8-27B) con capa MTP y codificador de vision, adaptado mediante LoRA fusionado y convertido a MLX |
| Parametros totales | 28.489.216.752 (aproximadamente 28,5 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits en la mayoria de capas lineales (afin, grupo 64); 4 bits en embedding de tokens, capa de salida, v_proj y down_proj; promedio de aproximadamente 3,91 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 13,8 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | harness-hub/Qwen3.8-27B-super-adapter (revision adb00e9), sobre Qwen/Qwen3.8-27B (revision 3756181) |
| Fecha de creacion | 2026-11-21 |
| Ultima actualizacion | 2026-12-01 |
| Descargas | 114 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal con codificador de vision y una capa MTP (multi-token prediction) que el autor conserva en la conversion a MLX mediante mlx-vlm. Sobre ese modelo base, harness-hub entrena y fusiona un super-adapter: un unico LoRA que agrega tres especialistas de reinforcement learning, uno por cada agente de codificacion (pi y Hermes Agent en el paso 160, OpenCode en el paso 150), combinados a peso 1/2 cada uno sin entrenamiento posterior. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas adicionales como DPO.

La build de netprojects aplica cuantizacion por capas: la mayoria de las capas lineales a 3 bits con cuantizacion afin y grupo 64, mientras que el embedding de tokens, la capa de salida y las capas v_proj y down_proj (las ocho primeras y ocho ultimas capas y cada tercera capa intermedia) se mantienen a 4 bits por su mayor sensibilidad. El autor reporta que esta build conserva el mismo siguiente token que la referencia bf16 en el 92,2% de los casos, con una divergencia KL de 0,0885 frente a bf16, y una puntuacion de 46/50 en GSM8K (50 preguntas).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de vision incluido en la conversion.
- Programacion y tareas de agente de codificacion, gracias al super-adapter entrenado sobre pi, Hermes Agent y OpenCode.
- Soporte de tool calling y function calling, orientado a flujos de agente con multiples pasos.
- Modo thinking activable mediante la plantilla de chat (etiquetas think), que harness-hub recomienda mantener activado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion con capa MTP (multi-token prediction) conservada en la conversion.

## Casos de uso

- Agente de codificacion en local sobre Apple Silicon: el modelo puede ejecutarse con mlx-lm o LM Studio MLX en un Mac de 24 GB y usarse con pi, Hermes Agent u OpenCode, aprovechando el super-adapter para reducir llamadas a herramientas entre un 19% y un 48% por tarea.
- Automatizacion de tareas de terminal: con Terminal-Bench 2.1 como referencia, el modelo es adecuado para agentes que ejecutan comandos, inspeccionan ficheros y resuelven tareas de sistema en un entorno controlado.
- Resolucion de issues de repositorio: el rendimiento reportado en SWE-bench Pro (47,1% a 66,7% bajo OpenCode) lo hace util para flujos de reparacion de bugs y generacion de parches en proyectos reales.
- Asistente de programacion integrado en el IDE o en el terminal: al exponer una API compatible con OpenAI mediante mlx_lm.server, puede conectarse a clientes existentes sin infraestructura adicional.
- Prototipado de agentes multimodales: la inclusion del codificador de vision permite experimentar con tareas que combinan capturas de pantalla, diagramas o imagenes con instrucciones de texto.
- Evaluacion de cuantizaciones en hardware de consumo: con 13,8 GB de pesos y 14,6 GB de pico de memoria para un prompt de 8K tokens, sirve para medir el impacto de la cuantizacion de 3 bits en tareas de razonamiento y codigo antes de decidir una build mayor.
- Despliegue en Macs de 24 GB para equipos pequenos: permite disponer de un modelo de 28,5 mil millones de parametros con capacidades de agente sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador de origen, comparando con el modelo base con el mismo esfuerzo de razonamiento:

| Modo | Metrica | Base | Super-adapter |
|---|---|---|---|
| Thinking on | pass@1 medio (6 pares harness-benchmark) | 55,5% | 63,5% |
| Thinking on | SWE-bench Pro (hard 51) bajo OpenCode | 47,1% | 66,7% |
| Thinking on | SWE-bench Pro (hard 51) bajo Hermes Agent | 45,1% | 60,8% |
| Thinking off | pass@1 medio (6 pares) | 39,5% | 49,0% |

El adaptador queda por delante en cinco de los seis pares harness-benchmark con thinking activado y en los seis con thinking desactivado, con reducciones de llamadas a herramientas del 19% al 48% (thinking on) y del 53% al 73% (thinking off).

Metricas de fidelidad de la cuantizacion de esta build, publicadas por netprojects:

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens | Memoria de Mac sugerida |
|---|---|---|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 99,5% | 0,0014 | 45/50 | 23,4 GB | 36 GB+ |
| MLX-8bit | 30,0 GB | 99,6% | 0,0005 | 45/50 | 29,7 GB | 48 GB+ |
| MLX-4bit | 16,3 GB | 96,2% | 0,0194 | 45/50 | 17,1 GB | 32 GB+ |
| MLX-3bit (esta build) | 13,8 GB | 92,2% | 0,0885 | 46/50 | 14,6 GB | 24 GB+ |
| MLX-2.5bit | 11,8 GB | 85,2% | 0,2433 | 41/50 | 13,8 GB | 24 GB+ |
| bf16 (referencia local) | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 13,8 GB de pesos; 14,6 GB de pico de memoria con un prompt de 8K tokens.
- Memoria de Mac sugerida: 24 GB o superior. Cabe en Macs de 24 GB; en Macs de 16 GB solo como opcion forzada (stretch), cerrando otras aplicaciones y limitando el prompt a unos miles de tokens.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o mas. No se proporcionan datos para GPU NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Opciones de despliegue: mlx-lm (version 0.32.2 o superior) con servidor compatible con OpenAI, mlx-vlm, LM Studio en modo MLX. Existe tambien una variante GGUF del mismo modelo para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-super-adapter-MLX-3bit (esta build) | 28,5 mil millones | no disponible | MLX, 3 bits (promedio 3,91) | apache-2.0 | Hugging Face, 114 descargas |
| netprojects/Qwen3.8-27B-super-adapter-MLX-6bit | 28,5 mil millones | no disponible | MLX, 6 bits | apache-2.0 | Hugging Face, recomendada por el autor |
| netprojects/Qwen3.8-27B-super-adapter-MLX-4bit | 28,5 mil millones | no disponible | MLX, 4 bits | apache-2.0 | Hugging Face |
| netprojects/Qwen3.8-27B-super-adapter-GGUF (Q3_K_M) | 28,5 mil millones | no disponible | GGUF, 13,5 GB | apache-2.0 | Hugging Face, para llama.cpp, Ollama y LM Studio |

No se dispone de datos de benchmarks comparativos frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits reduce la fidelidad frente a bf16: solo el 92,2% de los siguientes tokens coinciden con la referencia y la divergencia KL es de 0,0885, muy superior a la de las builds de 4, 6 y 8 bits. Para produccion con requisitos de calidad alta, el autor recomienda la build de 6 bits.
- El modelo esta construido especificamente para Apple Silicon y el runtime MLX; no es directamente utilizable en GPU NVIDIA sin conversion a otro formato.
- El adaptador de origen esta entrenado para tres agentes concretos (pi, Hermes Agent y OpenCode). Fuera de esos harness el beneficio puede no mantenerse; harness-hub recomienda usar el especialista de cada harness cuando se trabaje con uno solo y thinking desactivado.
- Existe una build mas reciente (LayerFit-MLX-3bit) que el autor considera sucesora; esta se mantiene solo por compatibilidad.
- No se especifican los idiomas soportados ni la longitud de contexto en la informacion disponible, lo que impide garantizar un comportamiento multilingue o contextos largos.
- No se detallan sesgos conocidos ni tasas de alucinacion; como modelo de 28,5 mil millones de parametros cuantizado a 3 bits, es esperable una mayor propension a errores en tareas de razonamiento largo que las builds de mayor precision.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B y del adaptador original antes de desplegarlo en produccion.
- El modelo tiene un volumen de adopcion muy bajo (114 descargas, 0 likes) y no se han publicado evaluaciones independientes de esta build concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-3bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build sucesora LayerFit-MLX-3bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit
- Build MLX-6bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Build MLX-8bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Build MLX-4bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-4bit
- Build MLX-2.5bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-2.5bit
- Variante GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-GGUF
- Especialista pi en MLX: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Especialista Hermes Agent en MLX: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Especialista OpenCode en MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Repositorio pi: https://github.com/earendil-works/pi
- Repositorio Hermes Agent: https://github.com/NousResearch/hermes-agent
- OpenCode: https://opencode.ai
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
