# Podtyazhki1337/3d-neurons-segmentation

## Resumen

El repositorio `Podtyazhki1337/3d-neurons-segmentation` contiene los modelos entrenados del benchmark XSoma3D, un conjunto de modelos de segmentación de instancias de somas neuronales en volumen (pilas TIFF 3D) adquiridas con microscopia sin marcaje (iluminación oblicua y Dodt gradient contrast, DGC) en cortes cerebrales de rata, ratón y humano. No es un modelo generativo de lenguaje, sino un paquete de checkpoints de visión por computador biomédica que cubre seis familias de arquitecturas: nnU-Net v2 (3D fullres), 3D U-Net en Keras, StarDist3D, Cellpose 3, Cellpose-SAM (Cellpose 4) y micro-SAM con ViT-B fine-tuneado.

Su relevancia radica en que permite segmentar somas neuronales en datos de microscopia sin marcaje, lo que evita el uso de fluoróforos y simplifica la preparación de tejido, y en que el entrenamiento conjunto en varias especies y modalidades (conjuntos agrupados 101-105 y 108) demuestra generalización cruzada entre especies. El repositorio ocupa 40,9 GB y agrupa decenas de checkpoints con sus ajustes de inferencia documentados en el código de acompañamiento (`neuroseg`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Múltiple: nnU-Net v2 (3D fullres), 3D U-Net (Keras), StarDist3D, Cellpose 3, Cellpose-SAM (ViT, Cellpose 4), micro-SAM (ViT-B `vit_b_lm`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de segmentación de imagen 3D); entrada en pilas TIFF (Z, Y, X) |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento: `.pth`, `.h5`, `.pt`) |
| Idiomas soportados | no aplica (modelos de visión) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`, `.pt`), Keras/HDF5 (`.h5`), TensorFlow (`best.weights.h5`), más `thresholds.json` en StarDist3D |
| Resolucion de entrada | DGC: 1 × 0,115 × 0,115 µm; oblicua: 1 × 0,171 × 0,171 µm |
| Tamaño del repositorio | 40,9 GB |

## Arquitectura y entrenamiento

El repositorio reúne implementaciones heterogéneas en lugar de una única red. Por un lado, nnU-Net v2 en configuración `3d_fullres` (fold 0, `checkpoint_best.pth`) con el trainer `nnUNetTrainer_Comet`, que solo añade registro de experimentos sobre `nnUNetTrainer` estándar. Por otro, un 3D U-Net en Keras, StarDist3D con umbrales calibrados en validación, Cellpose 3, Cellpose-SAM fine-tuneado desde `cpsam` y micro-SAM fine-tuneado desde `vit_b_lm`. Cada familia se entrena en dos variantes (sin aumento de datos y con aumento ligero) y en dos regímenes: por conjunto especie-modalidad (`human_neurons_dodt`, `mice_neurons_dodt`, `rat_neurons_dodt`, `human_neurons_oblique`, `rat_neurons_oblique`, `mice_neurons_oblique`) y agrupados (rat+mouse DGC, rat+mouse oblicua, todo DGC, toda oblicua, todos los datos, humano DGC+oblicua).

Los datos provienen del dataset XSoma3D, con 240 pilas anotadas y partición train/val/test publicada en Zenodo. El preprocesado de inferencia (normalización, red y post-procesado seleccionado en validación) está codificado en `neuroseg/registry.py`; los hiperparámetros de entrenamiento se detallan en la Tabla Suplementaria S1 del manuscrito. No se indica en la información disponible el número de tokens, el uso de RLHF/DPO ni innovaciones como decodificación especulativa, por tratarse de modelos de segmentación y no de modelos de lenguaje.

## Capacidades

- Segmentación de instancias 3D de somas neuronales en pilas TIFF (Z, Y, X).
- Funcionamiento en microscopia sin marcaje: iluminación oblicua y Dodt gradient contrast (DGC).
- Generalización entre especies: modelos entrenados en rata, ratón y humano, además de modelos agrupados que combinan especies y modalidades.
- Seis familias de métodos comparables bajo un mismo pipeline de evaluación, lo que permite elegir el compromiso precisión/coste computacional.
- Variantes con y sin aumento de datos para analizar robustez.
- Post-procesado y umbrales calibrados en validación (por ejemplo, `thresholds.json` en StarDist3D).
- Entrada con tamaño de vóxel específico por modalidad, lo que exige remuestrear las imágenes al espaciado esperado.

## Casos de uso

- Segmentación de somas en cortes cerebrales de rata con DGC: usar `nnunet` con el modelo `rat_dgc` sobre pilas a 1 × 0,115 × 0,115 µm para obtener etiquetas de instancia listas para conteo y morfometría.
- Análisis morfológico de neuronas humanas en iluminación oblicua: `cellpose_sam` con `human_oblique` ofrece una alternativa basada en ViT fine-tuneado cuando se busca mayor tolerancia a variaciones de contraste.
- Estudios comparativos entre especies: los modelos agrupados (por ejemplo, Dataset105 con todos los datos) permiten aplicar un único modelo a pilas de rata, ratón y humano y evaluar la generalización cruzada.
- Reproducción de resultados del manuscrito: el comando `neuroseg.reproduce` descarga el dataset de Zenodo y ejecuta la evaluación sobre el split de test, útil para validar pipelines antes de usarlos en datos propios.
- Integración en pipelines de análisis de imagen: la API `load_model`/`read_volume` permite incrustar la segmentación en flujos automatizados de cuantificación neuronal.
- Selección de arquitectura según recursos: comparar nnU-Net v2, StarDist3D y Cellpose-SAM sobre el mismo volumen para decidir qué método se despliega en un servidor con GPU limitada.
- Anotación asistida: generar máscaras iniciales con un modelo rápido (3D U-Net o Cellpose) y corregirlas manualmente para construir nuevos conjuntos etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la Tabla Suplementaria S12 del manuscrito para los resultados de los conjuntos agrupados y al comando `neuroseg.reproduce` para reproducir las métricas del test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del método y del tamaño de la pila. nnU-Net 3D fullres y los modelos basados en ViT (Cellpose-SAM, micro-SAM) son los más exigentes.
- GPU recomendadas: no disponibles en la información proporcionada; por el tipo de modelos (3D fullres y ViT-B) se espera que requieran GPU con memoria suficiente para volúmenes 3D completos o troceados.
- Cabe en GPU de consumo: no disponible; los modelos 3D U-Net y StarDist3D son los candidatos más ligeros, pero no se especifican requisitos.
- Opciones de despliegue: paquete `neuroseg` del repositorio de código, con entornos conda separados por framework (`environments/nnunet.yml` y equivalentes); inferencia vía `python -m neuroseg.predict` o API Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| XSoma3D (este repositorio) | Conjunto de 6 familias (nnU-Net v2, 3D U-Net, StarDist3D, Cellpose 3/4, micro-SAM) | Pilas TIFF 3D, DGC y oblicua | MIT | Hugging Face + código en GitHub |
| nnU-Net v2 (original) | Segmentación biomédica 3D genérica | Volúmenes 3D | Apache 2.0 (según distribución original) | Repositorio oficial |
| StarDist3D (original) | Segmentación de instancias basada en estrellas convexas | Volúmenes 3D | BSD-3-Clause (según distribución original) | Repositorio oficial |
| Cellpose / Cellpose-SAM | Segmentación de células y núcleos 2D/3D | Imágenes 2D y pilas | BSD-3-Clause (según distribución original) | Repositorio oficial |

La comparativa se limita a las familias de métodos que el propio repositorio reimplementa y fine-tunea; no se dispone de métricas comparativas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Los modelos están especializados en somas neuronales de cortes cerebrales de rata, ratón y humano; su uso en otras especies, tejidos o modalidades no está validado.
- La entrada debe respetar el tamaño de vóxel de la modalidad (DGC 1 × 0,115 × 0,115 µm; oblicua 1 × 0,171 × 0,171 µm); no remuestrear puede degradar la segmentación.
- Es necesario elegir un modelo entrenado en la misma modalidad que las imágenes; mezclar DGC y oblicua sin usar los modelos agrupados adecuados introduce error.
- No hay información sobre sesgos, tasas de alucinación (no aplica en segmentación, pero sí falsos positivos/negativos) ni métricas de robustez fuera del conjunto de test.
- El repositorio pesa 40,9 GB, lo que complica su descarga y almacenamiento en entornos limitados.
- La licencia MIT permite uso comercial, pero se recomienda citar el preprint y el dataset XSoma3D según indica el autor.
- Los modelos dependen de un pipeline de post-procesado específico (`neuroseg/registry.py`); usar los checkpoints fuera de ese pipeline puede alterar los resultados.
- No se especifican requisitos de hardware ni latencias, por lo que el dimensionamiento en producción debe medirse empíricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Podtyazhki1337/3d-neurons-segmentation
- Código (inferencia, reproducción, entrenamiento): https://github.com/podtyazhki1337/3d-neurons-segmentation
- Preprint (bioRxiv): https://doi.org/10.64898/2026.12.14.773853
- Dataset XSoma3D (Zenodo): https://doi.org/10.5281/zenodo.19812777
