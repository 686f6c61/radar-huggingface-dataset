# radiant-bittensor/rad-testnet-cxr-001-5FRUjvY1AxpK6YxYxTLHjHcEwwYfb4Ah29LFQ7vGbLqFmJLo-s2-d4b0aa

## Resumen

RADiant testnet CXR 001 es un modelo de clasificación de radiografías de tórax basado en DenseNet-121, publicado por el usuario radiant-bittensor dentro del contexto de la red Bittensor. No se trata de un modelo de lenguaje: es un clasificador de imagen médica que predice 18 hallazgos radiológicos a partir de una radiografía de tórax en proyección frontal o lateral. El modelo es una conversión a safetensors de los pesos de `torchxrayvision/densenet121-res224-all`, el conocido checkpoint multimodal de TorchXRayVision entrenado sobre múltiples datasets públicos.

La relevancia de esta ficha es doble. Por un lado, documenta un artefacto de infraestructura (un "reference miner" de la testnet de RADiant) que sirve como referencia de pesos para validar mineros de la red. Por otro, ilustra un patrón técnico útil: la conversión de módulos PyTorch serializados con pickle a safetensors para eliminar la ejecución de código arbitrario al cargar el modelo. Los pesos no se han reentrenado; las salidas coinciden exactamente con las del cargador original de TorchXRayVision.

Con 7.049.682 parámetros y un tamaño de repositorio prácticamente nulo (0.0 GB según los metadatos del Hub), el modelo es ligero y está pensado para inferencia sobre imágenes de 224x224 píxeles. La licencia declarada es Apache-2.0, aunque los datos de entrenamiento originales incluyen conjuntos con restricciones de uso exclusivamente investigador, lo que condiciona su explotación comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN con conexiones densas) |
| Parametros totales | 7.049.682 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Etiquetas de salida | 18 hallazgos radiológicos (definidos en config.json) |
| Libreria | torchxrayvision |
| Dataset de entrenamiento | NIH, CheXpert, MIMIC-CXR, PadChest y otros (públicos, algunos solo para investigación) |

## Arquitectura y entrenamiento

La arquitectura es una DenseNet-121, una red convolucional en la que cada capa recibe como entrada las salidas de todas las capas anteriores del mismo bloque, lo que favorece la reutilización de características y reduce el número de parámetros respecto a alternativas de profundidad comparable. El checkpoint original, `densenet121-res224-all`, es el modelo "todo en uno" de TorchXRayVision: se entrenó conjuntamente sobre múltiples datasets de radiografía de tórax (NIH ChestX-ray14, CheXpert, MIMIC-CXR, PadChest, entre otros) para predecir 18 patologías y hallazgos, lo que le permite generalizar mejor entre dominios que los modelos entrenados sobre un único conjunto.

Esta publicación concreta no entrena nada: es una conversión de formato. El autor tomó el módulo pickle de TorchXRayVision en el commit `588eadcc6a744da71f8dce768bc974ec629443f5` y lo serializó en safetensors, de modo que la carga no puede ejecutar código. El `config.json` acompaña incluye el orden de las 18 etiquetas de salida, los umbrales de punto de operación que aplica TorchXRayVision y el sha256 del fichero fuente, lo que permite verificar la integridad de la conversión. No hay información disponible sobre régimen de aumentación de datos, función de pérdida exacta ni número de épocas en la información proporcionada.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 18 hallazgos radiológicos.
- Predicción de probabilidades por etiqueta con umbrales de operación predefinidos en `config.json`.
- Inferencia sobre imágenes de 224x224 píxeles, el tamaño de entrada estándar de TorchXRayVision.
- Carga segura sin ejecución de código gracias a la serialización en safetensors.
- Compatible con el ecosistema torchxrayvision para preprocesado (normalización, recorte) y postprocesado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking" ni de visión general más allá de la radiografía de tórax.

## Casos de uso

- Validación de mineros en la testnet de RADiant: el modelo actúa como "reference miner" contra el que se comparan las salidas de los nodos participantes, gracias a que sus pesos y umbrales están fijados y verificables por sha256.
- Triaje asistido de radiografías en investigación: dado un estudio de tórax, el modelo devuelve probabilidades por hallazgo que un investigador puede usar para priorizar casos en un pipeline de análisis retrospectivo.
- Etiquetado automático de datasets: usar las predicciones multi-etiqueta para preanotar grandes volúmenes de radiografías antes de la revisión por radiólogos, reduciendo el coste de anotación manual.
- Baseline en estudios de reproducibilidad: al ser una conversión exacta del checkpoint de TorchXRayVision, sirve como referencia fija para comparar nuevas arquitecturas o estrategias de entrenamiento.
- Extracción de embeddings visuales: las activaciones internas de la DenseNet pueden emplearse como características para tareas downstream como búsqueda por similitud de imágenes o clustering de estudios.
- Auditoría de seguridad de modelos médicos: la versión safetensors permite desplegar el clasificador en entornos donde cargar pickles de terceros está prohibido por política, manteniendo las mismas salidas que el original.
- Docencia y prototipado: su tamaño reducido (7M de parámetros) permite ejecutarlo en CPU o en GPU de gama baja para demostraciones de clasificación de imagen médica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de AUC, sensibilidad ni especificidad por etiqueta, y no se han encontrado evaluaciones independientes de esta conversión concreta. El checkpoint original de TorchXRayVision sí cuenta con métricas publicadas en su paper, pero no se reproducen aquí al no estar presentes en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los 7M de parámetros, más el espacio de activaciones para un lote de imágenes de 224x224 (típicamente menos de 1 GB en total).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, RTX 4090 o RTX 3060 no aportan ventaja significativa por el reducido tamaño del modelo.
- Cabe holgadamente en GPU de consumo (GTX 1050, RTX 2060, RTX 3050) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con `torchxrayvision` o `safetensors` + PyTorch; también es viable exportar a ONNX o TorchScript para servir con Triton u ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant testnet CXR 001 (este) | 7,05 M | 224x224 | 18 hallazgos en radiografía de tórax | Apache-2.0 | Hugging Face (repo de testnet) |
| torchxrayvision/densenet121-res224-all | 7,05 M | 224x224 | 18 hallazgos en radiografía de tórax | Apache-2.0 | Hugging Face (original, formato pickle) |
| torchxrayvision/densenet121-res224-nih | no disponible | 224x224 | 14 hallazgos (solo NIH) | Apache-2.0 | Hugging Face |
| CheXpert DenseNet (StanfordMLGroup) | no disponible | 320x320 | 14 hallazgos (CheXpert) | no disponible | GitHub / weights externos |

La comparación más directa es con el checkpoint original de TorchXRayVision, del que este modelo es una conversión exacta: mismas predicciones, distinto formato de serialización. Frente a variantes entrenadas solo con NIH o solo con CheXpert, el checkpoint "all" sacrifica algo de especialización por una mejor generalización entre dominios. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: no ha pasado validación regulatoria (CE, FDA) y no debe usarse para diagnóstico clínico sin supervisión profesional.
- Los datasets de entrenamiento originales (MIMIC-CXR, CheXpert, PadChest) tienen licencias de uso exclusivamente investigador, lo que puede limitar el uso comercial aunque la licencia del artefacto sea Apache-2.0.
- Riesgo de sesgo poblacional: los conjuntos de radiografías públicas están dominados por determinadas demografías y equipos, lo que puede degradar el rendimiento en otras poblaciones.
- Riesgo de falsos negativos y positivos: los umbrales de operación incluidos en `config.json` son los de TorchXRayVision y pueden no ser adecuados para un contexto clínico concreto.
- Limitación de resolución: la entrada se fija a 224x224 píxeles, lo que puede perder detalle en hallazgos finos.
- Solo radiografía de tórax: no procesa otras modalidades (TC, RMN, mamografía) ni otras regiones anatómicas.
- Sin información sobre calibración de probabilidades ni sobre comportamiento fuera de distribución.
- El repositorio tiene 0 descargas y 0 likes, y el nombre incluye un identificador de testnet: no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5FRUjvY1AxpK6YxYxTLHjHcEwwYfb4Ah29LFQ7vGbLqFmJLo-s2-d4b0aa
- Checkpoint original: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Repositorio TorchXRayVision: https://github.com/mlmed/torchxrayvision
- Paper de TorchXRayVision (Cohen et al.): https://arxiv.org/abs/2111.00595
- Documentación de safetensors: https://github.com/huggingface/safetensors
