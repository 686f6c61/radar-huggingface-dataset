# thefynnbe/xsoma3d-nnunet-all-mixed

## Resumen

XSoma3D nnU-Net all-mixed es un modelo de segmentación de imágenes biomédicas 3D, no un modelo de lenguaje. Lo desarrolla el equipo de Miroslav Maiurov y Viktor Pál (HUN-REN Biological Research Centre, Szeged) junto con colaboradores de la Universidad de Szeged y la Universidad de Bolonia, y esta ficha concreta la empaqueta Fynn Beuttenmueller para el ecosistema bioimage.io. El modelo segmenta somas neuronales (cuerpos celulares) en pilas 3D de cortes de cerebro de rata, ratón y humano obtenidas con microscopía sin marcaje, concretamente con iluminación oblicua y contraste de gradiente Dodt.

La relevancia práctica es clara: la microscopía label-free permite registrar tejido neural sin tinciones ni fluorescencia, pero la segmentación automática de somas en esas imágenes es difícil por el bajo contraste y la variabilidad entre especies y modalidades. Este paquete entrena una única red nnU-Net v2 sobre los seis conjuntos del dataset XSoma3D y exporta los pesos a TorchScript y ONNX, de modo que puede ejecutarse desde Python o desde la CLI de bioimage.io sin reentrenar.

El repositorio pesa 0,6 GB, se distribuye bajo licencia MIT y está etiquetado como paquete generado por IA (empaquetado por Claude a petición de Fynn Beuttenmueller), sin revisión de los autores originales. Es un modelo de visión por computador para neurociencia, no un LLM, por lo que muchas de las filas de especificaciones típicas de un modelo de lenguaje no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2 (U-Net con configuración automática de preprocesado, entrenamiento e inferencia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes 3D) |
| Tipos de cuantizacion | no disponible; exportaciones TorchScript y ONNX |
| Idiomas soportados | en (metadatos del paquete) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`checkpoint_best.pth`), TorchScript y ONNX |
| Version del modelo | 1.0 |
| Formato bioimage.io | 0.5.16 |
| Dependencias | bioimageio.spec >= 0.5.16.0, bioimageio.core con soporte del flag `blockwise` |
| Modelo base | Podtyazhki1337/3d-neurons-segmentation (conjunto `Dataset105_XD_AllSpecies_Mixed`, fold 0) |
| Salidas | Probabilidad de soma e instancias (post-procesado original) |
| Modalidades de entrada | Iluminación oblicua y contraste de gradiente Dodt, cortes de cerebro de rata, ratón y humano |

## Arquitectura y entrenamiento

El modelo es una instancia de nnU-Net v2, el framework auto-configurable de segmentación biomédica publicado por Isensee et al. en Nature Methods (2021). nnU-Net deriva automáticamente la topología de la U-Net, el parche de entrenamiento, la normalización, la augmentación y la estrategia de inferencia a partir de las propiedades estadísticas del dataset, de modo que el usuario no fija hiperparámetros manualmente. En este caso se entrena sobre el conjunto `Dataset105_XD_AllSpecies_Mixed`, que agrupa las seis particiones del dataset XSoma3D (Pál, Maiurov et al., 2026), cubriendo rata, ratón y humano con las dos modalidades de microscopía label-free mencionadas.

El entrenamiento se realizó sobre la fold 0 y se seleccionó el checkpoint `checkpoint_best.pth`. El paquete incluye el post-procesado original para obtener etiquetas de instancia a partir de la probabilidad de soma, además de exportaciones TorchScript y ONNX para despliegue. No se dispone en la información proporcionada de detalles sobre número de volúmenes de entrenamiento, resolución de los parches, número de épocas ni composición exacta del dataset. El paper de XSoma3D aún no está publicado según la model card.

## Capacidades

- Segmentación semántica de somas neuronales en pilas 3D de microscopía label-free.
- Segmentación de instancias: produce etiquetas individuales por soma además de la probabilidad.
- Generalización entre especies: entrenado conjuntamente con datos de rata, ratón y humano.
- Generalización entre modalidades: cubre iluminación oblicua y contraste de gradiente Dodt.
- Inferencia en bloque (`blockwise`) para volúmenes grandes que no caben en memoria de una vez.
- Ejecución desde Python mediante `bioimageio.core.predict` o mediante la CLI de `bioimageio`.
- Exportación a TorchScript y ONNX para integración en pipelines propios.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Cuantificación de densidad neuronal en cortes de cerebro: contar somas por volumen en pilas 3D de microscopía label-free para comparar regiones o condiciones experimentales, aprovechando que el modelo cubre rata, ratón y humano con un único checkpoint.
- Análisis de morfología somática: extraer instancias individuales y calcular áreas, volúmenes o formas de los somas segmentados en estudios de citoarquitectura.
- Screening preclínico en roedores: procesar lotes de cortes de rata y ratón con iluminación oblicua o Dodt sin reentrenar, reduciendo el trabajo manual de anotación.
- Histología humana label-free: segmentar somas en tejido humano obtenido con las mismas modalidades, útil en estudios de neuropatología que evitan tinciones.
- Integración en pipelines de bioimage.io: cargar el paquete con `bioimageio.core` y encadenarlo con herramientas de análisis compatibles reportadas en los informes de compatibilidad de bioimage.io.
- Despliegue en producción con ONNX: exportar el modelo a ONNX e integrarlo en un servicio de inferencia propio para procesar volúmenes de forma batch.
- Validación cruzada de métodos: usar este nnU-Net como referencia frente a otros enfoques del benchmark XSoma3D, como el modelo StarDist3D del mismo autor para ratón y Dodt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo de XSoma3D (aún no publicado) y al repositorio `3d-neurons-segmentation` para los resultados del benchmark; no se incluyen métricas numéricas en el paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del tamaño de parche configurado por nnU-Net y del modo `blockwise`; los volúmenes 3D de microscopía suelen requerir procesado por bloques para caber en memoria.
- GPU recomendadas: no disponible en la información proporcionada. Al ser un modelo U-Net 3D, se beneficia de GPUs con memoria suficiente para parches 3D; tarjetas de consumo como RTX 3090 o RTX 4090 son habituales para este tipo de cargas, pero no hay confirmación del autor.
- Cabe en GPU de consumo: probablemente sí con inferencia en bloque, aunque no está confirmado.
- Opciones de despliegue: `bioimageio.core` (Python), CLI de `bioimageio`, TorchScript y ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Especies / modalidades | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thefynnbe/xsoma3d-nnunet-all-mixed | nnU-Net v2 | Rata, ratón, humano; oblicua y Dodt | PyTorch, TorchScript, ONNX, bioimage.io | MIT | Hugging Face |
| thefynnbe/xsoma3d-stardist3d-mice-dgc | StarDist3D | Ratón; Dodt | bioimage.io | no disponible en la información | Hugging Face |
| Podtyazhki1337/3d-neurons-segmentation | Modelos del benchmark XSoma3D | Según conjunto del benchmark | no disponible | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Paquete generado por IA y no revisado por los autores originales del modelo ni del dataset; conviene validar antes de usarlo en producción.
- No apto para uso diagnóstico.
- No validado para modalidades de imagen distintas de las del entrenamiento (iluminación oblicua y contraste de gradiente Dodt).
- Puede sufrir sesgos por protocolo de imagen, tipo celular y especie; la generalización a condiciones experimentales no vistas no está garantizada.
- Riesgo de sobreconfianza en las salidas: se recomienda validación en el dataset propio antes de extraer conclusiones.
- Requiere versiones específicas de `bioimageio.spec` (>= 0.5.16.0) y `bioimageio.core` con soporte del flag `blockwise`; en el momento de la subida, el formato 0.5.16 aún no estaba publicado.
- Solo metadatos en inglés; no es un modelo multilingüe ni de texto.
- Licencia MIT: permite uso comercial, pero sin garantías por parte de los autores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thefynnbe/xsoma3d-nnunet-all-mixed
- Modelo base: https://huggingface.co/Podtyazhki1337/3d-neurons-segmentation
- Modelo relacionado StarDist3D: https://huggingface.co/thefynnbe/xsoma3d-stardist3d-mice-dgc
- Repositorio de código: https://github.com/podtyazhki1337/3d-neurons-segmentation
- Dataset XSoma3D (Zenodo): https://www.doi.org/10.5281/zenodo.19812777
- Software XSoma3D (Zenodo): https://www.doi.org/10.5281/zenodo.24320772
- Paper nnU-Net: https://www.doi.org/10.1038/s41592-020-01008-z
- Informes de compatibilidad bioimage.io: https://bioimage-io.github.io/collection/latest/compatibility/#compatibility-by-resource
- Licencia MIT: https://spdx.org/licenses/MIT.html
