# sfumato-ai/Viggle-Remake-INT4

## Resumen
Viggle-Remake-INT4 es una cuantizacion de 4 bits (W4A8) de los pesos DiT de Viggle-Remake, un modelo de video-a-video para reemplazo de personajes y edicion de video, publicada por sfumato-ai y construida sobre el modelo base MiniMaxAI/MiniMax-H3. El repositorio contiene dos checkpoints pre-calibrados de 11,77 GB en total: uno para la tarea `swap` (reemplazo de personaje) y otro para `edit` (edicion de video), pensados para ejecutarse con la herramienta `tela` del mismo autor.

La relevancia practica es la reduccion de requisitos de memoria: segun la model card, el pico de VRAM baja de 22,71-22,96 GiB con el oraculo INT8 a 14,21-14,47 GiB con `dit=w4a8` en una RTX 4090 de 24 GiB, manteniendo los 50 bloques DiT residentes. Es compatible con GPU CUDA desde RTX 30-series (`sm_86`) y RTX 40-series (`sm_89`) hasta Blackwell (`sm_120`/`sm_121`), con una variante NVFP4 separada para Blackwell nativo.

El modelo no genera audio: copia el audio de origen tal cual, lo que motivo que la calibracion de las Hessians se hiciera exclusivamente sobre video puro (`--av-lambda 0`). El repo ocupa 47,1 GB e incluye pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con 50 bloques; pesos cuantizados W4A8 con rama low-rank SVDQuant de rango 32 en BF16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de video; la card usa clips de 226 frames a 832x480) |
| Tipos de cuantizacion | INT4 W4A8 (GPTQ con rotacion Walsh-Hadamard de 256, group_size=256, escalas FP16, rama SVDQuant rango 32 BF16); variante NVFP4 separada en otro repo |
| Idiomas soportados | no disponible (pipeline video-to-video, no textual) |
| Licencia | minimax-h3-community-license (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (dos archivos: `dit/viggle-remake-swap-int4.safetensors` y `dit/viggle-remake-edit-int4.safetensors`) |

## Arquitectura y entrenamiento
Viggle-Remake es un modelo de difusion video-a-video basado en un DiT de 50 bloques que toma un video fuente y una o varias imagenes de referencia (`--ref`) para realizar reemplazo de personaje (`swap`) o edicion de video (`edit`). La cuantizacion se aplica sobre los pesos DiT calibrados nativamente en C++ y CUDA dentro de `tela`, sin dependencias de Python, a partir de trayectorias reales de denoising de video de Viggle-Remake.

El proceso de cuantizacion combina cuatro tecnicas: captura de Hessians de video puro en las 200 capas lineales del DiT (17 clips reales de swap con 2.626.448 tokens por capa y 18 clips de edit con 2.707.232 tokens por capa, con ratio de rango en `mlp.fc2` de 183,21x y 188,84x respectivamente); migracion de canales SmoothQuant nativa (busqueda centrada de alpha en `swap`, alpha fijo de 0,50 en `edit`, con ganancias de +1,02 dB en `edit_remove_turbines` y +0,14 dB en `edit_storm_rainbow` frente a busqueda RTN de 128 filas); rama low-rank SVDQuant de rango 32 en BF16 que conserva las 32 direcciones singulares ponderadas por Hessian por capa; y GPTQ con rotacion Walsh-Hadamard de 256, `group_size=256`, feedback de error Cholesky, busqueda de clip en 10 puntos y bloques puros de 4 bits (`K=0`). Se descarto el prior externo `mix50` de MiniMax-H3 y se calibro directamente sobre escalas RMS de activacion nativas de Viggle-Remake.

## Capacidades
- Reemplazo de personaje en video (tarea `swap`) a partir de un video fuente y una o varias imagenes de referencia.
- Edicion de video (tarea `edit`) guiada por prompt de texto, con control de keyframes mediante `--pins` y de trayectoria temporal mediante `--knots`.
- Generacion video-a-video con denoising por difusion sobre clips de al menos 226 frames a 832x480 (segun los ejemplos de la card).
- Preservacion del audio original: el modelo copia el audio fuente de forma literal en lugar de sintetizarlo.
- Control por semilla (`--seed`) para reproducibilidad de resultados.
- Ejecucion en GPU CUDA consumer y profesional desde `sm_86` hasta `sm_121`, con todos los bloques DiT residentes en memoria en el caso evaluado.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision general ni audio sintetico.

## Casos de uso
- Reemplazo de personaje en piezas de video cortas: el modelo permite sustituir a un interprete en un clip existente usando imagenes de referencia del nuevo personaje, manteniendo el movimiento y el audio originales, con un pico de 14,47 GiB de VRAM en RTX 4090.
- Edicion de video por prompt sin re-grabacion: tareas como eliminar elementos concretos (el ejemplo de la card elimina turbinas) o anadir efectos (arcoiris en una tormenta) sobre material ya rodado, usando `--pins` para fijar keyframes.
- Prototipado rapido en estaciones de trabajo con GPU consumer: al caber en 24 GiB con los 50 bloques residentes, permite iterar sobre prompts y semillas sin depender de clusters multi-GPU.
- Postproduccion de contenido para redes sociales: clips verticales u horizontales de 226 frames donde se necesita cambiar la identidad del personaje manteniendo coherencia temporal, con control de la trayectoria mediante `--knots`.
- Integracion en pipelines de `tela`: los checkpoints se cargan directamente con `tela render --preset viggle-remake --quant dit=w4a8`, lo que facilita automatizar lotes de clips con distintos prompts y referencias.
- Evaluacion comparativa de cuantizaciones: el repo incluye resultados held-out frente al oraculo INT8 que sirven para decidir entre W4A8 (14,2-14,5 GiB) e INT8 (22,7-23,0 GiB) segun la VRAM disponible.
- Recalibracion propia: los scripts de `tela quantize` permiten capturar Hessians de video puro y exportar INT4 para checkpoints o LoRA propios, util si se ajusta el modelo base.

## Benchmarks y rendimiento
Evaluacion held-out de 4 sondas (clips nunca vistos en calibracion, mismos prompts, semillas, entradas y keyframes, en RTX 4090 `sm_89` de 24 GiB). Cada ejecucion cuantizada se compara frame a frame contra el oraculo INT8 de 20,97 GB en la misma GPU.

| Sonda | Variante | Mean PSNR | Mid-Frame PSNR | Mean SSIM | RGB MAE | Peak VRAM | Tiempo total |
|---|---|---:|---:|---:|---:|---:|---:|
| Swap 1 - Pineapple Mascot (226 f, 832x480, pins 12,184) | INT8 Oracle | Oracle | Oracle | 1,0000 | 0,00 | 22,96 GiB | 78,05 s |
| Swap 1 - Pineapple Mascot (226 f, 832x480, pins 12,184) | W4A8 | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | 14,47 GiB | no disponible en el extracto |

Datos adicionales aportados por la card: el pico de VRAM pasa de 22,71-22,96 GiB (INT8 Oracle) a 14,21-14,47 GiB (`dit=w4a8`) en las 4 sondas, con un ahorro de 8,49-8,50 GiB y 50/50 bloques DiT residentes (0/50 en streaming). En la tarea `edit`, la card cita 34,04 dB frente al oraculo INT8 y 14,44 GiB de pico en RTX 4090. Las mejoras de SmoothQuant citadas son +1,02 dB en `edit_remove_turbines` y +0,14 dB en `edit_storm_rainbow`. El resto de filas de la tabla de evaluacion no estaba incluido en el extracto disponible.

## Requisitos de hardware
- VRAM estimada: 14,21-14,47 GiB de pico con `dit=w4a8` y los 50 bloques DiT residentes; el oraculo INT8 requiere 22,71-22,96 GiB.
- GPU recomendadas: RTX 4090 (24 GiB) validada en la card; compatible con CUDA `sm_86` (RTX 30-series), `sm_89` (RTX 40-series) y Blackwell `sm_120`/`sm_121`. Para FP4 nativo en Blackwell existe el repo `sfumato-ai/Viggle-Remake-NVFP4`.
- Cabe en GPU consumer: si, en RTX 4090 de 24 GiB con margen de unos 9 GiB; no hay datos de ejecucion en GPUs de 16 GiB o menos.
- Despliegue: la unica via documentada es `tela` (`tela render --preset viggle-remake --quant dit=w4a8`), con descarga via `huggingface-cli`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusion de video).
- Latencia y throughput: 78,05 s de tiempo total para el clip de 226 frames a 832x480 en el oraculo INT8 en RTX 4090; el tiempo correspondiente a W4A8 no estaba en el extracto disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viggle-Remake-INT4 | no disponible (DiT de 50 bloques; repo de 47,1 GB) | clips de 226 frames a 832x480 en los ejemplos | W4A8, 14,21-14,47 GiB pico | minimax-h3-community-license | Hugging Face, 101.212 descargas |
| Viggle-Remake (INT8) | no disponible | mismos clips | INT8, 22,71-22,96 GiB pico | minimax-h3-community-license | referenciado como oraculo en la card |
| sfumato-ai/Viggle-Remake-NVFP4 | no disponible | no disponible | NVFP4 nativo para Blackwell | minimax-h3-community-license (presumible) | Hugging Face, enlazado en la card |
| MiniMaxAI/MiniMax-H3 | no disponible | no disponible | no disponible | minimax-h3-community-license | modelo base en Hugging Face |

## Limitaciones y advertencias
- La licencia es `minimax-h3-community-license` (etiquetada como "other" en Hugging Face): es necesario revisar el archivo `LICENSE` antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- El modelo no sintetiza audio: copia el audio de origen literalmente, por lo que no sirve para tareas que requieran doblaje o regeneracion de pista sonora.
- Al ser una cuantizacion W4A8, introduce perdida frente al oraculo INT8; la card reporta 34,04 dB en una sonda de edicion, pero no se dispone de la tabla completa de PSNR/SSIM de las 4 sondas.
- Requiere el runtime `tela` y sus presets; no hay soporte documentado en otros frameworks de inferencia.
- La calibracion se hizo sobre clips concretos de `swap` y `edit`; el comportamiento fuera de ese dominio (otras resoluciones, duraciones o estilos) no esta documentado.
- No se dispone de informacion sobre sesgos, idiomas, alucinacion o robustez fuera de los ejemplos de la card.
- El pico de VRAM de 14,4 GiB deja poco margen en GPUs de 16 GiB; no hay datos de ejecucion en ese rango.

## Enlaces
- Hugging Face: https://huggingface.co/sfumato-ai/Viggle-Remake-INT4
- Modelo base Viggle-Remake: https://huggingface.co/Viggle/Viggle-Remake
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Variante NVFP4: https://huggingface.co/sfumato-ai/Viggle-Remake-NVFP4
- Repositorio `tela`: https://github.com/sfumato-ai/tela
- Metodologia de calibracion: https://github.com/sfumato-ai/tela/blob/main/docs/calibration.md
- Listas de prompts de calibracion: https://github.com/sfumato-ai/tela/tree/main/docs/calibration
- Paper SVDQuant: https://arxiv.org/abs/2411.05007
- Paper HSVDQuant: https://arxiv.org/abs/2610.11315
- Paper GPTQ: https://arxiv.org/abs/2210.17323
