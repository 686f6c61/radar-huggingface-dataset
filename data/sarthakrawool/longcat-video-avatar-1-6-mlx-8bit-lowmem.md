# SarthakRawool/LongCat-Video-Avatar-1.6-MLX-8bit-LowMem

## Resumen

LongCat-Video-Avatar 1.6 MLX 8-bit LowMem es una cuantizacion en 8 bits del modelo de generacion de video talking-head audio-dirigido de Meituan, empaquetada para Apple Silicon mediante MLX y diffusers. El modelo base, LongCat-Video-Avatar 1.6, genera video de una persona hablando a partir de un unico retrato y una pista de audio, con sincronizacion labial y movimiento natural de cabeza. Esta version, mantenida por SarthakRawool, reduce el peso en disco de unos 51 GB (bf16) a 37,5 GB y anade optimizaciones sin perdida que aceleran la generacion un 25,8% con fotogramas de salida identicos bit a bit.

La relevancia practica de esta ficha es que demuestra que un modelo de difusion de video de gran tamano puede ejecutarse en un Mac de 64 GB de memoria unificada con un pico de MLX de 36,3 GB, algo inviable con los pesos bf16 completos. El pipeline es image-to-video: recibe imagen y audio, y devuelve un clip con lip-sync. Solo se cuantizan las capas lineales del transformer de difusion (DiT); el resto de componentes (VAE, encoders de texto y audio, LoRAs de destilacion) se mantienen en bf16 sin cambios respecto a la version MLX original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con cross-attention de texto y audio; VAE Wan; encoder de texto umT5; encoder de audio Whisper |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generacion por segmentos de 93 fotogramas con solapamiento de 13) |
| Tipos de cuantizacion | 8 bits (mlx.nn.quantize, group size 64, 532 capas lineales del DiT); resto en bf16 |
| Idiomas soportados | no disponible (prompts en texto via umT5) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), tamano del repo 37,5 GB |
| Pipeline | image-to-video (audio-driven talking-head) |
| Resolucion de salida | 704x1312 (720p-class) o buckets 480p/720p por aspecto; cualquier multiplo de 32 |
| Pasos de inferencia | 8 pasos (por defecto, con LoRAs de destilacion DMD y OPSD) |
| FPS | 25 fps (93 fotogramas = 3,72 s por segmento) |

## Arquitectura y entrenamiento

El modelo base es un diffusion transformer condicionado por texto (umT5) y audio (Whisper encoder) que genera video a partir de una imagen de referencia. El VAE es el de Wan. La inferencia usa destilacion de pocos pasos: dos LoRAs de destilacion, DMD (`dmd_loraA`) y OPSD (`opsd_loraB`), de 2,5 GB cada una en bf16, que permiten generar con 8 pasos en lugar de decenas. La cuantizacion 8-bit se aplica solo a las capas lineales del DiT; adaLN, los embedders de timestep y texto y la capa final permanecen en bf16. Los LoRAs se aplican sobre las capas lineales cuantizadas.

Esta build anade varias optimizaciones de memoria y velocidad documentadas como bit-identicas: atencion SDPA fusionada por cabeza (`LC_SDPA_HEADS=1`, reduce el paso de DiT de 209,7 s a 164,3 s, -21,6%), intercambio de LoRAs para mantener solo la activa en memoria (`LC_LORA_SWAP=1`, -2,5 GB residentes), carga del DiT con `QuantizedLinear` desde el bloque `quantization` del config, y precarga de umT5 para evitar timeouts de Metal. Tambien hay modos opcionales de bajo consumo (`LC_BLOCK_SPLIT=1`, `LC_FFN_CHUNKS=4`) que reducen la memoria de trabajo de 14,8 GB a 12,1 GB con un 2-2,3% de penalizacion, y un modo experimental de recorte con caja (2,3x mas rapido, no sin perdida, con un bug de zoom-in conocido). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de video talking-head audio-dirigido (image-to-video) con sincronizacion labial.
- Generacion de clips largos por segmentos: audio mas alla de 93 fotogramas se procesa en segmentos que continuan desde los 13 fotogramas previos.
- Control de resolucion exacta mediante `--size HxW` (multiplos de 32) o buckets 480p/720p segun el aspecto de la imagen.
- Condicionamiento por prompt de texto (umT5) para describir la escena y el movimiento.
- Inferencia en 8 pasos con LoRAs de destilacion.
- Ejecucion en Apple Silicon via MLX, con control de limite de memoria (`mlx.core.set_memory_limit`).
- Decodificacion VAE por tiles (`--vae-tile 64`) para reducir memoria en 720p.
- Modo experimental de recorte de caja para mayor velocidad (no sin perdida).
- No se documenta soporte de tool calling, function calling, agentes, vision general ni audio de salida.

## Casos de uso

- Creacion de avatares para video corporativo: a partir de un retrato y una locucion grabada, generar un presentador que habla con lip-sync en 704x1312, util para formacion interna o comunicados sin grabar en estudio.
- Prototipado de personajes para contenido de redes: generar clips verticales de 3,72 s por segmento a 25 fps, encadenables para piezas mas largas, en un Mac local sin GPU dedicada.
- Doblaje y localizacion de video: sustituir la pista de audio de un presentador por otra voz o idioma manteniendo el movimiento de cabeza y la sincronizacion labial.
- Investigacion en generacion de video en Apple Silicon: banco de pruebas reproducible con fotogramas identicos bit a bit entre configuraciones, util para medir optimizaciones de MLX.
- Educacion y e-learning: generar explicaciones habladas de un instructor a partir de una foto y un guion de voz, con resolucion configurable segun la plataforma de destino.
- Demos interactivas y presentaciones: producir clips cortos bajo demanda en un portatil con 64 GB de memoria unificada, sin depender de servicios en la nube.
- Evaluacion de pipelines de difusion cuantizada: comparar la salida 8-bit frente a bf16 (identica en los fotogramas por defecto) y medir el impacto de variantes como `--vae-bf16` (46,6 dB PSNR medio frente a la decodificacion fp32).

## Benchmarks y rendimiento

Mediciones publicadas en la model card en un Apple M5 Max con 128 GB, resolucion 704x1312, 93 fotogramas (3,72 s a 25 fps), 8 pasos, seed 42, un segmento, `--vae-tile 64` y limite de MLX de 56 GB:

| Configuracion | s por paso de DiT | Total por clip | Salida |
|---|---|---|---|
| Puerto sin modificar, pesos 8-bit | 209,7 | 2038 s | referencia |
| Esta release (por defecto) | 164,0 | 1513 s (-25,8%) | 93/93 fotogramas identicos, diferencia maxima de pixel 0 |

Desglose del tiempo por bloque de DiT (8-bit, eager, antes de los cambios): self-attention SDPA 65%, FFN 12%, q/k norm + RoPE 6%, qkv linear 6%, cross-attention de texto y audio 8,5%, resto 2,5%.

Memoria de esta release en esa ejecucion: pico MLX 36,3 GB durante un paso de DiT, 34,8 GB durante la decodificacion VAE, huella del proceso 38,0 GB, pico de la maquina completa 40,3 GB (unos 5 GB de la maquina en reposo). Sin swap. En un Mac de 64 GB se espera un consumo de 38-40 GB.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de MLX de 36,3 GB y huella de proceso de 38,0 GB en 704x1312 con 93 fotogramas; se esperan 38-40 GB en un Mac de 64 GB. En disco, 37,5 GB.
- GPU recomendadas: Apple Silicon con 64 GB o mas de memoria unificada (medido en Apple M5 Max de 128 GB con limite de 56 GB simulando un Mac de 64 GB). No hay datos para GPUs NVIDIA/AMD.
- Cabe en consumer GPU: si, en Macs Apple Silicon de 64 GB; no aplica a GPUs consumer NVIDIA por el formato MLX. Con los modos de bajo consumo (`LC_BLOCK_SPLIT=1`, `LC_FFN_CHUNKS=4`) la memoria de trabajo baja de 14,8 GB a 12,1 GB, con un 2-2,3% de penalizacion.
- Opciones de despliegue: libreria MLX con el codigo incluido en `code/` (script `scripts/generate.py`); diffusers como tag de pipeline. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 164,0 s por paso de DiT, 1513 s (unos 25 minutos) por clip de 3,72 s en el M5 Max con la configuracion medida; decodificacion VAE fp32 con tiles de 64, 172 s y 13,8 GB, o bf16 con tiles, 96 s y 7,1 GB.
- Notas de ejecucion: cerrar otras aplicaciones grandes en un Mac de 64 GB; fijar `mlx.core.set_memory_limit(...)` en el wrapper propio antes de generar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LongCat-Video-Avatar 1.6 MLX 8-bit LowMem (esta ficha) | no disponible | segmentos de 93 fotogramas (3,72 s a 25 fps) | 1513 s por clip en M5 Max 128 GB; 36,3 GB pico MLX | MIT | Hugging Face, MLX |
| LongCat-Video-Avatar 1.6 (bf16 MLX) | no disponible | igual | no disponible; 51 GB en disco | MIT (modelo base) | Hugging Face / repo MLX |
| LongCat-Video-Avatar 1.6 (modelo base de Meituan) | no disponible | no disponible | no disponible | MIT (segun tag de esta ficha) | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 8-bit solo afecta al DiT; el resto de componentes ocupa unos 15 GB en bf16, por lo que el ahorro total es limitado (51 GB a 37,5 GB).
- El modo de velocidad experimental con caja de recorte (2,3x mas rapido) no es sin perdida y tiene un bug de zoom-in conocido (unos 1,1% de push de camara al final del clip con caja de 832 px); `LC_BG_ANCHOR=1` es un workaround.
- `--vae-bf16` no es bit-identico: 46,6 dB de PSNR medio y peor fotograma de 44,5 dB frente a la decodificacion fp32.
- `LC_T5_CPU=1` puede alterar los ultimos bits del embedding del prompt.
- La generacion de audio largo es por segmentos con solapamiento de 13 fotogramas, lo que puede introducir discontinuidades en clips muy largos.
- Requiere Apple Silicon con al menos 64 GB de memoria unificada para la configuracion medida; en 720p sin tiling de VAE la memoria aumenta considerablemente.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo de generacion de video condicionado por audio, pueden aparecer artefactos de lip-sync o movimientos no naturales.
- Idiomas soportados no disponibles; el prompt de texto pasa por umT5.
- La licencia MIT del modelo base y de esta build permite uso comercial, pero conviene verificar las condiciones de los componentes (VAE Wan, umT5, Whisper) en sus repositorios originales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una build de terceros, no oficial de Meituan.

## Enlaces

- Hugging Face: https://huggingface.co/SarthakRawool/LongCat-Video-Avatar-1.6-MLX-8bit-LowMem
- Modelo base: https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.6
- Repo del puerto MLX: https://github.com/fedeinfe/longcat-avatar-mlx
