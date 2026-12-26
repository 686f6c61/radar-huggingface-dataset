# xero0000/Qwen4-35B-Alembic-v5

## Resumen

Qwen4-35B-Alembic-v5 es un ajuste fino (variante "Alembic") del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario xero0000 con licencia Apache 2.0. Se trata de un transformer de arquitectura MoE orientado a generacion de texto en ingles, especializado en tareas de programacion de kernels GPU (Triton/CUDA), pruebas formales y razonamiento con presupuesto variable de tokens. El autor lo presenta como la version final de la linea Alembic, entrenada integramente en local sobre tres GPU de consumo heterogeneas (RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB, 26 GB de VRAM en total).

La relevancia de esta ficha es metodologica mas que de rendimiento absoluto: el autor publica sus recibos de evaluacion y ablaciones (carpeta `evals/`), documentando experimentos negativos (SFT off-policy de cadenas de pensamiento) y positivos (PivotRL on-policy, adaptador recurrente mHC-LoopMoE de 3,2 MB sobre las capas 28 a 32). El modelo se distribuye en formato GGUF y como adaptador LoRA, y depende de un motor de inferencia propio, Expert Streaming Engine (ESE), para aprovechar funcionalidades como el bucle selectivo y el enrutador automatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen/Qwen4-35B-A3B), con adaptador recurrente mHC-LoopMoE opcional sobre las capas 28-32 |
| Parametros totales | No disponible (el identificador indica 35B; el recuento de parametros del repo esta sin verificar) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere del orden de 3B, sin dato confirmado) |
| Longitud de contexto | No disponible (el adaptador de bucle se entrena con `max_len=3072`; el contexto nativo del modelo base no se indica) |
| Tipos de cuantizacion | GGUF; el recibo de evaluacion menciona `UD-IQ4_XS` y un LoRA en F16 (`lora-gguf/alembic-v5-guided-rpo-dpo-f16.gguf`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y adaptador LoRA en GGUF (F16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B y de la iteracion anterior xero0000/Qwen4-35B-Alembic-v4. La Arquitectura es un transformer MoE; sobre el se añade, de forma opcional, un adaptador de computo en tiempo de prueba denominado mHC-LoopMoE (3,2 MB), que aplica una segunda pasada interna de 4 capas sobre los tokens cuyo objetivo top-4 oligomodal de Decision-Fork supera 0,40. El adaptador se entrena con una guarda sintactica para tokens faciles (perdida CE < 0,30 mas anclaje en estados ocultos) para no perturbar sintaxis Triton ya resuelta con confianza.

El ajuste se realiza con PivotRL (On-Policy Guided Exploration con RPO-DPO condicionado por verificador) y un LoRA guiado sobre v4 como variante alternativa. Los datos, hiperparametros y resultados intermedios se publican en `evals/`, incluyendo el control negativo de SFT con cadenas de pensamiento retrospectivas (`ab_v5_stage1_scot.json`, `ab_v5_stage1_kscot.json`), la ablacion de PivotRL `ab_v5_guided_rpo_dpo.json` y la ablacion de 3 brazos del adaptador (`v5_stageB_ab_summary.json`). El numero total de tokens de entrenamiento y la composicion del dataset no estan disponibles en la informacion proporcionada. Tampoco se indica si hubo RLHF o DPO adicionales fuera del flujo PivotRL descrito.

## Capacidades

- Generacion de texto en ingles, con modo de razonamiento extenso (etiquetas think) y presupuesto de tokens configurable.
- Programacion de kernels GPU en Triton y CUDA, verificados frente a KernelBench L1+L2 con tolerancia FP32 1e-4, deteccion de salidas contaminadas con NaN y comprobacion de formas dinamicas.
- Pruebas formales en lenguaje AnTT (0 agujeros, 0 axiomas) evaluadas sobre un conjunto de 32 tareas.
- Razonamiento multi-razonamiento con computo en tiempo de prueba: el adaptador mHC-LoopMoE ejecuta una pasada extra selectiva en el 3,6 % de los tokens durante la evaluacion publicada.
- Integracion con el motor de inferencia ESE, que ofrece bucle selectivo (`--loop-adapter`), Dual PLE Cartridges con Auto-Router O(1) y FlashKV Sparse.
- No se reportan capacidades de vision, audio, tool calling ni uso como agente conversacional multi-turno.

## Casos de uso

- Optimizacion de kernels Triton en pipelines de investigacion: el modelo genera kernels candidatos evaluados con validacion de 1e-4 y formas dinamicas, adecuado por su entrenamiento especifico en KernelBench L1+L2.
- Generacion de kernels CUDA para despliegue en GPU de consumo: el perfil de 80-87 % en compilacion y formas dinamicas en la variante LoRA F16 sobre v4 lo hace apto como generador de primer borrador con verificacion posterior.
- Pruebas formales asistidas en AnTT: con un 59,4 % de exito en AnTT-32 sin bucle forzado, puede usarse como generador de pruebas iniciales con el compilador antt como verificador en bucle.
- Reduccion de coste de inferencia mediante bucle selectivo: al activar el adaptador de 3,2 MB solo sobre un 3,6 % de tokens, corta un 23,2 % el total de tokens y un 60 % los tokens en AnTT, util en servidores con presupuesto de GPU ajustado.
- Evaluacion cientifica de metodos de RL para MoE: los recibos publicados permiten reproducir comparaciones entre SFT off-policy y PivotRL on-policy en modelos con prior de cadena de pensamiento verbosa.
- Entrenamiento y despliegue en hardware de consumo heterogeneo: el modelo y su adaptador se han producido y ejecutado en 26 GB de VRAM repartidos entre tres GPU distintas, escenario relevante para laboratorios con equipamiento no homogeneo.
- Streaming de expertos en memoria limitada: mediante ESE (Expert Streaming Engine), se puede cargar el MoE en una GPU pequena paginando expertos, aunque el rendimiento real no se detalla.

## Benchmarks y rendimiento

Datos tomados de `evals/v5_stageB_ab_summary.json`, sobre KernelBench L1+L2 (40 tareas), AnTT-32 (32 tareas), temperatura 0,6, top_p 0,95 y presupuesto de 4K tokens:

| Brazo | KB compilado | KB 1e-4 | All fast_1 | L1 / L2 fast_1 | Formas dinamicas | AnTT-32 | Tokens totales | Tokens AnTT | Cortes de 4K | Tiempo (s) | % bucleado |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Alembic-v4 (`loop0_base`, ref) | 77,5 % | 60,0 % | 40,0 % | 20 % / 60 % | 80,8 % | 46,9 % | 108.091 | 29.310 | 6/72 | 1.128,2 | 0,0 % |
| v5 Guided LoRA (delta bf16 sobre v4) | 80,0 % | 60,0 % | 40,0 % | 25 % / 55 % | 87,0 % | 53,1 % | 117.829 | 27.689 | 7/72 | 1.522,1 | 0,0 % |
| v5_loop0_base (GGUF UD-IQ4_XS independiente) | 75,0 % | 50,0 % | 27,5 % | 15 % / 40 % | 81,0 % | 59,4 % | 118.809 | 35.851 | 5/72 | 1.226,8 | 0,0 % |
| v5_loop28_32_auto (+3,2 MB Stage B) | 75,0 % | 55,0 % | 35,0 % | 10 % / 60 % | 82,6 % | 53,1 % | 91.252 | 14.351 | 1/72 | 1.197,0 | 3,6 % |
| v5_loop28_32_always (bucle forzado al 100 %) | 77,5 % | 45,0 % | 22,5 % | 10 % / 35 % | 83,3 % | 46,9 % | 94.668 | 10.863 | 3/72 | 1.247,0 | 100,0 % |

Observaciones:

- El LoRA guiado sobre v4 alcanza el mejor perfil de compilacion y formas dinamicas (80,0 % y 87,0 %), pero a costa de un 35 % mas de tiempo de ejecucion.
- El bucle selectivo con un 3,6 % de tokens activados mejora KB 1e-4 en +5,0 pp, All fast_1 en +7,5 pp y reduce los cortes de 4K de 5/72 a 1/72, mientras que forzar el bucle al 100 % degrada el rendimiento.
- No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada. El repo ocupa 0,9 GB y el archivo citado es GGUF `UD-IQ4_XS`; no se proporcionan cifras de VRAM por cuantizacion.
- GPU recomendadas: no disponible. El entrenamiento se realizo en RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB (26 GB combinados), lo que sugiere que el modelo puede ejecutarse en hardware de consumo con streaming de expertos, aunque no se confirma el modelo completo residente en una sola de esas GPU.
- Cabe en GPU de consumo: si, mediante ESE con streaming de expertos, segun la descripcion del autor.
- Opciones de despliegue: Expert Streaming Engine (ESE) con `--loop-adapter`, Dual PLE Cartridges y Auto-Router; pesos GGUF estandar para otros runners, sin confirmacion de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento: 101-110 tok/s en flujo unico para la variante independiente `v5_loop0_base` (25 % mas rapida que con LoRA en tiempo de ejecucion, segun el autor). No se reportan datos de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B segun nomenclatura) | No disponible | Original | No indicada en la ficha | Hugging Face |
| Qwen4-35B-Alembic-v4 | No disponible | No disponible | Release previa del autor | Apache 2.0 | Hugging Face |
| Qwen4-35B-Alembic-v5 (este) | No disponible | No disponible | Release actual | Apache 2.0 | Hugging Face, GGUF + LoRA |

No se dispone de datos de rendimiento comparables de alternativas de la misma categoria en la informacion proporcionada; la comparacion se limita a los puntos medidos en la tabla de benchmarks frente a v4.

## Limitaciones y advertencias

- Modelo en ingles unicamente; no se declaran otros idiomas.
- El repo registra 0 descargas y 0 me gusta; no hay evidencia de uso externo ni de validacion independiente.
- La generacion de kernels puede producir codigo incorrecto (hasta un 40-45 % de fallos en KB 1e-4 en la mejor configuracion publicada); se requiere verificacion con compilador y pruebas numericas.
- El adaptador mHC-LoopMoE solo se ha probado con el motor ESE y con `max_len=3072`; su comportamiento con otros runners o contextos mayores no esta documentado.
- El bucle forzado al 100 % degrada el rendimiento, por lo que la configuracion recomendada depende del enrutador automatico del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias de software (ESE, ese-moe-trainer, antt) tienen licencias no detalladas en la informacion disponible.
- Los resultados proceden de evaluaciones internas del autor, sin publicacion en revisada por pares.
- Riesgo de alucinacion no medido en la informacion disponible.
- Sesgos conocidos: no se reportan.

## Enlaces

- Hugging Face: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v5
- Release previa: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia ESE: https://github.com/xero00000/expert-streaming-engine
- Entrenador local: https://github.com/xero00000/ese-moe-trainer
- Comunidad Discord de ESE: https://discord.gg/A7cHGupjKx
- Recibos de evaluacion (carpeta `evals/` dentro del repo): https://huggingface.co/xero0000/Qwen4-35B-Alembic-v5/tree/main/evals
- Adaptador LoRA GGUF F16: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v5/tree/main/lora-gguf
