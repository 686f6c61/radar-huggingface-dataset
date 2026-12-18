# radiant-bittensor/rad-testnet-cxr-001-5FZReRn8haUXuhGAtMRJc8Noz41mxBgMor8i1iQmri6rpZZz-s41-a65e24

## Resumen

RADiant testnet CXR 001 es un modelo de clasificación de radiografías de tórax basado en DenseNet-121, publicado por radiant-bittensor como parte del minero de referencia de su red. No es un modelo de lenguaje: es un clasificador de visión por computador que recibe una radiografía de tórax y devuelve probabilidades para 18 hallazgos patológicos (entre ellos neumonía, derrame pleural, neumotórax, cardiomegalia, atelectasia y consolidación, según los etiquetas estándar de TorchXRayVision).

Técnicamente, se trata de una conversión a `safetensors` del checkpoint `torchxrayvision/densenet121-res224-all` (commit `588eadcc6a744da71f8dce768bc974ec629443f5`), originalmente distribuido como módulo pickle de PyTorch. El objetivo de la conversión es eliminar la ejecución de código arbitrario al cargar los pesos: el archivo `config.json` incluye las 18 etiquetas de salida en orden, los umbrales de punto de operación que aplica TorchXRayVision y el hash sha256 del archivo fuente. No se ha reentrenado nada; las salidas coinciden exactamente con las del cargador original de TorchXRayVision.

Su relevancia es acotada pero clara: es un artefacto de infraestructura para validar el pipeline de mineros de la red Bittensor RADiant en testnet, y al mismo tiempo un ejemplo de conversión segura de pesos de visión médica. Cuenta con 7.049.682 parámetros y licencia Apache-2.0, aunque los datos de entrenamiento originales incluyen conjuntos restringidos a uso de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN, clasificación multi-etiqueta) |
| Parámetros totales | 7.049.682 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente fp32) |
| Idiomas soportados | no disponible (no aplica: entrada de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Librería | torchxrayvision |
| Etiquetas de salida | 18 (definidas en `config.json`) |
| Tamaño del repo | 0.0 GB (según metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo es una DenseNet-121 estándar adaptada por TorchXRayVision para clasificación multi-etiqueta de radiografías de tórax. DenseNet-121 es una red convolucional con conexiones densas entre bloques, lo que reduce el número de parámetros (7,05 M en esta implementación) manteniendo una capacidad representacional adecuada para imágenes de 224×224 píxeles. La cabeza de clasificación produce 18 salidas independientes, una por hallazgo, con umbrales de decisión específicos por etiqueta almacenados en `config.json`.

Los pesos originales proceden de Cohen et al. (TorchXRayVision, Apache-2.0) y fueron entrenados sobre múltiples conjuntos públicos de radiografías de tórax, entre ellos NIH ChestX-ray14, CheXpert, MIMIC-CXR y PadChest. Esta conversión concreta no introduce ningún reentrenamiento ni ajuste fino: es una traducción de formato de pickle a safetensors para evitar la ejecución de código al cargar el modelo. No se dispone de información sobre el número exacto de tokens o imágenes vistas, la composición detallada del dataset ni si se aplicaron técnicas de regularización o aumento de datos específicas en esta versión.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 18 hallazgos patológicos.
- Salida de probabilidades por etiqueta, con umbrales de punto de operación predefinidos en `config.json`.
- Carga segura mediante `safetensors`, sin ejecución de código arbitrario al importar el modelo.
- Compatible con la API de TorchXRayVision (`torchxrayvision.models`), lo que permite integrarlo en pipelines existentes de esa librería.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (etiquetas think), visión general fuera de radiografía de tórax, audio ni otras modalidades.

## Casos de uso

- Validación de mineros en la testnet de RADiant: el modelo actúa como referencia para comparar las predicciones de los mineros participantes en la red Bittensor, usando las 18 etiquetas y los umbrales de `config.json` como criterio de evaluación.
- Investigación en clasificación de radiografías de tórax: sirve como baseline reproducible para experimentos de detección de neumonía, derrame pleural, neumotórax, cardiomegalia, atelectasia, consolidación, edema, enfisema, fibrosis, hernia, masa, nódulo, infiltrado y otras etiquetas del conjunto TorchXRayVision.
- Prototipado de pipelines de triaje radiológico: permite construir un flujo de preprocesado de imagen (redimensionado a 224×224, normalización) y clasificación multi-etiqueta en entornos de investigación antes de sustituir el modelo por uno ajustado al dominio clínico concreto.
- Auditoría de seguridad en carga de modelos: al estar en safetensors, se puede usar como ejemplo de migración de pesos pickle a un formato seguro en entornos donde la ejecución de código al cargar un checkpoint es un riesgo.
- Evaluación comparativa de modelos de visión médica: su correspondencia exacta con el cargador de TorchXRayVision lo convierte en una referencia fiable para medir diferencias de implementación entre frameworks (por ejemplo, ONNX Runtime frente a PyTorch).
- Docencia y reproducción de resultados: al fijar el commit fuente y el sha256 en `config.json`, permite reproducir exactamente las salidas publicadas por TorchXRayVision en ejercicios y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 7,05 M de parámetros, más el espacio de activaciones para lotes de imágenes de 224×224; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100); el modelo no requiere GPU de datacenter.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con `torchxrayvision` y PyTorch; exportación a ONNX o TorchScript para servir con ONNX Runtime o Triton; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant testnet CXR 001 (este) | 7,05 M | Imagen 224×224 | Clasificación multi-etiqueta CXR (18 etiquetas) | Apache-2.0 | Hugging Face, safetensors |
| torchxrayvision/densenet121-res224-all | 7,05 M | Imagen 224×224 | Clasificación multi-etiqueta CXR (18 etiquetas) | Apache-2.0 | Hugging Face, pickle de PyTorch |
| DenseNet-121 (ImageNet) | ~8 M | Imagen 224×224 | Clasificación ImageNet (1000 clases) | BSD-3-Clause (implementación) | Múltiples repositorios |
| ResNet-50 (TorchXRayVision) | ~25 M | Imagen 224×224 | Clasificación multi-etiqueta CXR | Apache-2.0 | Hugging Face, torchxrayvision |

La diferencia principal frente a `torchxrayvision/densenet121-res224-all` es únicamente el formato: safetensors en lugar de pickle, con salidas idénticas. Frente a DenseNet-121 de ImageNet, la tarea y las etiquetas son completamente distintas. Frente a ResNet-50 de TorchXRayVision, el número de parámetros es menor y la arquitectura es densamente conectada en lugar de residual.

## Limitaciones y advertencias

- Sesgos conocidos: los pesos originales se entrenaron sobre conjuntos públicos con sesgos de población, equipo y protocolo; no se documenta análisis de sesgo en esta conversión.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; los umbrales de `config.json` están fijados y no se han recalibrado para poblaciones distintas.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada debe ser una radiografía de tórax en el formato esperado por TorchXRayVision (redimensionado y normalización concretos).
- Restricciones de licencia para uso comercial: la conversión es Apache-2.0, pero los datos de entrenamiento originales incluyen conjuntos (como MIMIC-CXR) con licencia solo para investigación; el uso clínico o comercial requiere revisar las condiciones de esos datasets y no está garantizado por la licencia del modelo.
- Caveat para producción: es un artefacto de testnet con 0 descargas y 0 likes; no hay validación clínica publicada, ni evaluación prospectiva, ni certificación regulatoria. No debe usarse como dispositivo médico ni para decisiones clínicas sin validación adicional.
- El tamaño del repo se reporta como 0.0 GB en los metadatos del Hub, lo que puede indicar que los pesos no están subidos o que el cálculo de tamaño no se ha actualizado; conviene verificar la integridad del archivo antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5FZReRn8haUXuhGAtMRJc8Noz41mxBgMor8i1iQmri6rpZZz-s41-a65e24
- Modelo original: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Repositorio TorchXRayVision: no disponible en la información proporcionada
- Paper de TorchXRayVision (Cohen et al.): no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
