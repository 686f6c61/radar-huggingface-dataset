# zulense/z1-v2-LeanVAE

## Resumen

z1-v2-LeanVAE es un VAE de vídeo de 4 canales con 39,8 millones de parámetros, publicado por el usuario zulense en Hugging Face. Se trata de los pesos de la etapa 2 (post-entrenamiento en alta resolución) del modelo LeanVAE, adaptados a clips de vídeo de 512x512x17 sobre el dataset OpenVid-1M con un presupuesto declarado de 48 horas-GPU A100. El modelo está pensado como autoencoder latente para pipelines de difusión de vídeo (video diffusion / latent diffusion), no como un modelo generativo de texto.

Su relevancia radica en que demuestra un post-entrenamiento de alta resolución computacionalmente eficiente: mejora simultáneamente métricas de fidelidad espacial y temporal (PSNR +0,79 dB, SSIM +0,0187, LPIPS -11,6 %, flicker temporal -15,8 %) manteniendo un coste de inferencia de 48,1 ms por clip de 17 fotogramas (unos 353 fps) y 1,13 GB de VRAM pico en una A100. La arquitectura combina DWT/IDWT con un cuello de botella ISTA y una compresión espacio-temporal de 4x8x8.

La ficha se basa únicamente en la información pública disponible del repositorio; varios datos (idiomas, cuantizaciones, benchmarks comparativos) no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeanVAE de 4 canales con DWT/IDWT y cuello de botella ISTA; compresión espacio-temporal 4x8x8 |
| Parametros totales | 39,8 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de compresión latente de vídeo); entrada de 512x512x17 fotogramas |
| Tipos de cuantizacion | no disponible (los pesos se publican en bf16 según los ejemplos de la model card) |
| Idiomas soportados | no disponible (etiqueta `en` en metadatos, sin detalle de cobertura) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoint PyTorch (`.ckpt`); tamaño del repo 1,1 GB |

## Arquitectura y entrenamiento

El modelo es un VAE de vídeo con un encoder y un decoder que operan sobre una representación transformada mediante DWT (discrete wavelet transform) e IDWT (inverse DWT). El cuello de botella es un módulo ISTA (iterative shrinkage-thresholding algorithm) con `ista_iter_num=2`, `ista_layer_num=2`, `sep_num_layer=2` y `fusion_num_layer=4`, y produce un latente de 4 canales con forma (B, 5, 64, 64, 4) para clips de 17 fotogramas, lo que corresponde a una compresión espacio-temporal de 4x8x8. La configuración de inferencia documentada usa `embedding_dim=512`, `l_dim=128` y `h_dim=384`.

El entrenamiento corresponde a una etapa 2 de post-entrenamiento en alta resolución (512x512x17) sobre OpenVid-1M, con un presupuesto de 48 horas-GPU A100. La model card documenta la trayectoria de convergencia hasta la época 2 (27,3k pasos) y un informe técnico asociado titulado "Compute-Efficient High-Resolution Post-Training of a 4-Channel Video VAE: Fidelity, Temporal Trade-Offs, and Generalization Analysis" (Manish Kumar, diciembre de 2026). No se detallan en la información disponible la composición exacta del dataset, el número de tokens ni si se emplearon técnicas de RLHF/DPO (no aplicables a un VAE). Un detalle técnico relevante es que el post-entrenamiento conjunto de encoder y decoder induce un desplazamiento relativo L2 del 33,2 % en las coordenadas latentes, por lo que el checkpoint no es un reemplazo directo ("drop-in") para DiT preentrenados congelados sin recalibrar la escala.

## Capacidades

- Compresión y reconstrucción de vídeo: codifica clips de 512x512x17 a un latente de 4 canales y los reconstruye a espacio de píxeles con alineación temporal exacta mediante la ruta determinista de clip completo.
- Extracción de latentes para entrenamiento de DiT de vídeo: proporciona latentes en formato channel-first (B, 4, 5, 64, 64) con factor de escala recalibrado `1/sigma = 0,7775`.
- Compresión espacio-temporal de 4x8x8 con transformada wavelet (DWT/IDWT) y cuello de botella ISTA.
- Inferencia en bf16 con bajo consumo de VRAM (1,13 GB pico en A100) y alta velocidad (48,1 ms por clip de 17 fotogramas, ~353 fps).
- No es un modelo de lenguaje: no soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.
- No se documentan capacidades de visión general ni de audio; su ámbito es exclusivamente la codificación/decodificación de vídeo.

## Casos de uso

- Entrenamiento de modelos de difusión de vídeo latente: el VAE comprime clips de 512x512x17 a latentes de 4 canales, reduciendo el coste computacional de los DiT que operan en espacio latente. El factor de escala 0,7775 permite cachear latentes coherentes con la distribución de entrenamiento.
- Post-entrenamiento o fine-tuning de DiT con latentes frescos: al aplicar el factor de escala recalibrado, se pueden generar latentes nuevos para entrenar o adaptar modelos de difusión sin el desplazamiento de coordenadas del 33,2 % respecto a la base.
- Reconstrucción y evaluación de calidad de vídeo: el modelo sirve para medir fidelidad de reconstrucción (PSNR 26,14 dB, SSIM 0,7690, LPIPS 0,1549) en pipelines de investigación que comparan codecs latentes.
- Reducción de flicker temporal en pipelines de vídeo: la mejora del 15,8 % en tL1 (0,0186) lo hace adecuado para tareas donde la coherencia temporal entre fotogramas es crítica, como la reconstrucción de clips cortos.
- Prototipado rápido en GPU consumer o de gama media: con 1,13 GB de VRAM pico y 39,8 M de parámetros, es viable ejecutar inferencia en GPUs con poca memoria para experimentos de investigación.
- Integración en pipelines de compresión de vídeo para almacenamiento o transmisión: la compresión 4x8x8 y la velocidad de ~353 fps permiten evaluar su uso como codec latente en escenarios de procesamiento por lotes.
- Investigación sobre eficiencia computacional: el modelo y su informe técnico sirven como referencia reproducible de post-entrenamiento de alta resolución con presupuesto limitado (48 horas-GPU A100).

## Benchmarks y rendimiento

Evaluación sobre 512 clips de validación de OpenVid-1M (512x512x17, bf16, semilla determinista 1234):

| Checkpoint | PSNR (mayor mejor) | SSIM (mayor mejor) | LPIPS (menor mejor) | L1 (menor mejor) | tL1 (menor mejor) | rFVD (menor mejor) | Latencia / VRAM |
|---|---|---|---|---|---|---|---|
| Base (`dim4`) | 25,35 +/- 4,12 | 0,7503 +/- 0,1070 | 0,1753 +/- 0,0476 | 0,0392 | 0,0221 | 46,02 | 49,7 ms / 1,13 GB |
| Época 1 (13,1k) | 26,12 +/- 4,07 | 0,7678 +/- 0,1041 | 0,1559 +/- 0,0461 | 0,0358 | 0,0186 | 70,82 | 48,1 ms / 1,13 GB |
| Época 1.10 (15,0k) | 26,13 +/- 4,05 | 0,7686 +/- 0,1036 | 0,1558 +/- 0,0459 | 0,0357 | 0,0186 | 70,39 | 48,1 ms / 1,13 GB |
| Época 2 (27,3k) | 26,14 +/- 4,04 | 0,7690 +/- 0,1035 | 0,1549 +/- 0,0455 | 0,0356 | 0,0186 | 72,47 | 48,1 ms / 1,13 GB |
| Delta (Ep. 2 vs. Base) | +0,79 dB | +0,0187 | -11,6 % | -9,2 % | -15,8 % | +26,45 | ~0 ms / 0,00 GB |

Estadísticas del espacio latente y deriva respecto a la base:

| Checkpoint | Media global | Desv. típica global | Escala DiT (1/std) | CosSim (mayor mejor) | L2 rel. (menor mejor) | Dif. abs. (menor mejor) | KL sim. (menor mejor) |
|---|---|---|---|---|---|---|---|
| Base (ref) | 0,1405 | 1,3616 | 0,7344 | 1,0000 | 0,0000 | 0,0000 | 0,00000 |
| Época 1 (13,1k) | 0,0838 | 1,3080 | 0,7645 | 0,9368 | 0,3234 | 0,2241 | 0,00435 |
| Época 1.10 (15,0k) | 0,0838 | 1,3036 | 0,7671 | 0,9359 | 0,3239 | 0,2291 | 0,00491 |
| Época 2 (27,3k) | 0,0780 | 1,2862 | 0,7775 | 0,9310 | 0,3318 | 0,2482 | 0,00714 |

Medias por canal en época 2: `[0,4344, -0,0128, -0,0674, -0,0423]`. No se han publicado resultados de benchmarks comparativos frente a otros VAE de vídeo en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,13 GB pico en A100 para un clip de 512x512x17 en bf16, según la model card.
- GPU recomendadas: A100 (medición oficial). Por el tamaño del modelo (39,8 M de parámetros) y la VRAM pico, es previsible que funcione en GPUs consumer con al menos 2-4 GB de VRAM, aunque no hay mediciones publicadas en esas tarjetas.
- Cabe en GPU consumer: sí, por tamaño de parámetros y VRAM pico (no hay benchmarks oficiales en RTX 4090, RTX 3090 u otras).
- Opciones de despliegue: inferencia directa en PyTorch (`LeanVAE` con `torch.bfloat16`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un VAE de vídeo).
- Latencia y throughput: 48,1 ms por clip de 17 fotogramas (~353 fps) en A100; 49,7 ms en el checkpoint base.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros VAE de vídeo (por ejemplo, variantes de 4 canales de la familia Open-Sora, CogVideoX VAE o Wan VAE). Los únicos puntos de comparación disponibles son los checkpoints internos del propio modelo (base frente a épocas 1 y 2), recogidos en la tabla de benchmarks.

## Limitaciones y advertencias

- El post-entrenamiento induce un desplazamiento relativo L2 del 33,2 % en las coordenadas latentes (coseno de similitud 0,9310), por lo que el checkpoint no es un reemplazo directo para DiT preentrenados congelados; es necesario aplicar el factor de escala 0,7775 o reentrenar el DiT con latentes frescos.
- La ruta de inferencia por streaming/chunks (`encode()`/`decode()`) sin gestión explícita del estado del primer chunk pierde un paso latente temporal (4 fotogramas), devolviendo 13 fotogramas en lugar de 17; debe usarse la ruta determinista de clip completo para alineación exacta.
- El rFVD empeora respecto a la base (46,02 -> 72,47), lo que indica una posible pérdida de realismo perceptual a nivel de distribución pese a la mejora en PSNR, SSIM, LPIPS y tL1.
- La entrada debe normalizarse a [-0,5, 0,5] y cumplir T % 4 == 1 (17 fotogramas en la configuración documentada).
- No hay información sobre sesgos, cobertura lingüística ni comportamiento fuera de la resolución y longitud de clip de entrenamiento (512x512x17).
- Licencia Apache-2.0: permite uso comercial con atribución, pero conviene revisar las condiciones del dataset OpenVid-1M para usos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card incluye una referencia a un repositorio distinto (`zulense/Compute-Efficient_High-Resolution_Post-Training_of_a_4-Channel_Video_VAE`) para la descarga de pesos; conviene verificar la ruta exacta del checkpoint.
- No se han publicado datos de cuantización ni de despliegue en hardware distinto de A100.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zulense/z1-v2-LeanVAE
- Repositorio citado en la model card para los pesos: https://huggingface.co/zulense/Compute-Efficient_High-Resolution_Post-Training_of_a_4-Channel_Video_VAE
- Dataset OpenVid-1M: https://huggingface.co/datasets/nkp37/OpenVid-1M
- Informe técnico asociado: "Compute-Efficient High-Resolution Post-Training of a 4-Channel Video VAE: Fidelity, Temporal Trade-Offs, and Generalization Analysis" (Manish Kumar, diciembre de 2026); no se proporciona URL en la información disponible.
