# upennpatchlab/mtl_blockface_nnunet

## Resumen

El modelo `upennpatchlab/mtl_blockface_nnunet` es un segmentador de imágenes biomédicas desarrollado por el PATCH lab de la Universidad de Pensilvania. Concretamente, se trata de una red nnU-Net v2 entrenada para segmentar materia gris y materia blanca en fotografías de bloques de tejido (blockface) del lóbulo temporal medial humano, tomadas durante el seccionamiento seriado de muestras ex vivo. No es un modelo de lenguaje: es un modelo de visión por computador especializado en una única tarea de segmentación semántica de tres clases (fondo, materia gris, materia blanca).

El modelo resuelve un problema muy concreto dentro de los flujos de neurociencia e histología: automatizar la anotación de las fotografías que se capturan al cortar bloques de tejido cerebral, un paso previo necesario para reconstruir volúmenes tridimensionales y mapear la carga de ovillos neurofibrilares en estudios de enfermedad de Alzheimer. Sustituye o asiste la segmentación manual que, de otro modo, requeriría horas de trabajo experto sobre cientos de cortes.

Es relevante por su carácter de infraestructura reproducible: se publica con las cinco particiones de validación cruzada, con la configuración 2D exacta de nnU-Net y con un pipeline de uso documentado (script `tau_recon_scripts` y su imagen Docker). Su tamaño de repositorio (2,4 GB) corresponde a los cinco checkpoints de fold más los ficheros de configuración y logs, no a un modelo de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, configuración `2d`, trainer `nnUNetTrainer_100epochs` (U-Net 2D con preprocesamiento y aumento de datos autoconfigurados) |
| Parámetros totales | no disponible (no se publica el recuento en la model card) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen; entrada RGB de aproximadamente 2592 × 3888 píxeles) |
| Tipos de cuantización | no disponible (checkpoints en formato nativo de nnU-Net; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de visión; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch, checkpoints `checkpoint_final.pth` por fold), más `dataset.json`, `plans.json` y `dataset_fingerprint.json` |

## Arquitectura y entrenamiento

La arquitectura es nnU-Net v2 en su configuración 2D, un framework de segmentación biomédica que autoconfigura el pipeline (normalización, resolución de parche, aumento de datos, función de pérdida y esquema de entrenamiento) a partir de las propiedades estadísticas del dataset. El entrenamiento emplea el trainer `nnUNetTrainer_100epochs`, es decir, 100 épocas, y la entrada es una fotografía RGB de tres canales (R, G, B) en formato PNG, con un tamaño aproximado de 2592 × 3888 píxeles. La salida son tres etiquetas: 0 = fondo, 1 = materia gris, 2 = materia blanca.

Los datos de entrenamiento son 90 imágenes blockface segmentadas manualmente, recogidas en el dataset interno `Dataset005_Blockface_Fixed`. Las anotaciones manuales fueron realizadas por Theodore Kaiser (Department of Biology, Universidad de Pensilvania) bajo supervisión de Amanda Denning, y el entrenamiento del modelo corrió a cargo de Amanda Denning, ambos en el PATCH lab. Se empleó validación cruzada de 5 particiones y el repositorio incluye los cinco folds (`fold_0` a `fold_4`). No se documenta el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un modelo de segmentación. La innovación técnica es la propia del framework nnU-Net: configuración automática del pipeline sin intervención manual y un esquema de entrenamiento reproducible.

## Capacidades

- Segmentación semántica de tres clases (fondo, materia gris, materia blanca) en fotografías blockface de bloques de tejido del lóbulo temporal medial humano.
- Procesamiento de imágenes RGB de alta resolución (aproximadamente 2592 × 3888 píxeles) en formato PNG o JPEG.
- Inferencia con validación cruzada de 5 folds, lo que permite generar predicciones con ensemble de los cinco modelos.
- Integración en pipelines automatizados mediante el script `nnunet_slide/run_nnunet.py` del repositorio `tau_recon_scripts`, que descarga el modelo desde Hugging Face y segmenta imágenes almacenadas en Google Cloud Storage.
- Distribución como imagen Docker dentro del pipeline `tau_recon_scripts`.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, capacidades multilingües ni modos de pensamiento: es exclusivamente un modelo de segmentación de imagen.

## Casos de uso

- Reconstrucción volumétrica de especímenes del lóbulo temporal medial: el modelo segmenta cada fotografía blockface para obtener máscaras de materia gris y blanca que alimentan la reconstrucción 3D del bloque de tejido, un paso necesario para mapear la carga de ovillos neurofibrilares.
- Mapeo de patología en estudios de Alzheimer: al automatizar la delimitación de materia gris y blanca en cortes seriados, permite correlacionar la carga de ovillos neurofibrilares con regiones anatómicas concretas a lo largo de todo el volumen del espécimen.
- Aceleración de flujos histológicos: sustituye la segmentación manual de cientos de fotografías blockface por inferencia automática con los cinco folds, reduciendo el tiempo de anotación experta.
- Procesamiento por lotes en la nube: mediante `tau_recon_scripts` y su imagen Docker, el modelo puede desplegarse en un pipeline que descarga imágenes JPEG de Google Cloud Storage, las segmenta y devuelve las máscaras, lo que facilita el procesamiento de cohortes completas.
- Control de calidad de seccionamiento: las máscaras predichas permiten detectar cortes con artefactos o desalineaciones al comparar la proporción de materia gris y blanca esperada frente a la predicha.
- Docencia y validación metodológica: al publicarse con los cinco folds y las métricas de validación, sirve como referencia reproducible para comparar nuevas aproximaciones de segmentación blockface en neuroimagen.
- Integración en pipelines de investigación clínica: el modelo puede incorporarse como etapa de preprocesamiento en estudios que requieran registro entre fotografías blockface e imágenes de resonancia magnética ex vivo.

## Benchmarks y rendimiento

La model card reporta el Dice de validación medio (promedio de materia gris y materia blanca) para cada fold de validación cruzada, según los resultados de nnU-Net:

| Fold | Dice de validación medio (GM + WM) |
|---|---|
| fold_0 | 0,690 |
| fold_1 | 0,870 |
| fold_2 | 0,925 |
| fold_3 | 0,887 |
| fold_4 | 0,887 |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos de segmentación blockface, ni métricas desagregadas por clase (Dice de materia gris y de materia blanca por separado).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Al tratarse de una U-Net 2D con parches de tamaño moderado, la huella de memoria es muy inferior a la de un modelo de lenguaje; una GPU consumer de 8-12 GB debería ser suficiente para la inferencia 2D estándar de nnU-Net, aunque este dato no está confirmado por el autor.
- GPU recomendadas: cualquier GPU NVIDIA compatible con PyTorch y CUDA; para procesar lotes grandes de imágenes de alta resolución conviene una GPU con al menos 16 GB (por ejemplo, RTX 4090, A100 o H100), si bien no se documenta una recomendación oficial.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más, dado el carácter 2D del modelo; no confirmado por el autor.
- Opciones de despliegue: nnU-Net v2 (`pip install nnunetv2`) mediante `nnUNetv2_predict_from_modelfolder`; pipeline `tau_recon_scripts` con su script `run_nnunet.py`; imagen Docker del mismo repositorio. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de segmentación blockface en la documentación proporcionada. Como referencia de categoría, cabría comparar con otras configuraciones de nnU-Net (2D, 3D fullres, 3D cascade) o con segmentadores genéricos de imágenes biomédicas, pero no se aportan datos de rendimiento de alternativas, por lo que la comparativa cuantitativa se considera no disponible.

| Modelo | Arquitectura | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mtl_blockface_nnunet | nnU-Net v2 2D | Imagen RGB ~2592 × 3888 | Dice medio 0,690-0,925 según fold | MIT | Hugging Face |
| Alternativas de segmentación blockface | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con 90 imágenes blockface de especímenes del lóbulo temporal medial humano del dataset `Dataset005_Blockface_Fixed`; su generalización a otros tejidos, otras tinciones, otros protocolos de seccionamiento u otros escáneres no está validada.
- El fold_0 presenta un Dice notablemente inferior (0,690) al resto (0,870-0,925), lo que sugiere variabilidad entre particiones y posibles casos atípicos en el conjunto de validación; conviene usar el ensemble de los cinco folds en producción.
- Riesgo de degradación ante cambios de iluminación, balance de blancos, resolución o compresión JPEG de las fotografías blockface, ya que el modelo se entrenó con PNG de resolución concreta.
- No se documentan análisis de sesgo demográfico ni de equidad; al tratarse de muestras ex vivo de un estudio concreto, la representatividad de la cohorte de entrenamiento es limitada.
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural; cualquier expectativa de uso como modelo conversacional es inaplicable.
- La licencia MIT permite uso comercial, pero el modelo depende de nnU-Net v2 (licencia Apache 2.0) y de las citas académicas obligatorias de los papers de Yushkevich et al. (2021) e Isensee et al. (2021); se recomienda citarlos en cualquier publicación derivada.
- No se publican métricas desagregadas por clase ni curvas de aprendizaje, lo que dificulta evaluar el equilibrio entre la segmentación de materia gris y la de materia blanca.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente del rendimiento reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/upennpatchlab/mtl_blockface_nnunet
- Repositorio nnU-Net v2: https://github.com/MIC-DKFZ/nnUNet
- Pipeline `tau_recon_scripts`: https://github.com/pyushkevich/tau_recon_scripts
- Paper de referencia (Yushkevich et al., 2021, *Brain*): https://doi.org/10.1093/brain/awab262
- Paper de nnU-Net (Isensee et al., 2021, *Nature Methods*): https://doi.org/10.1038/s41592-020-01008-z
- Licencia MIT: https://opensource.org/licenses/MIT
