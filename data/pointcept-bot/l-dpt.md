# pointcept-bot/L-DPT

## Resumen

L-DPT (Latent DPT) es un modelo de estimación de profundidad relativa y segmentación semántica presentado en ECCV 2026 por el equipo de Pointcept. Su propuesta central es un decodificador latente ligero (271M parámetros para profundidad, 772M para segmentación) que opera sobre el grid de parches de un codificador DINOv3 ViT-7B/16 congelado, lo que permite predecir profundidad a la resolución nativa de la fotografía, hasta 100 megapíxeles, pese a haberse entrenado únicamente con recortes de 768 x 768 píxeles.

El modelo no incluye el codificador DINOv3: los pesos publicados en este repositorio contienen solo el decodificador en fp32 y su configuración. El codificador es propiedad de Meta y debe solicitarse por separado (27 GB), lo que condiciona el despliegue. El repositorio aloja tres variantes: profundidad zero-shot (entrenada solo con datos sintéticos y multi-vista), profundidad mixta (añade los splits de entrenamiento de NYUv2, KITTI y DIODE) y segmentación COCO-Stuff con 171 clases.

La relevancia actual del modelo reside en su capacidad de generalización a resoluciones muy superiores a las de entrenamiento mediante decodificación latente y ventanas solapadas en el codificador, un enfoque que reduce el coste computacional frente a procesar imágenes completas de alta resolución con un ViT de 7B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-7B/16 congelado + decodificador DPT latente |
| Parametros totales | 7B (codificador, no incluido) + 271M (decodificador de profundidad) / 772M (decodificador de segmentación) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); ventana de entrenamiento 768 x 768 px, inferencia hasta 100 MP |
| Tipos de cuantizacion | no disponible (pesos del decodificador en fp32; decodificador ejecutado en bf16) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | CC-BY-NC-4.0 (decodificador); codificador DINOv3 bajo DINOv3 License de Meta |
| Formato de pesos | .pth (PyTorch) |

## Arquitectura y entrenamiento

El codificador es un DINOv3 ViT-7B/16 congelado, del que se extraen características tras los bloques 10, 20, 30 y 40 de un total de 40. El decodificador de profundidad es un DPT latente que opera sobre el grid de parches del codificador: 1024 canales, 16 cabezas de atención, 4 etapas de 4 bloques transformer con RoPE 2D, 271M parámetros ejecutados en bf16. La lectura a píxeles se realiza con una convolución 3x3 y pixel shuffle. La atención de la última etapa se ejecuta en fp32 y cada logit de atención del decodificador está acotado a 1000. La salida es una cabeza exponencial de profundidad relativa positiva (mayor valor = más lejos), definida salvo escala y desplazamiento por imagen.

El decodificador de segmentación mantiene el mismo codificador con un decodificador latente de 772M parámetros (2048 canales, 16 cabezas, 4 etapas de 2 bloques, atención a 1024 canales con QK-norm, BatchNorm en cada capa del codificador muestreada), características de píxel de 64 canales y un clasificador 1x1 sobre las 171 clases de COCO-Stuff.

El entrenamiento se realizó exclusivamente con recortes de 768 x 768 píxeles, sin datos de alta resolución. La variante zero-shot usa 506.790 muestras de Hypersim, Virtual KITTI 2, Structured3D, TartanAir, BlendedMVS, BlendedMVS+, BlendedMVS++ e IRS. La variante mixta usa 579.637 muestras añadiendo los splits de entrenamiento de NYUv2, KITTI y DIODE (interior y exterior). No se documenta en la información disponible el uso de RLHF o DPO (no aplica a un modelo de visión).

## Capacidades

- Estimación de profundidad relativa a resolución nativa de la imagen, hasta 100 megapíxeles.
- Inferencia a lado corto 768 (por defecto) o a resolución nativa con `size=None`.
- Procesamiento de imágenes grandes mediante ventanas solapadas de 3072 px en el codificador y decodificación del grid latente completo en una sola pasada.
- Segmentación semántica densa con 171 clases (modelo COCO-Stuff).
- Generalización zero-shot a fotografías reales pese al entrenamiento con datos sintéticos y multi-vista.
- Conversión a profundidad métrica ajustando escala y desplazamiento por imagen.
- No soporta tool calling, agentes, texto ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D y fotogrametría: la profundidad relativa a resolución nativa permite generar mapas de disparidad densos en fotografías de alta resolución sin reescalar, útiles como entrada para pipelines de estructura desde movimiento.
- Realce de retratos y fotografía computacional: el modelo zero-shot procesa fotos de 60-100 MP en una sola pasada, lo que permite aplicar desenfoque de profundidad o segmentación de sujeto en resolución completa.
- Automoción y robótica: la variante mixta, entrenada con KITTI y DIODE, ofrece menor error en escenas de conducción y exteriores, adecuada para percepción monocular.
- Interiorismo y realidad aumentada: la variante mixta con NYUv2 proporciona profundidad consistente en escenas de interior para colocación de objetos virtuales.
- Etiquetado semántico automatizado: el modelo COCO-Stuff genera máscaras densas de 171 clases para preanotar datasets de imagen.
- Análisis de imágenes satelitales o aéreas: la ventana deslizante de 3072 px y la decodificación latente permiten procesar ortomosaicos de gran tamaño con memoria acotada.
- Investigación en visión densa: sirve como baseline reproducible para estudiar decodificación latente sobre codificadores congelados de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta tiempos y memoria de inferencia:

| Foto, resolucion nativa | Memoria GPU pico | RTX PRO 6000 Blackwell |
|---|---|---|
| 2 MP | 15 GiB | 0,64 s |
| 8 MP | 19 GiB | 7,6 s |
| 32 MP | 21 GiB | 39 s |
| 60 MP | 24 GiB | 106 s |
| 100 MP | 33 GiB | 205 s |

Medido con el modelo zero-shot, un modelo cargado y caliente, sin pasada espejada, PyTorch 2.8.

## Requisitos de hardware

- Los pesos del decodificador ocupan 13,5 GiB de memoria GPU; el codificador DINOv3 ViT-7B/16 debe obtenerse aparte (27 GB en disco).
- VRAM pico de inferencia: 15 GiB para 2 MP, 19 GiB para 8 MP, 21 GiB para 32 MP, 24 GiB para 60 MP y 33 GiB para 100 MP (34 GiB reservados con `expandable_segments:True` en 100 MP).
- No cabe en GPUs de consumo de 24 GB para imágenes grandes; sí para 2 MP en una RTX 4090 (24 GB) con margen ajustado.
- GPU recomendadas: RTX PRO 6000 Blackwell (referencia de tiempos), A100 40/80 GB, H100 para lotes grandes.
- Despliegue mediante el código oficial de L-DPT (`pip install -e ".[demo]"`), con `LDPT_DINOV3` apuntando a los pesos del codificador; también disponible como demo en Hugging Face Spaces ejecutable en GPU propia.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión con codificador de 7B).
- Throughput de referencia: 0,64 s por foto de 2 MP y 205 s por foto de 100 MP en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion de inferencia | Contexto de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L-DPT Large | 7B (codificador) + 271M (decodificador) | hasta 100 MP | 768 x 768 | CC-BY-NC-4.0 + DINOv3 License | Pesos del decodificador en HF; codificador solicitado a Meta |
| Depth Anything V2 | ~1,3B (ViT-L) | resolución variable, típicamente hasta ~1 MP | múltiples escalas | Apache 2.0 / CC-BY-NC-4.0 según variante | Público en HF |
| MiDaS / DPT | ~0,3-1,4B | resolución variable | múltiples datasets | MIT / CC-BY-NC-4.0 según variante | Público en HF |

La comparación cuantitativa de error de profundidad no está disponible en la información proporcionada; los datos de la tabla para los modelos alternativos son orientativos y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- La licencia CC-BY-NC-4.0 prohíbe el uso comercial del decodificador; el codificador DINOv3 tiene además su propia licencia de Meta, lo que añade restricciones.
- El codificador no se distribuye con el modelo: sin acceso aprobado a los pesos de DINOv3 ViT-7B/16 el modelo no es utilizable.
- La profundidad es relativa y está definida salvo escala y desplazamiento; para uso métrico hay que ajustar ambos parámetros por imagen.
- El entrenamiento se realizó solo con recortes de 768 x 768; el comportamiento en resoluciones nativas muy altas se apoya en ventanas solapadas y puede introducir artefactos en las costuras.
- Riesgo de sesgo en los datos sintéticos y multi-vista (Hypersim, Virtual KITTI, TartanAir, etc.), que pueden no representar escenas reales diversas.
- No hay información sobre sesgos demográficos ni geográficos en la model card.
- El modelo no procesa texto ni idiomas: cualquier uso que requiera comprensión lingüística queda fuera de su alcance.
- El consumo de memoria crece con la resolución (33 GiB a 100 MP), lo que limita el despliegue en GPUs de consumo.
- La fecha de creación del repositorio (2026) y la ausencia de descargas y likes indican un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/pointcept-bot/L-DPT
- Proyecto: https://xywu.me/l-dpt
- Código: https://github.com/Pointcept/L-DPT
- Demo: https://huggingface.co/spaces/pointcept-bot/L-DPT
- Datos de entrenamiento: https://huggingface.co/datasets/pointcept-bot/DepthHybrid
- DINOv3 (release de Meta): https://github.com/facebookresearch/dinov3
- DINOv3 ViT-7B/16 en Hugging Face: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
