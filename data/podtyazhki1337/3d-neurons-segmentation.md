# Podtyazhki1337/3d-neurons-segmentation

## Resumen

XSoma3D es un conjunto de modelos de segmentación de instancias de somas neuronales en pilas 3D de microscopía *label-free* (iluminación oblicua y contraste de gradiente Dodt, DGC) de cortes cerebrales de rata, ratón y humano. Los modelos los publica el autor Podtyazhki1337 en Hugging Face como artefactos entrenados del benchmark XSoma3D, acompañados de un preprint en bioRxiv (2026), un repositorio de código (`neuroseg`) y un dataset de 240 pilas anotadas alojado en Zenodo.

No es un modelo de lenguaje: es un paquete de redes de segmentación 3D entrenadas con varios frameworks (nnU-Net v2, U-Net 3D en Keras, StarDist3D, Cellpose 3, Cellpose-SAM y micro-SAM). Su relevancia radica en que aborda la segmentación de somas en microscopía sin marcaje fluorescente, un escenario donde los métodos clásicos suelen fallar, y en que evalúa la generalización entre especies (rata, ratón, humano) y entre dos modalidades ópticas.

El repositorio ocupa 40,9 GB e incluye checkpoints por combinación especie–modalidad y por conjuntos de entrenamiento combinados (pooled). La licencia es MIT y la librería declarada es Keras, aunque el pipeline principal de inferencia se distribuye a través del paquete `neuroseg`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Múltiples: nnU-Net v2 (3d_fullres), U-Net 3D (Keras), StarDist3D, Cellpose 3, Cellpose-SAM (cellpose 4) y micro-SAM (ViT-B fine-tuned) |
| Parametros totales | No disponible (depende de la arquitectura; no se publican cifras por checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión 3D; entrada en vóxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no es modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pth` (nnU-Net v2, micro-SAM), `.h5` (Keras, StarDist3D), checkpoints de Cellpose/Cellpose-SAM |
| Tamaño del repositorio | 40,9 GB |
| Entrada | Pilas TIFF (Z, Y, X); DGC 1 × 0,115 × 0,115 µm; oblicua 1 × 0,171 × 0,171 µm |
| Descargas / likes | 843 descargas, 0 likes |

## Arquitectura y entrenamiento

El repositorio agrupa seis familias de métodos de segmentación de instancias 3D. Para nnU-Net v2 se entrenan variantes `3d_fullres` (fold 0, `checkpoint_best.pth`) por cada conjunto especie–modalidad (`human_neurons_dodt`, `mice_neurons_dodt`, `rat_neurons_dodt`, `human_neurons_oblique`, `rat_neurons_oblique`, `mice_neurons_oblique`) y además conjuntos combinados (*pooled*): rata + ratón DGC (Dataset101), rata + ratón oblicua (102), todo DGC (103), toda oblicua (104), todos los datos (105) y humano DGC + oblicua (108). El entrenador `nnUNetTrainer_Comet` solo añade registro de experimentos sobre `nnUNetTrainer` estándar. También se entrenan U-Net 3D en Keras y StarDist3D, cada uno con y sin aumento de datos (`no_aug`/`light_aug`), y variantes de Cellpose 3, Cellpose-SAM (fine-tuning desde `cpsam`) y micro-SAM (fine-tuning de `vit_b_lm`).

El dataset XSoma3D consta de 240 pilas anotadas con partición train/val/test, procedentes de cortes cerebrales de rata, ratón y humano en dos modalidades de microscopía *label-free*. Los ajustes de entrenamiento se documentan en la Tabla Suplementaria S1 del manuscrito, y los de inferencia (post-procesado, escalado) en `neuroseg/registry.py`. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni detalles de funciones de pérdida o aumentos concretos.

## Capacidades

- Segmentación de instancias 3D de somas neuronales en pilas de microscopía *label-free* (DGC e iluminación oblicua).
- Inferencia por vóxel y etiquetado de instancias individuales, con post-procesado seleccionado sobre datos de validación.
- Modelos especializados por especie (rata, ratón, humano) y por modalidad óptica, además de modelos combinados (*pooled*) para generalización entre especies y modalidades.
- Diversidad de frameworks que permite integrar el método en pipelines existentes: nnU-Net v2, Keras, StarDist3D, Cellpose 3, Cellpose-SAM y micro-SAM.
- Paquete `neuroseg` con API de Python (`load_model`, `read_volume`, `predict`) y CLI (`python -m neuroseg.predict`).
- Reproducibilidad de resultados del test set mediante `neuroseg.reproduce` sobre los datos de Zenodo.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni agentes: es un modelo puramente de visión 3D.

## Casos de uso

- Segmentación automatizada de somas en neurociencia: uso directo de los checkpoints `rat_dgc`, `mice_dodt` o `human_oblique` sobre pilas TIFF para obtener etiquetas de instancias sin marcaje fluorescente, reduciendo artefactos de fotoblanqueo y toxicidad.
- Análisis morfométrico de densidad neuronal: a partir de las etiquetas 3D se pueden calcular volúmenes, densidades y distribución espacial de somas por capa, útil en estudios de degeneración o desarrollo.
- Generalización entre especies: los modelos *pooled* (Dataset101–105, 108) permiten aplicar un único checkpoint a datos de rata, ratón y humano en la misma modalidad, simplificando pipelines multi-especie.
- Comparación de modalidades ópticas: entrenar y evaluar modelos DGC frente a oblicua permite seleccionar el método y la modalidad más adecuados según el microscopio disponible.
- Integración en pipelines de imagen biomédica: el paquete `neuroseg` expone `load_model` y `predict`, de modo que puede encadenarse a procesos de normalización, registro y análisis posteriores en Python.
- Reproducción de experimentos: `neuroseg.download_data` y `neuroseg.reproduce` permiten replicar las cifras del manuscrito sobre el test set de Zenodo, útil para validación metodológica y revisión por pares.
- Benchmarking de métodos de segmentación: el repositorio ofrece seis familias de modelos sobre el mismo dataset, lo que permite comparar nnU-Net, StarDist, Cellpose y micro-SAM en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la Tabla Suplementaria S12 del manuscrito para los resultados de los conjuntos *pooled* y a la Tabla Suplementaria S1 para los ajustes de entrenamiento, pero las cifras no aparecen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de volúmenes 3D (Z, Y, X) con vóxeles de 0,115–0,171 µm en XY, el consumo depende del tamaño de la pila y del método; nnU-Net `3d_fullres` y micro-SAM (ViT-B) son los más exigentes.
- GPU recomendadas: no se especifican. Por el tipo de carga (inferencia 3D con redes convolucionales y ViT-B), son razonables GPU con 16–24 GB o más (RTX 4090, A100, H100), aunque no hay cifras publicadas que lo confirmen.
- Cabe en GPU de consumo: no disponible; depende del tamaño de la pila y del checkpoint.
- Opciones de despliegue: el pipeline oficial es el paquete `neuroseg` con entornos conda por framework (`environments/nnunet.yml`, un entorno por framework). Los checkpoints de nnU-Net v2 se cargan con nnU-Net estándar; los de Keras con TensorFlow/Keras; StarDist3D con su librería; Cellpose y Cellpose-SAM con cellpose; micro-SAM con su repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XSoma3D (este repo) | Paquete de segmentación 3D (nnU-Net, U-Net 3D, StarDist3D, Cellpose, Cellpose-SAM, micro-SAM) | No disponible | Pilas TIFF 3D, vóxel 0,115–0,171 µm XY | MIT | Hugging Face (40,9 GB), código en GitHub, dataset en Zenodo |
| nnU-Net v2 (vanilla) | Segmentación 3D genérica | No disponible | Volúmenes 3D | Apache 2.0 (según el proyecto original) | Público |
| Cellpose-SAM (`cpsam`) | Segmentación de instancias 2D/3D | No disponible | Imágenes 2D y pilas | Licencia del proyecto Cellpose (no verificada aquí) | Público |
| micro-SAM (`vit_b_lm`) | Segmentación con SAM adaptado a microscopía | ViT-B (no se detalla cifra) | Imágenes de microscopía | Licencia del proyecto micro-SAM (no verificada aquí) | Público |

La ventaja diferencial de XSoma3D es que ofrece checkpoints ajustados específicamente a somas neuronales en microscopía *label-free* de tres especies y dos modalidades, con un benchmark y dataset asociados. Los modelos base (nnU-Net, Cellpose-SAM, micro-SAM) son genéricos y no están especializados en este dominio.

## Limitaciones y advertencias

- Dominio muy restringido: solo somas neuronales en cortes cerebrales de rata, ratón y humano con DGC u oblicua; no se ha validado en otras especies, tejidos ni modalidades.
- Requiere respetar el tamaño de vóxel de la modalidad (DGC 1 × 0,115 × 0,115 µm; oblicua 1 × 0,171 × 0,171 µm); usar un modelo entrenado en la modalidad equivocada degrada el resultado.
- El repositorio pesa 40,9 GB, lo que complica su descarga y almacenamiento en entornos con recursos limitados.
- No se publican métricas de rendimiento en la información disponible, por lo que no es posible evaluar la calidad esperada sin consultar el preprint.
- Los modelos *pooled* pueden generalizar peor que los específicos por especie en datos de una sola especie; conviene validar ambos en el caso de uso concreto.
- Riesgo de alucinación de instancias (falsos positivos o fusiones de somas) no cuantificado en el material disponible; en producción conviene revisión humana o umbrales de confianza.
- Licencia MIT: permite uso comercial, pero el manuscrito y el dataset tienen sus propias condiciones de cita; se debe citar el preprint y el dataset de Zenodo.
- El autor del repositorio de Hugging Face (`Podtyazhki1337`) y los autores del preprint no coinciden en el nombre; conviene verificar la procedencia antes de uso en producción.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Podtyazhki1337/3d-neurons-segmentation
- Preprint (bioRxiv): https://doi.org/10.64898/2026.12.14.773853
- Código (inferencia, reproducción, entrenamiento): https://github.com/podtyazhki1337/3d-neurons-segmentation
- Dataset XSoma3D (Zenodo): https://doi.org/10.5281/zenodo.19812777
