# sliderforthewin/Mistral-5-Nano-95B-A7B-XRay-Sushi

## Resumen

Mistral-5-Nano-95B-A7B-XRay-Sushi es un adaptador LoRA de rango 16 publicado por el usuario sliderforthewin sobre el modelo base beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi. No es un modelo completo, sino un ajuste fino de 6,25 millones de parametros entrenables (aproximadamente 24 MB) que se aplica sobre las capas 57 a 69 del modelo base. Su proposito es especializar al modelo en optimizacion de codigo para CPU y para kernels Metal en Apple Silicon, a partir de trazas verificadas de ejecucion generadas con las herramientas cpu-xray y metal-xray.

El adaptador esta orientado a entornos Apple Silicon con al menos 64 GB de memoria unificada. Segun la model card, el modelo base mas el adaptador ocupa 47,5 GiB residentes en RAM y genera entre 41 y 55 tokens por segundo en un Apple M2 Max de 64 GB. Se distribuye en tres formatos: adaptador nativo de Sushi, adaptador MLX y adaptador PEFT estandar, todos con licencia MIT.

Su relevancia actual radica en que demuestra un flujo de trabajo de ajuste fino local sobre hardware de consumo (un Mac de 64 GB) para una tarea muy concreta de ingenieria de rendimiento, con metricas de mejora medidas en tiempo de reloj frente al modelo base sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 sobre las capas 57..69 del modelo base (arquitectura del modelo base: no disponible) |
| Parametros totales | 6,25 M de parametros entrenables en el adaptador (tamano del modelo base: no disponible) |
| Parametros activos | No disponible (la nomenclatura 95B-A7B del modelo base sugiere un esquema MoE, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona Block-FP8 en el contexto del entrenamiento con LayerStream K=57, no como opcion de cuantizacion de inferencia) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Adaptadores en safetensors: Sushi (sushi_adapter/ + fold_into_sushi.py), MLX (mlx_adapter/adapters.safetensors + adapter_config.json) y PEFT (peft/adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 que modifica exclusivamente las capas 57 a 69 del modelo base, con 6,25 millones de parametros entrenables y un peso aproximado de 24 MB. El entrenamiento se realizo de forma local en un Apple M2 Max de 64 GB, con un pico de memoria unificada de 24,37 GiB y sin uso de swap. Se empleo LayerStream con K=57 y cacheo de fronteras en Block-FP8, y los datos de entrenamiento consistieron en trazas verificadas por ejecucion de las herramientas cpu-xray y metal-xray.

La innovacion principal del adaptador es que el ajuste fino se guia por trazas reales de ejecucion y verificacion de casos limite, con ejecucion palindromica A-B-B-A bajo reloj bloqueado, en lugar de por datos sinteticos de codigo. El adaptador se integra en el flujo de Sushi mediante un script que pliega la LoRA en el modelo base usando clones APFS copy-on-write, de modo que el espacio adicional en disco es minimo.

## Capacidades

- Optimizacion de codigo en CPU: genera y corrige codigo C y Rust orientado a rendimiento, con verificacion de compilacion y de casos limite segun la model card.
- Optimizacion de kernels Metal para Apple Silicon: ajuste de shaders GPU, incluida la seleccion de numero de threadgroups y la fusion de kernels de decodificacion.
- Razonamiento autonomo de descubrimiento y verificacion: la model card describe un bucle autonomo de descubrimiento y verificacion con cpu-xray.
- Generacion de codigo y matemáticas: capacidades heredadas del modelo base, no documentadas de forma independiente en la informacion disponible.
- Soporte de tool calling y agentes: la model card menciona integracion con Claude Code, Codex y Antigravity mediante lanzamiento desde Sushi, pero no se detalla el mecanismo de function calling.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Optimizacion de codigo C en produccion: el adaptador puede reescribir bucles y escaneos ASCII con SIMD y verificar el resultado compilando con -O2. En la model card, la herramienta CLI logproc paso de 500,51 ms a 52,63 ms (9,51x en tiempo de reloj) frente al modelo base.
- Migracion de codigo Rust a versiones seguras: para parsers de frames con requisitos de rendimiento, el adaptador logro un 5,13x en tiempo de reloj frente al 1,10x del modelo base, sin codigo unsafe, segun las mediciones publicadas.
- Desarrollo de shaders Metal para Apple Silicon: ajuste de RMSNorm y fusion de kernels de decodificacion para GPUs M1, M2 y M3. En la model card, 23 de 40 shaders de kbench dev40 mejoraron, con una mediana de 5,9x de aceleracion en GPU.
- Asistente de codigo local en un Mac de 64 GB: con Sushi sirviendo el modelo plegado en RAM a 41-55 tok/s, se puede conectar un agente como Claude Code a un backend local sin depender de la nube.
- Auditoria de rendimiento de codigo existente: usando las trazas de cpu-xray y metal-xray como entrada, el modelo puede proponer y verificar cambios concretos sobre cuellos de botella medidos.
- Prototipado de herramientas de perfilado: el flujo de instalacion incluye los CLI cpu-xray y metal-xray, por lo que el adaptador puede usarse como parte de un pipeline interno de analisis de rendimiento.
- Generacion de codigo general: al estar montado sobre un modelo base de gran tamano, puede usarse para tareas generales de programacion, aunque la model card no documenta su rendimiento en esas tareas.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de tiempo de reloj del adaptador frente al modelo base sin modificar, en un Apple M2 Max de 64 GB con GPU de 38 nucleos y CPU de 12 nucleos:

| Carga de trabajo | Modelo base sin modificar | Mistral 5 Nano + XRay Step-210 | Mejora |
|---|---|---|---|
| Parser de frames en Rust seguro (--release, C2) | 1,10x bruto (0,76x con prompt generico) | 5,13x mas rapido en tiempo de reloj | 4,7x sobre el modelo base |
| Escaner ASCII SIMD en C compilado con -O2 (C1) | 7,59x bruto (fallo de compilacion en el turno 2) | 8,81x bruto / 9,98x con tiempo de reloj de cpu-xray | Elimina el fallo de compilacion del turno 2 |
| Herramienta CLI de logs en C con -O2 (logproc) | 500,51 ms de linea base | 52,63 ms (9,51x mas rapido) | Bucle autonomo de cpu-xray |
| kbench dev40 (40 shaders Metal) | Falla RMSNorm en M1 (0x) y regresion en fusion de decodificacion M3 (0,41x) | 57,5% (23/40) de shaders mas rapidos, mediana de 5,9x en GPU; M1 3,61x, M2 1,80x, M3 2,59x | Dispatch multicore integrado en los pesos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: la model card indica que el modelo plegado ocupa 47,5 GiB residentes en RAM, con un pico de 24,37 GiB durante el entrenamiento del adaptador. Se recomienda un Mac con 64 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon M2 Max de 64 GB como referencia medida; la model card indica que es mas rapido en M3, M4 y M5 Max.
- GPU de consumo: no hay datos de ejecucion en GPU NVIDIA o AMD; el adaptador esta orientado a Apple Silicon (MLX, Metal, Sushi).
- Opciones de despliegue: Sushi (sushi serve), MLX (mlx_lm) y PEFT estandar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 41-55 tokens por segundo en un Apple M2 Max de 64 GB, segun la model card.
- Almacenamiento: el adaptador ocupa unos 24 MB; el script de plegado usa clones APFS copy-on-write para no duplicar los shards del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-XRay-Sushi | Adaptador LoRA de 6,25 M sobre modelo base de tamano no disponible | No disponible | Mejoras de 4,7x a 9,98x en tareas de optimizacion de codigo C/Rust y Metal frente al modelo base | MIT | Hugging Face, 0 descargas, 0 likes |
| Modelo base beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi | No disponible | No disponible | Linea base de las mediciones anteriores | No disponible | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto es un adaptador LoRA, no un modelo autonomo: requiere descargar y plegar el modelo base beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi antes de usarlo.
- El entrenamiento y las mediciones se realizaron exclusivamente en Apple Silicon (M2 Max de 64 GB); no hay datos de rendimiento en otras plataformas.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no existe validacion independiente de las mejoras publicadas.
- Las metricas de mejora son ratios de tiempo de reloj en cargas muy especificas (parsers, escaneres SIMD, shaders Metal) y no deben extrapolarse a tareas generales de programacion.
- No se documentan sesgos conocidos, riesgo de alucinacion ni comportamiento multilingue del adaptador.
- La licencia MIT se aplica al adaptador; las condiciones del modelo base deben verificarse por separado antes de uso comercial.
- La model card menciona integracion con agentes (Claude Code, Codex, Antigravity), pero no detalla el soporte de function calling ni de razonamiento multi-paso.
- La nomenclatura 95B-A7B sugiere un modelo base de tipo MoE, pero la informacion disponible no confirma arquitectura, contexto ni cuantizaciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/sliderforthewin/Mistral-5-Nano-95B-A7B-XRay-Sushi
- Modelo base: https://huggingface.co/beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi
- Repositorio cpu-xray: https://github.com/jasontitus/cpu-xray
- Repositorio metal-xray: https://github.com/jasontitus/metal-xray
- Repositorio Sushi: https://github.com/beamivalice/sushi
- Blog sobre optimizacion de CPU con cpu-xray: https://blog.tiltastech.com/projects/optimizing-code-with-cpu-xray/
- Blog sobre optimizacion de kernels Metal con metal-xray: https://blog.tiltastech.com/projects/optimizing-metal-kernels-with-metal-xray/
