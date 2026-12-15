# radiant-bittensor/rad-testnet-cxr-001-5FRUjvY1AxpK6YxYxTLHjHcEwwYfb4Ah29LFQ7vGbLqFmJLo-s3-99274b

## Resumen

`radiant-bittensor/rad-testnet-cxr-001-...` es un modelo de clasificación de radiografías de tórax basado en DenseNet-121, publicado por el usuario `radiant-bittensor` como parte de la infraestructura de su "reference miner" en la testnet de Bittensor. No se trata de un modelo entrenado desde cero: es una conversión a formato safetensors de los pesos de `torchxrayvision/densenet121-res224-all` (Cohen et al., TorchXRayVision), realizada para poder cargar el modelo sin ejecutar código arbitrario (el formato original de torchxrayvision usa módulos pickleados).

El interés práctico es limitado pero claro: ofrece los mismos pesos y salidas que el cargador oficial de TorchXRayVision, pero en un contenedor seguro y portable, con un `config.json` que documenta las 18 etiquetas de salida, los umbrales de operating point y el hash sha256 del fichero de origen. Con 7.049.682 parámetros, es un modelo pequeño (unos 28 MB en fp32) pensado para inferencia sobre imágenes de rayos X de tórax en entornos de investigación médica.

Es relevante ahora porque los formatos seguros de pesos (safetensors) se han convertido en requisito de facto en pipelines de despliegue, y porque el modelo sirve como referencia reproducible dentro del ecosistema Bittensor/RADiant para tareas de validación de mineros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN, torchxrayvision `densenet121-res224-all`) |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; fp32 presumiblemente) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DenseNet-121 es una red convolucional con conexiones densas entre capas: cada capa recibe como entrada las salidas de todas las capas anteriores del mismo bloque, lo que reduce el número de parámetros y mejora el flujo de gradientes. En esta variante de TorchXRayVision, la cabeza de clasificación produce 18 salidas correspondientes a patologías torácicas y hallazgos radiológicos (las etiquetas exactas, en orden, están en el `config.json` del repo).

No hubo reentrenamiento: la model card indica explícitamente que los pesos son una conversión de `torchxrayvision/densenet121-res224-all` en el commit `588eadcc6a744da71f8dce768bc974ec629443f5`, y que las salidas coinciden exactamente con el cargador propio de TorchXRayVision. El entrenamiento original (Cohen et al.) se realizó sobre datasets públicos como NIH, CheXpert, MIMIC-CXR y PadChest, entre otros. No se detalla en la información disponible el número de imágenes, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste fino o regularización específicas más allá de lo documentado en el paper de TorchXRayVision.

## Capacidades

- Clasificación multietiqueta de radiografías de tórax en 18 hallazgos (patologías y observaciones radiológicas).
- Salida de probabilidades por etiqueta, con umbrales de operating point incluidos en `config.json`.
- Carga segura mediante safetensors: no requiere ejecutar código pickleado.
- Compatible con la librería `torchxrayvision` para preprocesado e inferencia.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión por imagen médica.
- No dispone de modo "thinking", visión general (solo rayos X de tórax), audio ni otras modalidades.

## Casos de uso

- Triaje automatizado en investigación: el modelo puede puntuar un lote de radiografías de tórax y priorizar aquellas con alta probabilidad de hallazgos relevantes, usando los umbrales de operating point del `config.json` para fijar la sensibilidad.
- Validación de mineros en la testnet de Bittensor/RADiant: el "reference miner" usa estos pesos como referencia para comparar las predicciones de otros mineros y verificar consistencia, aprovechando que las salidas coinciden exactamente con el cargador oficial.
- Reproducibilidad de experimentos: al estar en safetensors con hash sha256 del origen, permite reconstruir resultados de TorchXRayVision en entornos donde no se permite cargar pickle.
- Preprocesado de datasets médicos: clasificar automáticamente imágenes de CheXpert/MIMIC-CXR/NIH para filtrar subconjuntos por patología antes de entrenar otros modelos.
- Docencia y prototipado: modelo pequeño (7M parámetros) que cabe en cualquier GPU consumer y sirve para demostrar pipelines de clasificación médica multietiqueta.
- Integración en servicios de segunda opinión (solo investigación): generar probabilidades por hallazgo que un radiólogo revisa, nunca como diagnóstico autónomo.
- Benchmark de conversión de formatos: comparar salidas del modelo convertido frente al original para validar pipelines de migración a safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas (AUC, sensibilidad, especificidad) y solo afirma que las salidas coinciden exactamente con el cargador de TorchXRayVision. Para métricas de referencia habría que consultar la documentación de TorchXRayVision o el paper de Cohen et al.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (7M parámetros ≈ 28 MB de pesos más activaciones de una imagen de 224x224); en fp16 rondaría 14 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier RTX (incluso GTX 1050 o inferiores) y también en CPU.
- Opciones de despliegue: carga directa con `torchxrayvision` y `safetensors`; exportación a ONNX o TorchScript para servir con Triton o FastAPI; no aplica vLLM, llama.cpp ni Ollama (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidad | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DenseNet-121 safetensors) | 7.049.682 | Rayos X de tórax, 18 etiquetas | no aplica | Apache-2.0 | Hugging Face |
| torchxrayvision/densenet121-res224-all | ~7M | Rayos X de tórax, 18 etiquetas | no aplica | Apache-2.0 | Hugging Face (formato pickle) |
| Otras variantes de TorchXRayVision (ResNet, DenseNet-121 CheXpert) | ~7M–11M | Rayos X de tórax, subconjuntos de etiquetas | no aplica | Apache-2.0 | Hugging Face |
| Modelos de visión médica tipo MedGemma o similares | miles de millones | Multimodal texto+imagen médica | miles de tokens | variable | Hugging Face |

La diferencia clave frente al original de TorchXRayVision es exclusivamente el formato (safetensors frente a pickle), con salidas idénticas. Frente a modelos multimodales médicos, este es mucho más pequeño, especializado y ligero, pero no ofrece razonamiento ni generación de texto.

## Limitaciones y advertencias

- Sesgos conocidos: los datasets de entrenamiento (NIH, CheXpert, MIMIC-CXR, PadChest) tienen sesgos demográficos y de adquisición documentados en la literatura; el modelo hereda esos sesgos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; no debe usarse como diagnóstico.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni múltiples idiomas.
- Restricciones de licencia: los pesos se publican como Apache-2.0, pero la model card advierte de que algunos datasets de entrenamiento originales están licenciados solo para uso en investigación; conviene revisar las condiciones antes de cualquier uso comercial.
- Caveat para producción: el modelo no está validado clínicamente; su uso en entornos sanitarios reales requiere validación regulatoria y supervisión profesional. Además, el repo tiene 0 descargas y 0 likes, y fue creado en 2026, por lo que su mantenimiento y soporte no están garantizados.
- Al ser una conversión, cualquier bug o limitación del modelo original de TorchXRayVision se reproduce exactamente.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5FRUjvY1AxpK6YxYxTLHjHcEwwYfb4Ah29LFQ7vGbLqFmJLo-s3-99274b
- Modelo original: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Repositorio TorchXRayVision: https://github.com/mlmed/torchxrayvision
- Paper de TorchXRayVision (Cohen et al.): no disponible en la información proporcionada
