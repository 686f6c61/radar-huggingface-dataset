# VVladTech/Kandinsky-6.0-Lite-distill-5s-MLX

## Resumen

Kandinsky-6.0-Lite-distill-5s-MLX es un port comunitario a MLX de los pesos de kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers, el modelo de generacion de video con audio sincronizado de Kandinsky Lab. Lo publica el desarrollador independiente VVladTech (Vladislav Vasilenko), que ha convertido los pesos originales para que se ejecuten de forma nativa sobre Apple Silicon mediante su propio pipeline en github.com/vladislav-vasilenko/kandinsky6-mlx. No es un lanzamiento oficial de Kandinsky Lab: todo el credito del modelo base corresponde al laboratorio, y el port anade la capa de ejecucion para MLX.

El modelo resuelve la generacion de video corto (5 segundos, 24 FPS, 25 frames) a partir de texto o de imagen, con una pista de audio generada de forma sincronizada mediante etiquetas de audio en el prompt. Segun la model card, funciona en resoluciones de 432x256 y 864x480 y permite generar un MP4 desde el prompt en un solo comando. La relevancia de este port concreto esta en que hace viable la inferencia en Macs sin necesidad de ajustar variables de entorno: frente a Torch MPS, MLX arranca sin configuracion adicional y puede operar con menos memoria (7,8 GiB en las pruebas del autor).

La arquitectura del modelo base no se detalla en la informacion disponible mas alla de que emplea un DiT (Diffusion Transformer) que se ejecuta en bf16 y un esquema de destilacion de 10 pasos (PiFlow). El repo ocupa 9,1 GB y se distribuye bajo licencia MIT. El rendimiento del port es correcto pero el beneficio es moderado: segun el autor, entre un 10 y un 12% mas rapido con 50 pasos y sin diferencia demostrada con 10 pasos a 432x256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) para video con audio; destilado a 10 pasos (PiFlow) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 en las pruebas; float32 como referencia) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Resoluciones soportadas | 432x256 y 864x480 |
| Duracion de video | 5 segundos, 25 frames, 24 FPS |
| Tamano del repo | 9,1 GB |
| Libreria | mlx |
| Modelo base | kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers (revision 4c487e8b) |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo base como un sistema de generacion de video con audio sincronizado que emplea un DiT ejecutado en bf16 y un proceso de destilacion que reduce la generacion a 10 pasos (PiFlow). El port a MLX reproduce la arquitectura del modelo original y anade un pipeline nativo para Apple Silicon; no se detalla en la informacion proporcionada el numero de parametros, el volumen de tokens de entrenamiento ni la composicion del dataset.

El autor verifica la fidelidad de la conversion: en float32, los frames generados por MLX coinciden con diffusers a 96 dB o mas; en bf16, la deriva es comparable a la de Torch bf16. La decodificacion de audio se integra en el mismo pipeline y se controla mediante etiquetas de audio en el prompt (etiquetas AUDCAP). No se mencionan datos sobre RLHF, DPO ni innovaciones adicionales de entrenamiento mas alla de la destilacion a 10 pasos.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio sincronizado.
- Generacion de video a partir de imagen (image-to-video) con audio.
- Generacion de audio integrada mediante etiquetas AUDCAP en el prompt (por ejemplo, sonidos ambientales descritos en lenguaje natural).
- Salida directa a MP4 en un solo comando desde el prompt.
- Dos resoluciones de trabajo: 432x256 y 864x480.
- Clips de 5 segundos a 24 FPS (25 frames).
- Ejecucion nativa en Apple Silicon mediante MLX, sin necesidad de ajustar variables de entorno como PYTORCH_MPS_HIGH_WATERMARK_RATIO.
- Control de reproducibilidad mediante semilla, embeddings de texto y ruido compartidos entre ejecuciones.

## Casos de uso

- Prototipado rapido de video generativo en Mac: un desarrollador puede generar clips de 5 segundos con audio desde un prompt en un solo comando, lo que permite iterar sobre ideas creativas sin salir del portatil y sin depender de GPUs dedicadas.
- Generacion de clips para redes sociales y contenido corto: la combinacion de 5 segundos, 24 FPS y audio sincronizado encaja con formatos de video breve; el modelo produce MP4 listo para publicar.
- Animacion de imagenes fijas (image-to-video): a partir de una fotografia o ilustracion se puede generar una version animada con sonido, util para presentaciones, catalogos o material promocional.
- Pruebas de concepto en estudios de diseno y publicidad: el modelo permite explorar variantes de una escena (por ejemplo, un zorro en la nieve o un plano orbital de una modelo) con audio ambiental, antes de producir el video final con herramientas de mayor calidad.
- Educacion y demostraciones tecnicas: sirve para ilustrar conceptos de difusion, destilacion y generacion multimodal en entornos con hardware Apple, dado que el pipeline es reproducible y verificable contra diffusers.
- Investigacion sobre portabilidad de modelos: el repositorio documenta la comparacion entre Torch MPS y MLX (fidelidad en float32 y bf16, tiempos de codificacion de prompt, memoria), lo que lo convierte en material de referencia para quienes portan modelos de difusion a Apple Silicon.
- Generacion de audio ambiental para video: la capacidad de describir sonidos en el prompt permite producir clips con banda sonora basica sin herramientas de audio adicionales.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre un Apple M3 Max con 48 GB, comparando este port MLX con los pesos estandar en diffusers sobre Torch MPS. No son benchmarks academicos estandar (MMLU, HumanEval, etc.), que no se han publicado en la informacion disponible.

| Metrica | Torch MPS (diffusers) | MLX (este repo) | Notas |
|---|---|---|---|
| Fidelidad en float32 | referencia | 96 dB o mas | Coincidencia de frames |
| Fidelidad en bf16 | deriva tipica de Torch bf16 | deriva comparable | PSNR entre pares: 23,5-40,7 dB |
| Velocidad con 50 pasos (Lite-5s), 432x256 | base | 10-12% mas rapido | 10 pares probados |
| Velocidad con 10 pasos, 432x256 | base | sin diferencia demostrada | 10 pares probados |
| Velocidad a 864x480 | 1024 s | 935 s | 3 ejecuciones cada uno |
| Codificacion de prompt (en caliente) | 1,5 s | 0,45 s | 5 ejecuciones cada uno |
| Memoria minima observada | no completo por debajo de 13 GiB | 7,8 GiB | Torch MPS supero 43 GiB con ajustes por defecto |
| Generacion completa (clip zorro, frio) | 39 s (carga 10, denoise 16, video 12, audio 0,3) | 28 s (carga 1, denoise 13, video 13, audio 0,5) | Una ejecucion en frio, no comparable en carga |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor reporta ejecuciones a 7,8 GiB en MLX; Torch MPS no completo ninguna ejecucion por debajo de 13 GiB. En el rango de 13-15 GiB, Torch MPS ajustado es aproximadamente un 10% mas rapido que MLX.
- GPU recomendadas: Apple Silicon; las pruebas se realizaron en un M3 Max con 48 GB de memoria unificada. No se han probado Macs con menos memoria.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se dispone de datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX (libreria nativa del repo) y diffusers sobre Torch MPS como alternativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 28 s por clip en frio en M3 Max (432x256, 10 pasos, con audio); 935 s a 864x480 frente a 1024 s en Torch MPS. La codificacion de prompt en caliente es de 0,45 s frente a 1,5 s.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos de la misma categoria (generacion de video con audio). La unica comparacion documentada es contra los pesos originales en diffusers sobre Torch MPS, que no es un modelo distinto sino la misma arquitectura en otro runtime:

| Criterio | Este port (MLX) | Modelo base en diffusers/Torch MPS |
|---|---|---|
| Licencia | MIT | MIT (modelo base) |
| Hardware | Apple Silicon | Apple Silicon (MPS) |
| Memoria minima observada | 7,8 GiB | no completo por debajo de 13 GiB |
| Velocidad a 432x256, 10 pasos | sin diferencia demostrada | sin diferencia demostrada |
| Velocidad a 432x256, 50 pasos | 10-12% mas rapido | base |
| Velocidad a 864x480 | 935 s | 1024 s |
| Ajuste necesario | ninguno | requiere bajar PYTORCH_MPS_HIGH_WATERMARK_RATIO |

## Limitaciones y advertencias

- Es un port comunitario independiente, no un lanzamiento oficial de Kandinsky Lab; la calidad del modelo subyacente es responsabilidad del laboratorio original.
- El beneficio de rendimiento es moderado: con 10 pasos a 432x256 no hay diferencia demostrada frente a Torch MPS, y en el rango de 13-15 GiB de memoria Torch MPS ajustado es aproximadamente un 10% mas rapido.
- No se han probado Macs con menos memoria; en equipos con menos RAM el chip tambien sera mas lento, por lo que la ventaja de memoria no esta validada en ese escenario.
- En bf16, la salida deriva respecto a float32 de forma comparable a Torch bf16; para maxima fidelidad hay que usar float32, con mayor coste de memoria.
- La duracion esta fijada en 5 segundos y 25 frames; no se documentan opciones para clips mas largos.
- Solo se documentan dos resoluciones (432x256 y 864x480); no hay datos sobre otras resoluciones.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base original antes de desplegarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad mas alla de las pruebas del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VVladTech/Kandinsky-6.0-Lite-distill-5s-MLX
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers
- Pipeline MLX del autor: https://github.com/vladislav-vasilenko/kandinsky6-mlx
- Informe tecnico del modelo base: https://arxiv.org/abs/2610.05608
- Pagina de modelos de Kandinsky Lab: https://kandinskylab.ai/models/video/
- Libreria MLX: https://github.com/ml-explore/mlx
- Benchmark de velocidad del port: https://huggingface.co/VVladTech/Kandinsky-6.0-Lite-distill-5s-MLX/blob/main/SPEED.md
