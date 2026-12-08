# sarimahsan101/Spire-9B-RL-GGUF

## Resumen

Spire-9B-RL es un modelo de lenguaje de 9.653 millones de parametros especializado en la generacion de shaders de computo para GPU, desarrollado por el usuario sarimahsan101 a partir de Qwen/Qwen3.5-9B. El modelo se entrena en dos fases: primero un ajuste fino supervisado (SFT) con LoRA en BF16 y despues un refuerzo con GRPO verificado contra un compilador real de Vulkan (SPIR-V) y WebGPU, lo que garantiza que las muestras de entrenamiento compilan y ejecutan correctamente en GPU.

El problema que resuelve es muy concreto: los modelos generalistas fallan de forma sistematica al generar shaders de computo standalone, especialmente en GLSL de Vulkan con `#version 450`, donde el modelo base Qwen3.5-9B obtiene un 0,0% de Pass@1. Spire-9B-RL eleva esa cifra al 65,4% en GLSL y al 59,6% global, superando incluso a Qwen3.5-27B Base pese a ser tres veces mas pequeno.

Es relevante ahora porque cubre un nicho poco atendido (programacion de GPU de bajo nivel para Vulkan y WebGPU) con un modelo de 9B que cabe en hardware consumer y se distribuye en cuantizaciones GGUF, lo que facilita su despliegue local en flujos de trabajo de desarrollo grafico y computo en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles de atencion no disponibles) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0; pesos base en BF16/safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9,65 mil millones de parametros, y se especializa mediante un pipeline de dos etapas. La primera es un ajuste fino supervisado con LoRA en BF16 sobre tareas de generacion de shaders de computo. La segunda es un entrenamiento con GRPO (Group Relative Policy Optimization) en el que las recompensas se calculan con verificacion de ejecucion real: cada shader generado debe pasar validacion con `glslangValidator -V` y `spirv-val` (GLSL) o `naga`/`wgpu` (WGSL), ejecutarse en una GPU real sin perdida de dispositivo ni accesos fuera de rango, y coincidir numericamente con referencias de NumPy/PyTorch con tolerancias `atol=1e-3` y `rtol=1e-2`.

La innovacion principal es ese bucle de refuerzo verificado por ejecucion: el modelo no aprende de shaders plausibles, sino de shaders que compilan, ejecutan y producen resultados correctos. La model card reporta que el GRPO verificado mejora o iguala al SFT en las ocho categorias de kernels de computo, con las mayores ganancias en kernels algoritmicamente dificiles (cuantizacion +13,6 pp, scan y sort +12,5 pp, reduccion +10,7 pp, atencion +8,3 pp). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset.

## Capacidades

- Generacion de shaders de computo standalone en Vulkan GLSL (`#version 450`) y WebGPU WGSL a partir de especificaciones en lenguaje natural.
- Reparacion de kernels rotos a partir de diagnosticos de compilador y de runtime.
- Traduccion entre GLSL y WGSL.
- Cobertura de dominios de kernels: elementwise, cuantizacion, movimiento de datos, scan y sort, multiplicacion de matrices, reduccion, atencion y procesamiento de datos.
- Generacion de codigo y razonamiento heredados del modelo base Qwen3.5-9B (no evaluados especificamente en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este fine-tune.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: la evaluacion se realiza con `enable_thinking=False`; no se detalla el comportamiento con etiquetas think activas.

## Casos de uso

- Generacion de kernels de computo en Vulkan para pipelines de render y calculo: el modelo escribe shaders GLSL `#version 450` completos a partir de una descripcion funcional, con un 65,4% de Pass@1 verificado en compilacion, ejecucion y equivalencia numerica, lo que lo hace util como primer borrador en desarrollo de motores graficos.
- Desarrollo de aplicaciones WebGPU: genera shaders WGSL validables con `naga`/`wgpu`, adecuado para prototipado rapido en navegador y en aplicaciones web con computo en GPU.
- Reparacion automatizada de shaders: dado un kernel que falla y los mensajes del compilador o del runtime, el modelo propone correcciones, gracias al entrenamiento con diagnosticos reales.
- Traduccion de codigo entre GLSL y WGSL: util para portar kernels existentes entre Vulkan y WebGPU sin reescribirlos desde cero.
- Optimizacion de kernels de cuantizacion y reduccion: son las categorias con mayores ganancias tras el GRPO (68,2% y 46,4% de Pass@1), utiles en pipelines de inferencia de modelos y procesamiento de tensores en GPU.
- Asistente de codigo especializado integrado en IDE o CI: el modelo puede generar y validar shaders en un pipeline que ejecute `glslangValidator` y `spirv-val` como paso de comprobacion, con un 91,8% de tasa de compilacion.
- Educacion y prototipado en computo GPU: permite a desarrolladores sin experiencia en SPIR-V obtener kernels funcionales que sirven como punto de partida.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el benchmark propio Spire Held-Out 104 (208 tests, GLSL + WGSL), con decodificacion greedy (`do_sample=False`, `enable_thinking=False`):

| Modelo | Metodo | Compile rate | Run rate | Pass@1 global | Pass@1 GLSL | Pass@1 WGSL |
|---|---|---:|---:|---:|---:|---:|
| Qwen3.5-9B | Base zero-shot | 32,7% | 30,3% | 20,7% (43/208) | 0,0% (0/104) | 41,3% (43/104) |
| Qwen3.5-27B | Base zero-shot | 76,4% | 62,5% | 42,8% (89/208) | 15,4% (16/104) | 70,2% (73/104) |
| Spire-9B-SFT | LoRA SFT BF16 | 91,4% | 90,9% | 52,9% (110/208) | 52,9% (55/104) | 52,9% (55/104) |
| Spire-9B-RL | SFT + GRPO verificado | 91,8% | 91,8% | 59,6% (124/208) | 65,4% (68/104) | 53,8% (56/104) |

Desglose por categoria (SFT frente a RL):

| Categoria de kernel | Tests | SFT | RL | Ganancia RL |
|---|---:|---:|---:|---:|
| Elementwise | 34 | 94,1% | 97,1% | +2,9 pp |
| Cuantizacion | 22 | 54,6% | 68,2% | +13,6 pp |
| Movimiento de datos | 22 | 63,6% | 68,2% | +4,5 pp |
| Scan y sort | 24 | 41,7% | 54,2% | +12,5 pp |
| Multiplicacion de matrices | 28 | 50,0% | 53,6% | +3,6 pp |
| Reduccion | 28 | 35,7% | 46,4% | +10,7 pp |
| Atencion y datos | 24 | 37,5% | 45,8% | +8,3 pp |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 9,65B de parametros. En BF16 requiere aproximadamente 19,3 GB; en Q8_0 unos 10 GB; en Q5_K_M unos 6,5-7 GB; en Q4_K_M unos 5,5-6 GB (estimaciones orientativas a partir del tamano del repo de 19,3 GB y del numero de parametros).
- GPU recomendadas: A100 o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) para BF16 o Q8_0; RTX 3090/4080 (16-24 GB) para Q8_0; GPUs de 8 GB para Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con cuantizacion GGUF Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM o TGI para safetensors en BF16; transformers para uso directo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 global (Spire 104) | Pass@1 GLSL | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Spire-9B-RL | 9,65B | no disponible | 59,6% | 65,4% | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-9B Base | 9,65B | no disponible | 20,7% | 0,0% | segun modelo base | Hugging Face |
| Qwen3.5-27B Base | 27B | no disponible | 42,8% | 15,4% | segun modelo base | Hugging Face |

No se dispone de datos de otros modelos especializados en shaders de computo para una comparativa mas amplia.

## Limitaciones y advertencias

- El modelo solo declara ingles como idioma soportado; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- La especializacion es muy estrecha: esta optimizado para shaders GLSL y WGSL de computo, y no se han publicado evaluaciones de sus capacidades generales de codigo, razonamiento o matematicas tras el fine-tune.
- Los benchmarks son propios (Spire Held-Out 104) y estan declarados por el autor con `verified: false`; no han sido validados de forma independiente.
- Los resultados en WGSL (53,8%) son inferiores a los del modelo base Qwen3.5-27B (70,2%), por lo que para tareas puramente WGSL un modelo mayor puede ser mejor opcion.
- Riesgo de alucinacion en APIs de Vulkan/WebGPU y en detalles de sintaxis no cubiertos por el conjunto de entrenamiento; se recomienda validar siempre con `glslangValidator`/`spirv-val` o `naga`.
- No hay informacion sobre sesgos, numero de tokens de entrenamiento ni composicion del dataset.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-9B y el cumplimiento de sus terminos.
- El modelo tiene 47 descargas y 0 likes; es un proyecto reciente sin adopcion comunitaria significativa, por lo que conviene tratarlo como experimental en produccion.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de casos de uso con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sarimahsan101/Spire-9B-RL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo RL en safetensors (referenciado en la model card): https://huggingface.co/sarimahsan101/Spire-9B-RL
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
