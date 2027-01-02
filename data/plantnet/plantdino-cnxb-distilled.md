# PlantNet/plantdino-cnxb-distilled

## Resumen

Pl@ntDINO ConvNeXt-B (distilled) es un backbone convolucional de extraccion de caracteristicas de imagen desarrollado por Pl@ntNet. Se obtiene por destilacion del modelo docente Pl@ntDINO ViT-L/16 (un ViT entrenado de forma auto-supervisada sobre unos 289 millones de imagenes de plantas) hacia una arquitectura ConvNeXt-B inicializada desde DINOv3 ConvNeXt-B. El resultado son 87,6 millones de parametros con dimensión de embedding de 1024 y un stride de 32.

El modelo resuelve un problema practico de la vision aplicada a botánica: proporcionar representaciones densas y globales especificas del dominio vegetal sin necesidad de etiquetas, utiles para tareas como clasificacion de especies, deteccion de enfermedades, segmentacion, deteccion de organos o conteo, siempre que se anada encima una cabeza o un clasificador especifico.

Es relevante ahora porque la destilacion permite acercar el rendimiento de un ViT-L/16 docente a un backbone ConvNeXt-B (~88M parametros, 0,4 GB en el Hub), reduciendo requisitos de computo e inference. No es un clasificador de especies: no incluye cabecera de clasificacion ni vocabulario de etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-B (stride 32, vision) |
| Parametros totales | 87.566.464 (87,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; salida `1 + H/32 × W/32` tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | dinov3-license (otra) |
| Formato de pesos | safetensors |
| Dimension de embedding | 1024 |
| Modelo base / inicializacion | facebook/dinov3-convnext-base-pretrain-lvd1689m |
| Docente de destilacion | PlantNet/plantdino-vitl-290m (ViT-L/16, congelado) |
| Pipeline | image-feature-extraction |
| Libreria | transformers |
| Resolucion de entrada recomendada | multiplos de 32; por defecto 512 × 512 |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es una ConvNeXt-B pura con factor de stride 32. La salida es una secuencia compuesta por un token de pooling global seguido de H/32 × W/32 tokens espaciales; no utiliza tokens de registro (register tokens). Con entrada 256 × 256 produce 64 parches (8 × 8), con 512 × 512 produce 256 parches (16 × 16) y con 768 × 768 produce 576 parches (24 × 24). El procesador redimensiona a 512 × 512 por defecto, con interpolacion bicubica, reescalado a [0, 1] y normalizacion con las estadisticas de Pl@ntNet (`mean = (0.442, 0.469, 0.326)`, `std = (0.235, 0.221, 0.232)`), no con las de ImageNet.

El entrenamiento es por destilacion auto-supervisada desde el docente ViT-L/16 congelado, inicializando desde DINOv3 ConvNeXt-B. Los datos de destilacion son aproximadamente 20 millones de imagenes: 19 millones de observaciones de plantas validadas por la comunidad en Pl@ntNet y 1,3 millones de ImageNet-1K. No se emplearon etiquetas. La model card no detalla la funcion de perdida de destilacion ni hiperparametros de entrenamiento.

## Capacidades

- Extraccion de embedding global de imagen (`pooler_output`, vector de 1024 dimensiones).
- Extraccion de caracteristicas espaciales densas por parche (`last_hidden_state[:, 1:]`), reordenables a mapa de caracteristicas (por ejemplo 1024 × 24 × 24 con entrada 768 × 768).
- Soporte de aprendizaje auto-supervisado para downstream: linear probing, k-NN, few-shot, segmentacion y deteccion mediante cabezas externas.
- Especializacion en imagenes de plantas: especies, enfermedades, variedades de cultivos, segmentacion de vegetacion, deteccion de hojas y conteo.
- No es un clasificador: no dispone de cabecera de clasificacion ni vocabulario de etiquetas.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio, vision-lenguaje ni modo de razonamiento.

## Casos de uso

- Clasificacion de especies con linear probe: congelar el modelo y entrenar una regresion logistica sobre el embedding global (1024 dimensiones) con Pl@ntNet u otros datasets botanicos etiquetados, aprovechando que las caracteristicas se han distillado sobre imagenes de plantas.
- Identificacion en aplicaciones moviles de biodiversidad: el modelo ocupa 0,4 GB y tiene 87,6M de parametros, por lo que puede ejecutarse en dispositivo o servidores modestos para recuperar imagenes similares via k-NN sobre embeddings almacenados.
- Deteccion de enfermedades y variedades de cultivos: usar los parches espaciales como entrada de una cabeza de clasificacion por region para distinguir sintomas en hojas o identificar variedades en tres cultivos evaluados.
- Segmentacion de vegetacion: reshape de los tokens espaciales a un mapa 1024 × H/32 × W/32 y entrenamiento de una cabeza tipo FPN/U-Net para segmentar plantas, evaluado mediante mean IoU en cuatro datasets de segmentacion.
- Deteccion de hojas y plantas: emplear los mapas de caracteristicas densas como backbone congelado en detectores (por ejemplo Fenwick o modelos tipo DINO/DETR) para localizar hojas y plantas (PhenoBench).
- Conteo de plantas: combinar las caracteristicas espaciales con una regresion ligera para estimar densidad de plantas en parcelas agricolas, con MAE evaluado sobre TPC-268.
- Filtrado y curacion de datasets de observaciones: calcular embeddings para agrupar, deduplicar o priorizar imagenes de Pl@ntNet antes del etiquetado manual, reduciendo el coste de anotacion.
- Recuperacion de imagenes por contenido (image retrieval): indexar embeddings globales de herbarios y observaciones ciudadanas para búsqueda de imágenes similares o vinculo con especies candidatas.

## Benchmarks y rendimiento

Resultados de caracteristicas congeladas, promediados por grupo de tareas sobre un banco de 17 datasets de plantas. Las metricas de especies, enfermedad y variedad y segmentacion, deteccion: mayor es mejor; conteo (MAE): menor es mejor.

| Arquitectura | Modelo | Especies ↑ | Enfermedad ↑ | Variedad ↑ | Segmentacion ↑ | Deteccion ↑ | Conteo MAE ↓ |
|---|---|---:|---:|---:|---:|---:|---:|
| ViT-S/16 | DINOv3 | 55,9 | 58,8 | 63,5 | 61,7 | 35,7 | 20,02 |
| ViT-S/16 | Pl@ntDINO | 68,9 | 60,6 | 69,8 | 61,7 | 34,3 | 19,61 |
| ViT-B/16 | DINOv3 | 64,3 | 61,2 | 64,9 | 64,2 | 38,5 | 23,70 |
| ViT-B/16 | Pl@ntDINO | 74,3 | 62,6 | 69,4 | 63,0 | 35,5 | 19,77 |
| ConvNeXt-T | DINOv3 | 54,6 | 54,9 | 57,2 | 53,7 | 36,6 | 24,60 |
| ConvNeXt-T | Pl@ntDINO | 71,2 | 61,2 | 71,4 | 56,5 | 41,3 | 23,89 |
| ConvNeXt-B | DINOv3 | 58,9 | 56,3 | 63,6 | 55,4 | 38,3 | 23,25 |
| ConvNeXt-B | Pl@ntDINO (este modelo) | 72,5 | 61,2 | 71,3 | 57,4 | 42,1 | 25,26 |
| ViT-L/16 | DINOv3 | 69,8 | 64,4 | 73,9 | 65,1 | 43,9 | 20,62 |
| ViT-L/16 | Pl@ntDINO (docente) | 75,8 | 64,7 | 75,7 | 64,9 | 45,4 | 17,05 |

Notas de evaluacion: *Especies* agrega 12 puntuaciones (lineal, 20-NN, few-shot, parcelas de vegetacion, herbarios); *Enfermedad*, 4 puntuaciones; *Variedad*, precision lineal en 3 cultivos; *Segmentacion*, mean IoU en 4 datasets; *Deteccion*, mAP medio en plantas y hojas de PhenoBench; *Conteo*, MAE medio en TPC-268. La model card remite las puntuaciones por dataset a una seccion no incluida en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card. Con 87,6M parametros en fp32 los pesos ocupan alrededor de 0,35 GB; el consumo real depende de la resolucion de entrada y del batch (los mapas de parches crecen con H/32 × W/32).
- GPU recomendadas: no disponibles. Por tamano, el modelo cabe en GPU consumer modernas (por ejemplo tarjetas con 8 GB o mas) y en GPU de datacenter (A100, H100, etc.) para lotes grandes.
- Cabe en GPU consumer: si, aunque la model card no lo certifica; el bloque de 0,4 GB y 88M de parametros son indicativos.
- Opciones de despliegue: transformers (`AutoImageProcessor` + `AutoModel`), tal como documenta la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Especies ↑ | Deteccion ↑ | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|---|
| Pl@ntDINO ConvNeXt-B (este) | ConvNeXt-B, stride 32 | 87,6M | 72,5 | 42,1 | entrada multiplos de 32; 512 × 512 por defecto | dinov3-license | Hub PlantNet |
| DINOv3 ConvNeXt-B | ConvNeXt-B | no disponible | 58,9 | 38,3 | misma familia | dinov3-license | Hub facebook |
| Pl@ntDINO ConvNeXt-T | ConvNeXt-T | no disponible | 71,2 | 41,3 | multiplos de 32 | dinov3-license | Hub PlantNet |
| Pl@ntDINO ViT-B/16 | ViT-B/16 | no disponible | 74,3 | 35,5 | multiplos de 16/32 segun patch | dinov3-license | Hub PlantNet |
| Pl@ntDINO ViT-L/16 (docente) | ViT-L/16 | no disponible | 75,8 | 45,4 | multiplos de 32 | dinov3-license | Hub PlantNet |

Pl@ntDINO ConvNeXt-B supera a DINOv3 ConvNeXt-B en especies (72,5 frente a 58,9), enfermedad (61,2 frente a 56,3), variedad (71,3 frente a 63,6), segmentacion (57,4 frente a 55,4) y deteccion (42,1 frente a 38,3), aunque empeora en conteo MAE (25,26 frente a 23,25). Frente al docente ViT-L/16, se queda a unos 3,3 puntos en especies y 3,5 en variedad, pero mantiene un rendimiento cercano en segmentacion (57,4 frente a 64,9) y empeora el conteo (25,26 frente a 17,05).

## Limitaciones y advertencias

- No es un clasificador de especies ni de enfermedades: no tiene cabecera ni vocabulario de etiquetas; requiere linear probe, k-NN o una cabeza especifica.
- Sesgos: los datos de destilacion provienen en su mayoria de observaciones de Pl@ntNet (19M) mas ImageNet-1K (1,3M), por lo que las representaciones estan sesgadas hacia flora observada por la comunidad y hacia distribución de las colecciones; la model card no cuantifica sesgos.
- Riesgo de alucinacion: no aplica en el sentido generativo (no genera texto), pero si hay riesgo de predicciones erroneas si las caracteristicas se usan con cabezas mal calibradas o fuera del dominio botanico.
- Limitaciones de contexto: no aplica longitud de contexto; la entrada son imagenes con dimensiones multiplos de 32. La model card no especifica el maximo resolucion soportado.
- Rendimiento: en el banco de 17 datasets el conteo empeora respecto a DINOv3 ConvNeXt-B y al docente; en deteccion y segmentacion el docente ViT-L/16 sigue siendo superior.
- Licencia `dinov3-license`: es una licencia "other" (no Apache/MIT), por lo que conviene revisar los terminos de licencia de DINOv3 antes de uso comercial; la model card enlaza la licencia en `https://ai.meta.com/resources/models-and-libraries/dinov3-license/` y no se detallan restricciones chatas en la informacion disponible.
- Uso en produccion: la model card no publica datos sobre cuantizacion, latencia ni monitorizacion; las cifras de benchmarks son solo para caracteristicas congeladas, sin fine-tuning completo.
- La fecha de creacion indicada es 2027-01-01 y el modelo no registra descargas ni likes en el Hub en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PlantNet/plantdino-cnxb-distilled
- Modelo base DINOv3 ConvNeXt-B: https://huggingface.co/facebook/dinov3-convnext-base-pretrain-lvd1689m
- Docente Pl@ntDINO ViT-L/16: https://huggingface.co/PlantNet/plantdino-vitl-290m
- Hermano Pl@ntDINO ViT-S/16: https://huggingface.co/PlantNet/plantdino-vits-distilled
- Hermano Pl@ntDINO ViT-B/16: https://huggingface.co/PlantNet/plantdino-vitb-distilled
- Hermano Pl@ntDINO ConvNeXt-T: https://huggingface.co/PlantNet/plantdino-cnxt-distilled
- Articulo arXiv: https://arxiv.org/abs/2612.30777
- Repositorio GitHub: https://github.com/ilyassmoummad/plantdino
- Web del proyecto: https://ilyassmoummad.github.io/plantdino/
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Pl@ntNet: https://plantnet.org
- Imagen de ejemplo de Pl@ntNet-300K: https://raw.githubusercontent.com/plantnet/PlantNet-300K/main/images/1.jpg
