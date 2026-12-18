# tysirai/XRV-ResNet50-512-All-CXR

## Resumen

XRV-ResNet50-512-All-CXR v3 es un modelo de clasificación multietiqueta de radiografías de tórax basado en ResNet-50, publicado por TysirAI como modelo alojado (*hosted*) para la tarea `medical/classification/multilabel`. Deriva de los pesos de TorchXRayVision (Cohen et al., MIDL 2022) entrenados a 512 x 512 píxeles sobre cinco conjuntos de datos clínicos: PadChest, NIH ChestX-ray14, RSNA Pneumonia, SIIM-ACR Pneumothorax y VinDr-CXR.

El modelo recibe un lote de imágenes (`images`) y devuelve dos tensores de forma `(B, K)`: probabilidades (`multilabel:probs`) y logits (`multilabel:logits`), donde K corresponde a las patologías del espacio de etiquetas de TorchXRayVision. Con 23,59 millones de parámetros y un repositorio de 0,1 GB en formato safetensors, es un modelo compacto pensado para inferencia sobre imágenes médicas en entornos con recursos moderados.

Su relevancia radica en que ofrece una vía estandarizada y reproducible (con comprobación de fidelidad numérica frente a los pesos originales) para desplegar un clasificador torácico multietiqueta mediante la librería `tysirai`, aunque su uso clínico real exige validación externa y atención a las limitaciones de generalización entre dominios documentadas por los autores originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional) |
| Parámetros totales | 23.591.762 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 512 x 512) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | CC-BY-4.0 (pesos); Apache-2.0 (código); datos de entrenamiento mixtos |
| Formato de pesos | safetensors |
| Tarea | Clasificación multietiqueta de radiografías de tórax |
| Entrada | `images` (tipo `image`) |
| Salidas | `multilabel:probs` `Tensor(B, K)`, `multilabel:logits` `Tensor(B, K)` |
| Librería | `tysirai` |
| Versión | v3 |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 convolucional estándar, adaptada a clasificación multietiqueta sobre un espacio de etiquetas K de patologías torácicas. Los pesos proceden de TorchXRayVision y se entrenaron a resolución 512 x 512 sobre PadChest, NIH ChestX-ray14, RSNA Pneumonia, SIIM-ACR Pneumothorax y VinDr-CXR (conjuntos de entrenamiento). No se documenta en la información disponible el número de tokens ni detalles de esquemas de refuerzo (RLHF/DPO), dado que no es un modelo de lenguaje.

Un punto técnico relevante es el particionado de datos: el script de entrenamiento de TorchXRayVision divide las imágenes de forma aleatoria por paciente y no según el split oficial de NIH, por lo que es probable que imágenes del conjunto de test oficial de NIH estén presentes en los datos de entrenamiento. Esto condiciona la interpretación de las métricas publicadas sobre NIH. Los cambios introducidos por TysirAI respecto a los pesos originales se limitan a la conversión a safetensors y al renombrado bajo el nodo de red del grafo, sin modificar los valores; se declara una comprobación de fidelidad con tolerancias `atol` de 1e-05 en probabilidades y 1e-04 en logits (rtol 0).

## Capacidades

- Clasificación multietiqueta de radiografías de tórax: devuelve probabilidades y logits por cada etiqueta del espacio K.
- Procesamiento por lotes: las salidas tienen dimensión de batch B.
- Inferencia sobre imágenes a 512 x 512 píxeles.
- Integración mediante la librería `tysirai` con carga directa desde el Hub (`hf://tysirai/XRV-ResNet50-512-All-CXR@v3`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generalista, tool calling, capacidades de agente ni multilingüismo; es exclusivamente un clasificador de imagen médica.

## Casos de uso

- Triaje de radiografías en investigación clínica: el modelo genera probabilidades multietiqueta por imagen, lo que permite priorizar estudios con mayor probabilidad de hallazgos en conjuntos de datos de investigación, siempre con revisión por personal cualificado.
- Etiquetado asistido de grandes volúmenes de imágenes: al procesar lotes (`Tensor(B, K)`), puede preetiquetar datasets de radiografías para acelerar la curación de corpus en proyectos de aprendizaje supervisado.
- Evaluación de generalización entre dominios: dado que se entrenó con cinco fuentes (PadChest, NIH, RSNA, SIIM-ACR y VinDr-CXR), sirve como línea base para estudiar el rendimiento cruzado entre conjuntos y centros.
- Detección de neumotórax y neumonía en pipelines de investigación: las etiquetas cubren patologías presentes en SIIM-ACR Pneumothorax y RSNA Pneumonia, lo que permite construir alertas experimentales en entornos de validación.
- Prototipado de sistemas de soporte a la decisión: su tamaño (23,59 M de parámetros, 0,1 GB) facilita el despliegue en entornos de desarrollo con GPU de gama media para pruebas de concepto.
- Reproducción de resultados de TorchXRayVision: la comprobación de fidelidad declarada (atol 1e-05/1e-04) permite verificar la equivalencia numérica con los pesos originales en estudios de reproducibilidad.
- Filtrado y control de calidad de datasets: puede usarse para detectar imágenes con hallazgos anómalos y separar subconjuntos de interés antes de un análisis más profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 23,59 M de parámetros en precisión de 32 bits los pesos ocupan aproximadamente 0,09 GB, por lo que el consumo vendrá dominado por las activaciones a 512 x 512 y el tamaño del lote.
- GPU recomendadas: no disponibles en la documentación; por tamaño, el modelo es apto para GPU de consumo y profesionales (gama RTX, A100, H100) sin requisitos especiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM, aunque no se especifica un mínimo oficial.
- Opciones de despliegue: librería `tysirai` (carga vía `hf://`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XRV-ResNet50-512-All-CXR v3 | ResNet-50 | 23,59 M | Imagen 512 x 512 | CC-BY-4.0 (pesos) | Hugging Face (`tysirai`) |
| Pesos originales TorchXRayVision (`pc-nih-rsna-siim-vin-resnet50-test512-e400-state.pt`) | ResNet-50 | no disponible | Imagen 512 x 512 | CC-BY-4.0 | GitHub (mlmed/torchxrayvision) |
| Otras variantes XRV de TorchXRayVision (p. ej. DenseNet) | CNN (DenseNet) | no disponible | Imagen | CC-BY-4.0 | GitHub / Hugging Face |

La comparativa se limita a las variantes de la familia TorchXRayVision, ya que no se dispone de datos de otros clasificadores torácicos multietiqueta en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; los conjuntos de entrenamiento (PadChest, NIH, RSNA, SIIM-ACR, VinDr-CXR) proceden de poblaciones y centros concretos, lo que puede introducir sesgo de dominio.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación multietiqueta.
- Fuga de datos potencial: el entrenamiento de TorchXRayVision divide por paciente de forma aleatoria y no con el split oficial de NIH, por lo que imágenes del test oficial de NIH probablemente estén en entrenamiento; las métricas sobre NIH deben interpretarse con cautela.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada está restringida a imágenes de 512 x 512 y al espacio de etiquetas K definido por TorchXRayVision.
- Restricciones de licencia: pesos bajo CC-BY-4.0 (requiere atribución), código bajo Apache-2.0 y datos de entrenamiento con licencias mixtas; el uso comercial de los datos subyacentes debe verificarse por separado.
- Caveat para producción: es un modelo de investigación médica; no está validado como dispositivo médico ni debe usarse para diagnóstico clínico sin evaluación regulatoria y validación externa.
- Dependencia de la librería `tysirai`: el despliegue está ligado a esta librería y a la versión v3 del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/XRV-ResNet50-512-All-CXR
- Paper TorchXRayVision (MIDL 2022): https://arxiv.org/abs/2111.00595
- Paper sobre generalización entre dominios en rayos X (MIDL 2020): https://arxiv.org/abs/2002.02497
- Código original: https://github.com/mlmed/torchxrayvision
- Pesos originales: https://github.com/mlmed/torchxrayvision/releases/download/v1/pc-nih-rsna-siim-vin-resnet50-test512-e400-state.pt
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset PadChest: https://huggingface.co/datasets/PadChest
- Dataset NIH-ChestXray14-Cls: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
- Dataset VinDr-CXR-Cls: https://huggingface.co/datasets/tysirai/VinDr-CXR-Cls
