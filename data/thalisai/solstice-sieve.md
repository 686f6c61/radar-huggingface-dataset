# ThalisAI/solstice-sieve

## Resumen

Solstice Sieve es una red neuronal convolucional residual de 954.371 parámetros desarrollada por ThalisAI (autor: thalismind) para puntuar sprites de pixel-art de 32×32 píxeles según la probabilidad de que un revisor humano los descarte de un conjunto de datos de entrenamiento. Detecta fragmentos, sprites cortados, formas ilegibles, teselas sueltas y composiciones con varios objetos no relacionados. Su función es priorizar la revisión y, por encima de un umbral alto, seleccionar sprites para eliminar y volver a dibujar; el modelo no mueve ni borra archivos por sí mismo.

El repositorio contiene tres versiones de la misma arquitectura (Residual 02, Residual 03 y Residual 04c, esta última por defecto), cada una en PyTorch (Safetensors) y ONNX, en fp32 y bf16, junto con un script único de carga y clasificación (`rank.py`). Las tres comparten preprocesado y arquitectura, y difieren únicamente en las etiquetas de entrenamiento: cada versión incorpora las marcas de revisión realizadas sobre los sprites con mayor puntuación de la versión anterior.

El modelo se empleó para curar los datos de entrenamiento de Solstice 62M, un modelo de generación de pixel-art. Es relevante porque aborda un problema concreto de los pipelines de curación de datos sintéticos: separar automáticamente los sprites defectuosos de los válidos antes de entrenar, con métricas de precisión y recuerdo publicadas sobre un conjunto de retención propio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN residual, 4 escalas espaciales, 1 logit de salida (drop-or-redraw) |
| Parámetros totales | 954.371 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada fija de 32×32 RGBA) |
| Tipos de cuantización | fp32 y bf16 (no se documentan cuantizaciones enteras) |
| Idiomas soportados | no disponible (modelo de imagen, no textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PyTorch) y ONNX |
| Pipeline | image-classification |
| Entrada | Tensor float32 `[N, 4, 32, 32]`, RGBA en [0, 1] |
| Salida | `drop_logit` `[N, 1]`; aplicar sigmoide para obtener `p_drop` |
| Tamaño del repositorio | 0,0 GB (según la API de Hugging Face) |
| Versiones publicadas | Residual 02 (2026-12-20), Residual 03 (2026-12-22), Residual 04c (2026-12-22, por defecto) |

## Arquitectura y entrenamiento

Solstice Sieve es una CNN residual compacta de 954.371 parámetros que procesa cuatro escalas espaciales y produce un único logit de tipo «descartar o volver a dibujar». Las tres versiones comparten arquitectura y preprocesado; el único cambio entre ellas son las etiquetas de entrenamiento, que se refrescan iterativamente con las marcas de revisión de los sprites mejor puntuados por la versión previa. El preprocesado admite PNG RGBA de 32×32 o ampliaciones exactas por vecino más cercano (64×64, 96×96, etc.), tomando el píxel central de cada bloque; `rank.py` binariza el canal alfa en 128 y premultiplica RGB por alfa.

El entrenamiento se realizó con datos de renders de Krea (Krea 2 con el LoRA de pixel-art publicado por el autor) y una segunda colección de pixel-art. Se aplicaron volteos horizontales como aumento de datos, optimizador AdamW, un esquema one-cycle y entropía cruzada ponderada sobre tres clases (keep / drop / redraw) con pesos 1:8:8. El script de carga combina drop y redraw en una única puntuación. No se documenta el número de tokens ni el volumen total de imágenes de entrenamiento.

## Capacidades

- Puntuación binaria de sprites de pixel-art de 32×32 por prioridad de revisión (un logit, convertido a `p_drop` mediante sigmoide).
- Detección de defectos concretos: fragmentos, sprites cortados, formas ilegibles, teselas y sprites con varios objetos no relacionados.
- Clasificación en bandas operativas: `DROP_AT` (p ≥ 0,95, eliminar y redibujar), `REVIEW_AT` (0,90–0,95, revisión humana) y `KEEP_BELOW` (p < 0,05, conservar).
- Soporte de inferencia en PyTorch (Safetensors) y ONNX Runtime, en fp32 y bf16, con el mismo script `rank.py`.
- Procesamiento por lotes: la salida es un tensor `[N, 1]`, apta para rankear directorios completos de sprites y exportar un TSV ordenado de peor a mejor.
- No dispone de tool calling, capacidades de agente, razonamiento en varios pasos, modalidad textual, visión general fuera del dominio pixel-art ni modo de razonamiento con etiquetas think.

## Casos de uso

- Curación previa al entrenamiento de modelos de pixel-art: se pasa el directorio de sprites sintéticos por `rank.py` y se eliminan los que superan el umbral de descarte, redibujándolos con el generador antes de incorporarlos al dataset. Es el uso original del modelo (repositorio Solstice 62M).
- Control de calidad en un pipeline de generación de LoRA: automatizar un primer filtro de renders de Krea y reducir el número de sprites que llegan a revisión manual, dado que la banda 0,90–0,95 concentra los casos dudosos.
- Detección de sprites cortados o fragmentados en packs de terceros: usar la puntuación para señalar los sprites que probablemente quedarían recortados por el borde del lienzo de 32×32.
- Auditoría de datasets existentes: ordenar por `p_drop` ascendente y revisar aleatoriamente un 1% de la banda de conservación, con la tasa de etiquetado malo observada (0,45% en Residuo 04c) como referencia de control.
- Detección de teselas y fondos repetidos: la categoría «tile» del conjunto de revisión permite descartar fragmentos de mosaico o fondos tileables que se cuelan como sprites.
- Integración en un servicio de revisión bajo demanda: el modelo es una CNN de menos de un millón de parámetros en ONNX, por lo que puede ejecutarse en CPU dentro de un endpoint o un job de CI que valide artefactos de un pipeline de assets.
- Comparación de generadores de pixel-art: puntuar la misma cantidad de sprites generados por dos modelos o LoRA distintos y usar la tasa de sprites con `p_drop` ≥ 0,95 como métrica de calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible: es un clasificador de imagen de dominio específico. El autor publica métricas propias de precisión y recuerdo sobre su colección de pixel-art.

### Sprites de Krea en retención (unas 14.600 imágenes, 3,3% marcadas como malas)

| Banda | Acción | R02 % / marcadas mal | R03 % / marcadas mal | R04c % / marcadas mal |
|---|---|---:|---:|---:|
| p ≥ 0,95 | eliminar y redibujar | 1,9% / 92% | 1,8% / 99% | 2,3% / 88% |
| 0,90–0,95 | revisión humana | 0,3% / 58% | 0,4% / 57% | 0,3% / 29% |
| 0,05–0,90 | conservar, auditar 1% | 16% / 5,9% | 14% / 6,7% | 30% / 2,9% |
| p < 0,05 | conservar | 82% / 0,56% | 84% / 0,55% | 68% / 0,45% |
| Recuerdo en p ≥ 0,95 | | 53% | 52% | 62% |
| Average precision | | 0,737 | 0,766 | 0,750 |

### Cada versión frente a su predecesora (test de retención propio de cada versión)

| Comparación | Average precision | ROC AUC | Malos en top 500 | Marcados mal en p ≥ 0,95 | Recuerdo en p ≥ 0,95 |
|---|---:|---:|---:|---:|---:|
| R02 frente a R01 | 0,647 frente a 0,569 | 0,908 frente a 0,895 | 272 frente a 246 | | |
| R03 frente a R02 | 0,697 frente a 0,688 | 0,907 frente a 0,912 | 335 frente a 325 | 92% frente a 90% | 50% frente a 53% |
| R04c frente a R03 | 0,672 frente a 0,710 | 0,901 frente a 0,909 | 332 frente a 355 | 85% frente a 99% | 54% frente a 48% |

Residual 04c es inferior a Residual 03 en average precision (diferencia por bootstrap emparejado de −0,037, intervalo del 95% de −0,060 a −0,017), pero captura más sprites malos en p ≥ 0,95 (recuerdo del 62% frente al 52%).

## Requisitos de hardware

- VRAM estimada: el modelo tiene 954.371 parámetros; en fp32 ocupa aproximadamente 3,8 MB y en bf16 unos 1,9 MB, por lo que la huella de memoria es marginal y dominada por los lotes de entrada (cada sprite son 4 × 32 × 32 × 4 bytes ≈ 16 KB en fp32).
- GPU recomendadas: cualquiera con soporte de PyTorch u ONNX Runtime; el modelo no requiere GPU de datacenter (A100, H100) y funciona en RTX 4090, RTX serie 30/20 e incluso GPU de portátil.
- Cabe en GPU de consumo y también en CPU: al ser una CNN de menos de un millón de parámetros con entrada 32×32, la inferencia en CPU con ONNX Runtime es viable para directorios de miles de sprites.
- Opciones de despliegue: PyTorch + Safetensors, ONNX Runtime (backend por defecto en `rank.py`), o cualquier runtime compatible con ONNX. No se ofrecen pesos GGUF ni integración con vLLM, TGI o Ollama, al no ser un modelo de lenguaje.
- Latencia y caudal: no disponibles. El autor no publica medidas de tiempo por sprite ni de throughput por lotes.

## Comparativa con modelos similares

No disponible. El autor no referencia clasificadores alternativos de calidad de sprites ni la información disponible permite identificar modelos comparables de la misma categoría (clasificación de defectos en pixel-art 32×32) con métricas publicadas.

## Limitaciones y advertencias

- Las métricas de precisión y recuerdo se midieron sobre el propio pixel-art del autor, no sobre un benchmark independiente. El autor recomienda medir de nuevo sobre arte propio antes de copiar los umbrales.
- La puntuación es una puntuación de ranking sin calibrar, no una probabilidad: `p_drop` no debe interpretarse como probabilidad real de ser descartado.
- Aproximadamente la mitad de los sprites malos puntúan por debajo de 0,95, por lo que la eliminación automática exige la banda de revisión (0,90–0,95) y una auditoría aleatoria de lo que se conserva.
- Sesgo de selección en las etiquetas: parte de los sprites se eligieron para revisión porque una versión anterior los puntuó alto, por lo que las etiquetas no son independientes de Residual 02 y 03 y su precisión en p ≥ 0,95 es probablemente optimista.
- Residual 04c es peor que Residual 03 en average precision (0,672 frente a 0,710 en su propio split); si la prioridad es precisión, Residual 03 es la versión indicada.
- Dominio restringido: solo sprites de 32×32 en RGBA (o ampliaciones exactas por vecino más cercano). No hay datos sobre su comportamiento con otros tamaños, otros estilos de arte o imágenes fotográficas.
- No se documentan sesgos específicos ni idiomas, al no ser un modelo textual.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se han documentado restricciones adicionales.
- El modelo no elimina ni mueve archivos: cualquier borrado o redibujado debe implementarlo el pipeline que lo consume.
- El repositorio figura con 0 descargas y 0 likes y un tamaño reportado de 0,0 GB en la API de Hugging Face; verificar que los pesos estén realmente subidos antes de integrarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-sieve
- Modelo de generación asociado (Solstice 62M): https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Perfil del autor en GitHub: https://github.com/thalismind
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
