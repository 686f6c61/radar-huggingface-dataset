# tysirai/XRV-DenseNet121-NIH-CXR

## Resumen

XRV-DenseNet121-NIH-CXR es un modelo de clasificación multilabel de radiografías de tórax desarrollado por TysirAI como "rebuild" reproducible de los pesos DenseNet-121 de TorchXRayVision entrenados sobre el dataset NIH ChestX-ray14. El modelo recibe una imagen de radiografía de tórax y devuelve, para cada una de las K patologías del conjunto NIH, tanto probabilidades (`multilabel:probs`) como logits (`multilabel:logits`), con una interfaz tipada (`images` como entrada, dos tensores de salida).

La relevancia de esta ficha es doble: por un lado, reproduce un baseline clásico de la literatura de deep learning médico (DenseNet-121 sobre ChestX-ray14, con la configuración de entrenamiento de TorchXRayVision); por otro, documenta de forma explícita una advertencia crítica sobre la partición de datos: el modelo se entrenó con un split aleatorio paciente a paciente 80/20 (GroupShuffleSplit, seed 0), no con el split oficial, por lo que imágenes del test oficial probablemente estén en el conjunto de entrenamiento. Esto invalida las métricas publicadas en el paper original como referencia de generalización para este artefacto concreto.

El repositorio no publica los pesos directamente (tamano del repo 0.0 GB): son reconstruidos a partir del fichero original de los autores de TorchXRayVision, cuyo SHA-256 queda registrado en la model card. La licencia de los pesos no está declarada por los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN densamente conectada, clasificación multilabel) |
| Parametros totales | no disponible (DenseNet-121 estándar en TorchXRayVision; cifra exacta no publicada en la información disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imagen; sin componente de texto) |
| Licencia | Código: Apache-2.0; pesos: unknown (no declarada por TorchXRayVision); datos de entrenamiento: mixed |
| Formato de pesos | pesos no publicados en el repo (0.0 GB); reconstruidos desde el fichero `.pt` original de TorchXRayVision con SHA-256 registrado |

## Arquitectura y entrenamiento

DenseNet-121 es una red convolucional con conexiones densas entre bloques: cada capa recibe como entrada las activaciones de todas las capas anteriores dentro del mismo bloque, lo que reduce parámetros y mitiga el desvanecimiento de gradiente. En TorchXRayVision se emplea como backbone de clasificación multilabel sobre radiografías de tórax, con una cabeza de salida que produce K logits (uno por patología del conjunto NIH ChestX-ray14) y sus probabilidades asociadas vía sigmoide.

El entrenamiento se realizó sobre el dataset NIH ChestX-ray14 con el pipeline de TorchXRayVision (`scripts/train_model.py`), usando un split aleatorio paciente a paciente 80/20 mediante `GroupShuffleSplit` con seed 0. Según la model card, la configuración corresponde al fichero `nih-densenet121-d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt`, cuyos hiperparámetros sugeridos por el nombre incluyen learning rate 0.001, rotación hasta 45 grados, traslación 0.15 y escala 0.15. No se especifica en la información disponible el número de épocas, el tamaño de lote, la función de pérdida exacta ni si hubo aumento de datos adicional. La innovación técnica destacable de este artefacto no es arquitectónica, sino de trazabilidad: la model card documenta el linaje (paper, código original, URL de pesos originales, SHA-256) y una comprobación de fidelidad con tolerancia `atol=1e-05` y `rtol=0` sobre `multilabel:probs`.

## Capacidades

- Clasificación multilabel de radiografías de tórax: devuelve probabilidades y logits por patología del conjunto NIH ChestX-ray14.
- Inferencia por lotes: la salida `Tensor(B, K)` indica soporte para batch de imágenes (B) y K clases.
- Interfaz tipada mediante la librería `tysirai`: carga con `tysirai.load("hf://tysirai/XRV-DenseNet121-NIH-CXR@v1")` y salidas con nombres de slot (`multilabel:probs`, `multilabel:logits`).
- Reproducibilidad verificada: comprobación de fidelidad frente a los pesos originales con tolerancia numérica documentada.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües ni modos de razonamiento: es exclusivamente un clasificador de imagen médico.

## Casos de uso

- Triaje automatizado de radiografías de tórax: el modelo asigna probabilidades a cada patología del conjunto NIH, lo que permite priorizar estudios con alta probabilidad de hallazgos para revisión radiológica temprana. Es adecuado por su coste computacional bajo (DenseNet-121) y su salida multilabel estructurada.
- Preetiquetado para anotación de datasets: en un pipeline de curación de datos, el modelo genera etiquetas preliminares que un radiólogo revisa, reduciendo el tiempo de anotación manual. La salida de logits permite ajustar umbrales por patología según la sensibilidad deseada.
- Investigación en aprendizaje médico: como baseline reproducible para comparar arquitecturas o estrategias de aumento de datos en clasificación de radiografías, con linaje y SHA-256 documentados que facilitan la replicación.
- Detección de sesgos y estudio de generalización: al conocer que el split no es el oficial, el modelo sirve como caso de estudio de fuga de datos (data leakage) y de cómo el split afecta a las métricas reportadas.
- Integración en sistemas de segunda opinión: como componente de apoyo en herramientas de software clínico que muestran probabilidades por patología al especialista, siempre con supervisión humana y sin valor diagnóstico autónomo.
- Filtrado y selección de cohortes en estudios retrospectivos: aplicar el modelo sobre grandes volúmenes de radiografías archivadas para identificar pacientes candidatos a un análisis posterior, aprovechando la inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas (AUC, precisión, recall) del artefacto reconstruido; además, advierte que el split de entrenamiento no es el oficial, por lo que las métricas del paper original no serían directamente atribuibles a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por tratarse de DenseNet-121 (backbone CNN de tamaño moderado), la inferencia cabe holgadamente en GPU de consumo, aunque no se publica una cifra exacta.
- GPU recomendadas: no disponibles en la información proporcionada; no se especifican A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma explícitamente en la información disponible, pero el tamaño del backbone (DenseNet-121) es compatible con GPU de consumo; no se indica cuáles.
- Opciones de despliegue: la única vía documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/XRV-DenseNet121-NIH-CXR@v1")`). No se mencionan vLLM, llama.cpp, Ollama, TGI ni otras.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XRV-DenseNet121-NIH-CXR (este) | DenseNet-121 | Clasificación multilabel NIH CXR14 | Imagen | Código Apache-2.0; pesos unknown | Pesos no publicados en el repo; reconstruidos desde TorchXRayVision |
| TorchXRayVision `nih-densenet121` original | DenseNet-121 | Clasificación multilabel NIH CXR14 | Imagen | Pesos unknown (consulta abierta en mlmed/torchxrayvision#206) | Pesos públicos en releases de GitHub de TorchXRayVision |
| Otros modelos de TorchXRayVision (p. ej. DenseNet-121 sobre otros datasets) | DenseNet-121 | Clasificación multilabel CXR | Imagen | Pesos unknown | Pesos públicos en releases de TorchXRayVision |

No se dispone en la información proporcionada de comparativas numéricas de rendimiento frente a alternativas; cualquier comparación de métricas requeriría evaluar ambos artefactos sobre el mismo split.

## Limitaciones y advertencias

- Fuga de datos probable: el entrenamiento usó un split aleatorio paciente a paciente 80/20 (GroupShuffleSplit, seed 0) en lugar del split oficial de NIH ChestX-ray14; imágenes del test oficial probablemente estén en el entrenamiento, lo que infla las métricas si se evalúa con el split oficial.
- Licencia de pesos no declarada: TorchXRayVision no especifica la licencia de los pesos (consulta abierta en mlmed/torchxrayvision#206); el uso comercial de los pesos es incierto.
- Licencia de datos de entrenamiento "mixed": la procedencia y condiciones de uso del dataset NIH ChestX-ray14 deben verificarse antes de cualquier uso en producción.
- Los pesos no se publican en el repositorio (tamano 0.0 GB): la disponibilidad depende de la reconstrucción desde el fichero original de TorchXRayVision y del SHA-256 registrado.
- Uso clínico: es un modelo de investigación, no un dispositivo médico; no debe emplearse para diagnóstico autónomo ni sin supervisión de un profesional sanitario.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero los modelos entrenados sobre ChestX-ray14 heredan los sesgos de población y adquisición del dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es la clasificación errónea (falsos positivos y negativos) en patologías con baja prevalencia.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen sin componente textual); la entrada debe ser una radiografía de tórax compatible con el preprocesado de TorchXRayVision.
- Caveat de producción: la comprobación de fidelidad solo cubre `multilabel:probs` con `atol=1e-05` y `rtol=0`; no se documenta fidelidad de `multilabel:logits` ni comportamiento fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/XRV-DenseNet121-NIH-CXR
- Paper TorchXRayVision (MIDL 2022): https://arxiv.org/abs/2111.00595
- Paper límites de generalización cross-domain (MIDL 2020): https://arxiv.org/abs/2002.02497
- Código original: https://github.com/mlmed/torchxrayvision
- Pesos originales: https://github.com/mlmed/torchxrayvision/releases/download/v1/nih-densenet121-d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt
- Consulta sobre licencia de pesos: https://github.com/mlmed/torchxrayvision/issues/206
- Dataset de entrenamiento: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
