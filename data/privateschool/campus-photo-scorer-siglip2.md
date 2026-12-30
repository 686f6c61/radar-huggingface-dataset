# PrivateSchool/campus-photo-scorer-siglip2

## Resumen

`campus-photo-scorer-siglip2` es un clasificador binario de imágenes desarrollado por PrivateSchool.org que detecta fotografías de exteriores de campus escolares auténticas frente al ruido habitual de las webs de colegios (retratos de alumnos, logotipos, gráficos de stock, aulas, deportes y folletos). No es un modelo entrenado de cero: se trata de una cabeza de regresión logística calibrada de solo 50 KB entrenada sobre los embeddings congelados del modelo de visión `google/siglip2-base-patch16-384`.

Sus cifras publicadas son notables para un artefacto tan pequeño: ROC-AUC out-of-fold de 0,9702 y Average Precision de 0,9335 sobre un conjunto auditado de 6.204 imágenes repartidas en 5 particiones disjuntas por colegio. En la rebanada más difícil de webs reales alcanza una precisión del 99,3 % con umbral de probabilidad 0,90 y del 100 % con umbral 0,92.

Su relevancia radica en el coste operativo: ejecuta la torre de visión en aproximadamente 186 MiB de VRAM en FP16, a más de 20 imágenes por segundo en una GPU de 8 GB, lo que permite curar fotografías de portada para miles de fichas de colegios a un coste marginal casi nulo. Incluye además una cabeza auxiliar de 4 KB para localizar gráficos de tablas de matrícula con fines de OCR selectivo. La licencia MIT facilita su reutilización en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de vision SigLIP 2 (ViT patch 16, 384x384) congelada + cabeza de regresion logistica lineal calibrada |
| Parametros totales | Cabeza del modelo: 50 KB de pesos `.npz`; parametros exactos de la torre base no disponibles en la informacion proporcionada |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada 384x384) |
| Tipos de cuantizacion | No disponible; el autor ejecuta la torre de vision en FP16 (~186 MiB) |
| Idiomas soportados | No disponibles (clasificacion de imagenes, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | `.npz` (pesos lineales NumPy); la torre base se carga desde `google/siglip2-base-patch16-384` en formato safetensors |
| Modelo base | `google/siglip2-base-patch16-384` (finetune mediante linear probe) |
| Pipeline | image-classification |
| Artefactos auxiliares | `siglip2_tuition_graphic_head.npz` (4 KB), `siglip2_campus_scorer.py` (script de inferencia) |

## Arquitectura y entrenamiento

El modelo combina la torre de visión del SigLIP 2 base con patch de 16 y resolución 384x384, que se mantiene congelada, con una cabeza de regresión logística calibrada de 50 KB. El entrenamiento es por tanto un linear probe: se extraen embeddings de las imágenes auditadas y se ajusta un modelo lineal con hiperparámetro `C=5.0` y ponderación de negativos difíciles `3.0x`. El autor no detalla el número de epochs ni otros hiperparámetros.

Los datos de entrenamiento proceden del conjunto PrivateSchool.org Audited School Website Images (n=6.204), evaluado con validación cruzada de 5 particiones disjuntas por colegio para evitar fuga de datos entre escuelas. La composición se orienta a separar fotografías reales de exteriores de campus del 97,5 % de ruido típico de webs escolares. En la rebanada difícil out-of-distribution, la versión v2 mejora el ROC-AUC de 0,7967 a 0,8587 respecto a la v1. No se reporta uso de RLHF ni de DPO, algo esperable en un modelo sin componente generativo.

## Capacidades

- Clasificación binaria de fotografías de exteriores de campus escolar con probabilidad calibrada.
- Puntuación con umbral configurable (por ejemplo, 0,90 para alta precisión en candidatas difíciles).
- Salida con etiqueta semántica además del score (el ejemplo de la model card muestra `tag: "aerial_campus"`).
- Detección auxiliar de gráficos de tablas de matrícula incrustadas en páginas web para orientar OCR selectivo.
- Ejecución sobre GPU o CPU cargando solo la torre de visión.
- No dispone de generación de texto, tool calling, capacidades de agente ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de audio.

## Casos de uso

- Curación automática de fotografías de portada en directorios de colegios: se puntúan las imágenes rastreadas de cada web y se conservan solo las que superan el umbral de 0,90, con precisión del 99,3 % según el autor.
- Enriquecimiento de fichas de centros educativos: ordenar las candidatas por score y seleccionar las mejores imágenes de exteriores para la cabecera de cada perfil.
- Filtrado previo de datasets web scrapeados: descartar el 97,5 % de ruido (retratos, logotipos, folletos) antes de alimentar otros modelos de visión, reduciendo coste de anotación.
- Segmentación de OCR en páginas escolares: la cabeza auxiliar `siglip2_tuition_graphic_head.npz` identifica gráficos de tarifas para aplicar OCR solo a esas imágenes.
- Moderación de calidad de catálogos propios: auditar las imágenes subidas por los propios colegios en su perfil y marcar como pendientes las que no superen el umbral.
- Investigación sobre visión aplicada de bajo coste: servir de base para linear probes sobre SigLIP 2 en dominios de nicho con presupuestos de cómputo reducidos.
- Clasificación masiva en pipelines de CI o batch offline: con más de 20 imágenes por segundo en una GPU de 8 GB permite procesar lotes de decenas de miles de imágenes en minutos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (verificación: `verified: false`).

| Metrica | Resultado |
|---|---:|
| 5-Fold OOF ROC-AUC | 0,9702 |
| 5-Fold OOF Average Precision | 0,9335 |
| Hard Web Slice Precision (p >= 0,90) | 99,3 % |
| Hard Out-of-Distribution Web Slice ROC-AUC (v1 -> v2) | 0,7967 -> 0,8587 |
| Hard Slice Precision (p >= 0,92) | 100,0 % |
| Huella del artefacto (cabeza lineal) | 50 KB |

Conjunto de evaluación: PrivateSchool.org Audited School Website Images (n=6.204), partición 5fold_oof, tarea Exterior Campus Photo Detection.

## Requisitos de hardware

- VRAM estimada: ~186 MiB en FP16 para la torre de visión SigLIP 2 base; la cabeza lineal apenas añade 50 KB.
- GPU recomendadas: cualquier GPU comercial con 8 GB o más, como RTX 4060 Ti, RTX 4070 o RTX 4090; también funciona en A10, L4, A100 o H100 sin aprovechar plenamente la capacidad.
- Cabe en GPU de consumo: sí, incluso en GPUs de gama media con 8 GB; el autor reporta más de 20 imágenes por segundo en una GPU de portátil de 8 GB.
- Despliegue: script `siglip2_campus_scorer.py` del propio autor; al cargar solo `vision_model`, también es viable con `transformers` o `optimum` sobre ONNX o TensorRT; no está documentado soporte con vLLM, llama.cpp, Ollama ni TGI (son motores orientados a LLM y este modelo no es generativo).
- Modo CPU: soportado por el script del autor; latencia y throughput en CPU no disponibles.
- Coste de almacenamiento del repo: 0,0 GB reportados por Hugging Face, inferior a 1 MB sumando cabezas y script.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| campus-photo-scorer-siglip2 | Linear probe sobre SigLIP 2 base | 50 KB de cabeza + torre congelada | 384x384 | ROC-AUC 0,9702 (OOF), AP 0,9335 | MIT | HF, 0 descargas |
| SigLIP 2 base sin ajustar (zero-shot) | Vision-language model | Escala base, no disponible el detalle | 384x384 | No disponible para esta tarea específica | Apache 2.0 (segun modelo base; verificacion no incluida) | HF |
| CLIP ViT-B/32 | Vision-language model | 151 M aprox. (no disponible en la informacion) | 224x224 | No disponible en la informacion | MIT | HF |
| Linear probes de terceros sobre CLIP o SigLIP | Cabeza lineal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado modelos comparables publicados específicamente para detección de fotografías de exteriores de campus; la alternativa práctica es entrenar un linear probe propio sobre SigLIP 2 o CLIP con datos del dominio.

## Limitaciones y advertencias

- Los resultados de benchmark están declarados por el autor con `verified: false`; no han sido reproducidos de forma independiente.
- La cabeza está entrenada con datos de PrivateSchool.org, lo que puede introducir sesgo hacia el estilo visual de las webs y colegios presentes en ese conjunto y penalizar en dominios distintos (por ejemplo, universidades o centros en otros países).
- En la rebanada difícil out-of-distribution el ROC-AUC baja hasta 0,8587, sensiblemente inferior al 0,9702 global; conviene calibrar el umbral por caso de uso.
- La detección es binaria y con etiquetas auxiliares limitadas; no aporta razonamiento sobre el porqué de una decisión ni bounding boxes.
- Requiere descargar la torre SigLIP 2 base desde Hugging Face, que es una dependencia pesada frente al tamaño total real del clasificador.
- El idioma y las etiquetas de salida están en inglés (`tag`, `campus`, `tuition`).
- Licencia MIT: permite uso comercial y modificación; conserve los avisos de copyright.
- No es un clasificador generalista: fuera del dominio "exterior de campus escolar" las puntuaciones no deben interpretarse como una probabilidad fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrivateSchool/campus-photo-scorer-siglip2
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-384
- Sitio web del autor: https://privateschool.org
- Dataset de matrículas: https://huggingface.co/datasets/PrivateSchool/us-private-school-tuition
