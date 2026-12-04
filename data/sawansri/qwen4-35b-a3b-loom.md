# sawansri/Qwen4-35B-A3B-loom

## Resumen

Qwen4-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario sawansri a partir del checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en su cuantizacion `UD-Q4_K_XL`. No es un modelo nuevo ni un fine-tune de pesos: es un artefacto de empaquetado y optimizacion para el runtime Loom del ecosistema HRX/ROCm, orientado a ejecutar el modelo sobre hardware AMD Ryzen AI Max+ 395 ("Strix Halo") con GPU integrada Radeon 8060S (gfx1151). El modelo subyacente es un Qwen de cuarta generacion con arquitectura MoE de 35B parametros totales y 3B activos, con capacidad de vision (pipeline `image-text-to-text`) y decodificacion especulativa mediante MTP (multi-token prediction).

La relevancia del paquete es fundamentalmente de rendimiento en inferencia local sobre APU AMD: el autor reporta, frente a llama.cpp ROCm y llama.cpp Vulkan sobre el mismo GGUF y el mismo hardware, una mejora del 72 % en decodificacion de prompt corto (93,1 tok/s frente a 54,0 tok/s del mejor backend llama.cpp) y mejoras de entre el 196 % y el 241 % en prefill de documentos de 2k a 32k tokens. Estas cifras situan a Loom en torno al 62 % del roofline de decodificacion y al 40-41 % del de prefill en esa APU.

El repo tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de 0.0 GB y fue creado el 4 de diciembre de 2026. La licencia declarada es Apache 2.0. Se trata, por tanto, de un artefacto experimental y muy reciente, no de una distribucion consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base Qwen4-35B-A3B); paquete de despliegue Loom sobre GGUF |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada (las pruebas usan contextos de hasta 32k tokens; llama.cpp se configura con `-c 73728`) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); borrador MTP en Q8_0 (`mtp-Qwen4-35B-A3B-Q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint original) empaquetado como paquete Loom (`.loom` + `model.json`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Ubuntu 24.04 |
| Runtime | loom-serve (hrx-loom 0.3.0), backend IREE |
| Decodificacion especulativa | MTP, profundidad de borrador 3 en Loom |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen4-35B-A3B, es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, segun la nomenclatura del checkpoint de unsloth. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; estos datos corresponden a la model card del modelo base, que no se incluye en la informacion proporcionada. El paquete en si no modifica los pesos: el autor indica explicitamente que trabaja sobre el "unmodified GGUF checkpoint".

La innovacion tecnica del paquete es el motor de ejecucion. Loom compila y sirve el grafo del modelo sobre IREE con backend ROCm para la APU Strix Halo, e incorpora decodificacion especulativa con el cabezal MTP del propio modelo (profundidad de borrador 3, con una tasa de aceptacion reportada del 69-72 %). El paquete incluye un preset `vision-mtp` que combina el pipeline de vision con la decodificacion especulativa. El autor documenta un ajuste de espera activa (`completion_spin_ns=4294967295`) que consume CPU mientras hay trabajo de GPU en vuelo y que es el usado en todas las mediciones de rendimiento. En hosts con memlock de 8 MiB, la tarjeta recomienda lanzar `loom-serve` bajo `systemd-run` con `io_uring_setup` deshabilitado para forzar el proactor POSIX de IREE.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (MoE de 3B activos).
- Procesamiento de imagen y texto (`image-text-to-text`): el paquete incluye preset de vision.
- Modo thinking opcional, desactivable por peticion mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Decodificacion especulativa integrada mediante MTP, con profundidad de borrador configurable.
- Servicio compatible con la API de chat completions de OpenAI (`/v1/chat/completions`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en una APU AMD Strix Halo: el paquete permite servir el modelo cuantizado en Q4_K_XL sobre memoria unificada de la APU, sin GPU dedicada, con 93,1 tok/s de decodificacion en prompt corto medidos por el autor.
- Procesamiento de documentos largos en local: el prefill sostenido de 3.276-3.360 tok/s entre 2k y 32k tokens hace viable resumir o extraer informacion de documentos de decenas de miles de tokens en una maquina de sobremesa con GPU integrada.
- Asistentes con vision en el borde: el preset `vision-mtp` permite enviar imagenes junto con texto a traves de la API de chat completions, util para descripcion de imagenes, extraccion de datos de capturas o soporte tecnico con fotos.
- Servicio multi-cliente ligero: con 4 streams en paralelo y decodificacion agregada de 101,3 tok/s (sin drafting) segun la comparativa, el paquete puede atender varias sesiones concurrentes en un unico equipo.
- Desarrollo y evaluacion de runtimes alternativos: al comparar Loom contra llama.cpp ROCm y Vulkan con el mismo GGUF y las mismas peticiones, el paquete sirve como banco de pruebas reproducible para medir el rendimiento de IREE/ROCm en gfx1151.
- Prototipado de aplicaciones con modo thinking conmutable: la posibilidad de activar o desactivar el razonamiento por peticion permite usar el mismo endpoint para tareas de razonamiento costosas y para respuestas rapidas de baja latencia.
- Despliegue sin root en equipos de desarrollo: la receta con `systemd-run --user` y el fallback al proactor POSIX de IREE facilita instalar el servicio en estaciones de trabajo sin privilegios de administrador.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Ubuntu 24.04, modo de 123 W, comparando Loom contra llama.cpp ROCm b1397 y llama.cpp Vulkan b12973 con el mismo GGUF y los mismos prompts. Medianas de 1-3 sesiones.

| Metrica | llama.cpp ROCm | llama.cpp Vulkan | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|---|
| Decodificacion tok/s, prompt corto | 51,4 | 54,0 | 93,1 (IC 95 %: 90,6-94,5; aceptacion 72 %) | +72 % | 149,8 | 62 % |
| Decodificacion tok/s, contexto 32k | 42,4 | 45,5 | no medido | no disponible | 137,8 | no disponible |
| Prefill tok/s, documento 1k | 1010,4 | 830,2 | no medido | no disponible | 8458,5 | no disponible |
| Prefill tok/s, documento 2k | 1100,8 | 934,8 | 3359,9 | +205 % | 8329,1 | 40 % |
| Prefill tok/s, documento 8k | 1125,8 | 976,5 | 3328,0 | +196 % | 8103,8 | 41 % |
| Prefill tok/s, documento 16k | 1076,1 | 943,0 | no medido | no disponible | 8089,4 | no disponible |
| Prefill tok/s, documento 32k | 960,2 | 866,9 | 3276,1 | +241 % | 8060,5 | 41 % |
| 4 streams, agregado tok/s (sin drafting) | 101,3 | 101,0 | no medido | no disponible | 190,9 | no disponible |
| Tokens borrador aceptados (especulativa) | no disponible | no disponible | 69 % | no aplica | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son exclusivamente de rendimiento de inferencia.

## Requisitos de hardware

- Hardware objetivo declarado: AMD Ryzen AI Max+ 395 con GPU integrada Radeon 8060S (gfx1151), memoria unificada, Ubuntu 24.04. Las mediciones se hicieron en un equipo EVO-X2 en modo de 123 W; los runners DevLab de Strix Halo funcionan a 85 W.
- VRAM/memoria estimada: no disponible de forma explicita; el checkpoint es un GGUF Q4_K_XL de 35B parametros, mas el borrador MTP en Q8_0. El paquete esta pensado para memoria unificada de la APU, no para VRAM dedicada.
- GPU dedicadas: el autor indica que la AMD Radeon AI PRO R9700 (gfx1201, 32 GB) no es objetivo de este paquete y no se ha medido; las variantes de kernel RDNA4 estan en desarrollo y no validadas en esa tarjeta a fecha de 3 de diciembre de 2026.
- GPU de consumo: no disponible; no se reportan mediciones en RTX 4090, A100, H100 ni otras GPU dedicadas.
- Despliegue: `loom-serve` con `hrx-loom[hf]==0.3.0` (instalacion via pipx), preset `vision-mtp`, backend IREE. En hosts con memlock de 8 MiB, lanzar bajo `systemd-run --user` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.
- Latencia y throughput: 93,1 tok/s de decodificacion en prompt corto y 3.276-3.360 tok/s de prefill entre 2k y 32k tokens, con espera activa de completions de GPU habilitada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-loom (este paquete) | 35B | 3B | no disponible (probado hasta 32k) | Apache 2.0 | GGUF Q4_K_XL empaquetado para Loom/IREE | Optimizado para APU AMD Strix Halo; 93,1 tok/s de decodificacion medidos |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base del paquete) | 35B | 3B | no disponible | Apache 2.0 | GGUF | Mismo checkpoint sin empaquetar; sirve como referencia de pesos |
| llama.cpp ROCm b1397 sobre el mismo GGUF | 35B | 3B | 73.728 configurado | Apache 2.0 (llama.cpp) | GGUF + llama.cpp | 51,4 tok/s de decodificacion, 1.010-1.126 tok/s de prefill |
| llama.cpp Vulkan b12973 sobre el mismo GGUF | 35B | 3B | 73.728 configurado | Apache 2.0 (llama.cpp) | GGUF + llama.cpp | 54,0 tok/s de decodificacion, 830-977 tok/s de prefill |

No se dispone de datos para comparar con otras familias de modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: hereda integramente los sesgos, el riesgo de alucinacion y las limitaciones del checkpoint Qwen4-35B-A3B de unsloth. La informacion disponible no detalla esos sesgos.
- Soporte de hardware muy restringido: solo se ha medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151). La Radeon AI PRO R9700 no esta soportada aun y las variantes de kernel RDNA4 estan sin validar.
- Las mediciones de rendimiento usan espera activa (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo de GPU en vuelo; en produccion esto puede competir con otras cargas del sistema.
- La comparativa contra llama.cpp es de 1-3 sesiones por metrica, con margen de ruido declarado de +-3 %, y varias filas de Loom quedan sin medir (contexto 32k, prefill de 1k y 16k, 4 streams).
- El baseline de llama.cpp conserva condiciones historicas de medicion (algunas a 123 W y otras a 85 W en runners DevLab), lo que puede introducir sesgo en los margenes reportados.
- La cuantizacion Q4_K_XL implica perdida de precision frente al modelo en BF16; no se reportan evaluaciones de calidad que cuantifiquen esa perdida.
- En hosts con memlock de 8 MiB es necesario un lanzamiento especial bajo `systemd-run` o elevar `ulimit -l`; sin ello, el servicio puede fallar al usar io_uring.
- El repo tiene 0 descargas y 0 likes, con un tamano de 0.0 GB, lo que sugiere que los ficheros del paquete podrian no estar materializados o que el artefacto es puramente experimental.
- Licencia Apache 2.0 declarada, que en principio permite uso comercial, pero conviene verificar la licencia del checkpoint base de Qwen y de unsloth antes de desplegar en produccion.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/sawansri/Qwen4-35B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
