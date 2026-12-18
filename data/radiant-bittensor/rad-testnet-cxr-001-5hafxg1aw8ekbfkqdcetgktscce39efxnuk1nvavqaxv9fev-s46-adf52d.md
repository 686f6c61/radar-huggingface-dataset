# radiant-bittensor/rad-testnet-cxr-001-5HafxG1aW8ekBfkqDcEtGKtsCCE39efXNUK1nVAvQaXv9feV-s46-adf52d

## Resumen

RADiant reference miner (identificador `rad-testnet-cxr-001-...`) es un modelo de clasificación de radiografías de tórax basado en DenseNet-121, publicado por el usuario `radiant-bittensor`. No es un modelo entrenado desde cero: se trata de una conversión a formato `safetensors` de los pesos de `torchxrayvision/densenet121-res224-all` (Cohen et al., TorchXRayVision), realizada para que la carga no ejecute código arbitrario (el original se distribuye como módulo pickle de PyTorch). El autor declara que no se ha reentrenado nada y que las salidas coinciden exactamente con las del cargador de TorchXRayVision.

El modelo resuelve la tarea de clasificación multi-etiqueta sobre radiografías de tórax en proyección, con 18 etiquetas de patología (configurables mediante `config.json`, que también incluye los umbrales operativos de TorchXRayVision y el sha256 del fichero origen). Cuenta con 7.049.682 parámetros y se distribuye bajo licencia Apache-2.0. Su relevancia es de infraestructura más que de investigación: empaqueta un modelo clínico de referencia en un formato seguro y portable para pipelines de minería o validación en el contexto de la testnet de RADiant/Bittensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN con conexiones densas, clasificación multi-etiqueta) |
| Parametros totales | 7.049.682 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en precisión original) |
| Idiomas soportados | no aplica (entrada de imagen; etiquetas en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DenseNet-121 es una red convolucional en la que cada capa recibe como entrada las salidas de todas las capas anteriores dentro de un bloque denso, lo que reduce el número de parámetros y favorece la reutilización de características. En este caso la cabeza de clasificación produce 18 salidas independientes (multi-etiqueta) correspondientes a las patologías del conjunto `densenet121-res224-all` de TorchXRayVision, con umbrales operativos específicos por etiqueta almacenados en `config.json`.

No hubo entrenamiento por parte del publicador: los pesos son una conversión directa del checkpoint de TorchXRayVision (commit `588eadcc6a744da71f8dce768bc974ec629443f5`). Según la model card, el modelo original se entrenó sobre datasets públicos como NIH, CheXpert, MIMIC-CXR y PadChest, entre otros. No se dispone de detalles sobre número de tokens, composición exacta del dataset, esquema de aumento de datos ni si hubo ajuste fino con RLHF/DPO (no aplica en un clasificador de visión). La innovación técnica del artefacto es de seguridad: sustituir un módulo pickle por `safetensors` elimina la ejecución de código al cargar el modelo.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 18 patologías (según `config.json`).
- Salida de probabilidades por etiqueta y aplicación de umbrales operativos predefinidos.
- Inferencia sobre imágenes en proyección (frontal/lateral) procesadas con el preprocesado de TorchXRayVision.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.
- Carga segura mediante `safetensors` (sin ejecución de código arbitrario).

## Casos de uso

- Validación de modelos en la testnet de RADiant: el minero de referencia usa estos pesos como baseline para comparar las predicciones de otros participantes; al estar en `safetensors`, la carga es reproducible y segura en entornos no confiables.
- Triaje asistido de radiografías en investigación: el modelo puede priorizar estudios con alta probabilidad de hallazgos (p. ej. derrame pleural o cardiomegalia) antes de la revisión radiológica, siempre como herramienta de apoyo y no de diagnóstico.
- Etiquetado automático de datasets de tórax: generar etiquetas preliminares multi-etiqueta sobre grandes volúmenes de imágenes para acelerar la curación de conjuntos de entrenamiento.
- Control de calidad de pipelines de imagen médica: detectar estudios con distribuciones anómalas de probabilidades que sugieran errores de preprocesado, DICOM mal convertido o proyecciones no válidas.
- Benchmarking reproducible de modelos médicos: servir como referencia fija (los pesos no cambian) para medir mejoras de otros clasificadores en tareas de radiografía de tórax.
- Integración en sistemas de soporte a la decisión en investigación clínica: alimentar dashboards con probabilidades por patología y umbrales operativos para estudios retrospectivos.
- Filtrado previo en pipelines de anonimización o selección de cohortes: usar las etiquetas para segmentar poblaciones de estudio (p. ej. pacientes con sospecha de neumonía) antes de análisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que las salidas coinciden exactamente con las del cargador de TorchXRayVision, sin cifras de AUC, sensibilidad o especificidad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (7,05 M de parámetros, ~28 MB de pesos) más el coste de los mapas de activación de DenseNet-121, que dependen de la resolución de entrada (típicamente 224x224 en TorchXRayVision).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, incluso integradas con suficiente memoria).
- Opciones de despliegue: carga directa con `safetensors` y PyTorch; integración con TorchXRayVision para el preprocesado; exportación a ONNX o TorchScript para servir con ONNX Runtime o Triton. No es compatible con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en milisegundos por imagen en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant reference miner (este) | 7,05 M | Imagen (DenseNet-121) | Clasificación multi-etiqueta de tórax (18 etiquetas) | Apache-2.0 | Hugging Face, safetensors |
| torchxrayvision/densenet121-res224-all | 7,05 M | Imagen (DenseNet-121) | Igual (modelo origen) | Apache-2.0 | Hugging Face / PyPI, pickle |
| DenseNet-121 (ImageNet) | ~8 M | Imagen | Clasificación general de imágenes | BSD-like | torchvision |

El modelo es funcionalmente idéntico al checkpoint original de TorchXRayVision; la diferencia es el formato de distribución (safetensors frente a pickle) y el empaquetado de la configuración de etiquetas y umbrales en `config.json`. No se dispone de comparativas con otros clasificadores de tórax (p. ej. CheXNet) en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: no debe usarse para diagnóstico clínico ni para decisiones de tratamiento sin validación regulatoria y supervisión profesional.
- Sesgos conocidos: los datasets de entrenamiento (NIH, CheXpert, MIMIC-CXR, PadChest) tienen sesgos de población, equipamiento y protocolo; el rendimiento puede degradarse en dominios distintos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en las etiquetas; los umbrales operativos deben calibrarse para cada uso.
- Limitaciones de contexto o idioma: no procesa texto; las etiquetas están en inglés y el modelo espera el preprocesado específico de TorchXRayVision.
- Restricciones de licencia: el artefacto es Apache-2.0, pero los datos originales de entrenamiento incluyen conjuntos (p. ej. MIMIC-CXR) con licencias solo para investigación; el uso comercial de los pesos puede estar condicionado por esas restricciones de datos.
- Caveat de producción: el modelo no se ha reentrenado ni validado por el publicador; la reproducibilidad depende de usar exactamente el preprocesado de TorchXRayVision.
- Repositorio sin descargas ni likes en el momento de la consulta y con tamaño de repo de 0,0 GB en metadatos: verificar la integridad de los ficheros antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5HafxG1aW8ekBfkqDcEtGKtsCCE39efXNUK1nVAvQaXv9feV-s46-adf52d
- Modelo origen: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Repositorio TorchXRayVision: https://github.com/mlmed/torchxrayvision
- Paper TorchXRayVision (Cohen et al.): https://arxiv.org/abs/2111.00595
