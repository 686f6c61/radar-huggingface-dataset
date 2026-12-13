# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-0.6-8.7GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-0.6-8.7GB es una cuantizacion extrema del modelo `thinkingmachines/Inkling-2-Mini`, un Mixture-of-Experts de 26.4B parametros totales (5.4B activos) desarrollado por Thinking Machines. El checkpoint, publicado por el usuario shinmegamiboson, empaqueta los 18.89 GB de pesos nativos en BF16 dentro de un unico fichero de 8.69 GB mediante una tecnica propia llamada LookAtMyQuant, que apila cada peso MoE con una base trellis rotada de 0.5 bits (`rtr0p5`) y un residuo ortogonal de 2 bits (`rtr2`).

La propuesta central es que el mismo checkpoint sirve para cualquier perfil de memoria: desde 0.62 GB de VRAM o memoria unificada hasta 8.53 GB, con logits y respuestas identicos entre presets. Los expertos frios se transmiten bajo demanda desde NVMe en Apple Silicon o por PCIe desde RAM del host en GPUs NVIDIA, mientras la espina densa y la cache de expertos elegida residen en memoria. Esto permite ejecutar un modelo de 26B en hardware de consumo sin recurrir a distintos ficheros cuantizados por cada tier de memoria.

El autor reporta una retencion del 95.7% macro y 96.4% micro de la precision de razonamiento del modelo BF16 original sobre 1.022 problemas de alta exigencia, ademas de una pasada de destilacion consciente de la cuantizacion (QAD) de 160 pasos que mejoro la precision macro-6 en +3.27 puntos porcentuales sin anadir bytes. Es relevante porque demuestra una via practica para servir modelos MoE grandes en entornos con memoria muy limitada manteniendo un comportamiento casi identico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, con 48 visitas logicas de capa y regla de expansion condicional `Weight > 0.8836` |
| Parametros totales | 26.4B |
| Parametros activos | 5.4B |
| Longitud de contexto | no disponible (se reportan pruebas a 8.192 y 16K tokens) |
| Tipos de cuantizacion | Base trellis rotada 0.5 bits (`rtr0p5`) + residuo ortogonal 2 bits (`rtr2`); presets de memoria 0.6gb, 1.6gb, 2.1gb, 3.4gb, all, d24 |
| Idiomas soportados | en, multilingual |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoint propio consumido por la libreria `lookatmyquant` / `trellis`) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 26.4B parametros totales y 5.4B activos, organizado en 48 visitas logicas de capa. La cuantizacion LookAtMyQuant apila por peso una base trellis rotada de 0.5 bits y un residuo ortogonal de 2 bits, de modo que la representacion completa ocupa una fraccion minima del espacio del BF16 original. En inferencia se aplica una regla de expansion condicional (`Weight > 0.8836`) que decide que expertos entran en la cache caliente; los expertos frios se transmiten desde NVMe (Apple Silicon, via MLX) o desde RAM del host por PCIe (NVIDIA CUDA), con un modo opcional de tres niveles GPU + RAM acotada + NVMe.

El autor realizo una pasada de destilacion consciente de la cuantizacion (QAD) de 160 pasos y cero bytes adicionales, entrenada en una NVIDIA B200 durante 37 minutos (45.5 minutos con evaluacion). Segun la model card, esta pasada mejoro la precision macro-6 en +3.27 puntos porcentuales (+59 victorias frente a 28 derrotas, McNemar p = 0.0012) y redujo la divergencia KL del modo thinking de alta exigencia en un 41%, sin cambiar bytes en disco ni en RAM ni las dimensiones de los kernels. El checkpoint publicado es posterior a QAD y las velocidades en M5 Max se midieron sobre el mismo con I/O NVMe en frio (`F_NOCACHE=1`).

## Capacidades

- Generacion de texto y razonamiento de alta exigencia con modo thinking activable mediante `--thinking`.
- Razonamiento matematico: 79.0% en MATH-500 y 95.0% en GSM8K segun la model card.
- Generacion de codigo: 96.3% en HumanEval.
- Recuperacion en contexto largo: 15/16 (93.8%) en multi-needle recall a 16K tokens.
- Soporte multilingue declarado (en y multilingual).
- Ejecucion con memoria muy limitada mediante streaming de expertos desde NVMe o RAM del host.
- Servidor HTTP compatible con la API de OpenAI (`lamq serve`) y chat multi-turno interactivo (`lamq chat`).
- Presets de memoria intercambiables en caliente (`0.6gb`, `1.6gb`, `2.1gb`, `3.4gb`, `all`, `d24`) con salidas identicas salvo en `d24`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico en produccion con presupuesto de VRAM minimo: usar el preset `0.6gb` en una GPU de consumo o Apple Silicon para resolver problemas tipo GSM8K o MATH-500 con el modo thinking, aceptando un throughput de ~11 tok/s en M5 Max o ~20.5 tok/s en A10G a cambio de ~0.62 GB de memoria.
- Asistente de codigo en estaciones de trabajo sin GPU dedicada: desplegar con `lamq serve` en modo `1.6gb` y consumir la API compatible con OpenAI desde un IDE o pipeline de CI/CD, aprovechando el 96.3% en HumanEval y el streaming de expertos desde NVMe.
- Servicio multi-tenant con memoria acotada: configurar el servidor con `--cpu-cache-mb` para limitar la RAM del host (por ejemplo 2.2 GB) y dejar que los expertos frios se sirvan desde SSD, permitiendo varias instancias en un solo nodo.
- Procesamiento de documentos largos: emplear la ventana de contexto con pruebas a 8.192 y 16K tokens para resumen y extraccion sobre contratos o informes, apoyandose en el 93.8% de multi-needle recall a 16K.
- Evaluacion e investigacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para comparar presets de memoria con la misma salida logica, util para estudiar el compromiso memoria/throughput en MoE.
- Despliegue en Apple Silicon para desarrollo local: ejecutar `lamq generate` o `lamq chat` con MLX en un Mac con M5 Max, alcanzando ~55 tok/s en preset `all` (8.33 GB) o ~30 tok/s en `3.4gb`.
- Razonamiento agentico de varios pasos con presupuesto de latencia ajustable: alternar entre presets segun la carga para priorizar throughput (~37.8 tok/s en H100 con preset por defecto) o memoria.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 1.022 problemas de razonamiento retenidos (AIME, MATH-500, GPQA Diamond, HumanEval, MMLU-Pro, GSM8K) con presupuesto de 8.192 tokens y `temp = 1.0`:

| Metrica | LookAtMyQuant (post-QAD) | BF16 sin modificar |
|---|---|---|
| Micro (aciertos / 1.022) | 75.73% (774) | 78.57% (803) |
| Macro-6 | 72.91% | 76.16% |
| MATH-500 | 79.0% | 77.0% |
| HumanEval | 96.3% | no disponible |
| GSM8K | 95.0% | no disponible |
| Multi-needle recall 16K | 93.8% (15/16) | no disponible |
| Retencion macro vs BF16 | 95.7% | 100% |
| Retencion micro vs BF16 | 96.4% | 100% |

Rendimiento y memoria por preset segun la model card:

| Preset / Baseline | RAM GPU o MLX pico (GB) | M5 Max (tok/s) | A10G (tok/s) | H100 (tok/s) | Macro-6 (% de BF16) | Micro (% de BF16) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 sin tocar | 18.89 | — | — | — | 76.16% (100.0%) | 78.57% (100.0%) |
| Majorana-1 (todo en RAM) | 5.59 | — | — | — | 74.45% (97.8%) | 77.30% (98.4%) |
| Preset `all` | 8.33 / 8.53 | ~55.0 | — | — | no disponible | no disponible |
| Preset `3.4gb` | 3.40 | ~30.0 | — | — | no disponible | no disponible |
| Preset por defecto (~1.6 GB) | 1.62 / 1.66 | ~22.8 | ~27.6 | ~37.8 | no disponible | no disponible |
| Preset `0.6gb` | 0.62 / 0.64-0.66 | ~11.0 | ~20.5 | ~28.4 | no disponible | no disponible |

## Requisitos de hardware

- VRAM minima: ~0.62 GB en MLX (Apple Silicon) o ~0.64-0.66 GB en CUDA, con ~8.1 GB de RAM del host en el caso NVIDIA para el preset `0.6gb`.
- VRAM recomendada: ~1.62 GB MLX o ~1.66 GB CUDA (preset por defecto) para el punto de equilibrio entre memoria y throughput.
- Modo todo en memoria: ~8.33 GB MLX o ~8.53 GB CUDA, con ~9.09 GB de RAM fisica en macOS.
- GPUs probadas: NVIDIA A10G (~27.6 tok/s por defecto, ~20.5 tok/s en `0.6gb`) y H100 (~37.8 tok/s por defecto, ~28.4 tok/s en `0.6gb`); Apple M5 Max (~22.8 tok/s por defecto, ~11.0 tok/s en `0.6gb`, ~30.0 tok/s en `3.4gb`, ~55.0 tok/s en `all`).
- Cabe en GPU de consumo: si, siempre que se acepte el streaming de expertos desde NVMe o RAM del host; el autor no detalla modelos concretos de consumo (RTX 4090, etc.).
- Almacenamiento: el checkpoint completo ocupa 8.69 GB; el preset `0.6gb` requiere lectura NVMe continua (~MB/tok no disponible en el extracto).
- Opciones de despliegue: exclusivamente la libreria `lookatmyquant >= 0.8.3` (`runtime_mlx` para Apple Silicon, `runtime_cuda` para NVIDIA); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: los valores de tok/s anteriores corresponden a un prompt matematico de 128 tokens con modo thinking y shortlist `top_2048`; con CUDA graphs y streaming PCIe de dos niveles en NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-LookAtMyQuant (este) | 26.4B totales / 5.4B activos | no disponible | LookAtMyQuant (MLX / CUDA) | no disponible | Presets de 0.62 a 8.53 GB con salidas identicas; 95.7% macro de BF16 |
| thinkingmachines/Inkling-2-Mini (BF16) | 26.4B totales / 5.4B activos | no disponible | safetensors BF16 | no disponible | Modelo base sin cuantizar; 18.89 GB de pesos; referencia de precision |
| Majorana-1 baseline (mencionado en la model card) | no disponible | no disponible | todo en RAM | no disponible | 5.59 GB de RAM; 74.45% macro-6 (97.8% de BF16) |
| Otros modelos de ~26B MoE | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada para comparar con alternativas externas |

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; antes de uso comercial hay que verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini`.
- El checkpoint depende de una libreria de terceros (`lookatmyquant`) y de su runtime especifico; no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- El rendimiento depende criticamente de la velocidad de NVMe (Apple Silicon) o de PCIe y RAM del host (NVIDIA); con almacenamiento lento el throughput puede degradarse respecto a las cifras reportadas.
- El preset `d24` no sigue la misma regla de expansion condicional que el resto y puede producir salidas distintas.
- La retencion de precision es del 95.7% macro y 96.4% micro frente a BF16, no del 100%; en tareas de razonamiento de alta exigencia hay una perdida medible (774 frente a 803 aciertos sobre 1.022).
- Los benchmarks son autocontenidos en la model card del autor; no se dispone de verificacion independiente en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay senales de validacion por parte de la comunidad.
- El modelo base declara soporte de en y multilingual, pero no se detalla la lista concreta de idiomas ni su calidad relativa.

## Enlaces

- Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-0.6-8.7GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de la libreria: https://github.com/ShinMegamiBoson/lookatmyquant
- Paper, blog, demo o repos adicionales: no disponible en la informacion proporcionada.
