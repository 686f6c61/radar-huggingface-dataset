# nondescriptusername/Qwen-Qwen4-35B-A3B-loom

## Resumen

Qwen4-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `Qwen4-35B-A3B-Q4_K_M.gguf`, publicado por el usuario `nondescriptusername`. No se trata de un modelo entrenado desde cero, sino de un artefacto de empaquetado generado con el flujo de trabajo loom-skills para ejecutar el modelo Qwen4-35B-A3B sobre GPUs AMD concretas: la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, con capacidades de vision (pipeline image-text-to-text) y una ventana de contexto nativa de 1.048.576 tokens. El paquete Loom incorpora decodificacion especulativa mediante MTP (multi-token prediction) y presets de memoria ajustados a cada GPU.

Su relevancia es de nicho pero practica: demuestra que el modelo puede servirse a velocidades competitivas frente a llama.cpp en hardware AMD de consumo y de estacion de trabajo, con mejoras medidas de hasta el 97 % en decodificacion y el 233 % en prefill sobre Strix Halo. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text; decodificacion especulativa MTP |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | 3B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens nativos; hasta 262.144 tokens por peticion en R9700 con `--pool_backing=elastic` |
| Tipos de cuantizacion | Q4_K_M (pesos del checkpoint); el paquete es especifico para esa cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen4-35B-A3B-Q4_K_M.gguf) empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura de mezcla de expertos: 35B parametros totales con 3B activos por token, lo que reduce el coste computacional por token a costa de memoria para almacenar todos los expertos. El checkpoint es multimodal (procesa imagen y texto) y soporta modo de razonamiento opcional, desactivable mediante `chat_template_kwargs` con `enable_thinking: false`. Incluye una cabeza MTP (multi-token prediction) que el paquete Loom aprovecha para decodificacion especulativa con profundidad de borrador 2.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO: la model card solo describe el empaquetado y el rendimiento del motor. La innovacion tecnica destacable del paquete es el propio motor Loom: presupuesto de memoria configurable (`--memory_bytes`), slabs de asignacion para estado y pesos, pool de memoria elastico en la R9700 y espera activa de finalizaciones de GPU (`completion_spin_ns`), que consume CPU mientras hay trabajo en vuelo en la GPU para reducir latencia.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional (etiquetas think), desactivable por peticion.
- Procesamiento de imagenes y texto (pipeline image-text-to-text).
- Codigo y matematicas: capacidad esperada por la familia Qwen4, aunque no verificada en la informacion disponible.
- Servicio de API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Decodificacion especulativa con MTP y compuerta de activacion automatica segun carga.
- Multilingue: no disponible (idiomas no declarados en la model card).
- Tool calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos en local: con contexto nativo de 1.048.576 tokens (262.144 por peticion en R9700), permite resumir o consultar expedientes, manuales o bases de codigo extensas sin fragmentar en trozos.
- Asistente multimodal en estacion de trabajo AMD: la R9700 de 32 GB puede servir el modelo con vision para tareas de descripcion de imagenes, extraccion de datos de capturas o documentos escaneados.
- Inferencia en hardware de consumo: la APU Strix Halo con 80 GB de presupuesto de memoria ejecuta el Q4_K_M a ~96 tok/s de decodificacion, viable para asistentes interactivos personales.
- Servicio multiusuario ligero: con 4 flujos concurrentes alcanza 201 tok/s agregados en Strix Halo, adecuado para pequenos equipos internos.
- Procesamiento por lotes de prompts largos: el prefill de ~2.800-3.300 tok/s en documentos de 1k a 32k tokens lo hace util para indexacion y resumen masivo.
- Evaluacion y prototipado de la familia Qwen4: permite probar el modelo sin GPU NVIDIA, usando el ecosistema Loom o Lemonade (`lemonade pull loom-fun/Qwen-Qwen4-35B-A3B-loom`).
- Comparativa de motores de inferencia: sirve como referencia reproducible para medir Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF y el mismo hardware.

## Benchmarks y rendimiento

Rendimiento del motor Loom frente a llama.cpp en Strix Halo (gfx1151, limite de 85 W), mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline | Margen vs Gufo (UD-Q4_K_XL) |
|---|---|---|---|---|
| Decodificacion tok/s, prompt corto | 96,0 | +94 % | 85 % | +15 % |
| Decodificacion tok/s, contexto 2k | 96,3 | +97 % | 78 % | +24 % |
| Decodificacion tok/s, contexto 32k | 87,6 | +97 % | 73 % | +8 % |
| Prefill tok/s, documento 1k | 2882,6 | +225 % | 38 % | +11 % |
| Prefill tok/s, documento 2k | 3037,4 | +213 % | 40 % | +8 % |
| Prefill tok/s, documento 8k | 3271,6 | +222 % | 45 % | +27 % |
| Prefill tok/s, documento 16k | 2980,6 | +212 % | 41 % | +6 % |
| Prefill tok/s, documento 32k | 2831,7 | +233 % | 39 % | +1 % |
| 4 flujos, decodificacion agregada tok/s | 201,2 | +73 % | 44 % | +51 % |
| Decodificacion especulativa, tokens aceptados | 68 % | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores miden rendimiento del motor, no capacidad del modelo.

## Requisitos de hardware

- GPUs objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, presupuesto de 83 GB configurado en el ejemplo) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB, presupuesto de 33,8 GB).
- VRAM estimada: el Q4_K_M de un MoE de 35B ronda los 20-22 GB de pesos; el paquete reserva ademas memoria para estado y slabs (8 MiB de estado y 64 MiB de pesos en R9700).
- GPU de consumo: no se documenta soporte para GPUs NVIDIA ni para Radeon de consumo distintas de las listadas; la informacion disponible solo cubre Strix Halo y R9700.
- Despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`), `loom-fetch` para descarga, y Lemonade como gestor alternativo. No se menciona soporte de vLLM, llama.cpp ni Ollama para este paquete concreto (llama.cpp solo aparece como referencia de comparacion).
- Throughput medido: ~96 tok/s de decodificacion en un flujo y ~201 tok/s agregados con 4 flujos en Strix Halo; prefill de ~2.800-3.300 tok/s.
- En R9700, `--pool_backing=elastic` permite servir hasta 262.144 tokens por peticion dentro del presupuesto de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-loom | 35B totales / 3B activos | 1.048.576 nativos | MIT | Hugging Face (paquete Loom) | Optimizado para AMD Strix Halo y R9700 |
| Qwen4-35B-A3B (GGUF original, loom-fun) | 35B totales / 3B activos | 1.048.576 nativos | no disponible | Hugging Face | Mismo checkpoint sin empaquetar; ejecutable con llama.cpp |
| llama.cpp ROCm / Vulkan (motor) | n/a | n/a | MIT (llama.cpp) | GitHub | Referencia de rendimiento: hasta 97 % mas lento en decodificacion y 233 % en prefill |
| Gufo (UD-Q4_K_XL) | no disponible | no disponible | no disponible | no disponible | Variante de cuantizacion comparada en el benchmark |

No se dispone de datos para comparar con alternativas de la misma categoria (otros MoE de ~35B con vision) en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Paquete de despliegue, no modelo nuevo: cualquier limitacion del Qwen4-35B-A3B subyacente (sesgos, alucinacion, calidad en idiomas distintos del entrenado) se hereda sin cambios.
- Soporte de hardware muy restringido: solo se documentan Strix Halo y R9700; no hay garantia de funcionamiento en otras GPUs AMD ni en NVIDIA.
- La cuantizacion es fija (Q4_K_M): no se ofrecen variantes de mayor o menor precision en este paquete.
- Idiomas soportados no declarados: riesgo de rendimiento desigual fuera de los idiomas principales del modelo base.
- Cifras de rendimiento con metodologia limitada: llama.cpp se midio en ejecuciones distintas (no en la misma sesion) y sin barrido de ajustes en ninguno de los dos motores; los margenes dentro de +-3 % se consideran empate.
- Sin datos de calidad: no hay benchmarks de capacidad (MMLU, HumanEval, GSM8K) que permitan validar el modelo para tareas concretas.
- El paquete tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: ecosistema muy reciente y sin validacion comunitaria.
- La licencia MIT se declara en la model card, pero conviene verificar los terminos del checkpoint base antes de uso comercial en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nondescriptusername/Qwen-Qwen4-35B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio del motor Loom: https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/47272617823
- Ejecucion de referencia llama.cpp (segunda): https://github.com/loom-fun/loom-skills/actions/runs/47603481343
- Ejecucion de referencia Loom: https://github.com/loom-fun/loom-skills/actions/runs/47667508138/job/146138815522
