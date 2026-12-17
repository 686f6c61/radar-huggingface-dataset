# SUSSYEATING/Pony-Diffusion-V2-ConvRot

## Resumen

Pony Diffusion V2 ConvRot es un conjunto de checkpoints cuantizados en un único archivo de tipo `safetensors` para ComfyUI, derivados del modelo de difusión texto-a-imagen AstraliteHeart/pony-diffusion-v2. Lo publica el usuario SUSSYEATING y aplica cuantización ConvRot en tres niveles (INT8, INT6 y INT4) sobre los pesos FP32 originales, manteniendo las capas Conv2d, el codificador de texto CLIP ViT-L/14 y el VAE en FP16.

El objetivo es reducir el espacio en disco y el uso de VRAM de un checkpoint SD 1.4 afinado (Pony Diffusion V2) sin perder calidad perceptible en los niveles INT8 e INT6, de modo que pueda ejecutarse en GPUs de consumo. Los archivos pesan entre 1,75 GB (INT4) y 1,87 GB (INT8), frente a los 2,13 GB del FP16 y los 4,27 GB del FP32 del modelo base.

Es relevante porque permite cargar el checkpoint directamente con el nodo `Load Checkpoint` estándar de ComfyUI (versión 0.45.0 o superior) usando los kernels nativos de `comfy-kitchen`, sin nodos adicionales y sin capas de respaldo mezcladas de distinto ancho de bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + VAE + codificador de texto CLIP ViT-L/14), derivada de Stable Diffusion v1.4 / Waifu-Diffusion |
| Parametros totales | No disponible (checkpoint cuantizado; el modelo base no declara cifra en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; ventana de tokens del codificador CLIP ViT-L/14, no declarada) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | No disponible (el prompt se procesa con CLIP ViT-L/14, predominantemente entrenado en ingles) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | `safetensors` de archivo unico para ComfyUI (`diffusion-single-file`) |

## Arquitectura y entrenamiento

El modelo base es Pony Diffusion V2, un afinado de Waifu-Diffusion sobre Stable Diffusion v1.4 con un UNet de difusion latente, un VAE y un codificador de texto CLIP ViT-L/14. Esta publicacion no reentrena el modelo: toma los pesos FP32 de AstraliteHeart/pony-diffusion-v2 y los cuantiza mediante ConvRot en tres variantes de ancho de bits fijo (INT8 tensorwise, INT6 con activaciones INT8 y INT4 asimetrico con activaciones INT8).

Cada tier es estrictamente de un solo ancho de bits, sin capas de respaldo INT8 mezcladas, y las capas Conv2d, el codificador CLIP y el VAE se mantienen en FP16. Los checkpoints se empaquetan como archivos unicos cargables con el nodo `Load Checkpoint` de ComfyUI >= v0.45.0, que invoca los kernels nativos de `comfy-kitchen` en GPU CUDA. No se documenta en la informacion disponible el dataset de entrenamiento del modelo base, el numero de tokens de imagen-texto ni si hubo etapas de ajuste por preferencias.

## Capacidades

- Generacion de imagenes texto-a-imagen (pipeline `text-to-image`) con resoluciones cuadradas y no cuadradas (se muestran ejemplos 768x512 y 512x768 en las comparativas).
- Soporte de imagen-a-imagen en los casos de evaluacion (2 casos real-render I2I de los 10 medidos).
- Estilo y contenido propios de Pony Diffusion V2 (personajes antropomorficos, ponis, fantasia, escenas ilustradas).
- Ejecucion nativa en ComfyUI mediante el nodo `Load Checkpoint` estandar, sin nodos personalizados.
- Tres perfiles de calidad/espacio seleccionables (INT8, INT6, INT4) segun presupuesto de VRAM.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video: es un modelo de difusion de imagen.

## Casos de uso

- Generacion de ilustraciones en estaciones de trabajo con GPU de consumo: el tier INT8 (1,87 GB) o INT6 (1,82 GB) cabe en GPUs de 8-12 GB y permite iterar prompts a 30 pasos con tiempos del orden de 1,7-2,9 s por imagen en una RTX 5070 de 12 GB.
- Flujos de trabajo en ComfyUI para artistas y creadores de contenido: al cargarse con el nodo `Load Checkpoint` estandar, se integra en grafos existentes sin instalar extensiones.
- Prototipado rapido de pipelines texto-a-imagen en entornos con VRAM limitada: el tier INT4 (1,75 GB) reduce el espacio en disco un 59 % respecto al FP32 y sirve para pruebas de concepto donde prima el ahorro de memoria sobre la fidelidad.
- Generacion de variaciones imagen-a-imagen: los casos I2I de la evaluacion muestran que el modelo conserva la estructura de la imagen de entrada con perdida controlada en INT8/INT6.
- Despliegue en servidores de inferencia con multiples instancias por GPU: al ocupar menos de 2 GB por checkpoint, es posible cargar varias copias o alternar estilos en una misma GPU.
- Evaluacion comparativa de metodos de cuantizacion: los informes JSON incluidos (`metrics/pony_v2_int8.json`, `int6`, `int4`) permiten reproducir la comparativa frente a FP16 y BF16 con SSIM, PSNR, LPIPS y similitud coseno.

## Benchmarks y rendimiento

Evaluacion publicada por el autor en una RTX 5070 de 12 GB sobre 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I real-render), comparada con el FP16 sin cuantizar de AstraliteHeart/pony-diffusion-v2:

| Tier | Coseno medio / minimo | SSIM medio / minimo | PSNR medio / minimo | LPIPS medio | Tiempo en caliente |
|---|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 1,68 s |
| BF16 (referencia) | 0,99286 / 0,96912 | 0,94715 / 0,84941 | 32,74 / 22,18 dB | 0,0337 | 1,67 s |
| INT8 ConvRot | 0,99518 / 0,97946 | 0,95963 / 0,89223 | 33,35 / 23,65 dB | 0,0220 | 1,74 s |
| INT6 ConvRot | 0,99237 / 0,96768 | 0,94811 / 0,81810 | 31,21 / 22,24 dB | 0,0299 | 2,88 s |
| INT4 ConvRot | 0,96413 / 0,89283 | 0,82825 / 0,66731 | 23,69 / 18,45 dB | 0,1219 | 2,76 s |

Lectura de los datos: INT8 iguala o supera ligeramente al BF16 de referencia en todas las metricas; INT6 se mantiene muy cerca del BF16 con un coste de tiempo mayor (2,88 s frente a 1,67 s); INT4 degrada de forma apreciable (LPIPS 0,1219 frente a 0,0337 del BF16, SSIM minimo 0,66731). No se publican resultados de benchmarks estandar de generacion (FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa entre 1,75 GB y 1,87 GB en disco; el consumo real incluye el VAE, el codificador CLIP y los buffers de activacion de difusion, por lo que se recomienda al menos 8 GB de VRAM para resoluciones de 512-768 px.
- GPU recomendadas: el autor mide en una RTX 5070 de 12 GB; cualquier GPU NVIDIA con CUDA y soporte de `comfy-kitchen` es valida (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas NVIDIA con 8 GB o mas; no hay soporte documentado para CPU ni para GPUs sin CUDA.
- Opciones de despliegue: ComfyUI >= v0.45.0 con el nodo `Load Checkpoint` y kernels nativos `comfy-kitchen`. No se documentan formatos GGUF, llama.cpp, vLLM ni TGI para este checkpoint.
- Latencia y throughput estimados: 1,74 s por imagen en INT8, 2,88 s en INT6 y 2,76 s en INT4 (tiempo en caliente, 30 pasos, sampler `euler`/`normal`, RTX 5070 12 GB).

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Licencia | Notas |
|---|---|---|---|---|
| Pony Diffusion V2 ConvRot INT8 (este) | 1,87 GB | `safetensors` cuantizado INT8 | CreativeML Open RAIL-M | Carga directa en ComfyUI >= 0.45.0; coseno 0,99518 frente a FP16 |
| Pony Diffusion V2 ConvRot INT6 (este) | 1,82 GB | `safetensors` cuantizado INT6 | CreativeML Open RAIL-M | Coseno 0,99237; tiempo 2,88 s |
| Pony Diffusion V2 ConvRot INT4 (este) | 1,75 GB | `safetensors` cuantizado INT4 | CreativeML Open RAIL-M | Coseno 0,96413; perdida perceptible |
| AstraliteHeart/pony-diffusion-v2 (FP16) | 2,13 GB | `safetensors` FP16 | CreativeML Open RAIL-M | Referencia sin cuantizar; 1,68 s por imagen |
| AstraliteHeart/pony-diffusion-v2 (FP32) | 4,27 GB | `safetensors` FP32 | CreativeML Open RAIL-M | Base de la cuantizacion |

No se dispone en la informacion proporcionada de comparativas frente a otros modelos de difusion de la misma categoria (por ejemplo, otros afinados de SD 1.4 o SDXL), por lo que la comparativa se limita a las variantes del propio modelo base.

## Limitaciones y advertencias

- El tier INT4 muestra una degradacion notable de calidad (SSIM minimo 0,66731, LPIPS 0,1219); no es recomendable para produccion con requisitos de fidelidad.
- Los tiempos de INT6 (2,88 s) y INT4 (2,76 s) son superiores a los de INT8 (1,74 s) en la evaluacion del autor, por lo que el ahorro de memoria no siempre se traduce en menor latencia.
- Requiere ComfyUI >= v0.45.0 y una GPU CUDA con `comfy-kitchen`; no hay soporte documentado para CPU, ROCm ni otros backends.
- El modelo hereda los sesgos y limitaciones de Pony Diffusion V2 y de su base Stable Diffusion v1.4 / Waifu-Diffusion; la informacion disponible no detalla sesgos concretos.
- El prompt se procesa con CLIP ViT-L/14, entrenado principalmente en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion visual y artefactos en prompts poco representados en el dataset del modelo base; no se cuantifica en la model card.
- La licencia CreativeML Open RAIL-M incluye restricciones de uso por proposito (Attachment A); cualquier redistribucion debe acompanar `LICENSE.md` y `NOTICE`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay validacion independiente de las metricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V2-ConvRot
- Modelo base: https://huggingface.co/AstraliteHeart/pony-diffusion-v2
- Licencia (en el repositorio): ./LICENSE.md
- Atribuciones (en el repositorio): ./NOTICE
- Informes de metricas: ./metrics/pony_v2_int8.json, ./metrics/pony_v2_int6.json, ./metrics/pony_v2_int4.json
- Comparativas visuales: ./comparisons/pony_v2_p0_pony_garden_4way.png, ./comparisons/pony_v2_p1_anthro_fox_4way.png, ./comparisons/pony_v2_p2_pegasus_storm_4way.png, ./comparisons/pony_v2_p6_wide_valley_4way.png, ./comparisons/pony_v2_p7_tall_alicorn_4way.png
