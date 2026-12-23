# NeXtagG/DeepSeek-V4.1-Flash-1214-E128-Code-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-E128-Code-GGUF es una cuantizacion GGUF podada y orientada a codigo del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario NeXtagG. Se trata de un modelo de arquitectura MoE (mixture of experts) en el que los expertos enrutados se han recortado de 384 a 128 por capa, seleccionando los 128 expertos con mayor uso de router sobre un conjunto de calibracion de prompts de codigo. El resultado es una variante pensada para ejecutarse en hardware domestico de gama media (por ejemplo, un par de GPU de 12 GB + 8 GB con el resto de pesos en RAM), manteniendo una tabla Engram leida de forma perezosa desde disco.

La relevancia de esta ficha radica en que muestra un caso extremo de compromiso entre tamano y capacidad: el modelo conserva el comportamiento de generacion de codigo del modelo base en tareas acotadas, pero destruye de forma severa el conocimiento general. Ademas, incorpora una ruta de ejecucion especifica mediante el motor Strata DS41 (SYCL para Intel Arc, con dispositivo Vulkan opcional para AMD Polaris), que expone una API compatible con OpenAI.

El modelo se distribuye en cinco shards GGUF con un total de 162,1 GB en el repositorio, y los pesos completos declarados en los metadatos del Hub son 386.054.328.944 parametros. La licencia es MIT, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, con expertos enrutados podados de 384 a 128 por capa; tabla Engram (`per_layer_token_embd.weight`) |
| Parametros totales | 386.054.328.944 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K, segun la configuracion de prueba con KV en f16); 131.072 tokens en la configuracion de llama.cpp reportada |
| Tipos de cuantizacion | GGUF UD-IQ1_M (mezcla de IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S para capas podadas e IQ4_NL para la tabla Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (5 shards) |

## Arquitectura y entrenamiento

El modelo es una variante podada del DeepSeek-V4.1-Flash-1214 original de DeepSeek, cuantizado en GGUF por Unsloth (UD-IQ1_M) y posteriormente sometido a una poda de expertos por parte de NeXtagG. La poda consiste en conservar, para cada capa, los 128 expertos con mayor uso de router sobre un conjunto de calibracion de prompts de codigo. El nuevo experto *j* corresponde al antiguo experto `keep[layer][j]` en orden ascendente; se recortan las losas de expertos (`ffn_{gate,up,down}_exps`), las filas del router (`ffn_gate_inp`) y los sesgos de enrutamiento (`exp_probs_b`, `exp_probs_b_vl`) con la misma lista de indices, y se fija `expert_count` a 128. No hubo reentrenamiento ni recuantizacion adicional.

La distribucion de los cinco shards es la siguiente: el primer shard (5,8 MB) contiene metadatos, tokenizer y claves `deepseek41.*` con `expert_count` = 128; los shards 2 a 4 (51 GB en total) contienen las capas con los expertos podados a 128 en cuantizaciones IQ1_S / IQ2_XXS / IQ2_XS / IQ2_S; y el shard 5 (110 GB) contiene la tabla Engram (`per_layer_token_embd.weight`, IQ4_NL), identica byte a byte al shard 5 de Unsloth. La tabla Engram se lee de forma perezosa desde disco.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco menciona innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo en multiples lenguajes: C++, NASM, Lua, LuaJIT, Rust, JavaScript, HTML, asm, Win32, UEFI, entre otros, segun los conjuntos de prueba reportados.
- Razonamiento en modo "thinking": la model card indica que con el razonamiento desactivado el rendimiento en el conjunto de 8 tareas de codigo cae de 8/8 a 3/8. El presupuesto de razonamiento usado en las pruebas es de 2048 tokens (`--reasoning-budget 2048`).
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; los conjuntos de prueba incluyen tareas de proyecto con cadenas, pero el modelo obtuvo 0/3 cadenas en ambos runtimes.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidades especiales: modo de razonamiento (etiquetas think), tabla Engram con lectura perezosa desde disco, y compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de conocimiento general: severamente danada por la poda; la model card advierte que ante "The capital of France is" el modelo podado escribe texto sin sentido, mientras que el modelo completo responde "Paris".

## Casos de uso

- Generacion de codigo en entornos con hardware domestico limitado: el modelo cabe en un par de GPU de 12 GB + 8 GB con el resto de pesos en RAM, lo que permite ejecutar un MoE de 386.000 millones de parametros en un equipo de escritorio para tareas de programacion acotadas.
- Asistencia de programacion en lenguajes de bajo nivel: los conjuntos de prueba incluyen asm, NASM, Win32, UEFI y DLL, donde el modelo logra 8/8 en el conjunto de 8 tareas con llama.cpp, lo que lo hace adecuado para generar fragmentos de codigo de sistema y utilidades de bajo nivel.
- Generacion de scripts para videojuegos y modding: las pruebas cubren CS2 events, Source 2 paths, CS2 cfg, VPK y CS2 share code, escenarios donde el modelo puede generar scripts y configuraciones especificas de esos ecosistemas.
- Prototipado de herramientas en Lua y LuaJIT: el modelo se evaluo en tareas de Lua y LuaJIT, por lo que puede emplearse para generar scripts de automatizacion y extensiones en esos lenguajes.
- Integracion en pipelines con API compatible con OpenAI: el motor Strata DS41 expone una API compatible con OpenAI (front end llama-server sobre el motor Strata), lo que permite conectar el modelo a clientes y orquestadores existentes sin adaptadores personalizados.
- Evaluacion de tecnicas de poda de expertos en MoE: el modelo sirve como caso de estudio reproducible para investigar el impacto de recortar expertos por uso de router sobre el rendimiento en codigo frente a conocimiento general.
- Ejecucion en GPUs Intel Arc y AMD Polaris: mediante el motor Strata DS41 (SYCL para Intel Arc con dispositivo Vulkan opcional para AMD Polaris), el modelo puede desplegarse en hardware que no dispone de soporte CUDA.

## Benchmarks y rendimiento

Los resultados reportados en la model card corresponden a evaluaciones estrictas, primera pasada, temperatura 0 y maximo 6000 tokens. Cada respuesta se compila y se ejecuta contra pruebas ocultas; una tarea se considera superada solo si pasan todas las pruebas.

| Conjunto | llama.cpp | Strata DS41 |
|---|---|---|
| 8 tareas: CS2 events, Source 2 paths, Lua, LuaJIT, asm, Linux, Win32, swapchain | 8/8 | 7/8 |
| v2, 10 tareas: asm, CS2, KV3, Lua, LuaJIT, /proc, stack VM, Win32, ticks | 9/10 | 7/10 |
| v3, 13 tareas: C++, NASM, Lua, CS2 cfg, Win32 UTF-16, Win32 tree, DLL, UEFI, VPK, CS2 share code, Rust, JS, HTML | 4/13 | 5/13 |
| Proyecto: 8 partes de un toolkit de CS2 (asm, C++, Lua, JS, DLL, EXE, UEFI, cfg) | 4/8 partes, 0/3 cadenas | 3/8 partes, 0/3 cadenas |

Velocidad de decodificacion en respuestas largas (v3 y proyecto): Strata DS41 4,96 y 5,1 tokens/s de media; llama.cpp 3,17 y 2,98 tokens/s.

En el hardware de prueba (Intel Arc B580 12 GB + AMD RX 580 8 GB, contexto 256K con KV en f16, top-4 expertos), Strata DS41 alcanza 5,7-6,7 tokens/s de decodificacion, y llama.cpp 3,3-5,5 tokens/s con `--override-kv deepseek41.expert_used_count=int:4 --reasoning-budget 2048 -c 131072`, KV en f16 y los expertos de las ultimas seis capas en la segunda GPU.

Ambos runtimes fallan de forma similar: identificadores mal escritos (`STD_OUTPUT_HINAME`, `re_cast`), sentencias sin terminar, marcadores de posicion como `0x...`, o deliberacion en la respuesta hasta agotar el limite de 6000 tokens. Una comparacion de logits en los mismos prompts no encontro errores numericos en el motor Strata: las diferencias entre Strata y llama.cpp son menores que las diferencias de llama.cpp consigo mismo con un reparto CPU/GPU distinto. Con enrutamiento top-4 sobre un modelo IQ1_M, esas pequenas diferencias cambian algunos tokens, de modo que tareas individuales pueden variar entre runtimes.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo esta disenado para caber en un par de GPU de 12 GB + 8 GB con el resto de pesos en RAM, y la tabla Engram se lee de forma perezosa desde disco.
- GPU recomendadas: Intel Arc B580 12 GB + AMD RX 580 8 GB es la configuracion probada. No se dispone de datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en configuraciones como la indicada (12 GB + 8 GB) con el resto de pesos en RAM; no se especifican otras combinaciones.
- Opciones de despliegue: llama.cpp (requiere una build que soporte la arquitectura `deepseek41`) y Strata DS41 (rama `ds41` del fork de Strata, motor SYCL para Intel Arc con dispositivo Vulkan opcional para AMD Polaris), que sirve una API compatible con OpenAI mediante un front end llama-server. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 5,7-6,7 tokens/s de decodificacion con Strata DS41 y 3,3-5,5 tokens/s con llama.cpp en el hardware de prueba; en respuestas largas, 4,96-5,1 tokens/s con Strata y 2,98-3,17 tokens/s con llama.cpp.
- Configuracion de llama.cpp usada: `--override-kv deepseek41.expert_used_count=int:4 --reasoning-budget 2048 -c 131072`, KV en f16, expertos de las ultimas seis capas en la segunda GPU y el resto en RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-E128-Code-GGUF | 386.054.328.944 (metadatos) | 256K (prueba); 131.072 en llama.cpp | MoE podado a 128 expertos por capa, orientado a codigo | MIT | Hugging Face (NeXtagG) |
| DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | MoE completo con 384 expertos por capa | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-GGUF (Unsloth) | no disponible | no disponible | Cuantizacion UD-IQ1_M sin poda de expertos | MIT | Hugging Face (unsloth) |

La comparativa se limita al linaje del propio modelo, ya que la informacion disponible no incluye alternativas de otros autores. El modelo podado conserva la licencia MIT y el formato GGUF del cuantizado de Unsloth, pero reduce los expertos enrutados de 384 a 128 por capa a cambio de un menor consumo de memoria y de una perdida severa de conocimiento general.

## Limitaciones y advertencias

- Conocimiento general gravemente danado: la model card advierte explicitamente que ante "The capital of France is" el modelo podado escribe texto sin sentido, mientras que el modelo completo responde "Paris". Debe usarse para codigo y verificarse sus respuestas.
- Riesgo de alucinacion elevado en tareas fuera del dominio de codigo para el que se calibro la poda.
- Fallos observados en generacion de codigo: identificadores mal escritos (`STD_OUTPUT_HINAME`, `re_cast`), sentencias sin terminar, marcadores de posicion como `0x...` y deliberacion hasta agotar el limite de 6000 tokens.
- El rendimiento cae drasticamente en tareas complejas: 4/13 en el conjunto v3 con llama.cpp y 0/3 cadenas en el proyecto de 8 partes.
- El razonamiento debe permanecer activado: con el razonamiento desactivado, el conjunto de 8 tareas de codigo baja de 8/8 a 3/8.
- Sensibilidad al enrutamiento top-4 sobre cuantizacion IQ1_M: pequenas diferencias numericas entre runtimes cambian tokens, por lo que tareas individuales pueden variar entre llama.cpp y Strata DS41.
- Requiere builds especificas: llama.cpp necesita soporte para la arquitectura `deepseek41`, y Strata DS41 esta en la rama `ds41` de un fork.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingue.
- Restricciones de licencia: MIT, igual que el modelo base, sin restricciones conocidas para uso comercial.
- La tabla Engram (shard 5, 110 GB) se lee de forma perezosa desde disco, lo que implica requisitos de almacenamiento y de acceso a disco durante la inferencia.
- No se dispone de datos sobre parametros activos, numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/NeXtagG/DeepSeek-V4.1-Flash-1214-E128-Code-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Fork de Strata (rama ds41): https://github.com/nextagg-zxc/Strata/tree/ds41
