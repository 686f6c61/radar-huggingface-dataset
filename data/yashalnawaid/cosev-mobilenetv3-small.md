# yashalnawaid/cosev-mobilenetv3-small

## Resumen

CoSEV cotton-leaf condition classifier es un modelo de clasificación de imágenes basado en MobileNetV3-Small, adaptado mediante transfer learning desde pesos preentrenados en ImageNet para clasificar hojas de algodón en siete categorías definidas por el dataset CoSEV. Lo publica el autor yashalnawaid como demostración académica dentro de un experimento de validación cruzada agrupada de tres folds, y el checkpoint publicado corresponde concretamente al fold 0 con semilla 42. No se trata de un modelo de propósito general, sino de un artefacto de investigación ligado a un dataset concreto.

El modelo resuelve un problema acotado: la clasificación de condiciones foliares en algodón a partir de imágenes RGB de 224 píxeles, con un backbone convolucional ligero de aproximadamente 1,53 millones de parámetros y un checkpoint PyTorch de 6,22 MB. Su relevancia es limitada y experimental: sirve como referencia reproducible para comparar arquitecturas ligeras (MobileNetV3-Small frente a ResNet18) sobre el mismo protocolo de evaluación, no como herramienta de diagnóstico agronómico.

La información disponible es escasa en varios frentes: no se declara licencia del modelo, no se especifican idiomas (es un modelo de visión, por lo que la noción de idioma no aplica), no hay datos de benchmarks estándar y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta. La model card es inusualmente explícita sobre las limitaciones, lo que conviene tener en cuenta al evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN, MobileNetV3-Small (torchvision) con cabeza de clasificación fine-tuned |
| Parametros totales | Aproximadamente 1,53 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 224 px) |
| Tipos de cuantizacion | No disponible (se publica checkpoint PyTorch y grafo ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica / no disponible (clasificación de imágenes) |
| Licencia | No disponible (la model card indica que no debe inferirse del dataset, que es CC BY 4.0) |
| Formato de pesos | PyTorch (`finetune.pt`) y ONNX (`model.onnx`); también `config.json` y `export_verification.json` |

## Arquitectura y entrenamiento

La arquitectura es una MobileNetV3-Small preentrenada en ImageNet y adaptada a siete clases del dataset CoSEV. El entrenamiento parte de 485 imágenes preparadas, agrupadas en 405 grupos conservadores, con redimensionado a 224 px en RGB con padding que preserva la relación de aspecto y normalización de ImageNet. Se usa AdamW con entropía cruzada ponderada, batch de 16 sobre Apple M1 Pro con backend MPS, hasta 10 épocas con el backbone congelado (solo cabeza) y 40 épocas de fine-tuning completo, con early stopping tras siete épocas sin mejora en macro-F1 de validación y semilla 42.

El protocolo es de validación cruzada agrupada de tres folds, con validación agrupada separada y selección de checkpoint basada en validación. La model card advierte que el checkpoint publicado (fold 0, semilla 42) no es el de mejor rendimiento en el test externo ni está entrenado con las 485 imágenes retenidas. No se documentan innovaciones técnicas destacables más allá del transfer learning estándar y la exportación a ONNX con verificación de equivalencia numérica sobre entradas preprocesadas de forma idéntica.

## Capacidades

- Clasificación de imágenes de hojas de algodón en siete categorías definidas por el dataset CoSEV.
- Inferencia en PyTorch (checkpoint `finetune.pt`) y en ONNX (`model.onnx`), con verificación de equivalencia numérica entre ambos grafos.
- Preprocesado documentado en `config.json` (orden de categorías y constantes de preprocesamiento).
- Script de predicción por imagen (`predict_image.py`).
- Demo en navegador (Hugging Face Spaces) que no requiere instalación de Python.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni visión general; es un clasificador cerrado de siete clases.
- No dispone de mecanismo verificado de rechazo de imágenes desconocidas ni de calibración de confianza.

## Casos de uso

- Demostración académica de clasificación de condiciones foliares: el modelo sirve para ilustrar un pipeline completo de transfer learning ligero sobre un dataset agronómico concreto, con scripts de preparación, entrenamiento y evaluación reproducibles.
- Comparación de arquitecturas ligeras: permite contrastar MobileNetV3-Small frente a ResNet18 bajo el mismo protocolo de folds agrupados (84,95 % frente a 82,89 % de accuracy), útil en trabajos de selección de backbone para visión embebida.
- Prototipado de clasificadores en dispositivos con recursos limitados: con 1,53 M de parámetros y 6,22 MB de checkpoint, es adecuado para experimentar con despliegue en entornos de baja capacidad, aunque sin validación de campo.
- Investigación sobre agrupamiento de datos y fuga de información: el uso de 405 grupos conservadores a partir de 485 imágenes es un ejemplo práctico de cómo estructurar folds agrupados para evitar fugas entre imágenes relacionadas.
- Evaluación de exportación a ONNX: el par `model.onnx` más `export_verification.json` sirve para estudiar la equivalencia numérica entre un checkpoint PyTorch y su grafo exportado en un caso real.
- Docencia y talleres de visión por computador: el repositorio incluye scripts de preparación de datos, entrenamiento y predicción, lo que facilita usarlo como material didáctico reproducible con Python 3.12.
- No es adecuado para diagnóstico agronómico real, recomendación de tratamiento ni despliegue en producción agrícola, según las propias advertencias del autor.

## Benchmarks y rendimiento

Los únicos datos publicados son los del experimento de tres folds agrupados sobre 485 predicciones out-of-fold, no una prueba externa del checkpoint individual publicado.

| Metrica | MobileNetV3-Small | ResNet18 |
|---|---|---|
| Accuracy (out-of-fold, 3 folds) | 84,95 % | 82,89 % |
| Macro-F1 medio por fold | 0,7768 (SD 0,0093) | 0,7200 |
| Macro-F1 agrupado (pooled) | 0,7778 | No disponible |
| F1 de la triple combinación (pooled) | 0,311 | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni tiene sentido aplicarlos a un clasificador de imágenes de siete clases.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas de MB para el modelo en FP32 (1,53 M de parámetros, 6,22 MB de checkpoint); no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento original se realizó en Apple M1 Pro con MPS, y los scripts admiten CUDA o CPU.
- Cabe en cualquier GPU consumer y también en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch (`predict_image.py`), ONNX Runtime para el grafo exportado y la demo en navegador de Hugging Face Spaces.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoSEV MobileNetV3-Small (este) | ~1,53 M | Imagen 224 px, 7 clases | 84,95 % accuracy out-of-fold; macro-F1 0,7778 | No disponible | Hugging Face, 0 descargas |
| ResNet18 (comparación del mismo autor) | No disponible en la ficha | Imagen 224 px, mismas 7 clases | 82,89 % accuracy; macro-F1 medio 0,7200 | No disponible | Solo como referencia en la model card |
| Otros clasificadores de hojas de algodón | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas externas de la misma categoría más allá de la comparación interna con ResNet18 que reporta el autor.

## Limitaciones y advertencias

- No es un diagnóstico confirmado ni una recomendación de tratamiento; la model card lo califica como demostración académica.
- No hay mecanismo verificado de rechazo de imágenes desconocidas ni calibración de confianza, por lo que las predicciones sobre imágenes fuera de distribución no son fiables.
- El rendimiento en clases combinadas es desigual: el F1 agrupado de la triple combinación es 0,311, muy inferior a la media.
- El agrupamiento automático de imágenes no garantiza un muestreo independiente de fincas u hojas.
- El checkpoint publicado (fold 0, semilla 42) no es el de mejor rendimiento en test externo y no se entrenó con las 485 imágenes retenidas.
- No se declara licencia del modelo; la licencia CC BY 4.0 del dataset CoSEV no debe extrapolarse al modelo ni al código, y los pesos preentrenados de torchvision e ImageNet conservan sus propios términos.
- No se han realizado estudios de campo, con usuarios, de sesgos de género ni una evaluación de preparación para frameworks.
- Las imágenes del dataset no se redistribuyen en el repositorio, lo que condiciona la reproducibilidad sin la descarga original.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yashalnawaid/cosev-mobilenetv3-small
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/yashalnawaid/cotton-leaf-classifier
- Dataset CoSEV en Mendeley Data: https://data.mendeley.com/datasets/y7544ghy3y/1 (DOI 10.17632/y7544ghy3y.1)
