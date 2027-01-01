# SUSSYEATING/SD-2.0-768-ConvRot

## Resumen

SD-2.0-768-ConvRot es una coleccion de checkpoints de Stable Diffusion 2.0 768 (variante `768-v-ema` con prediccion v) cuantizados mediante la tecnica ConvRot y empaquetados en ficheros unicos `.safetensors` para su uso nativo en ComfyUI. Lo publica el usuario SUSSYEATING en Hugging Face como derivado cuantizado del modelo base `sd2-community/stable-diffusion-2`.

El objetivo es reducir el peso de los pesos manteniendo la calidad de generacion: se ofrecen tres niveles (INT8, INT6 y INT4) que van de 2,31 GB a 2,18 GB frente a los 2,61 GB del checkpoint FP16 y los 5,21 GB del original FP32. La cuantizacion afecta a las capas Conv2d, mientras que el text encoder OpenCLIP ViT-H/14 y el VAE se mantienen en FP16.

Su relevancia practica es que permite ejecutar un modelo de difusion text-to-image de nivel 768x768 en GPUs de consumo con menos VRAM y con carga directa mediante el nodo `Load Checkpoint` de ComfyUI (v0.45.0 o superior), sin nodos adicionales y con deteccion automatica de v-prediction. La informacion disponible incluye metricas de fidelidad frente a FP16 y tiempos de inferencia medidos en una RTX 5070 de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion latente (Stable Diffusion 2.0 768, v-prediction, `768-v-ema`) con U-Net convolucional, text encoder OpenCLIP ViT-H/14 y VAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; sin ventana de contexto de texto) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) aplicados a Conv2d; text encoder y VAE en FP16 |
| Idiomas soportados | no disponibles (los prompts se procesan con el text encoder OpenCLIP, predominantemente en ingles) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (checkpoint unico, libreria `diffusion-single-file`) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de Stable Diffusion 2.0 768, un modelo de difusion latente con prediccion v (frente a la prediccion epsilon de la variante Base). La arquitectura comprende una U-Net con capas convolucionales, un text encoder OpenCLIP ViT-H/14 y un VAE. La cuantizacion ConvRot se ha aplicado a las capas Conv2d partiendo de los pesos FP32 originales, dejando el text encoder y el VAE en FP16.

En cuanto al entrenamiento, no ha habido reentrenamiento: los pesos derivan del checkpoint `768-v-ema` de `sd2-community/stable-diffusion-2` y solo se transforman mediante cuantizacion. La informacion disponible no detalla el volumen de datos de entrenamiento original (numero de imagenes o tokens), la composicion del dataset ni si hubo fases de ajuste con feedback humano, ya que se remite al modelo base. Cada tier esta empaquetado con un unico ancho de bits, sin capas de reserva mixtas en INT8.

## Capacidades

- Generacion de imagenes text-to-image a resolucion nativa 768x768 y relaciones de aspecto compatibles como 960x640 y 640x960.
- Generacion fija mediante los tres niveles de cuantizacion ConvRot (INT8, INT6, INT4) seleccionables segun el compromiso calidad/Vram.
- Carga nativa en ComfyUI con el nodo `Load Checkpoint` (v0.45.0 o superior) y deteccion automatica de v-prediction.
- Ejecucion con kernels nativos `comfy-kitchen` sobre GPU CUDA, sin extenders ni nodos personalizados.
- Soporte de flujos T2I (imagen a partir de texto) y de I2I fotografico (en la evaluacion del autor se incluyen dos casos de foto I2I).
- No se documentan capacidades de control adicionales (ControlNet, LoRA, inpainting, tool calling, agentes o razonamiento multilingue); son funcionalidades que no constan en la informacion disponible.

## Casos de uso

- Prototipado de diseno grafico en 768x768: generar bocetos e ilustraciones a resolucion nativa con el tier INT8 (2,31 GB) para equilibrar calidad y velocidad, verificando composicion y estilo antes de pasar a un modelo de mayor fidelidad.
- Despliegue en equipos de consumo: usar el tier INT4 (2,18 GB) para ejecutar el modelo en portatiles o GPUs con 8 GB o menos de VRAM, donde un checkpoint FP16 no cabezaria con comodidad.
- Integracion en pipelines de ComfyUI: al cargarse con `Load Checkpoint` y deteccion automatica de v-prediction, se puede incrustar en workflows existentes de generacion sin reescribir los nodos de carga.
- Generacion de imagenes foto-I2I para retoques: los casos de evaluacion incluyen dos pruebas de foto I2I, y el formato unico permite usar el mismo fichero en entornos de editado ligero.
- Creacion de activos para redes y fondos 640x960 (formato vertical): el modelo soporta esta resolucion sin reentrenar, lo que resulta adecuado para contenido de feed en formato retrato.
- Ahorro de almacenamiento en granja de inferencia: repartir el tier INT6 (2,25 GB) entre varios nodos reduce un 13,6 % el espacio frente a FP16 y un 56,8 % frente a FP32, manteniendo un fichero por modelo.
- Recuperacion rapida de entorno tras cambios de version: ComfyUI v0.45.0 o superior detecta v-prediction automaticamente, lo que reduce errores de configuracion en equipos compartidos.

## Benchmarks y rendimiento

Las metricas publicadas comparan cada tier cuantizado frente a FP16 (baseline `sd2-community/stable-diffusion-2`) en una RTX 5070 de 12 GB con 10 casos a 768 px nativos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I fotograficos).

| Tier | Cosine (media / min) | SSIM (media / min) | PSNR (media / min) | LPIPS (media) | Tiempo de imagen caliente |
|---|---|---|---|---|---|
| FP16 baseline | ref | ref | ref | ref | 3,11 s |
| BF16 referencia | 0,99740 / 0,99048 | 0,94853 / 0,81448 | 32,27 / 20,16 dB | 0,0314 | 3,09 s |
| INT8 ConvRot | 0,99715 / 0,99441 | 0,92883 / 0,86643 | 29,60 / 18,86 dB | 0,0398 | 2,94 s |
| INT6 ConvRot | 0,98818 / 0,97360 | 0,85442 / 0,70953 | 25,07 / 17,81 dB | 0,0912 | 4,60 s |
| INT4 ConvRot | 0,96400 / 0,91462 | 0,69940 / 0,53449 | 19,72 / 12,96 dB | 0,2214 | 4,52 s |

No se han publicado resultados de benchmarks de utilidad estandar (FID, CLIP score, MMLU, HumanEval o GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: no se especifica un valor exacto en la informacion disponible; el tier INT8 pesa 2,31 GB de pesos, el INT6 2,25 GB y el INT4 2,18 GB, a los que hay que sumar los estados intermedios de la U-Net, el VAE y el text encoder en FP16.
- GPU recomendadas: el autor informa de mediciones en una RTX 5070 de 12 GB; requiere una GPU CUDA con soporte de `comfy-kitchen`.
- Cabe en GPU de consumo: con 12 GB cabe el modelo cargado en los tres tiers; con 8 GB o menos, el tier INT4 (2,18 GB de pesos) es el mas indicado, aunque la VRAM total necesaria no esta indicada.
- Opciones de despliegue: ComfyUI v0.45.0 o superior con el nodo `Load Checkpoint`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput medidos: 2,94 s por imagen con INT8 (mas rapido que FP16, 3,11 s), 4,60 s con INT6 y 4,52 s con INT4, sobre RTX 5070 de 12 GB, 10 casos a 768 px, 30 pasos, sampler `euler` / `normal`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Contexto / resolucion | Metrica comparativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SD-2.0-768-ConvRot INT8 | Cuantizado derivado de SD 2.0 768 | 2,31 GB | 768x768, 640x960 | Cosine 0,99715 frente a FP16 | OpenRAIL++ | Hugging Face, ComfyUI |
| SD-2.0-768-ConvRot INT6 | Cuantizado derivado de SD 2.0 768 | 2,25 GB | 768x768, 640x960 | Cosine 0,98818 frente a FP16 | OpenRAIL++ | Hugging Face, ComfyUI |
| SD-2.0-768-ConvRot INT4 | Cuantizado derivado de SD 2.0 768 | 2,18 GB | 768x768, 640x960 | Cosine 0,96400 frente a FP16 | OpenRAIL++ | Hugging Face, ComfyUI |
| Stable Diffusion 2.0 768 FP16 (upstream) | Modelo original | 2,61 GB | 768x768, 640x960 | Referencia (baseline) | OpenRAIL++ | Hugging Face, ComfyUI |
| Stable Diffusion 2.0 768 FP32 (upstream) | Modelo original | 5,21 GB | 768x768, 640x960 | Referencia FP32 (no usado) | OpenRAIL++ | Hugging Face, ComfyUI |

No se dispone en la informacion proporcionada de comparativas con otros esquemas de cuantizacion (por ejemplo, FP8 o GGUF) ni con modelos SDXL o SD 2.1.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion de calidad: de INT8 a INT4 el SSIM medio cae de 0,92883 a 0,69940 y el LPIPS sube de 0,0398 a 0,2214; el INT4 puede producir artefactos apreciables respecto a FP16.
- El tier INT8 es el unico cuyo tiempo por imagen (2,94 s) iguala o mejora al FP16 (3,11 s); INT6 (4,60 s) e INT4 (4,52 s) son mas lentos pese a pesar menos.
- La deteccion automatica de v-prediction y las funciones `comfy-kitchen` requieren ComfyUI v0.45.0 o superior y una GPU CUDA; no se documenta soporte en macOS/Apple Silicon ni en backend CPU.
- Al ser un derivado de Stable Diffusion 2.0, hereda los sesgos del modelo original, no documentados en la informacion disponible.
- Riesgo de alucinacion visual: el modelo puede generar detalles incoherentes o artefactos en composiciones complejas, igual que el modelo base.
- El text encoder OpenCLIP ViT-H/14 se ha entrenado predominantemente en ingles; los idiomas soportados no estan declarados, por lo que los prompts en castellano pueden degradar el resultado.
- Licencia OpenRAIL++: existen restricciones de uso basadas en el anexo A que obligan a todo distribuidor a propagar `LICENSE.md` y `NOTICE` al redistribuir.
- La modelo card no detalla el numero de parametros totales ni la VRAM operativa minima, lo que dificulta la estimacion de capacidad en despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot
- Modelo base: https://huggingface.co/sd2-community/stable-diffusion-2
- Checkpoint SD 2.0 Base ConvRot: https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot
- Checkpoint SD 2.1 Base ConvRot: https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot
- Checkpoint SD 2.1 768 ConvRot: https://huggingface.co/SUSSYEATING/SD-2.1-768-ConvRot
- Licencia del repositorio: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot/blob/main/LICENSE.md
- Avisos y atribuciones: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot/blob/main/NOTICE
- Metricas INT8: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot/blob/main/metrics/sd_v2_0_768_int8.json
- Metricas INT6: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot/blob/main/metrics/sd_v2_0_768_int6.json
- Metricas INT4: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot/blob/main/metrics/sd_v2_0_768_int4.json
