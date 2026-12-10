# yashalnawaid/cosev-mobilenetv3-small

## Resumen

CoSEV cotton-leaf condition classifier es un modelo de clasificación de imágenes basado en MobileNetV3-Small, adaptado mediante transfer learning desde pesos preentrenados en ImageNet para clasificar hojas de algodón en siete categorías definidas por el dataset CoSEV. Lo desarrolla el autor independiente yashalnawaid como demostración de investigación académica, no como producto listo para producción. El checkpoint publicado corresponde al fold 0 con semilla 42 de un experimento de validación cruzada agrupada de tres folds, y no representa el mejor resultado del conjunto.

El modelo resuelve una tarea acotada: clasificar imágenes de hojas de algodón según la condición definida por el dataset original CoSEV (Mendeley Data, DOI 10.17632/y7544ghy3y.1). Con aproximadamente 1,53 millones de parámetros y un checkpoint PyTorch de 6,22 MB, es deliberadamente ligero y puede ejecutarse en hardware modesto, incluido un navegador mediante el grafo ONNX exportado. Su relevancia es fundamentalmente metodológica: demuestra un flujo completo de preparación de datos, agrupación conservadora, validación cruzada agrupada y exportación a ONNX sobre un dataset agrícola pequeño.

La información disponible es limitada en varios aspectos clave. La licencia del modelo no está declarada explícitamente (la model card advierte que no debe inferirse de la licencia CC BY 4.0 del dataset), no se especifican idiomas soportados (es un modelo de visión, no de texto) y no hay resultados de benchmarks estándar publicados. Los datos de rendimiento proceden únicamente del experimento interno del autor sobre 485 predicciones out-of-fold.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (CNN, torchvision) con transfer learning desde ImageNet |
| Parámetros totales | ~1,53 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 px RGB) |
| Tipos de cuantización | no disponible (se publica checkpoint PyTorch y grafo ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | no disponible (la model card indica que no debe inferirse de la licencia CC BY 4.0 del dataset) |
| Formato de pesos | PyTorch (`finetune.pt`, 6,22 MB) y ONNX (`model.onnx`) |
| Número de clases | 7 categorías CoSEV |
| Resolución de entrada | 224 px, RGB, padding con preservación de aspecto, normalización ImageNet |
| Tamaño del repositorio | 0,0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV3-Small, una CNN ligera con bloques de convolución separable en profundidad y módulos de atención squeeze-and-excitation, tomada de torchvision con pesos preentrenados en ImageNet como inicialización. El entrenamiento se realizó en dos fases: hasta 10 épocas con el backbone congelado entrenando solo la cabeza de clasificación, seguidas de hasta 40 épocas de fine-tuning completo. Se usó AdamW, entropía cruzada ponderada por clase, batch de 16 y ejecución en Apple M1 Pro con backend MPS. Se aplicó early stopping tras siete épocas sin mejora en macro-F1 de validación, con semilla 42.

El dataset preparado contiene 485 imágenes agrupadas en 405 grupos conservadores, derivadas del dataset CoSEV original tras deduplicación, exclusión de conflictos conectados y agrupación conservadora. Se empleó validación cruzada agrupada de tres folds con validación separada y selección de checkpoint basada en validación. La innovación técnica destacable no está en la arquitectura sino en la metodología de evaluación: agrupación conservadora para evitar fuga de datos entre folds y exportación verificada numéricamente a ONNX (`export_verification.json` comprueba equivalencia en entradas idénticamente preprocesadas). No se documenta RLHF, DPO ni técnicas de decodificación (no aplican a clasificación).

## Capacidades

- Clasificación de imágenes de hojas de algodón en 7 categorías definidas por el dataset CoSEV.
- Inferencia en CPU, GPU (CUDA) o Apple MPS, con checkpoint PyTorch o grafo ONNX.
- Ejecución en navegador mediante el demo de Hugging Face Spaces (ONNX).
- Preprocesamiento integrado documentado en `config.json` (orden de categorías y constantes de preprocesamiento).
- Exportación ONNX con verificación de equivalencia numérica frente al modelo PyTorch.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador de imágenes).
- No tiene capacidades multilingües, de generación de texto, visión general, audio ni modo thinking.

## Casos de uso

- Demostración académica de pipeline de clasificación agrícola: sirve para ilustrar un flujo completo de preparación de datos, validación cruzada agrupada y exportación ONNX en cursos o publicaciones metodológicas, gracias a que los scripts de entrenamiento y evaluación están incluidos en el repositorio.
- Prototipado rápido en navegador: el grafo ONNX y el Space asociado permiten probar la clasificación de una hoja sin instalar Python, útil para validar la viabilidad de una interfaz de usuario antes de invertir en un modelo mayor.
- Baseline ligero para experimentos de agricultura de precisión: con 1,53 M de parámetros y 6,22 MB, sirve como referencia de bajo coste frente a la que comparar arquitecturas mayores (el autor ya compara con ResNet18) en tareas de clasificación de enfermedades foliares.
- Inferencia en dispositivos con recursos limitados: el tamaño reducido permite desplegarlo en CPU o en hardware embebido con ONNX Runtime, aunque la model card no reclama preparación para despliegue en campo.
- Investigación sobre fuga de datos en datasets agrícolas pequeños: la agrupación conservadora en 405 grupos sobre 485 imágenes es un ejemplo reproducible de cómo mitigar la fuga entre folds en datasets con imágenes correlacionadas.
- Evaluación comparativa de backbone ligeros: permite reproducir la comparación MobileNetV3-Small frente a ResNet18 publicada por el autor (84,95 % frente a 82,89 % de accuracy) en un entorno controlado con los mismos folds y semilla.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden del experimento interno del autor sobre 485 predicciones out-of-fold en validación cruzada agrupada de tres folds. No son un test externo fresco del checkpoint publicado.

| Métrica | MobileNetV3-Small | ResNet18 |
|---|---|---|
| Accuracy (out-of-fold, 485 imágenes) | 84,95 % | 82,89 % |
| Macro-F1 medio por fold | 0,7768 (SD 0,0093) | 0,7200 |
| Macro-F1 agrupado (pooled) | 0,7778 | no disponible |
| F1 agrupado clase triple-combinación | 0,311 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un clasificador de imágenes de dominio específico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el checkpoint PyTorch ocupa 6,22 MB y el grafo ONNX es de tamaño similar, por lo que cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: no se requieren GPU dedicadas; el autor entrenó en Apple M1 Pro con MPS. Para inferencia basta CPU, y para lotes grandes cualquier GPU consumer moderna (RTX 3060 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna, y también en CPU.
- Opciones de despliegue: PyTorch (`predict_image.py`), ONNX Runtime, Hugging Face Spaces (demo en navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible en la información proporcionada; por el tamaño del modelo (1,53 M de parámetros) se espera latencia de milisegundos por imagen en CPU moderna, pero el autor no publica medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoSEV MobileNetV3-Small (este) | ~1,53 M | 224 px RGB | 84,95 % accuracy OOF; macro-F1 0,7778 | no disponible | Hugging Face (26 descargas) |
| ResNet18 (comparación del autor) | ~11,7 M | 224 px RGB | 82,89 % accuracy OOF; macro-F1 0,7200 | pesos torchvision con términos originales | torchvision |
| Otros clasificadores de hojas de algodón | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con ResNet18, que el propio autor incluye en el experimento. No se dispone de datos sobre otros clasificadores específicos de condiciones de hojas de algodón en la información proporcionada.

## Limitaciones y advertencias

- No es un diagnóstico confirmado ni una recomendación de tratamiento; la model card lo restringe explícitamente a demostración académica.
- No hay rechazo verificado de imágenes desconocidas ni calibración de confianza: el modelo puede asignar una de las 7 clases a cualquier imagen de entrada.
- Rendimiento desigual por clase: el F1 agrupado de la clase triple-combinación es 0,311, muy inferior a la media.
- El checkpoint publicado es el fold 0 con semilla 42, no el mejor del experimento, y no está entrenado con las 485 imágenes completas.
- La agrupación automática de imágenes no garantiza un muestreo independiente de granjas u hojas.
- No se ha realizado despliegue en campo, estudio de usuarios ni evaluación de resultados por género; el autor lo declara como trabajo futuro.
- Licencia del modelo no declarada: no puede asumirse uso comercial libre; la licencia CC BY 4.0 del dataset CoSEV no se extiende automáticamente al modelo ni al código.
- Los pesos preentrenados de torchvision y el dataset ImageNet conservan sus términos originales.
- Sesgos conocidos: no documentados explícitamente, pero al derivar de un dataset pequeño (485 imágenes, 7 clases) es probable un sesgo hacia las condiciones mejor representadas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea con alta confianza en imágenes fuera de distribución.
- Limitaciones de idioma: no aplica (modelo de visión); las etiquetas de clase están en el orden definido en `config.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yashalnawaid/cosev-mobilenetv3-small
- Dataset preparado: https://huggingface.co/datasets/yashalnawaid/cosev-cotton-leaf-clean
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/yashalnawaid/cotton-leaf-classifier
- Dataset original CoSEV (Mendeley Data): https://data.mendeley.com/datasets/y7544ghy3y/1
- DOI del dataset CoSEV: 10.17632/y7544ghy3y.1
