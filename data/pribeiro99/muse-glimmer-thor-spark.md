# pribeiro99/muse-glimmer-thor-spark

## Resumen

Muse Glimmer 1.5 Thor Spark es un repositorio de herramientas publicado por pribeiro99 que empaqueta un lanzador, parches para vLLM y un benchmark de agentes para ejecutar Muse Glimmer 1.5 30B en cuantizacion NVFP4 sobre maquinas con 128 GB de memoria unificada (Jetson AGX Thor y DGX Spark). El modelo base es desarrollado por Meta y tiene 30.000 millones de parametros, pero el repositorio no incluye pesos ni binarios de NVIDIA: solo el codigo y los resultados medidos.

El proyecto resuelve un problema concreto de despliegue: vLLM no selecciona FlashAttention 4 en compute capability 10.x y recurre a FA2, y el soporte NVFP4 en Grace-Blackwell requiere combinaciones de kernels especificas. El lanzador amplia la comprobacion de capacidad de computo para habilitar FA4 con atencion y cache KV en FP8 (lo que duplica la cache a 4,89 millones de tokens en un pool de 32 GiB), mezcla kernels Marlin para decodificacion (hasta 64 filas) con CUTLASS para prefill, y anade decodificacion especulativa DFlash2 que redacta 15 tokens por paso.

Es relevante porque documenta con mediciones reproducibles el rendimiento real de un 30B NVFP4 con contexto de hasta 1 millon de tokens en hardware de borde de 128 GB, incluyendo comparativas frente a Qwen4 35B-A3B en tareas de agentes con Claude Code y Pi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con decodificacion especulativa DFlash2 (no disponible el detalle interno de capas) |
| Parametros totales | 30B (Muse Glimmer 1.5 30B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | hasta 1M tokens (servido; validado con prompts de 383.399 y 409.600 tokens) |
| Tipos de cuantizacion | NVFP4 (MLP), FP8 (atencion y cache KV), BF16 (copias de prefill de atencion y borrador) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no incluye pesos) |

## Arquitectura y entrenamiento

El repositorio empaqueta el modelo Muse Glimmer 1.5 30B de Meta en cuantizacion NVFP4 y describe la configuracion de inferencia, no el entrenamiento. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

Las innovaciones tecnicas documentadas son de despliegue e inferencia. Por un lado, atencion FlashAttention 4 con FP8 en atencion y cache KV en Jetson Thor (el lanzador parchea la comprobacion de compute capability 10.x de vLLM), lo que duplica la capacidad de cache a 4,89M tokens en un pool de 32 GiB. Por otro, kernels MLP mixtos: las capas feed-forward NVFP4 usan Marlin hasta 64 filas (decodificacion) y CUTLASS por encima (prefill), con copias BF16 de los pesos de atencion y borrador en bloques de prefill de 1.024 tokens. La decodificacion especulativa DFlash2 redacta 15 tokens por paso y acepta entre 5,8 y 8,1 por paso de verificacion en sesiones de agentes. Ademas se habilita prefix caching, cuya desactivacion ralentiza construcciones de tres turnos entre 1,9 y 3,0 veces.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables: low, medium, high y xhigh (no existe nivel off).
- Generacion de codigo, incluyendo proyectos multi-archivo en Python, JavaScript y three.js.
- Soporte de agentes multi-turno con herramientas externas: ejecutado con Phi 1.10.0 y Claude Code 2.1.353.
- Contexto largo de hasta 1M tokens con recuperacion de informacion en documentos extensos (4/4 registros recuperados en un prompt de 383.399 tokens).
- Prefix caching para reducir coste en agentes que reenvian el prompt en cada llamada (hasta 95,6% de aciertos de cache).
- Decodificacion especulativa DFlash2 para acelerar generacion.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con historial largo: el modelo sirve hasta 1M tokens de contexto y con prefix caching mantiene conversaciones multi-turno reenviando el historial con un 94,7-95,6% de aciertos de cache, lo que reduce las llamadas de seguimiento de 243,6 s a 27-42 s.
- Analisis de archivos de operaciones extensos: con un prompt inicial de 409.600 tokens, un agente puede leer el archivo completo en frio (243,6 s) y aplicar cambios en tres turnos posteriores manteniendo las pruebas y verificaciones de politicas en verde en cada turno.
- Generacion de codigo en produccion con agentes: integrado en Claude Code o Pi, resuelve los 34 ejercicios Python de Aider Polyglot en 11,4-13,9 minutos (17,3-22,4 s por ejercicio), apto para pipelines de CI/CD con presupuesto de llamadas y timeout de 600 s.
- Desarrollo de aplicaciones web multi-turno: construye escenas 3D en three.js, dashboards meteorologicos con modo oscuro y graficos SVG, y aplicaciones de taquilla con 27/27 comprobaciones de aceptacion superadas en 110-123 s.
- Agentes sobre hardware de borde de 128 GB: despliegue en Jetson AGX Thor o DGX Spark mediante `./muse thor serve` o `./muse spark serve` sin necesidad de GPUs de centro de datos.
- Recuperacion de informacion en documentos masivos: encuentra registros ocultos en prompts de 383.399 tokens con FA4 FP8 en 218 s (mediana de cuatro ejecuciones), frente a 511,9 s con FA2.
- Ajuste de esfuerzo de razonamiento segun tarea: el nivel low resuelve la escena three.js en 152 s con 9.471 tokens de salida; xhigh tarda 831 s con 45.006 tokens y produce escenas mas ricas (arroyo, estanque, rocas, ventanas iluminadas).

## Benchmarks y rendimiento

Contexto largo (un prompt de 383.399 tokens con cuatro registros ocultos, Jetson AGX Thor 128 GB MAXN):

| Atencion | Primera peticion (prefill + respuesta) | Seguimiento de 256 tokens | Registros recuperados |
|---|---:|---:|---:|
| FA2 (por defecto en Thor) | 511,9 s | 13,2 tok/s | 4/4 |
| FA4 FP8 | 218 s | 31,5 tok/s | 4/4 |

La fila FA4 FP8 es la mediana de cuatro ejecuciones sobre tres documentos (215,6 a 218,7 s; 27,3 a 33,5 tok/s).

Agente sobre archivo largo (Claude Code, archivo de operaciones, tres turnos):

| Archivo | Primera llamada en frio | Turnos 1/2/3 | Aciertos de prefix cache | Pruebas y politicas |
|---|---:|---:|---:|---|
| 409.600 tokens | 243,6 s | 282 / 42 / 27 s | 94,7% | pass en cada turno |
| 262.144 tokens | 131,5 s | 169 / 46 / 23 s | 95,6% | pass en cada turno |

Con atencion BF16 las mismas llamadas en frio tardaron 310,2 s y 152,9 s.

Aider Polyglot, 34 ejercicios Python (commit 7e0611e, limite de 600 s por sesion):

| Modelo y agente | Superados | Tiempo total | Mediana por ejercicio | Llamadas al modelo |
|---|---:|---:|---:|---:|
| Muse · Pi 1.10.0 | 34/34 | 11,4 min | 17,3 s | 146 |
| Muse · Claude Code 2.1.353 | 34/34 | 13,9 min | 22,4 s | 147 |
| Qwen4 35B-A3B · Pi 1.10.0 | 26/34 | 54,4 min | 51,6 s | 708 |

Diferencia de 8 ejercicios a favor de Muse con McNemar exacto p = 0,008 y unas 4,1 veces mas rapido.

Construcciones multi-turno (tiempo en segundos):

| Construccion | Muse · Pi | Muse · Claude Code | Qwen4 · Pi |
|---|---:|---:|---:|
| Isla 3D en three.js (escena, animacion dia/noche, controles de orbita) | 153 | 154 | 147 |
| Dashboard meteorologico (pagina, modo oscuro y grafico SVG, layout 390 px) | 211 | 202 | 199 |
| App de taquilla (retenciones de asientos, confirmar/cancelar, carreras e informe) | 123 | 110 | no ejecutado |

Esfuerzo de razonamiento en la construccion three.js con Pi:

| Esfuerzo | Tiempo Muse | Tokens de salida Muse | Tiempo Qwen4 | Tokens de salida Qwen4 |
|---|---:|---:|---:|---:|
| off | no aplica | no aplica | 147 s | 8.310 |
| low | 152 s | 9.471 | 135 s | 9.470 |
| medium | 379 s | 22.543 | no disponible | no disponible |
| high | 620 s | 34.513 | 148 s | 10.402 |
| xhigh | 831 s | 45.006 | 278 s | 17.508 |

No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Maquina objetivo: un host Linux ARM64 con GPU, Docker y NVIDIA Container Toolkit, con 128 GB de memoria unificada (Jetson AGX Thor o DGX Spark).
- VRAM estimada: no disponible de forma explicita; el modelo es 30B en NVFP4 y la cache KV en FP8 ocupa un pool de 32 GiB con capacidad para 4,89M tokens.
- GPUs recomendadas: Jetson AGX Thor 128 GB (modo MAXN, configuracion medida) y DGX Spark.
- GPU de consumo: no disponible; el requisito de 128 GB de memoria unificada descarta las tarjetas consumer habituales.
- Opciones de despliegue: vLLM con los parches incluidos, invocado mediante `./muse thor serve` (FA4 FP8) y `./muse spark serve` (FA2). No se mencionan llama.cpp, Ollama ni TGI para esta configuracion.
- Rendimiento estimado en Thor: 218 s de prefill y respuesta para 383.399 tokens; 31,5 tok/s en seguimiento de 256 tokens; 13,2 tok/s con FA2.
- Aceptacion de borrador DFlash2: 5,8 a 8,1 tokens aceptados por paso de verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aider Polyglot (Python, Pi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B NVFP4 | 30B | hasta 1M | 34/34 en 11,4 min | Apache 2.0 | no se incluyen pesos en este repositorio |
| Qwen4 35B-A3B NVFP4 | 35B (A3B, MoE) | no disponible | 26/34 en 54,4 min | no disponible | ejecutado sobre la misma imagen vLLM con MTP de 3 tokens |
| Alternativa adicional | no disponible | no disponible | no disponible | no disponible | no disponible |

Qwen4 35B-A3B fue el unico comparador evaluado. En configuraciones sin pruebas los tiempos son parecidos (147 frente a 153 s en la isla three.js), pero en tareas con pruebas Qwen4 tiende a entrar en bucles y agota el presupuesto de llamadas en 8 de los primeros 19 ejercicios bajo Claude Code.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni binarios de NVIDIA; hay que descargar el checkpoint y el stack de vLLM por separado.
- El checkpoint requiere edicion manual segun la seccion de instalacion de la model card, por lo que la reproducibilidad depende de ese paso.
- Todos los resultados proceden de una unica Jetson AGX Thor 128 GB en modo MAXN; no hay mediciones en DGX Spark ni en otras plataformas.
- Los resultados de agentes se obtuvieron con temperatura 0, presupuesto de 75 llamadas y 8.192 tokens de salida por llamada; con ese limite de salida ambos modelos se quedaron sin tokens a mitad de razonamiento en el nivel xhigh, que requirio ampliar a 128K.
- Muse no dispone de nivel de esfuerzo "off" y Qwen4 no dispone de "medium", por lo que la comparacion por niveles no es simetrica.
- El nivel xhigh multiplica el coste: 831 s y 45.006 tokens de salida frente a 152 s y 9.471 en low para la misma tarea.
- La tasa de aciertos de cache del 94,7-95,6% depende de que el agente reenvie el mismo prefijo; otros patrones de uso reducirian el ahorro.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permisiva para uso comercial, pero debe verificarse que cubre el checkpoint base de Meta y no solo el codigo del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/pribeiro99/muse-glimmer-thor-spark
- GitHub: https://github.com/pauloacribeiro92/muse-glimmer-thor-spark
- Resultados en bruto: https://github.com/pauloacribeiro92/muse-glimmer-thor-spark/tree/main/results
- Galeria: https://github.com/pauloacribeiro92/muse-glimmer-thor-spark/tree/main/gallery
- Datos de archivo con atencion FP8: https://github.com/pauloacribeiro92/muse-glimmer-thor-spark/blob/main/results/thor/archive-fp8.json
- Estadisticas de agentes: https://github.com/pauloacribeiro92/muse-glimmer-thor-spark/blob/main/results/agents/stats.txt
- Benchmark Aider Polyglot: https://github.com/Aider-AI/polyglot-benchmark
