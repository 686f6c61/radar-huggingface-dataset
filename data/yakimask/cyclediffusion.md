# Yakimask/CycleDiffusion

## Resumen

CyclingDiffusion es un motor de inferencia no oficial para StreamDiffusionV2, desarrollado por Yakimask, que acelera la generacion de video a video (video-to-video) sobre una unica GPU RTX 3060 de 12 GB. No modifica los pesos del modelo original de StreamDiffusionV2 (basado en Wan 1.3B en BF16 a 512 x 512 y 1 paso de difusion); en su lugar, aplica mas de veinte optimizaciones de ingenieria en el pipeline de entrada, el DiT y el decodificador para multiplicar el rendimiento sin sustituir el modelo por uno mas ligero ni recurrir a INT8 o TensorRT.

La propuesta es relevante porque demuestra que es posible pasar de 2,81 fps a 6,29 fps en el flujo completo (y de 3,04 a 9,22 fps en regimen estacionario) manteniendo la calidad de referencia en la mayoria de escenas, lo que acerca la difusion de video en tiempo real a hardware de consumo. El proyecto esta orientado a Windows x64 con GPU de arquitectura sm_86 (RTX 3060 y misma generacion), con soporte de idiomas japones e ingles en la documentacion, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia sobre StreamDiffusionV2 (DiT basado en Wan 1.3B) con pipeline de video a video |
| Parametros totales | 1,3 mil millones (modelo base Wan 1.3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion de video, no de lenguaje) |
| Tipos de cuantizacion | BF16 (unica precision soportada; no se usa INT8 ni TensorRT) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del modelo base StreamDiffusionV2 (aprox. 23,2 GB); no se especifica formato (safetensors/GGUF) |

## Arquitectura y entrenamiento

CyclingDiffusion no entrena un modelo nuevo: reutiliza integramente los pesos de StreamDiffusionV2 y rediseña el recorrido de inferencia en tres etapas. En la entrada (encoder), aplica "Pedal Skip" para omitir pasos temporales interpolables, reutiliza regiones sin cambios en las escalas 512, 256 y 128, cancela la reutilizacion tras movimientos bruscos y fusiona operaciones (normalizacion, activacion, residual) en kernels CUDA personalizados, ademas de usar Winograd en convoluciones de la etapa 128. En el DiT mantiene todas las posiciones (descarto eliminar posiciones porque degradaba la calidad), acelera RoPE con un kernel dedicado, optimiza la actualizacion de la cache KV y emplea FlashAttention 2.7.4.

En el decodificador introduce "Spotlight Decode", que puntua regiones de 16 x 16 segun movimiento y cambios de luminosidad para calcular solo las mas relevantes (16 regiones en 128/256 y 20 en 512), aproxima bloques residuales pesados con una matriz lineal ajustada en los primeros fotogramas, fusiona el upsampling 2x con la convolucion posterior en cuatro fases, y calcula 3 fotogramas internos para emitir 4 mediante interpolacion guiada por movimiento. El pipeline completo se ejecuta en BF16, con el codificador de texto (11 GB) cargado una sola vez y liberado, y verifica en cada ejecucion que todas las optimizaciones se aplicaron (features.json), deteniendose si alguna falla.

## Capacidades

- Generacion de video a video en tiempo real a 512 x 512 con 1 paso de difusion.
- Inferencia sobre una unica GPU de 12 GB (RTX 3060, sm_86).
- Aceleracion adaptativa segun el movimiento de la escena: escenas estaticas alcanzan mayor fps.
- Interpolacion temporal guiada por movimiento para emitir 4 fotogramas calculando 3.
- Correccion de artefactos: supresion de imagenes residuales (ghosting) y ajuste de luminosidad en fotogramas sintetizados.
- Ejecucion verificable: comprobacion por ejecucion de que las optimizaciones estan activas.
- Comparacion integrada contra la linea base StreamDiffusionV2 con el mismo prompt, precision y metodo de medida.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es un modelo de difusion de video.

## Casos de uso

- Filtros de video en directo desde camara: el pipeline procesa fotogramas a 512 x 512 con latencia reducida en regimen estacionario (hasta 9,22 fps en el benchmark de boxeo), adecuado para estilizacion en tiempo real en una RTX 3060.
- Prototipado de efectos visuales para produccion audiovisual: permite iterar sobre prompts y clips de 81 fotogramas en Windows con hardware de consumo antes de escalar a GPUs de datacenter.
- Benchmarking reproducible de optimizaciones de difusion: el proyecto incluye tres clips de prueba (boxing, bird, original), scripts de medida (timing.json) y evaluacion de calidad (score.py) frente a StreamDiffusionV2.
- Investigacion en aceleracion de modelos de difusion: las tecnicas documentadas (Pedal Skip, Spotlight Decode, fusion de kernels, Winograd) sirven como referencia implementada en CUDA para estudiar compromisos velocidad-calidad.
- Demos interactivas de video a video en ferias o presentaciones: al caber en 12 GB y ejecutarse en Windows x64, se puede desplegar en un PC con RTX 3060 sin infraestructura adicional.
- Generacion de clips cortos estilizados (81 fotogramas): util para redes sociales o previsualizaciones donde el coste de una GPU dedicada no esta justificado.
- Evaluacion de calidad subjetiva y objetiva: el script score.py compara coincidencia de contornos en movimiento, ghosting y coincidencia de luminosidad frente a la linea base, util en validacion de pipelines de video generativo.

## Benchmarks y rendimiento

Comparativa publicada por el autor (2026-12-18, clip de boxeo de 81 fotogramas, cada uno ejecutado una vez, misma maquina y metodo):

| Metrica | StreamDiffusionV2 | CyclingDiffusion |
|---|---:|---:|
| fps global (81 fotogramas) | 2,81 | 6,29 |
| fps estacionario (68 fotogramas) | 3,04 | 9,22 |
| Encoder / 4 fotogramas | 386,51 ms | 124,16 ms |
| DiT / 4 fotogramas | 263,04 ms | 222,45 ms |
| Decoder / 4 fotogramas | 663,64 ms | 82,04 ms |

Resultados de calidad en tres clips (referencia: salida de StreamDiffusionV2):

| Clip | Fotogramas retenidos | fps estacionario | fps global | Coincidencia de contorno en movimiento | Ghosting | Coincidencia de luminosidad |
|---|---:|---:|---:|---:|---:|---:|
| Bird | 24 / 81 | 10,87 | 7,01 | 82,44 % | 1,53 % | 4,25 % |
| Original | 27 / 81 | 10,57 | 6,90 | 72,75 % | 5,60 % | 16,41 % |
| Boxing | 72 / 81 | 8,94 | 6,16 | 61,23 % | 5,68 % | 57,62 % |

Experimento descartado: eliminar el 25 % de posiciones en la entrada del DiT redujo el tiempo de 220,54 ms a 161,87 ms por 4 fotogramas (media de 3 videos), pero bajo la coincidencia de contorno en boxeo de 64,593 % a 42,372 % y aumento el ghosting de 4,431 % a 7,955 %; se descarto por perdida de calidad.

## Requisitos de hardware

- VRAM: 12 GB (el proyecto esta disenado para caber en una RTX 3060 de 12 GB en BF16; el codificador de texto de 11 GB se carga una vez y se libera).
- Pesos: aproximadamente 23,2 GB en disco.
- GPU recomendadas: RTX 3060 (sm_86) como objetivo principal; el autor no ha verificado otras GPU ni Linux. Los kernels CUDA personalizados estan compilados para sm_86.
- Entorno: Windows x64, Python 3.13, PyTorch 2.6.0+cu124, FlashAttention 2.7.4.post1.
- Despliegue: scripts propios (run.py, fetch_weights.py, score.py, report.py) sobre el codigo upstream de StreamDiffusionV2 con parches; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusion).
- Rendimiento estimado: 6,29 fps globales y 9,22 fps estacionarios en el clip de boxeo; la velocidad varia segun el movimiento del video (escenas con poco movimiento retienen menos fotogramas y alcanzan mayor fps).
- No se incluyen en las cifras el tiempo de carga del modelo, la lectura/escritura de video ni la latencia de camara.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyclingDiffusion | 1,3 B (Wan 1.3B) | No aplica | 6,29 fps global / 9,22 fps estacionario (RTX 3060, 512 x 512, 1 paso) | Apache 2.0 | Hugging Face (Yakimask/CycleDiffusion) |
| StreamDiffusionV2 (linea base) | 1,3 B (Wan 1.3B) | No aplica | 2,81 fps global / 3,04 fps estacionario (misma prueba) | Apache 2.0 (upstream) | Codigo y pesos oficiales de StreamDiffusionV2 |
| Otros motores de difusion de video en tiempo real | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos publicados es frente a StreamDiffusionV2, su propia linea base, sobre la que CyclingDiffusion obtiene aproximadamente 2,2 veces el rendimiento global y 3 veces el estacionario con los mismos pesos.

## Limitaciones y advertencias

- Perdida de calidad en detalles finos: el autor reconoce que el detalle facial, los contornos finos y las zonas con emision de luz son peores que en StreamDiffusionV2.
- La velocidad depende del contenido: escenas con mucho movimiento retienen mas fotogramas y reducen los fps (boxeo: 6,16 fps globales frente a 7,01 en bird).
- El fps publicado incluye fotogramas interpolados, no todos calculados por el modelo.
- Solo verificado en Windows x64 con GPU sm_86 (RTX 3060); los kernels CUDA personalizados no se han probado en otras GPU ni en Linux.
- Requiere FlashAttention 2.7.4.post1 y PyTorch 2.6.0+cu124 con Python 3.13; dependencias muy especificas que complican el despliegue.
- El proyecto es no oficial y depende de parches sobre una version fijada por commit del codigo upstream de StreamDiffusionV2.
- Prompt fijo en los benchmarks ("A futuristic cybernetic robot, detailed metallic surface, cinematic lighting"); el comportamiento con otros prompts no esta documentado.
- Entrada de video de al menos 81 fotogramas, redimensionada a 512 x 512; no se documenta soporte para resoluciones mayores.
- Riesgo de artefactos visuales (ghosting, perdida de coincidencia de luminosidad de hasta el 57,62 % en el clip de boxeo) en escenas de movimiento rapido.
- Licencia Apache 2.0: permite uso comercial, pero las dependencias upstream (StreamDiffusionV2, Wan 1.3B) deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Yakimask/CycleDiffusion
- README en ingles (referenciado en la model card): README_en.md
- Resultados de medicion: BENCHMARKS.md
- Diagrama de arquitectura: docs/Architecture.md
- Trabajo relacionado: docs/RelatedWork.md
- Experimentos comparativos: docs/Experiments.md
- Instalacion: SETUP.md
- Repositorio upstream de StreamDiffusionV2: referenciado en upstream/NOTICE.md (URL no disponible en la informacion proporcionada)
