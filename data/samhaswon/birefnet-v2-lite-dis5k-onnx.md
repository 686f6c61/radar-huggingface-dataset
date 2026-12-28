# samhaswon/BiRefNet-V2-Lite-DIS5K-ONNX

## Resumen

BiRefNet-V2 Lite DIS5K ONNX es una exportación cuantizada del modelo de segmentación dicotómica de imágenes BiRefNet-V2 Lite, desarrollado originalmente por ZhengPeng7 y publicado en formato ONNX para su despliegue con TensorRT por el usuario samhaswon. El modelo genera una máscara de primer plano (foreground) a partir de una imagen RGB, empleando un codificador DINOv3 ViT-S+ y un diseño de atención y decodificador compacto. Su propósito es la segmentación de alta precisión de objetos sobre fondos complejos, tarea conocida como segmentación dicotómica de imágenes (DIS).

La relevancia de esta ficha radica en que ofrece dos variantes optimizadas para inferencia: una en FP16 compacta (73,5 MB) y otra en INT8 (59,4 MB) con cuantización SmoothQuant sobre las proyecciones de entrada del MLP del codificador. El modelo acepta una entrada fija de una imagen RGB normalizada con ImageNet en formato NCHW a 1024 × 1024 y devuelve logits a los que debe aplicarse una sigmoide para obtener probabilidades de primer plano. Está pensado para entornos de producción con GPU NVIDIA donde la latencia y el consumo de memoria son críticos.

El repositorio ocupa 0,1 GB y se distribuye bajo una licencia compuesta DINOv3 y MIT, lo que condiciona su uso comercial según los términos de ambas licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de segmentación con codificador DINOv3 ViT-S+ y decodificador BiRefNet-V2 compacto |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 1024 × 1024) |
| Tipos de cuantizacion | FP16 compacta (73,5 MB) e INT8 con SmoothQuant α = 0,5 (59,4 MB) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | dinov3-and-mit (licencia compuesta: DINOv3 + MIT de BiRefNet-V2) |
| Formato de pesos | ONNX (ejecutable con TensorRT 10.16.1.11 y CUDA 12) |

## Arquitectura y entrenamiento

El modelo es un segmentador de imágenes basado en un backbone ViT-S+ de DINOv3 como codificador, combinado con el decodificador y el mecanismo de atención de BiRefNet-V2 en su variante Lite. La exportación a ONNX utiliza una ruta compacta de atención y decodificador que reduce la latencia frente a la versión upstream en FP16. La entrada es un lote de tamaño uno, imagen RGB normalizada con estadísticas de ImageNet, en disposición NCHW y resolución fija de 1024 × 1024; la salida son logits que deben pasar por una sigmoide para interpretarse como probabilidades de primer plano.

La variante INT8 cuantiza pesos y activaciones en las proyecciones de entrada del MLP del codificador mediante SmoothQuant con α = 0,5, manteniendo el resto del grafo en precisión mixta. La calibración se realizó con las 3.000 imágenes emparejadas del conjunto DIS-TR2 a 1024 × 1024. No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento original, ni sobre el uso de RLHF o DPO, dado que se trata de un modelo de visión y la ficha se centra en la exportación cuantizada.

## Capacidades

- Segmentación dicotómica de imágenes: genera una máscara de primer plano a partir de una imagen RGB.
- Entrada fija de 1024 × 1024 en formato NCHW con normalización ImageNet.
- Salida de logits interpretables como probabilidades tras aplicar sigmoide.
- Ejecución optimizada con TensorRT 10.16.1.11 sobre CUDA 12.
- Dos variantes de precisión: FP16 compacta e INT8 compacta con calibración SmoothQuant.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni capacidades de audio o vídeo.

## Casos de uso

- Extracción de fondos en aplicaciones de edición fotográfica: el modelo genera una máscara de primer plano a 1024 × 1024 que puede aplicarse para recortar sujetos de fondos complejos, con una latencia media de 122,45 ms en FP16 compacta sobre RTX 3060.
- Segmentación en pipelines de visión por computador en producción: la exportación ONNX con TensorRT permite integrar el modelo en servicios de inferencia con un consumo de pico de 1.384 MiB (FP16) o 1.356 MiB (INT8) en RTX 3060.
- Procesamiento de catálogo de producto: generación automática de máscaras para imágenes de producto que requieren separación precisa del fondo, aprovechando la métrica de Mask IoU de 0,8441 en FP16.
- Segmentación médica o científica de sujetos sobre fondos no uniformes: el entrenamiento en DIS5K está orientado a objetos con bordes complejos, adecuado para tareas donde la precisión en el contorno es crítica (MAE de 0,03005 en FP16).
- Preprocesado para modelos posteriores: uso de la máscara generada como entrada para modelos de clasificación, detección o generación que requieran aislar el objeto principal.
- Despliegue en dispositivos con memoria limitada: la variante INT8 reduce el pico de memoria en 31 MiB respecto a FP16 compacta y la latencia en aproximadamente un 5 %, útil en GPUs con menos VRAM.
- Evaluación comparativa de estrategias de cuantización: el repositorio proporciona métricas por fold (DIS-TE1 a DIS-TE4) que permiten medir el impacto de INT8 frente a FP16 en latencia, memoria y calidad.

## Benchmarks y rendimiento

Resultados medidos en una RTX 3060 con tamaño de lote 1 a 1024 × 1024, 500 imágenes por fold de test DIS y 2.000 imágenes por variante. La latencia es el tiempo de ejecución de TensorRT en milisegundos, excluyendo copias host/dispositivo, preprocesado y evaluación de máscara. TE1–TE4 muestran la mediana de cada fold; la latencia resumen es la media de esas cuatro medianas. La memoria GPU es el pico máximo muestreado por proceso. Las métricas de calidad son medias sobre folds de igual tamaño. Menor HCE y MAE son mejores.

| Variante | TE1 ms | TE2 ms | TE3 ms | TE4 ms | Media de medianas ms | Pico GPU MiB | Mask IoU | Relaxed HCE | MAE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Upstream FP16 | 216,83 | 216,72 | 216,64 | 216,35 | 216,64 | 1800 | 0,8440 | 731,79 | 0,03008 |
| Compact FP16 | 122,58 | 122,47 | 122,43 | 122,32 | 122,45 | 1384 | 0,8441 | 731,52 | 0,03005 |
| Compact INT8 | 116,32 | 116,33 | 116,23 | 116,13 | 116,25 | 1356 | 0,8401 | 742,59 | 0,03058 |

La variante INT8 reduce la latencia aproximadamente un 5 % respecto a la FP16 compacta y el pico de memoria GPU en 31 MiB, a costa de una caída de Mask IoU de 0,0040 y un aumento de Relaxed HCE de 11,1.

## Requisitos de hardware

- VRAM estimada: pico de 1.800 MiB para la variante upstream FP16, 1.384 MiB para la compacta FP16 y 1.356 MiB para la compacta INT8, medidos en RTX 3060 con lote 1.
- GPU recomendadas: el modelo se ha probado en RTX 3060; por su tamaño (0,1 GB de repositorio y modelos de 59,4–73,5 MB) cabe en cualquier GPU consumer NVIDIA con al menos 2 GB de VRAM. GPUs de gama alta como RTX 4090, A100 o H100 no aportan datos de rendimiento en la información disponible.
- Cabe en GPU consumer: sí, en RTX 3060 y superiores; también en GPUs con menos de 2 GB de VRAM dedicada si el pico medido se mantiene.
- Opciones de despliegue: TensorRT 10.16.1.11 con CUDA 12 (comando `trtexec --stronglyTyped --onnx=... --saveEngine=model.engine`); al tratarse de ONNX, es compatible con otros runtimes ONNX Runtime si se dispone de ellos, aunque no se documentan en la ficha.
- Latencia y throughput estimados: latencia media de 122,45 ms en FP16 compacta y 116,25 ms en INT8 compacta sobre RTX 3060 con lote 1; no se proporcionan datos de throughput para otros lotes ni otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Latencia (RTX 3060, lote 1) | Pico GPU MiB | Mask IoU | Licencia |
| --- | --- | --- | ---: | ---: | ---: | --- |
| BiRefNet-V2 Lite DIS5K ONNX (compacta FP16) | no disponible | 1024 × 1024 | 122,45 ms | 1384 | 0,8441 | dinov3-and-mit |
| BiRefNet-V2 Lite DIS5K ONNX (compacta INT8) | no disponible | 1024 × 1024 | 116,25 ms | 1356 | 0,8401 | dinov3-and-mit |
| BiRefNet-V2 Lite DIS5K ONNX (upstream FP16) | no disponible | 1024 × 1024 | 216,64 ms | 1800 | 0,8440 | dinov3-and-mit |

No se dispone de datos de otros modelos de segmentación dicotómica comparables en la información proporcionada.

## Limitaciones y advertencias

- La entrada está fija a una imagen por lote, resolución 1024 × 1024, formato NCHW y normalización ImageNet; no admite otras resoluciones ni lotes mayores sin reexportar el modelo.
- La salida son logits, no probabilidades; es necesario aplicar sigmoide antes de interpretar la máscara.
- La cuantización INT8 degrada la calidad: Mask IoU baja de 0,8441 a 0,8401 y Relaxed HCE sube de 731,52 a 742,59 respecto a la FP16 compacta.
- Los resultados de rendimiento se han medido únicamente en una RTX 3060 y sobre los folds DIS-TE1 a DIS-TE4; pueden variar en otros datos y hardware.
- La licencia es compuesta (DINOv3 y MIT de BiRefNet-V2); el uso comercial está sujeto a los términos de DINOv3, que deben revisarse antes de desplegar en producción.
- El modelo base es una cuantización de ZhengPeng7/BiRefNet-V2_lite-DIS5K; no se documentan sesgos específicos ni tasas de alucinación (no aplica a un modelo de segmentación, pero sí posibles fallos en bordes finos o fondos de baja textura).
- No se proporcionan datos sobre el dataset de entrenamiento original, número de parámetros ni composición, lo que limita la evaluación de su robustez fuera del dominio DIS5K.
- No se documenta soporte para otros runtimes distintos de TensorRT en la ficha proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/samhaswon/BiRefNet-V2-Lite-DIS5K-ONNX
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Licencia BiRefNet-V2 MIT: incluida en el repositorio como LICENSE-BiRefNet-V2
- Licencia DINOv3 en el repositorio: incluida como LICENSE-DINOv3.md
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
