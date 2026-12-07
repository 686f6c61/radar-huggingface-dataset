# Sanicee/POLAR-ReID

## Resumen

POLAR-ReID (Polar One-Hop Long-Horizon Anchored Test-Time Adaptation for Streaming Person Re-Identification) es un conjunto de checkpoints preentrenados para re-identificación de personas (person ReID) en régimen de streaming, es decir, adaptación en tiempo de test sobre flujos continuos de imágenes sin etiquetas. Lo desarrolla Sanicee (repositorio asociado en github.com/Sharizilla/POLAR-ReID) y está preparado para su publicación en IEEE TCSVT. El modelo no es un LLM ni un modelo generativo: es un sistema de visión por computador orientado a extraer embeddings de identidad de personas a partir de recortes de imagen.

El hub aloja cinco backbones principales y dos baselines opcionales. Los backbones principales son CLIP-ReID ViT-B/16 (dimensión de embedding 1280) entrenados sobre MSMT17, Market-1501 y PersonX, y ResNet-50-IBN-a entrenados 120 épocas (dimensión 2048) sobre MSMT17 y Market-1501. Los baselines opcionales son ResNet-50 BoT de 60 épocas sobre los mismos dos datasets. El repositorio pesa 1,7 GB en total.

La relevancia actual reside en el escenario de streaming ReID: en lugar de asumir un conjunto de galería estático, el modelo se adapta de forma continua a medida que llegan nuevas observaciones, usando una descomposición polar y un esquema de adaptación anclada de un solo paso (one-hop) con horizonte largo. La licencia es MIT, lo que facilita su uso tanto académico como comercial, aunque con las cautelas éticas propias de la biometría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos familias: CLIP-ReID ViT-B/16 y ResNet-50-IBN-a (CNN); baselines ResNet-50 BoT |
| Parametros totales | No disponible (no se publica el recuento; se indica dimensión de embedding y tamaño de checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (no se especifica safetensors ni GGUF) |

Dimensiones y tamaños de checkpoint por backbone:

| Backbone | Dimension embedding | Tamaño checkpoint | Dataset origen |
|---|---|---|---|
| CLIP-ReID ViT-B/16 | 1280 | 488 MiB | MSMT17 |
| CLIP-ReID ViT-B/16 | 1280 | 484 MiB | Market-1501 |
| CLIP-ReID ViT-B/16 | 1280 | 331 MiB | PersonX |
| ResNet-50-IBN-a 120ep | 2048 | 90 MiB | MSMT17 |
| ResNet-50-IBN-a 120ep | 2048 | 90 MiB | Market-1501 |
| ResNet-50 BoT 60ep (opcional) | 2048 | 90 MiB | MSMT17 |
| ResNet-50 BoT 60ep (opcional) | 2048 | 90 MiB | Market-1501 |

## Arquitectura y entrenamiento

El sistema combina dos familias de extractores de características. Por un lado, CLIP-ReID con backbone ViT-B/16, que aprovecha el preentrenamiento visión-lenguaje de CLIP y produce embeddings de 1280 dimensiones; por otro, una CNN ResNet-50-IBN-a entrenada durante 120 épocas que genera embeddings de 2048 dimensiones. El método POLAR aplica una descomposición polar sobre las representaciones y una adaptación en tiempo de test anclada de un solo paso con horizonte largo, pensada para flujos de streaming donde la distribución de identidades cambia con el tiempo. En la variante CNN se emplea Conv-LoRA sobre las capas Layer3 y Layer4 para la adaptación.

Los datos de entrenamiento son los benchmarks académicos estándar de ReID: Market-1501, MSMT17, CUHK03-NP y PersonX. DukeMTMC-reID se excluye explícitamente por motivos éticos y de privacidad. No se especifica en la información disponible el número de tokens ni la composición exacta de los datasets, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de visión). La innovación técnica destacable es el esquema de adaptación test-time en streaming con anclaje polar, junto con la integración de telemetría y diagnósticos ORPS que el repositorio permite ejecutar.

## Capacidades

- Extracción de embeddings de identidad de personas a partir de recortes de imagen (person ReID).
- Adaptación en tiempo de test sobre flujos continuos de imágenes sin etiquetas (streaming ReID).
- Dos familias de backbone intercambiables: ViT-B/16 basado en CLIP (1280-D) y ResNet-50-IBN-a (2048-D).
- Soporte de ablaciones, sensibilidad a bordes, robustez, eficiencia, plug-and-play y diagnósticos de telemetría mediante tareas del script de test.
- Evaluación sobre Market-1501, MSMT17, CUHK03-NP y PersonX.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de un LLM.
- No dispone de capacidades multilingües, visión generativa, audio ni modo thinking.

## Casos de uso

- Vigilancia con cámaras distribuidas: el modelo extrae embeddings de identidad de recortes de personas y permite reidentificar individuos entre cámaras, adaptándose en streaming a cambios de iluminación y ángulo sin reentrenamiento supervisado.
- Seguimiento de personas en vídeo largo: la adaptación test-time con horizonte largo permite mantener la coherencia de identidad a lo largo de secuencias extensas donde la apariencia varía gradualmente.
- Analítica de afluencia en retail: contar y seguir visitantes recurrentes entre cámaras de una tienda usando los embeddings de 1280-D de CLIP-ReID, con adaptación continua a la distribución cambiante de clientes.
- Investigación en adaptación de dominio: usar los checkpoints como base para experimentos de test-time adaptation con los scripts de ablación y robustez incluidos en el repositorio.
- Despliegue en dispositivos con recursos limitados: la variante ResNet-50-IBN-a (checkpoint de 90 MiB, 2048-D) es adecuada para entornos con poca memoria frente a la ViT-B/16 de ~488 MiB.
- Reproducción de resultados académicos: los scripts `prepare_datasets.py` y `run_test.py` permiten descargar checkpoints vía `huggingface_hub` y reproducir las tablas del paper (table1_clip, table3_cnn, table5_ablations, table6_robustness, table7_efficiency).
- Benchmarking de pipelines de ReID: comparar ViT-B/16 frente a ResNet-50-IBN-a y frente al baseline ResNet-50 BoT sobre los mismos datasets.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (mAP / R-1):

| Backbone | Dataset | Val mAP | Val R-1 |
|---|---|---|---|
| CLIP-ReID ViT-B/16 | MSMT17 | no disponible | no disponible |
| CLIP-ReID ViT-B/16 | Market-1501 | no disponible | no disponible |
| CLIP-ReID ViT-B/16 | PersonX | 90.09 | 96.14 |
| ResNet-50-IBN-a 120ep | MSMT17 | 43.20 | 71.71 |
| ResNet-50-IBN-a 120ep | Market-1501 | 51.30 | 83.88 |
| ResNet-50 BoT 60ep (opcional) | MSMT17 | 39.60 | 66.40 |
| ResNet-50 BoT 60ep (opcional) | Market-1501 | 71.87 | 87.44 |

No se han publicado en la información disponible resultados de benchmarks de streaming test-time adaptation ni comparaciones con otros métodos de la literatura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints van de 90 MiB (ResNet-50) a ~488 MiB (CLIP-ReID ViT-B/16), por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con CUDA compatible; el repositorio indica instalar PyTorch 2.5–2.9 con CUDA (se muestra el índice cu128). No se especifican modelos concretos como A100 o H100.
- Cabe en GPU de consumo: sí, dado el tamaño reducido de los checkpoints (90–488 MiB).
- Opciones de despliegue: PyTorch con los scripts del repositorio (`test/run_test.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Dim. embedding | Tamaño checkpoint | Licencia | Adaptación streaming |
|---|---|---|---|---|---|
| POLAR-ReID (CLIP-ReID) | ViT-B/16 | 1280 | 331–488 MiB | MIT | Sí (test-time) |
| POLAR-ReID (ResNet-50-IBN-a) | ResNet-50-IBN-a | 2048 | 90 MiB | MIT | Sí (test-time) |
| POLAR-ReID (ResNet-50 BoT, opcional) | ResNet-50 | 2048 | 90 MiB | MIT | Sí (test-time) |

No se dispone en la información proporcionada de datos de otros modelos de ReID comparables (por ejemplo, TransReID, OSNet o FastReID) para establecer una comparación cuantitativa; se indica "no disponible".

## Limitaciones y advertencias

- Modelo de biometría: la reidentificación de personas tiene implicaciones de privacidad; su uso debe cumplir la normativa aplicable (RGPD en la UE) y contar con base legal para el tratamiento de datos biométricos.
- Sesgos conocidos: no se documentan en la información disponible; los datasets académicos de ReID presentan sesgos demográficos y de escenario que pueden trasladarse al modelo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos/negativos en la coincidencia de identidades, especialmente en condiciones de baja calidad de imagen.
- Limitaciones de contexto o idioma: no aplica idioma; el rendimiento depende del dominio visual (cámaras, iluminación, resolución) y de la similitud entre el dataset de entrenamiento y el de despliegue.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero debe respetarse la normativa de protección de datos y las condiciones de uso de los datasets originales.
- Caveat para producción: el repositorio excluye DukeMTMC-reID por motivos éticos; conviene revisar la procedencia y los permisos de los datos de despliegue.
- Los resultados de streaming test-time adaptation no se han publicado en la información disponible, por lo que el rendimiento en producción frente a los valores de validación estática es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/Sanicee/POLAR-ReID
- Repositorio de código, configuraciones, logs y figuras: https://github.com/Sharizilla/POLAR-ReID
- Paper: preparado para IEEE TCSVT (no se proporciona enlace directo en la información disponible)
