# ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-Krea2-ConvRot-INT8

## Resumen

Hybrid-Sensitivity-Weighted-Quantization-Krea2-ConvRot-INT8 es una cuantizacion INT8 del modelo de difusion text-to-image Krea2, concretamente de la variante Moody Krea 2 Mix V8SE. Lo publica el usuario ussoewwin como parte de su framework HSWQ (Hybrid Sensitivity Weighted Quantization), orientado a reducir el peso de modelos de difusion manteniendo la fidelidad de la trayectoria latente respecto al modelo original en BF16/FP16.

El modelo base Krea2 emplea una arquitectura SingleStreamDiT (Diffusion Transformer de flujo unico), y esta version cuantizada aplica una rotacion ortogonal Hadamard (ConvRot) sobre los canales de entrada con grupos de 256 elementos y cuantizacion int8 tensorwise, combinada con una seleccion data-driven de que capas proteger en float32 mediante un ranking compuesto de sensibilidad en cuatro ejes.

La relevancia practica esta en el ahorro de memoria: el checkpoint ocupa unos 14,13 GB (13,16 GiB) frente al modelo BF16 original, lo que permite ejecutar generacion fotorrealista a 1024x1024 en GPUs de consumo con 16-24 GB de VRAM. El autor publica una comparativa determinista de 25 semillas que muestra una mejora sustancial frente a la cuantizacion INT8 nativa sin proteccion por sensibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SingleStreamDiT (Diffusion Transformer de flujo unico) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | INT8 tensorwise con ConvRot (Hadamard), groupsize=256; capas protegidas en float32 |
| Idiomas soportados | no disponible (prompts en lenguaje natural; el text encoder es Qwen3-VL-4B) |
| Licencia | other (licencia del modelo base original; ver limitaciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un Diffusion Transformer de flujo unico (SingleStreamDiT) que procesa conjuntamente tokens de texto e imagen en un unico flujo de atencion, tipico de las arquitecturas DiT modernas para text-to-image. El text encoder asociado es Qwen3-VL-4B con CLIPType.KREA2, y el pipeline requiere un VAE especifico de Krea2.

Esta publicacion no entrena el modelo, sino que lo cuantiza. El pipeline HSWQ aplica tres mecanismos combinados: una lista negra estructural fija que mantiene en float32 las capas `first.`, `last.`, `mod.`, `norm`, `projector`, `tmlp`, `txtmlp`, `tproj`, `txtfusion` y todos los `bias`; una rotacion ortogonal Hadamard (ConvRot) sobre los canales de entrada para redistribuir valores atipicos antes de cuantizar; y un ranking de sensibilidad compuesto por cuatro ejes (DualMonitor E[x^2], HistCosine V5, error medido NVFP4 y SVD Leverage) que decide que pesos adicionales se protegen. El resultado es un checkpoint INT8 con grupos de 256 y escala tensorwise, ejecutable en ComfyUI mediante el loader propio y la dependencia `comfy_kitchen`.

## Capacidades

- Generacion de imagenes text-to-image fotorrealistas a 1024x1024 con el scheduler euler/simple y CFG 1.0.
- Estilo estetico heredado de Moody Krea 2 Mix V8SE, un merge afinado para resultados fotograficos y sin censura segun su autor original.
- Compatibilidad con el ecosistema ComfyUI mediante Load Diffusion Model / UNetLoader.
- Ejecucion en INT8 con rotacion Hadamard, lo que reduce el uso de VRAM frente al modelo BF16.
- Soporte de prompts en lenguaje natural a traves del text encoder Qwen3-VL-4B.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente generativo de imagen.

## Casos de uso

- Generacion de imagenes fotorrealistas en estaciones de trabajo con GPU de consumo: al ocupar unos 14 GB, cabe en tarjetas de 16-24 GB y permite iterar a 1024x1024 sin recurrir a servicios en la nube.
- Prototipado rapido de pipelines de difusion en ComfyUI: el loader HSWQ y el formato safetensors se integran directamente en flujos de trabajo existentes de Krea2.
- Produccion de material visual para blogs y documentacion tecnica: la preservacion de la trayectoria latente (coseno medio 0,9767) garantiza que las imagenes se mantengan fieles al modelo original en la mayoria de semillas.
- Investigacion sobre cuantizacion de modelos de difusion: sirve como referencia reproducible para comparar tecnicas de rotacion y proteccion por sensibilidad frente a INT8 nativo.
- Despliegue en entornos con VRAM limitada donde el BF16 no cabe: la reduccion de huella permite ejecutar Krea2 en GPUs de 16 GB con cuantizacion INT8.
- Generacion de imagenes por lotes en local para pruebas A/B de prompts: el coste de memoria reducido facilita mantener el modelo cargado mientras se experimenta con el text encoder.

## Benchmarks y rendimiento

El autor publica una comparativa determinista de 25 semillas sobre trayectorias latentes (12 pasos, 1024x1024, CFG 1.0, euler/simple) frente al modelo BF16 original:

| Modelo | Coseno final medio (mayor mejor) | MSE final medio (menor mejor) | Semillas bifurcadas | Veredicto de trayectoria |
|---|---|---|---|---|
| BF16 / FP16 original | 1,0000 | 0,0000 | 0/25 (0 %) | Baseline |
| ConvRot INT8 nativo (modelo completo) | 0,95265 | 0,1119 | 2/25 (8 %) | 7/25 misma imagen, 16/25 con deriva |
| HSWQ ConvRot INT8 (`1off`) | 0,97671 | 0,0551 | 0/25 (0 %) | 16/25 misma imagen, 9/25 con deriva |

No se han publicado resultados de benchmarks estandar de calidad de imagen (FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-16 GB para el checkpoint INT8, mas la memoria del text encoder Qwen3-VL-4B y el VAE.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A100 o H100 para despliegues de mayor volumen. Una RTX 3090 (24 GB) tambien es viable.
- Cabe en GPU de consumo de 16 GB o superior, siempre que se gestione la memoria del text encoder y el VAE.
- Opciones de despliegue: ComfyUI con el plugin ComfyUI-HSWQ-Loader-and-Tools y la dependencia `comfy_kitchen` para ejecutar ConvRot INT8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSWQ Krea2 ConvRot INT8 (este) | no disponible | no aplica | safetensors INT8 | other (base) | Hugging Face |
| Krea2 Moody Mix V8SE BF16 | no disponible | no aplica | safetensors BF16 | licencia del autor original | Civitai |
| ConvRot INT8 nativo (sin HSWQ) | no disponible | no aplica | safetensors INT8 | segun base | referencia del benchmark |

No se dispone de datos de otros modelos text-to-image comparables (Flux, SDXL, etc.) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio Krea2.

## Limitaciones y advertencias

- La licencia es "other": se hereda la del modelo base Moody Krea 2 Mix V8SE, por lo que el uso comercial depende de los terminos del autor original en Civitai. No se especifican restricciones concretas.
- El modelo base es un merge "uncensored" segun su autor, lo que implica menor filtrado de contenido y riesgos de sesgos y contenido inapropiado en produccion.
- La cuantizacion INT8 introduce deriva en 9 de 25 semillas segun el benchmark del autor; no es una replica exacta del BF16.
- Requiere el loader y la dependencia `comfy_kitchen` especificos; no es un checkpoint estandar cargable en cualquier runtime de difusion.
- No hay informacion sobre sesgos demograficos, alucinacion visual o limitaciones por idioma del text encoder.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion independiente de la comunidad.
- No se dispone de resultados de benchmarks estandar de calidad de imagen (FID, CLIP) que permitan comparar objetivamente con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-Krea2-ConvRot-INT8
- Framework HSWQ: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Guia de cuantizacion Krea2: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/How%20to%20quantize%20Krea2.md
- Loader ComfyUI: https://github.com/ussoewwin/ComfyUI-HSWQ-Loader-and-Tools
- Resultados de benchmark: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/benchmark%20result/benchmark_krea2_int8.md
- Modelo base Moody Krea 2 Mix: https://civitai.red/models/2731187
- Perfil del autor del modelo base: https://civitai.red/user/catlover1937
