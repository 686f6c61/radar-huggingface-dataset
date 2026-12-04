# sarimahsan101/Spire-9B-RL

## Resumen

Spire-9B-RL es un modelo de lenguaje de 9.653 millones de parametros especializado en la generacion de shaders de computo para GPU. Lo desarrolla el usuario sarimahsan101 y deriva del modelo base Qwen/Qwen3.5-9B mediante un ajuste fino en dos fases: primero un SFT con LoRA en BF16 y despues un entrenamiento con GRPO verificada por ejecucion contra un compilador real de Vulkan (SPIR-V) y WebGPU. El modelo resuelve un problema muy concreto: escribir kernels de computo correctos en GLSL (Vulkan, `#version 450`) y WGSL (WebGPU) a partir de especificaciones en lenguaje natural, ademas de reparar kernels rotos a partir de diagnosticos de compilacion y traducir entre ambos lenguajes.

La relevancia del modelo esta en el salto cuantitativo que consigue sobre su propio base: pasa de un 20,7 % a un 59,6 % de Pass@1 en el benchmark interno de 104 tareas retenidas (208 tests), con una mejora de +38,9 puntos porcentuales. En GLSL Vulkan, donde el base puntua un 0,0 %, alcanza el 65,4 %. Ademas supera al Qwen3.5-27B base (tres veces mas grande) en +16,8 puntos porcentuales globales y +50,0 en GLSL.

Arquitectura transformer heredada de Qwen3.5, 9B de parametros, licencia Apache 2.0 y pesos en safetensors (con versiones GGUF Q4_K_M, Q5_K_M y Q8_0 publicadas aparte). Es un modelo de nicho, orientado a ingenieria de shaders y computo GPU, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original); GGUF Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de 9B parametros, y se ajusta en dos etapas. La primera es un SFT con LoRA en BF16 sobre el modelo base, que eleva el Pass@1 global del 20,7 % al 52,9 % y, de forma especialmente llamativa, lleva el GLSL Vulkan del 0,0 % al 52,9 %. La segunda etapa aplica GRPO (Group Relative Policy Optimization) con verificacion por ejecucion: cada shader generado se compila y valida con `glslangValidator -V` y `spirv-val` en el caso de GLSL, o con `naga`/`wgpu` en el de WGSL, se ejecuta en una GPU real y se compara numericamente con salidas de referencia en NumPy/PyTorch (atol=1e-3, rtol=1e-2). Esta senal de recompensa basada en ejecucion real es la innovacion tecnica central: el modelo aprende de si el shader compila, corre y produce resultados correctos, no de coincidencia textual.

El resultado es que el GRPO anade +6,7 puntos porcentuales sobre el SFT (52,9 % a 59,6 %) sin ninguna regresion por categoria en los ocho dominios de kernels evaluados. Las mayores ganancias se dan en kernels algoritmicamente dificiles: cuantizacion (+13,6 pp), scan y sort (+12,5 pp), reduccion (+10,7 pp) y atencion (+8,3 pp). No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de shaders de computo Vulkan GLSL (`#version 450`) a partir de especificaciones en lenguaje natural.
- Generacion de shaders de computo WebGPU WGSL a partir de especificaciones en lenguaje natural.
- Reparacion de kernels rotos usando diagnosticos de compilador y errores de ejecucion en tiempo de ejecucion.
- Traduccion entre GLSL y WGSL.
- Cobertura de ocho dominios de kernels: elementwise, cuantizacion, movimiento de datos, scan y sort, multiplicacion de matrices, reduccion, atencion y movimiento de datos asociado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo thinking desactivado en la evaluacion (`enable_thinking=False`); no se documentan modos de vision ni audio.

## Casos de uso

- Generacion de kernels de computo para Vulkan en produccion: el modelo escribe shaders GLSL `#version 450` completos y validables a partir de una descripcion de la operacion, lo que acelera el desarrollo de pipelines de computo en aplicaciones nativas Vulkan con una tasa de compilacion del 91,8 %.
- Desarrollo de aplicaciones WebGPU en el navegador: genera WGSL para pipelines de computo en web, con un Pass@1 del 53,8 % en WGSL, util para prototipado rapido de kernels en entornos web.
- Reparacion automatizada de shaders: dado un kernel que falla y los diagnosticos de `glslangValidator`, `spirv-val` o `naga`, el modelo propone correcciones; la tasa de ejecucion del 91,8 % sobre shaders validos respalda este flujo.
- Portabilidad entre APIs graficas: la capacidad de traduccion GLSL a WGSL permite migrar kernels existentes de Vulkan a WebGPU (y viceversa) sin reescribirlos a mano.
- Optimizacion de kernels de cuantizacion: con un Pass@1 del 68,2 % en cuantizacion (el segundo dominio mas fuerte tras elementwise), es adecuado para generar rutinas de cuantizacion de pesos y activaciones en pipelines de inferencia.
- Implementacion de primitivas de reduccion y scan: utiles para construir librerias de computo paralelo (sumas, prefijos, ordenaciones) donde el modelo alcanza un 46,4 % y un 54,2 % respectivamente, con margen para revision humana.
- Docencia y generacion de ejemplos: produce shaders de referencia comentados para ensenar computo GPU en Vulkan y WebGPU, con la ventaja de que la mayoria compilan y ejecutan correctamente.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el benchmark interno Spire Held-Out 104 (208 tests, decodificacion greedy, `enable_thinking=False`). Cada shader debe compilar y validar, ejecutar en GPU y coincidir numericamente con la referencia.

| Modelo | Metodo | Compile rate | Run rate | Pass@1 global | GLSL Pass@1 | WGSL Pass@1 |
|---|---|---:|---:|---:|---:|---:|
| Qwen3.5-9B | Base zero-shot | 32,7 % | 30,3 % | 20,7 % (43/208) | 0,0 % (0/104) | 41,3 % (43/104) |
| Qwen3.5-27B (3x mayor) | Base zero-shot | 76,4 % | 62,5 % | 42,8 % (89/208) | 15,4 % (16/104) | 70,2 % (73/104) |
| Spire-9B-SFT | LoRA SFT BF16 | 91,4 % | 90,9 % | 52,9 % (110/208) | 52,9 % (55/104) | 52,9 % (55/104) |
| Spire-9B-RL | SFT + Verifier-GRPO | 91,8 % | 91,8 % | 59,6 % (124/208) | 65,4 % (68/104) | 53,8 % (56/104) |

Desglose por categoria (SFT a RL):

| Categoria de kernel | Tests | SFT | RL | Ganancia RL |
|---|---:|---:|---:|---:|
| Elementwise | 34 | 94,1 % | 97,1 % | +2,9 pp |
| Cuantizacion | 22 | 54,6 % | 68,2 % | +13,6 pp |
| Movimiento de datos | 22 | 63,6 % | 68,2 % | +4,5 pp |
| Scan y sort | 24 | 41,7 % | 54,2 % | +12,5 pp |
| Multiplicacion de matrices | 28 | 50,0 % | 53,6 % | +3,6 pp |
| Reduccion | 28 | 35,7 % | 46,4 % | +10,7 pp |
| Atencion y datos | 24 | 37,5 % | 45,8 % | +8,3 pp |

Nota: los resultados son declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB solo para pesos, mas memoria para KV cache y activaciones; se recomienda un minimo de 24 GB.
- VRAM en cuantizacion GGUF: Q8_0 en torno a 10-11 GB, Q5_K_M en torno a 7-8 GB y Q4_K_M en torno a 5-6 GB (estimaciones segun el tamano de parametros; no publicadas por el autor).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para BF16 sin compromisos; RTX 4090 (24 GB) para BF16 justo o GGUF Q8_0.
- GPU de consumo: cabe en RTX 3090/4090 con GGUF Q8_0 o Q5_K_M, y en GPUs de 8 GB con Q4_K_M.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama con los GGUF publicados, vLLM y TGI previsiblemente compatibles al ser un transformer estandar de Qwen3.5 (no confirmado en la informacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 global (benchmark Spire) | GLSL Pass@1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Spire-9B-RL | 9,65B | 59,6 % | 65,4 % | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-9B (base) | 9B | 20,7 % | 0,0 % | no disponible | Hugging Face |
| Qwen3.5-27B (base) | 27B | 42,8 % | 15,4 % | no disponible | Hugging Face |
| Spire-9B-SFT | 9,65B | 52,9 % | 52,9 % | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros modelos especializados en generacion de shaders dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste fino esta orientado a shaders GLSL/WGSL; el rendimiento en tareas generales de lenguaje puede haberse degradado respecto al base y no se documenta.
- Solo ingles: el modelo declara unicamente el idioma `en`; las especificaciones en castellano pueden producir resultados de menor calidad.
- Tasa de fallo no trivial: incluso en su mejor configuracion, el 40,4 % de los tests no pasan; el 8,2 % de los shaders no compilan y otro 8,2 % no ejecutan. Requiere validacion automatica en produccion.
- Riesgo de alucinacion: puede generar shaders sintacticamente plausibles pero con errores semanticos o de indices de memoria; la verificacion por compilacion y ejecucion es imprescindible.
- Benchmarks no verificados: los resultados del model-index tienen `verified: false` y proceden del propio autor sobre un benchmark interno; no hay evaluacion independiente.
- Sesgos: no se documentan sesgos especificos, pero al derivar de Qwen3.5-9B hereda los del modelo base, no evaluados en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B, cuya licencia no se detalla en la informacion disponible.
- Longitud de contexto no documentada: no se puede confirmar la ventana maxima para especificaciones largas o conversaciones multi-turno.
- Fecha de creacion futura en los metadatos (2026-11-28): conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sarimahsan101/Spire-9B-RL
- Version GGUF: https://huggingface.co/sarimahsan101/Spire-9B-RL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
