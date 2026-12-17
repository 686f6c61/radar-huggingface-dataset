# SUSSYEATING/Cosmos3-Edge-ConvRot

## Resumen

Cosmos3-Edge-ConvRot es un conjunto de checkpoints cuantizados del modelo NVIDIA Cosmos3-Edge, publicado por el usuario SUSSYEATING. Se trata de una cuantización post-entrenamiento mediante la técnica ConvRot, que aplica rotaciones de canales para reducir el error de cuantización en pesos y activaciones. El repositorio ofrece tres niveles de precisión: INT8, INT6 e INT4, todos con el mismo ancho de bit en las 336 capas lineales MoT del modelo (168 de comprensión y 168 de generación), sin capas de respaldo en precisión mixta.

El modelo base es omnimodal: cubre generación de imagen a vídeo, texto a imagen, dinámica de acciones (forward e inverse dynamics) y razonamiento multimodal con etiquetas think. Esta versión cuantizada permite ejecutar todas esas modalidades en GPUs de consumo con menos VRAM que el checkpoint BF16 original (6,74 GB de transformer), manteniendo una fidelidad alta según las métricas publicadas por el autor.

El interés actual reside en que reduce el peso del transformer de 6,74 GB a entre 3,92 GB (INT8) y 2,69 GB (INT4), lo que facilita el despliegue en tarjetas de 24 GB o menos sin renunciar a las capacidades de generación y comprensión del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoT (Mixture of Transformers), con 336 capas lineales (168 de comprensión y 168 de generación) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | no disponible |
| Licencia | openmdw1.1-license (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base, nvidia/Cosmos3-Edge, emplea una arquitectura MoT (Mixture of Transformers) con dos ramas diferenciadas: una de comprensión multimodal (VLM) y otra de generación (difusión para imagen y vídeo). El checkpoint cuantizado conserva las 336 capas lineales del transformer original, con cuantización uniforme por nivel (336/336 capas en cada tier) y sin capas en precisión mixta.

La cuantización se realiza mediante ConvRot, una técnica de rotación de canales aplicada antes de la cuantización que reduce la magnitud de los valores atípicos y, por tanto, el error introducido al pasar a enteros de 8, 6 o 4 bits. Los kernels de ejecución son los de `comfy-kitchen` sobre CUDA, y el cargador incluido (`cosmos3_convrot.py`) permite usar el mismo checkpoint tanto con la pipeline de Diffusers (`Cosmos3OmniPipeline`) como con el modelo de razonamiento multimodal de Transformers (`Cosmos3EdgeForConditionalGeneration`). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto a imagen (Text-to-Image) con resoluciones como 640×640 y 832×480.
- Generación de imagen a vídeo (Image-to-Video) con secuencias de 121 y 49 fotogramas.
- Razonamiento multimodal (VLM Understanding), con y sin etiquetas think.
- Forward dynamics de acciones (Action Forward Dynamics), orientado a robótica (por ejemplo, UMI con 32 fotogramas).
- Inverse dynamics de acciones (Action Inverse Dynamics), orientado a conducción autónoma con trayectorias de 9 dimensiones.
- Pipeline any-to-any: el mismo checkpoint sirve para generación y comprensión.
- Soporte de cuantización INT8, INT6 e INT4 con kernels CUDA nativos.
- No se dispone de información sobre tool calling, function calling, agentes o capacidades multilingües.

## Casos de uso

- Generación de vídeo a partir de una imagen en GPUs de consumo: con INT8 el pico de VRAM en I2V a 832×480 y 121 fotogramas es de 10,47 GB, frente a 13,28 GB del BF16, lo que permite ejecutarlo en tarjetas de 12-16 GB.
- Prototipado de texto a imagen en local: el tier INT4 ocupa 2,69 GB de pesos y un pico de 5,70 GB en T2I, adecuado para equipos con GPUs de gama media.
- Robótica y planificación de acciones: el modo Action Forward Dynamics mantiene una similitud coseno de 0,99994 en INT8 y 0,99643 en INT4 respecto al BF16, útil para simular trayectorias de manipuladores UMI.
- Conducción autónoma y predicción de trayectorias: el modo Action Inverse Dynamics alcanza un error absoluto medio de 0,00140 en INT8 y 0,00287 en INT4, suficiente para evaluación offline de políticas.
- Razonamiento multimodal con etiquetas think: el tier INT6 mantiene un 98,1 % de acuerdo top-1 con el BF16, adecuado para tareas de comprensión visual en entornos con VRAM limitada.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas por modalidad que permiten elegir el tier según el compromiso entre calidad y VRAM (INT8 para máxima fidelidad, INT4 para máximo ahorro).
- Despliegue en pipelines de Diffusers y Transformers: el cargador `cosmos3_convrot.py` permite integrar el checkpoint en flujos existentes sin reentrenar.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan cada tier con el baseline BF16 en NVIDIA L4 de 24 GB.

Razonamiento multimodal (6 sondas, con y sin etiquetas think):

| Tier | KL medio | Acuerdo top-1 | VRAM pico |
|---|---|---|---|
| BF16 | referencia | referencia | 5,46 GB |
| INT8 | 0,00308 | 97,8 % | 4,13 GB |
| INT6 | 0,00560 | 98,1 % | 3,89 GB |
| INT4 | 0,04436 | 92,6 % | 3,53 GB |

Image-to-Video (832×480, 121f oficial y 49f no visto):

| Tier | Cos oficial | SSIM oficial | PSNR oficial | LPIPS oficial | Tiempo 121f/49f | VRAM pico |
|---|---|---|---|---|---|---|
| BF16 | referencia | referencia | referencia | referencia | 119,8 s / 44,3 s | 13,28 GB |
| INT8 | 0,99360 | 0,7819 | 24,92 dB | 0,0775 | 111,0 s / 41,2 s | 10,47 GB |
| INT6 | 0,99431 | 0,8143 | 25,43 dB | 0,0731 | 111,8 s / 41,7 s | 10,02 GB |
| INT4 | 0,98535 | 0,6700 | 21,29 dB | 0,1464 | 111,7 s / 41,7 s | 9,29 GB |

Text-to-Image (3 escenas, 640×640 y 832×480):

| Tier | Cos medio | SSIM medio | PSNR medio | LPIPS medio | Tiempo | VRAM pico |
|---|---|---|---|---|---|---|
| BF16 | referencia | referencia | referencia | referencia | 7,6 s | 9,70 GB |
| INT8 | 0,98388 | 0,90768 | 23,06 dB | 0,0599 | 9,7 s | 6,89 GB |
| INT6 | 0,97052 | 0,84342 | 20,04 dB | 0,1191 | 10,7 s | 6,43 GB |
| INT4 | 0,94692 | 0,70972 | 16,58 dB | 0,2294 | 10,7 s | 5,70 GB |

Action Forward Dynamics (UMI, 32f) y Action Inverse Dynamics (AV, 9-dim × 2 clips):

| Tier | AFD Cos / SSIM / PSNR / LPIPS | AID Cos / MAE / RMSE | Tiempo AID |
|---|---|---|---|
| BF16 | referencia | referencia | 42,6 s |
| INT8 | 0,99994 / 0,9968 / 46,46 dB / 0,0012 | 0,999993 / 0,00140 / 0,00193 | 39,1 s |
| INT6 | 0,99978 / 0,9904 / 41,74 dB / 0,0032 | 0,999992 / 0,00154 / 0,00211 | 39,3 s |
| INT4 | 0,99643 / 0,9215 / 30,37 dB / 0,0312 | 0,999976 / 0,00287 / 0,00396 | 39,3 s |

## Requisitos de hardware

- VRAM pico medida en NVIDIA L4 de 24 GB: 13,28 GB (BF16 I2V), 10,47 GB (INT8 I2V), 9,29 GB (INT4 I2V); en T2I el pico va de 9,70 GB (BF16) a 5,70 GB (INT4); en comprensión multimodal de 5,46 GB a 3,53 GB.
- GPU recomendadas: NVIDIA L4 (referencia de las métricas), A100, H100 y GPUs de consumo con 12-16 GB para los tiers INT8 e INT4 en I2V; para T2I y comprensión, GPUs de 8 GB pueden ser suficientes en INT4.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más para I2V con INT8/INT4; en 8 GB para T2I y razonamiento multimodal con INT4.
- Opciones de despliegue: Diffusers con `Cosmos3OmniPipeline`, Transformers con `Cosmos3EdgeForConditionalGeneration`, y kernels CUDA de `comfy-kitchen`; el cargador `cosmos3_convrot.py` gestiona la carga de los checkpoints cuantizados.
- Latencia y throughput: en L4, I2V 121f tarda 111,0 s (INT8) frente a 119,8 s (BF16); I2V 49f tarda 41,2 s (INT8) frente a 44,3 s (BF16); T2I tarda 9,7 s (INT8) frente a 7,6 s (BF16); AFD/AID tarda 39,1 s (INT8) frente a 42,6 s (BF16).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cosmos3-Edge-ConvRot (este) | no disponible | no disponible | openmdw1.1-license | Hugging Face, 10,0 GB de repo |
| nvidia/Cosmos3-Edge (BF16) | no disponible | no disponible | openmdw1.1-license | Hugging Face |
| Otras cuantizaciones de Cosmos3-Edge | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- El tier INT4 muestra una degradación notable en T2I (SSIM 0,70972 frente a 0,90768 en INT8) y en I2V (PSNR 21,29 dB frente a 24,92 dB en INT8); para producción se recomienda INT8 o INT6.
- El acuerdo top-1 en razonamiento multimodal baja al 92,6 % en INT4, frente al 97,8 % en INT8.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma.
- La licencia openmdw1.1-license debe revisarse antes de uso comercial; el campo `license` figura como `other`.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- Requiere GPU CUDA y los kernels `comfy-kitchen`; no se indica soporte para CPU ni para otras aceleradoras.
- El autor del checkpoint cuantizado (SUSSYEATING) no es NVIDIA; conviene verificar la reproducibilidad de las métricas publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/Cosmos3-Edge-ConvRot
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Licencia: https://openmdw.ai/license/1-1/
- Diffusers (rama principal): https://github.com/huggingface/diffusers
- Cargador incluido: `cosmos3_convrot.py` en el repositorio
- Métricas completas: `metrics/cosmos3_edge_eval_summary.json` en el repositorio
