# neuregex/Wan2.1-I2V-14B-480P-w4a8-comfy

## Resumen

Wan2.1-I2V-14B-480P-w4a8-comfy es una version cuantizada a 4 bits del modelo de generacion de video imagen-a-video Wan 2.1 I2V 14B 480P, publicado por el usuario neuregex sobre el modelo base Wan-AI/Wan2.1-I2V-14B-480P. El repositorio distribuye un unico archivo safetensors de 9,2 GB que ocupa el 28 % de los 32,8 GB de los pesos originales en bf16, pensado para cargarse directamente en ComfyUI con los nodos estandar de carga de modelos de difusion (UNETLoader), sin nodos personalizados.

La cuantizacion emplea el formato asym_w4a8_int8 de ComfyUI: codigos de 4 bits sobre un codebook de Lloyd-Max, escalas fp8 (E4M3) cada 16 pesos, una escala fp32 por fila de salida y una rotacion de Hadamard en grupos de 256. Solo se cuantizaron las 488 capas que el archivo oficial fp8_scaled tambien cuantiza; el resto de tensores permanece en bf16 original.

Su relevancia practica es directa: reduce el peso del modelo de 32,8 GB a 9,2 GB y permite ejecutar generacion de video imagen-a-video de 14B en tarjetas de 8 a 24 GB con picos de RAM de 24-26 GB, manteniendo una fidelidad visual equivalente al archivo fp8 en las pruebas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video (imagen-a-video), cuantizado en formato asym_w4a8_int8 de ComfyUI |
| Parametros totales | 14B (segun nombre del modelo base Wan2.1-I2V-14B-480P) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | w4a8 (4 bits en pesos, 8 bits en activaciones), formato asym_w4a8_int8 de ComfyUI |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un archivo: `wan2.1_i2v_480p_14B_w4a8.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es Wan2.1-I2V-14B-480P, un modelo de difusion de 14B parametros para generacion de video a partir de una imagen con resolucion 480p. Este repositorio no entrena el modelo: solo aplica cuantizacion post-entrenamiento sobre los pesos originales en bf16.

La cuantizacion se realizo con Comfy Kitchen 0.2.39, la libreria que ComfyUI utiliza para ejecutar estos formatos. El esquema asym_w4a8_int8 combina codigos de 4 bits sobre un codebook de Lloyd-Max, escalas fp8 (E4M3) cada 16 pesos, una escala fp32 por fila de salida y una rotacion de Hadamard en grupos de 256. Se cuantizaron 488 capas, exactamente las mismas que el archivo oficial `wan2.1_i2v_480p_14B_fp8_scaled.safetensors`; el resto de tensores se mantuvo en bf16 original.

El error de peso por capa tras ida y vuelta, medido como ‖W − Ŵ‖ / ‖W‖, es de 0,073 de media y 0,073 de maximo. El autor verifico el resultado ejecutando el mismo flujo de trabajo y semilla que con el archivo fp8 sustituido (imagen a video con el LoRA de efecto Cakeify, 81 fotogramas, en una L40S): el efecto se reproduce igual, con diferencias de detalle en el corte y el interior del pastel.

## Capacidades

- Generacion de video imagen-a-video a partir de una imagen de entrada, con resolucion 480p.
- Generacion de clips de 81 fotogramas (segun la prueba publicada por el autor).
- Compatibilidad con LoRAs de efecto aplicados sobre el modelo base (el autor probo el LoRA Cakeify).
- Carga directa en ComfyUI mediante el nodo estandar Load Diffusion Model (UNETLoader), sin nodos personalizados.
- Ejecucion con kernels int8 en tarjetas RTX 30 series y posteriores; en tarjetas anteriores se descomprime cada capa antes de multiplicar (mismo consumo de memoria, mas lento).
- No dispone de capacidades de texto, codigo, razonamiento, tool calling ni agentes: es un modelo de difusion de video.

## Casos de uso

- Generacion de video a partir de una imagen en estaciones de trabajo con GPU consumer: el archivo de 9,2 GB permite ejecutar el modelo 14B en tarjetas de 8, 12, 16 y 24 GB con picos de RAM de 24-26 GB, segun las mediciones del autor en una L40S.
- Creacion de contenido para redes sociales a 480p: un clip de 81 fotogramas generado en 316-348 s en una L40S con 12-16 GB de VRAM es adecuado para piezas cortas de formato vertical u horizontal.
- Aplicacion de LoRAs de efecto sobre imagen-a-video: el autor valido el flujo con el LoRA Cakeify, por lo que el modelo sirve para pipelines de efectos visuales que combinen un modelo base cuantizado con LoRAs especificos.
- Prototipado en ComfyUI sin nodos personalizados: al cargarse con UNETLoader y el formato nativo asym_w4a8_int8, encaja en flujos de trabajo existentes sin cambios adicionales.
- Despliegue en entornos con VRAM limitada: con 8 GB de VRAM el modelo completa la generacion en 422 s (frente a 416 s con los archivos originales), lo que permite usar GPUs de gama media para pruebas y demostraciones.
- Reduccion de huella de almacenamiento en granjas de inferencia: sustituir el archivo bf16 de 32,8 GB o el fp8 de 16,4 GB por el de 9,2 GB reduce el espacio en disco y el tiempo de carga del modelo en cada arranque de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo proporciona mediciones de tiempo y memoria en una NVIDIA L40S con ComfyUI limitado a cada tamano de tarjeta, para imagen a video con LoRA Cakeify y 81 fotogramas en horizontal:

| Tarjeta | Archivos originales | Con estos archivos |
|---|---|---|
| 8 GB | 416 s · 32 GB RAM | 422 s · 26 GB RAM |
| 12 GB | 413 s · 30 GB RAM | 348 s · 24 GB RAM |
| 16 GB | 426 s · 30 GB RAM | 316 s · 24 GB RAM |
| 24 GB | 414 s · 30 GB RAM | 319 s · 24 GB RAM |

## Requisitos de hardware

- VRAM estimada para inferencia: desde 8 GB de VRAM (con pico de 26 GB de RAM del sistema) hasta 24 GB (pico de 24 GB de RAM), segun las mediciones del autor en una L40S.
- GPU recomendadas: NVIDIA L40S (mediciones oficiales); tarjetas RTX 30 series y posteriores ejecutan con kernels int8; tarjetas anteriores descomprimen cada capa antes de multiplicar (mismo consumo de memoria, mas lento).
- Cabe en GPU consumer: si, en tarjetas de 8, 12, 16 y 24 GB, con los tiempos de la tabla anterior.
- Opciones de despliegue: ComfyUI (version del 19 de octubre de 2026 o posterior, probada en el commit e3bee7f, posterior a 0.42.0), mediante el nodo UNETLoader. No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 316-422 s por clip de 81 fotogramas en una L40S segun el tamano de tarjeta; en tarjetas mas pequenas el autor indica que es mas lento, sin dar cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.1-I2V-14B-480P-w4a8-comfy (este) | 14B | safetensors w4a8 (asym_w4a8_int8) | 9,2 GB | Apache 2.0 | Hugging Face, para ComfyUI |
| Wan2.1-I2V-14B-480P (bf16 original) | 14B | safetensors bf16 | 32,8 GB | Apache 2.0 | Hugging Face, modelo base oficial |
| Wan2.1-I2V-14B-480P fp8_scaled | 14B | safetensors fp8 | 16,4 GB | Apache 2.0 | Hugging Face, archivo oficial cuantizado |

No se dispone de datos comparativos de rendimiento (benchmarks) entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, formato, tamano en disco, licencia y disponibilidad.

## Limitaciones y advertencias

- Al ser una cuantizacion a 4 bits, introduce error de peso por capa con media y maximo de 0,073 (‖W − Ŵ‖ / ‖W‖); el autor observa diferencias de detalle en el corte y el interior del pastel respecto al archivo fp8 en la prueba con LoRA Cakeify.
- La cuantizacion solo afecta a las 488 capas que el archivo fp8_scaled oficial cuantiza; el resto de tensores queda en bf16, por lo que el ahorro de memoria no es uniforme en toda la red.
- Requiere ComfyUI del 19 de octubre de 2026 o posterior (probado en el commit e3bee7f, posterior a 0.42.0); versiones anteriores pueden no cargar el formato asym_w4a8_int8.
- En tarjetas anteriores a la serie RTX 30 no hay kernels int8: cada capa se descomprime antes de multiplicar, con el mismo consumo de memoria pero mas lento.
- Cerca del limite de VRAM, el contexto CUDA y algunos kernels consumen memoria fuera del limite configurado, por lo que ComfyUI mantiene parte de los pesos en RAM del sistema.
- Los tiempos publicados corresponden a una NVIDIA L40S; en tarjetas mas pequenas el rendimiento es inferior y no se proporcionan cifras concretas.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo de video; la model card no los documenta.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte de que los archivos fueron modificados (pesos cuantizados) respecto al modelo base; no se indica ninguna restriccion adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neuregex/Wan2.1-I2V-14B-480P-w4a8-comfy
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P
- Comunidad (Discord): https://discord.gg/HxfP9TnctJ
