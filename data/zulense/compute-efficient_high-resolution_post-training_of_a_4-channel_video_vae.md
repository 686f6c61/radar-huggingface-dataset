# zulense/Compute-Efficient_High-Resolution_Post-Training_of_a_4-Channel_Video_VAE

## Resumen

El repositorio `zulense/Compute-Efficient_High-Resolution_Post-Training_of_a_4-Channel_Video_VAE` publica los pesos de la etapa 2 (post-entrenamiento en alta resolucion) de un VAE de video de 4 canales denominado LeanVAE, con 39,8 millones de parametros. El modelo comprime clips de video de 512x512x17 con un factor espacio-temporal de 4x8x8 y esta adaptado al conjunto de datos OpenVid-1M. El autor del repositorio es zulense y el informe tecnico asociado esta firmado por Manish Kumar (diciembre de 2026).

El problema que resuelve es el post-entrenamiento de un VAE de video en alta resolucion con un presupuesto de computo muy reducido: 48 horas-GPU A100. Frente al checkpoint base (`dim4`), el modelo mejora de forma simultanea la fidelidad de reconstruccion (PSNR +0,79 dB, SSIM +0,0187, LPIPS -11,6 %) y la coherencia temporal (parpadeo temporal tL1 -15,8 %), manteniendo una latencia de 48,1 ms por clip de 17 fotogramas y un pico de VRAM de 1,13 GB en una A100.

Es relevante porque los VAE de video son la pieza que define el espacio latente sobre el que se entrenan los modelos de difusion de video (DiT); un VAE mas fiel y temporalmente estable a bajo coste de entrenamiento reduce directamente el coste y mejora la calidad de los modelos generativos posteriores. El repositorio incluye ademas el factor de reescalado del latente para entrenar DiT aguas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeanVAE de 4 canales (VAE espacio-temporal con DWT/IDWT y cuello de botella ISTA) |
| Parametros totales | 39,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de compresion de video) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, inferencia en `bf16`) |
| Idiomas soportados | no disponible (modelo de vision; la model card declara `en` en metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint `.ckpt` de PyTorch (`stage2_epoch2_27300.ckpt`) |

## Arquitectura y entrenamiento

LeanVAE es un autoencoder variacional de video con compresion espacio-temporal de 4x8x8: un clip de 3 canales y 17 fotogramas a 512x512 se proyecta a un latente de 4 canales de forma (B, 5, 64, 64, 4). La arquitectura combina una transformada wavelet discreta (DWT) en la entrada y su inversa (IDWT) en la salida con un cuello de botella basado en ISTA (iterative shrinkage-thresholding algorithm), configurado con `ista_iter_num=2`, `ista_layer_num=2`, `sep_num_layer=2` y `fusion_num_layer=4`. La dimension de embedding es 512, con `l_dim=128` y `h_dim=384`.

El post-entrenamiento de etapa 2 se realizo sobre OpenVid-1M a resolucion 512x512x17 con un presupuesto de 48 horas-GPU A100. La model card reporta la trayectoria de convergencia en tres checkpoints (epoca 1 en 13,1k pasos, epoca 1.10 en 15,0k pasos y epoca 2 en 27,3k pasos) evaluados sobre 512 clips de validacion con semilla determinista 1234 en `bf16`. No se detallan en la informacion disponible el numero total de tokens de video procesados, la composicion exacta del dataset ni el uso de tecnicas de alineacion como RLHF o DPO (no aplicables a un VAE). Como innovacion destacable, el repositorio documenta el desplazamiento del espacio latente inducido por el post-entrenamiento conjunto (desplazamiento relativo L2 del 33,2 % y similitud coseno de tokens de 0,9310) y proporciona un factor de reescalado recalibrado de 0,7775 (1/sigma) para entrenar DiT aguas abajo.

## Capacidades

- Compresion y reconstruccion de video: codifica clips de 17 fotogramas a 512x512 en latentes de 4 canales con forma (B, 5, 64, 64, 4) y los decodifica de vuelta a pixel.
- Inferencia determinista de clip completo: la model card advierte que la ruta `encode()`/`decode()` en streaming o por chunks pierde un paso latente temporal (4 fotogramas, salida de 13 en lugar de 17) si no se gestiona explicitamente el estado del primer chunk; se recomienda la ruta forward determinista de clip completo.
- Extraccion de latentes para entrenamiento de DiT: proporciona el factor de escala unit-variance (`DIT_SCALING_FACTOR = 0.7775`) y el reordenado a formato channel-first (B, 4, 5, 64, 64).
- Eficiencia: 48,1 ms por clip de 17 fotogramas (aproximadamente 353 fps) con 1,13 GB de VRAM pico en A100.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues: es un componente de vision, no un modelo de lenguaje.

## Casos de uso

- Entrenamiento de modelos de difusion de video (DiT): el VAE se usa como codificador congelado para cachear latentes de OpenVid-1M u otros datasets y entrenar un DiT sobre ellos; el factor de escala 0,7775 y las estadisticas por canal permiten normalizar correctamente los latentes.
- Pipelines de generacion de video texto-a-video: el decodificador reconstruye latentes generados por un DiT a video 512x512x17 en 48,1 ms por clip, lo que permite servir generaciones de forma interactiva con poca VRAM.
- Compresion de video para almacenamiento o transmision: la compresion 4x8x8 reduce el volumen de datos en un factor de 256 en espacio y tiempo, util para prototipos de codecs neuronales con reconstruccion de alta fidelidad (PSNR 26,14 dB).
- Investigacion en post-entrenamiento eficiente: el repositorio documenta la trayectoria completa de convergencia y el presupuesto de 48 horas-GPU A100, por lo que sirve como referencia reproducible para experimentos de ajuste fino de VAE de video con recursos limitados.
- Analisis del compromiso fidelidad-coherencia temporal: los datos de rFVD (46,02 en base frente a 72,47 en epoca 2) y tL1 permiten estudiar como el post-entrenamiento mejora la reconstruccion por fotograma a costa de la distribucion temporal, util en estudios de evaluacion de VAE.
- Generacion de latentes para modelos de video condicionados: la extraccion de latentes channel-first (B, 4, 5, 64, 64) se integra en pipelines de difusion latente que requieran un espacio latente de 4 canales de bajo coste computacional.
- Prototipado en GPU de consumo: con 1,13 GB de VRAM pico en A100 y 39,8 M de parametros, el modelo puede ejecutarse en tarjetas consumer para pruebas de reconstruccion y depuracion de pipelines antes de escalar.

## Benchmarks y rendimiento

Evaluacion sobre 512 clips de validacion de OpenVid-1M (512x512x17, `bf16`, semilla determinista 1234):

| Checkpoint | PSNR (mayor mejor) | SSIM (mayor mejor) | LPIPS (menor mejor) | L1 (menor mejor) | tL1 (menor mejor) | rFVD (menor mejor) | Latencia / VRAM |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Base (`dim4`) | 25,35 +/- 4,12 | 0,7503 +/- 0,1070 | 0,1753 +/- 0,0476 | 0,0392 | 0,0221 | 46,02 | 49,7 ms / 1,13 GB |
| Epoca 1 (13,1k) | 26,12 +/- 4,07 | 0,7678 +/- 0,1041 | 0,1559 +/- 0,0461 | 0,0358 | 0,0186 | 70,82 | 48,1 ms / 1,13 GB |
| Epoca 1.10 (15,0k) | 26,13 +/- 4,05 | 0,7686 +/- 0,1036 | 0,1558 +/- 0,0459 | 0,0357 | 0,0186 | 70,39 | 48,1 ms / 1,13 GB |
| Epoca 2 (27,3k) | 26,14 +/- 4,04 | 0,7690 +/- 0,1035 | 0,1549 +/- 0,0455 | 0,0356 | 0,0186 | 72,47 | 48,1 ms / 1,13 GB |
| Delta (Ep. 2 vs. Base) | +0,79 dB | +0,0187 | -11,6 % | -9,2 % | -15,8 % | +26,45 | ~0 ms / 0,00 GB |

Estadisticas del espacio latente y deriva frente al base:

| Checkpoint | Media global | Desv. global | Escala DiT (1/std) | CosSim (mayor mejor) | L2 rel. (menor mejor) | Dif. abs. (menor mejor) | KL sim. (menor mejor) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Base (ref.) | 0,1405 | 1,3616 | 0,7344 | 1,0000 | 0,0000 | 0,0000 | 0,00000 |
| Epoca 1 (13,1k) | 0,0838 | 1,3080 | 0,7645 | 0,9368 | 0,3234 | 0,2241 | 0,00435 |
| Epoca 1.10 (15,0k) | 0,0838 | 1,3036 | 0,7671 | 0,9359 | 0,3239 | 0,2291 | 0,00491 |
| Epoca 2 (27,3k) | 0,0780 | 1,2862 | 0,7775 | 0,9310 | 0,3318 | 0,2482 | 0,00714 |

Medias por canal en epoca 2: [0,4344, -0,0128, -0,0674, -0,0423]. Las desviaciones por canal aparecen truncadas en la model card (no disponibles). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,13 GB pico en A100 con `bf16` (dato reportado por el autor para clips 512x512x17).
- GPU recomendadas: A100 (entorno de evaluacion del autor); por el bajo consumo de VRAM, tambien es viable en GPU consumer de gama media-alta con soporte de `bf16`.
- Cabe en GPU consumer: si, con 1,13 GB de pico el modelo cabe en practicamente cualquier GPU consumer moderna con al menos 2-4 GB de VRAM libre, siempre que soporte `bf16` (o se ajuste a `fp16`/`fp32`).
- Opciones de despliegue: inferencia directa con PyTorch (`torch.load` + `LeanVAE` del modulo `autoencoder`); no hay soporte documentado en la informacion disponible para vLLM, llama.cpp, Ollama ni TGI, dado que es un VAE de vision y no un LLM.
- Latencia y throughput estimados: 48,1 ms por clip de 17 fotogramas (aproximadamente 353 fps) en A100; el checkpoint base tarda 49,7 ms por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Compresion | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeanVAE 4-ch (este repo) | 39,8 M | 4x8x8 espacio-temporal | 512x512x17 | Apache 2.0 | Hugging Face |
| LeanVAE 4-ch base (`dim4`) | 39,8 M | 4x8x8 espacio-temporal | 512x512x17 | Apache 2.0 (mismo linaje) | Referencia en el informe del autor |
| Otros VAE de video (p. ej. los usados en pipelines de difusion de video) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de otros VAE de video comparables (parametros, contexto, rFVD, licencia), por lo que la comparativa con alternativas externas queda como no disponible. La unica comparacion cuantitativa documentada es la del checkpoint de epoca 2 frente al base `dim4` del mismo modelo, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- No es un reemplazo directo (zero-shot) para DiT preentrenados congelados: el post-entrenamiento conjunto induce un desplazamiento relativo L2 del 33,2 % en las coordenadas latentes (similitud coseno de tokens 0,9310); es necesario reescalar con el factor 0,7775 y, en su caso, reentrenar o recalibrar el DiT.
- Compromiso fidelidad-coherencia temporal: el rFVD empeora de 46,02 (base) a 72,47 (epoca 2), un incremento de 26,45 puntos, aunque las metricas por fotograma (PSNR, SSIM, LPIPS, L1) y el parpadeo temporal (tL1) mejoran.
- Riesgo de desalineacion temporal en inferencia: usar la ruta `encode()`/`decode()` en streaming o por chunks sin gestionar el estado del primer chunk pierde un paso latente temporal (4 fotogramas, salida de 13 en lugar de 17). La model card exige la ruta forward determinista de clip completo para alinear con el entrenamiento.
- Restriccion de forma de entrada: los clips deben tener T % 4 == 1 (17 fotogramas en el caso documentado) y normalizarse al rango [-0,5, 0,5]; no se documenta soporte para otras resoluciones o duraciones.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo se entrena sobre OpenVid-1M y hereda la distribucion de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo equivalente es la perdida de detalle o artefactos de reconstruccion en escenas complejas, no cuantificado mas alla de las metricas agregadas.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales documentadas en la informacion disponible.
- Caveat para produccion: la model card indica que el nombre del checkpoint (`stage2_epoch2_27300.ckpt`) debe verificarse contra el archivo real del repositorio; no se documentan versiones cuantizadas ni formatos alternativos de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zulense/Compute-Efficient_High-Resolution_Post-Training_of_a_4-Channel_Video_VAE
- Dataset OpenVid-1M: https://huggingface.co/datasets/nkp37/OpenVid-1M
- Informe tecnico asociado: "Compute-Efficient High-Resolution Post-Training of a 4-Channel Video VAE: Fidelity, Temporal Trade-Offs, and Generalization Analysis" (Manish Kumar, diciembre de 2026); no se proporciona URL en la informacion disponible.
- Repositorio de codigo de LeanVAE (modulo `autoencoder`): no disponible en la informacion proporcionada.
- Resultados de busqueda web: los enlaces devueltos (moonpay.com, theblockverse.co, betanet.net) tratan sobre herramientas NFT y no guardan relacion con este modelo; se descartan.
