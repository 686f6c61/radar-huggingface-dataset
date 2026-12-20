# NeXtagG/DeepSeek-V4.1-Flash-1214-E128-Code-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-E128-Code-GGUF es una cuantización GGUF podada de forma agresiva del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario NeXtagG. Se trata de un modelo de arquitectura MoE (Mixture of Experts) orientado a generación de código, en el que los expertos enrutados de cada capa se han reducido de 384 a 128, seleccionando los expertos con mayor uso del router sobre un conjunto de calibración de prompts de código. El resultado es un modelo de aproximadamente 386.000 millones de parámetros totales (según metadatos del Hub), distribuido en cinco shards GGUF que suman 162,1 GB, pensado para ejecutarse en hardware doméstico modesto (por ejemplo, una pareja de GPU de 12 GB + 8 GB con el resto de pesos en RAM).

El modelo parte de la cuantización UD-IQ1_M de Unsloth y conserva la tabla Engram (shard 5, 110 GB, en IQ4_NL) byte a byte idéntica a la del modelo base cuantizado. La poda de expertos no implica reentrenamiento ni recuantización posterior: se eliminan filas del router y los bloques de expertos según un índice seleccionado, y se ajusta `expert_count` a 128. El autor advierte explícitamente de que el conocimiento general está gravemente degradado por la poda y recomienda usarlo únicamente para tareas de código.

La relevancia actual del modelo radica en su enfoque de "código en hardware pequeño": demuestra que es posible ejecutar un MoE de cientos de miles de millones de parámetros en GPUs de consumo mediante poda selectiva de expertos y carga perezosa de la tabla Engram desde disco, con velocidades de decodificación de entre 3,3 y 6,7 tokens por segundo en un Intel Arc B580 + AMD RX 580.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer con tabla Engram; arquitectura `deepseek41` |
| Parametros totales | 386.054.328.944 (metadatos Hub); expertos enrutados podados de 384 a 128 por capa |
| Parametros activos | No disponible (el modelo usa top-4 expertos en las pruebas del autor) |
| Longitud de contexto | Hasta 262.144 tokens (256K) en Strata DS41; 131.072 tokens (128K) en las pruebas con llama.cpp |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S (expertos enrutados, según UD-IQ1_M); IQ4_NL (tabla Engram) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (5 shards) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE de DeepSeek V4.1 Flash, con capas de expertos enrutados (`ffn_{gate,up,down}_exps`), router (`ffn_gate_inp`) y sesgos de enrutamiento (`exp_probs_b`, `exp_probs_b_vl`). La innovación principal de esta publicación es la poda de expertos: para cada capa se conservan los 128 expertos con mayor uso del router sobre un conjunto de calibración de código, y se recortan las filas correspondientes del router y los sesgos con el mismo índice. El nuevo experto *j* corresponde al antiguo experto `keep[layer][j]` en orden ascendente. No hay reentrenamiento ni recuantización posterior: los pesos conservados mantienen la cuantización original de UD-IQ1_M.

El modelo incluye una tabla Engram (`per_layer_token_embd.weight`) de 110 GB en IQ4_NL, idéntica a la del shard 5 de Unsloth, que se lee de forma perezosa desde disco. Los datos de entrenamiento originales del modelo base no se detallan en la información disponible; tampoco se especifica si hubo RLHF o DPO en el entrenamiento del modelo base. El autor indica que el modelo dispone de modo de razonamiento (etiquetas think) y que desactivarlo degrada notablemente el rendimiento en código (de 8/8 a 3/8 en el conjunto de 8 tareas).

## Capacidades

- Generación de código en múltiples lenguajes y dominios: Lua, LuaJIT, ensamblador (asm), Linux, Win32, paths de Source 2, eventos de CS2, KV3, swapchain, ticks y máquinas de pila.
- Razonamiento multi-paso con modo de razonamiento activado (etiquetas think); el autor recomienda mantenerlo activado.
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecución en llama.cpp (con soporte para la arquitectura `deepseek41`) y en el motor Strata DS41 (SYCL para Intel Arc, con dispositivo Vulkan opcional para AMD Polaris).
- API compatible con OpenAI a través del front-end `llama-server` sobre el motor Strata.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en hardware doméstico: el modelo permite ejecutar un MoE de ~386.000 millones de parámetros en una pareja de GPU de 12 GB + 8 GB con el resto de pesos en RAM, gracias a la poda de expertos y a la carga perezosa de la tabla Engram. Es adecuado para desarrolladores que quieren un modelo de código local sin infraestructura de centro de datos.
- Asistencia de programación en Lua y LuaJIT: el conjunto de evaluación del autor incluye tareas específicas de Lua y LuaJIT, con 8/8 y 9/10 de aciertos en los conjuntos v1 y v2 respectivamente en llama.cpp, lo que lo hace útil para scripting de videojuegos y herramientas embebidas.
- Programación de bajo nivel (ensamblador, Win32, Linux): el modelo ha sido evaluado en tareas de asm, Win32 y Linux, con resultados de 8/8 y 9/10 en los conjuntos del autor, lo que lo hace aplicable a tareas de sistemas y binarios.
- Desarrollo de mods y herramientas para Source 2 / CS2: el conjunto de evaluación incluye eventos de CS2 y paths de Source 2, por lo que el modelo es adecuado para generar código de integración con la API de Source 2 y eventos del juego.
- Prototipado de motores gráficos y swapchains: la evaluación incluye tareas de swapchain y KV3, lo que lo hace útil para generar código de inicialización de dispositivos gráficos y estructuras de datos de bajo nivel.
- Inferencia local con API compatible con OpenAI: el motor Strata DS41 sirve una API compatible con OpenAI, lo que permite integrar el modelo en pipelines existentes que esperan un endpoint tipo OpenAI sin cambiar el código cliente.
- Evaluación de técnicas de poda de MoE: el modelo sirve como caso de estudio reproducible de poda selectiva de expertos por uso del router, con shards y metodología documentados, útil para investigadores que estudian compresión de MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluación estricta, primera pasada, temperatura 0, máximo 6000 tokens; cada respuesta se compila y ejecuta contra tests ocultos; una tarea pasa solo si pasan todos los tests):

| Conjunto | llama.cpp | Strata DS41 |
|---|---|---|
| 8 tareas: eventos CS2, paths de Source 2, Lua, LuaJIT, asm, Linux, Win32, swapchain | 8/8 | 7/8 |
| v2, 10 tareas: asm, CS2, KV3, Lua, LuaJIT, /proc, stack VM, Win32, ticks | 9/10 | 7/10 |
| v3, 13 tareas | pendiente | pendiente |
| project, 8 partes | pendiente | pendiente |

El autor señala que los fallos de Strata se deben mayoritariamente a un patrón: el modelo termina su razonamiento y sigue deliberando en la respuesta hasta agotar el límite de 6000 tokens, sin llegar a emitir código. Con el razonamiento desactivado, el conjunto de 8 tareas cae de 8/8 a 3/8.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el modelo cabe en una pareja de GPU de 12 GB + 8 GB con el resto de pesos en RAM; la tabla Engram (110 GB) se lee de forma perezosa desde disco.
- GPU recomendadas: configuración probada con Intel Arc B580 (12 GB) + AMD RX 580 (8 GB). El motor Strata DS41 usa SYCL para Intel Arc y Vulkan opcional para AMD Polaris.
- Cabe en GPU de consumo: sí, en la configuración de 12 GB + 8 GB descrita; no se especifican otras combinaciones.
- Opciones de despliegue: llama.cpp (requiere una build con soporte para la arquitectura `deepseek41`), Strata DS41 (rama `ds41` del fork de Strata, con API compatible con OpenAI mediante `llama-server`).
- Ajustes usados en llama.cpp: `--override-kv deepseek41.expert_used_count=int:4 --reasoning-budget 2048 -c 131072`, caché KV en f16, expertos de las últimas seis capas en la segunda GPU y el resto en RAM.
- Latencia y throughput: 5,7–6,7 tokens/s de decodificación en Strata DS41 con contexto de 256K (KV en f16, top-4 expertos) sobre Intel Arc B580 + AMD RX 580; 3,3–5,5 tokens/s en llama.cpp sobre el mismo hardware.
- Almacenamiento: 162,1 GB para los cinco shards GGUF, que deben descargarse en una misma carpeta y cargarse apuntando al primer shard.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-E128-Code-GGUF (este) | ~386.000 M totales, 128 expertos por capa (podado) | Hasta 256K (Strata) / 128K (llama.cpp) | 8/8 y 9/10 en conjuntos de código del autor | MIT | Hugging Face, GGUF |
| DeepSeek-V4.1-Flash-1214 (original) | No disponible | No disponible | No disponible | MIT (según el autor) | Hugging Face |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF (UD-IQ1_M) | No disponible | No disponible | No disponible | MIT (según el autor) | Hugging Face, GGUF |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de código de tamaño similar (por ejemplo, variantes de Qwen o Llama); se indica "no disponible".

## Limitaciones y advertencias

- El conocimiento general está gravemente dañado por la poda: el autor advierte que, preguntado "The capital of France is", el modelo podado escribe sinsentidos, mientras que el modelo completo responde "Paris". Debe usarse solo para código y verificarse sus respuestas.
- Riesgo de alucinación elevado en tareas fuera del dominio de código debido a la poda de expertos.
- El modo de razonamiento debe mantenerse activado: desactivarlo reduce el rendimiento en el conjunto de 8 tareas de 8/8 a 3/8.
- En Strata DS41, el modelo tiende a seguir deliberando en la respuesta tras terminar el razonamiento hasta agotar el límite de 6000 tokens, sin emitir código, lo que provoca fallos en algunas tareas.
- Requiere una build de llama.cpp con soporte para la arquitectura `deepseek41`; las builds estándar pueden no cargar el modelo.
- El modelo ocupa 162,1 GB en disco y necesita leer la tabla Engram (110 GB) de forma perezosa desde disco, lo que exige almacenamiento rápido.
- Los idiomas soportados no están documentados; no se garantiza un rendimiento multilingüe adecuado.
- La licencia MIT permite uso comercial, pero el modelo base y la cuantización original son de terceros (DeepSeek y Unsloth); conviene revisar sus condiciones.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y los conjuntos de evaluación v3 y project están pendientes, por lo que la evidencia de rendimiento es limitada.
- No se han documentado capacidades de tool calling, agentes o visión; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeXtagG/DeepSeek-V4.1-Flash-1214-E128-Code-GGUF
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización UD-IQ1_M de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Fork de Strata (rama `ds41`): https://github.com/nextagg-zxc/Strata/tree/ds41
- Documentación del motor Strata DS41: `engine/sycl/src/deepseek41/README.md` dentro del repositorio de Strata
