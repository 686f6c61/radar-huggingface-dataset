# pyxploiter/HandMvNet

## Resumen

HandMvNet es un modelo de visión por computador para la estimación de pose 3D de manos y la reconstrucción de malla a partir de entradas RGB multicámara calibradas. Lo desarrollan Muhammad Asad Ali, Nadia Robertini y Didier Stricker, y se publicó en las actas de VISAPP 2025 (20th International Joint Conference on Computer Vision, Imaging and Computer Graphics Theory and Applications). El repositorio de Hugging Face, publicado por el usuario pyxploiter, contiene únicamente los checkpoints de inferencia de los modelos base ResNet-50 descritos en la Tabla 1 del artículo, no el código de entrenamiento completo.

El modelo resuelve un problema clásico de reconstrucción 3D: recuperar las articulaciones y la malla de una mano a partir de varias vistas sincronizadas, aprovechando la calibración de las cámaras para fusionar información mediante atención cruzada multivista. Frente a enfoques monoculares, la fusión multivista permite resolver ambigüedades de profundidad y oclusiones, lo que se traduce en errores de articulación en el rango de 2 a 7 mm en los conjuntos de referencia (DexYCB-MV, MVHand y HO3D-MV), salvo en el split de test de HO3D-MV, donde el error se dispara a 21,4 mm.

La relevancia actual del paquete es acotada: se trata de un artefacto de reproducibilidad científica con cero descargas y cero likes en el momento de la consulta, orientado a investigadores que quieran replicar los resultados del artículo, no a un modelo de propósito general. La arquitectura concreta (más allá del backbone ResNet-50 y la fusión por atención cruzada) y los detalles de entrenamiento no se detallan en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 con fusión multivista por atención cruzada (según el título del artículo) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT (checkpoints); datasets y assets MANO con licencias propias |
| Formato de pesos | checkpoints Lightning `.ckpt` (355 tensores por checkpoint, `state_dict` de PyTorch) |

## Arquitectura y entrenamiento

La model card indica que se trata de modelos ResNet-50 "camera-aware" con fusión multivista mediante atención cruzada, según el título del artículo. El backbone se inicializa con TorchVision ResNet-50 en las configuraciones de release, aunque la evaluación no descarga pesos de TorchVision porque el checkpoint contiene el `state_dict` completo. La decodificación de malla depende de MANO (Romero, Tzionas y Black).

Los datos de entrenamiento corresponden a tres benchmarks multivista: DexYCB-MV (8 vistas; 25.812 frames de entrenamiento, 1.201 de validación y 4.737 de test), MVHand (4 vistas; 15.417 / 1.927 / 3.856) y HO3D-MV (5 vistas; 9.087 / 1.369 / 2.706, con `add_val_to_train: true`). No se especifica en la información disponible el número total de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo). Los checkpoints publicados son snapshots de inferencia: el estado del optimizador, callbacks, hiperparámetros y estado del trainer fueron eliminados, conservando nombres, dtypes, formas y bits de los tensores. El entorno de reproducción declarado es Python 3.8, PyTorch 2.0.1 y CUDA 11.7.

## Capacidades

- Estimación de pose 3D de mano: predicción de articulaciones 3D a partir de imágenes RGB multicámara calibradas.
- Reconstrucción de malla de mano: decodificación de vértices mediante MANO.
- Fusión multivista: integración de 4, 5 u 8 vistas según el checkpoint (MVHand, HO3D-MV y DexYCB-MV respectivamente).
- Conciencia de calibración de cámara: los modelos son "camera-aware", es decir, incorporan los parámetros extrínsecos e intrínsecos de las cámaras.
- Evaluación con métricas estándar: MPJPE relativo, PAJ, AUC de articulaciones, MPVPE relativo, PAV y AUC de vértices, con y sin alineamiento de Procrustes.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es un modelo puramente perceptivo de visión 3D.
- No se documentan capacidades de visión general (detección de objetos, segmentación, VQA) más allá de la pose de manos.

## Casos de uso

- Investigación en reconstrucción 3D de manos: reproducción de los resultados de la Tabla 1 del artículo con los checkpoints y configuraciones de evaluación incluidos, útil para validar pipelines propios frente a una referencia publicada.
- Teleoperación de robots con manos antropomórficas: el modelo proporciona articulaciones 3D en milímetros a partir de un rig multicámara, lo que permite mapear el movimiento humano a un efector final con precisión subcentimétrica en configuraciones controladas.
- Captura de movimiento para animación y VFX: reconstrucción de malla de mano cuadro a cuadro en estudios con varias cámaras calibradas, aprovechando la fusión multivista para reducir oclusiones.
- Evaluación comparativa de métodos de pose: servir como baseline ResNet-50 frente a arquitecturas más recientes en los conjuntos DexYCB-MV, MVHand y HO3D-MV.
- Análisis de interacción mano-objeto en entornos de manipulación: el conjunto DexYCB-MV está orientado a agarres, por lo que el checkpoint correspondiente es adecuado para estudiar la pose de la mano durante la sujeción de objetos.
- Docencia y formación en visión 3D: el paquete incluye manifiesto de artefactos con tamaños y SHA-256, configuraciones de replay y JSON de resultados, lo que facilita su uso como material didáctico reproducible.
- Validación de rigs de captura: comparar el error medido del modelo sobre datos propios con los valores de referencia para decidir si un montaje multicámara cumple los requisitos de precisión de una aplicación.

## Benchmarks y rendimiento

Resultados medidos en la evaluación de los checkpoints publicados (errores en milímetros; AUC con umbral de 20 mm en DexYCB-MV y MVHand, y 50 mm en HO3D-MV):

| Dataset | Split | MPJPErel | PAJ | AUCJ | MPVPErel | PAV | AUCV |
|---|---|---:|---:|---:|---:|---:|---:|
| DexYCB-MV | Validación | 6,018 | 3,272 | 0,711 | 6,864 | 3,863 | 0,667 |
| DexYCB-MV | Test | 6,726 | 4,079 | 0,674 | 7,189 | 4,518 | 0,650 |
| MVHand | Validación | 2,050 | 1,286 | 0,898 | 7,485 | 4,093 | 0,626 |
| MVHand | Test | 2,064 | 1,299 | 0,898 | 7,571 | 4,136 | 0,625 |
| HO3D-MV | Validación | 2,776 | 2,040 | 0,945 | 4,834 | 3,621 | 0,904 |
| HO3D-MV | Test | 21,411 | 10,877 | 0,589 | 20,149 | 10,146 | 0,611 |

Valores publicados en la Tabla 1 del artículo:

| Dataset | Fila | MPJPErel | PAJ | AUCJ | MPVPErel | PAV | AUCV |
|---|---:|---:|---:|---:|---:|---:|---:|
| DexYCB-MV | 6 | 6,73 | 4,08 | 0,67 | 7,19 | 4,52 | 0,65 |
| MVHand | 19 | 2,07 | 1,30 | 0,90 | 7,57 | 4,14 | 0,62 |
| HO3D-MV | 14 | 21,43 | 10,89 | 0,59 | 20,17 | 10,16 | 0,61 |

DexYCB-MV coincide con los valores impresos en el artículo hasta dos decimales en articulaciones y malla, aunque el artículo describe 25.387 / 1.412 / 4.951 frames de train/validación/test frente a los 25.812 / 1.201 / 4.737 del snapshot, por lo que la coincidencia es entre cohortes distintas. MVHand y HO3D-MV presentan pequeñas diferencias en test a la precisión impresa. La divergencia entre validación y test en HO3D-MV (2,776 mm frente a 21,411 mm de MPJPE relativo) es notable y conviene tenerla en cuenta al interpretar el rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de un backbone ResNet-50 con fusión multivista, la huella es moderada, pero el número de vistas (4 a 8) multiplica las activaciones y no se publica una cifra concreta.
- GPU recomendadas: no disponible. El entorno de reproducción declara CUDA 11.7 y "one evaluation device", sin especificar el modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada. Un ResNet-50 en FP32 probablemente cabe en GPUs de consumo con suficiente memoria, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: el paquete está pensado para ejecutarse con el script `src/eval.py` del repositorio de GitHub, con PyTorch 2.0.1 y Lightning. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. El título del artículo menciona "real-time", pero no se proporcionan medidas de latencia ni FPS en la información disponible.

## Comparativa con modelos similares

No se han publicado tablas comparativas con otros modelos en la información disponible. Como referencia de categoría, cabría comparar con otros métodos de estimación de pose 3D de mano multivista evaluados sobre DexYCB, MVHand y HO3D, pero la model card no incluye dichas comparaciones ni datos de parámetros, contexto o licencia de alternativas, por lo que no es posible elaborar una tabla rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Requiere entradas RGB multicámara calibradas: no funciona con una sola imagen ni con cámaras sin calibración, lo que restringe su despliegue a rigs específicos.
- Dependencia de MANO: la evaluación de malla necesita archivos MANO obtenidos por separado en `src/mano/`, con su propia licencia (no MIT) y condiciones de uso.
- Reproducibilidad condicionada: el paquete requiere implementaciones de loaders locales ("those loader implementations") que no se incluyen; los JSON de resultados se generaron desde un checkout con cambios locales en los loaders.
- Divergencia validación/test en HO3D-MV: el MPJPE relativo pasa de 2,776 mm a 21,411 mm, lo que sugiere sensibilidad al split o sobreajuste; no debe extrapolarse el rendimiento de validación a datos nuevos.
- Cohortes distintas entre artículo y snapshot: los recuentos de frames no coinciden, por lo que las comparaciones directas con la Tabla 1 deben tomarse con cautela.
- Licencia MIT solo para los checkpoints: los datasets de origen (DexYCB, MVHand, HO3D, POEM-v2) y los assets MANO conservan sus propios términos, que pueden limitar el uso comercial.
- Sin datos de sesgos, alucinación o rendimiento multilingüe: no aplicables en el sentido habitual, pero tampoco se documenta el sesgo demográfico o de tono de piel de los conjuntos de entrenamiento, relevante para aplicaciones reales.
- Artefacto de investigación con nula tracción: cero descargas y cero likes en el momento de la consulta; no hay evidencia de mantenimiento ni de soporte.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; cualquier uso generativo requeriría combinarlo con otro sistema.

## Enlaces

- Hugging Face: https://huggingface.co/pyxploiter/HandMvNet
- Artículo en arXiv: https://arxiv.org/abs/2608.20093
- PDF del artículo: https://arxiv.org/pdf/2608.20093
- Actas en SciTePress: https://www.scitepress.org/PublishedPapers/2025/131073/
- Código fuente público: https://github.com/pyxploiter/handmvnet/tree/aa08ed1c4aa0a600eea077f2589c79824a71f58d
- Benchmark DexYCB: https://dex-ycb.github.io/
- Dataset MVHand: https://github.com/ShichengChen/multiviewDataset
- Dataset HO-3D: https://github.com/shreyashampali/ho3d
- POEM-v2: https://github.com/JubSteven/POEM-v2
- Modelos TorchVision ResNet-50: https://docs.pytorch.org/vision/main/models.html
- Licencia MANO: https://mano.is.tue.mpg.de/license.html
