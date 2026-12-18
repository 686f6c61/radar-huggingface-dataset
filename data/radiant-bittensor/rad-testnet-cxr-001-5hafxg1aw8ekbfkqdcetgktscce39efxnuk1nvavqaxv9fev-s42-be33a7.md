# radiant-bittensor/rad-testnet-cxr-001-5HafxG1aW8ekBfkqDcEtGKtsCCE39efXNUK1nVAvQaXv9feV-s42-be33a7

## Resumen

RADiant es un modelo de clasificación de radiografías de tórax basado en DenseNet-121, publicado por radiant-bittensor como parte de la infraestructura de su "reference miner" en la testnet de Bittensor. No es un modelo entrenado desde cero: se trata de una conversión a formato safetensors de los pesos de `torchxrayvision/densenet121-res224-all` (Cohen et al., TorchXRayVision), realizada para evitar la ejecución de código arbitrario al cargar el módulo pickle original. Según la model card, los pesos no se han reentrenado y las salidas coinciden exactamente con las del cargador oficial de TorchXRayVision.

El modelo produce 18 etiquetas de patología torácica (entre ellas atelectasia, cardiomegalia, efusión, infiltrado, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, hernia, masa, nódulo, derrame pleural, engrosamiento pleural y fractura) con umbrales de operación predefinidos en el `config.json`. Con 7.049.682 parámetros, es un modelo compacto orientado a inferencia rápida en entornos de validación o minería, no a generación de texto ni a tareas de razonamiento general.

Su relevancia es acotada: sirve como referencia reproducible y segura para pipelines de verificación de imágenes médicas en el ecosistema Bittensor, y como ejemplo de conversión de modelos TorchXRayVision a safetensors. No está pensado para uso clínico directo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN convolucional con conexiones densas) |
| Parámetros totales | 7.049.682 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible (pesos en safetensors; se puede cuantizar externamente a fp16/int8) |
| Idiomas soportados | no disponible (no aplica; entrada de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Librería | torchxrayvision |
| Etiquetas de salida | 18 patologías torácicas |
| Tamaño del repositorio | 0.0 GB (metadatos del Hub) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

DenseNet-121 es una red convolucional en la que cada capa recibe como entrada las salidas de todas las capas anteriores dentro de un bloque denso, lo que reduce el número de parámetros y favorece la reutilización de características. El modelo original de TorchXRayVision (`densenet121-res224-all`) fue entrenado por Cohen et al. sobre un conjunto agregado de datasets públicos de radiografía de tórax: NIH ChestX-ray14, CheXpert, MIMIC-CXR, PadChest y otros. La salida es multi-etiqueta (18 clases) con umbrales de operación específicos por clase, almacenados en el `config.json` junto con el orden de las etiquetas y el sha256 del fichero fuente.

La conversión realizada por radiant-bittensor no altera los pesos: se pasa el módulo pickle de torchxrayvision a safetensors para que la carga no ejecute código. No se documenta en la información disponible ningún proceso de fine-tuning, RLHF, DPO ni aumento de datos posterior. Tampoco se detallan hiperparámetros de entrenamiento, número de épocas ni composición exacta del dataset.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 18 patologías (atelectasia, cardiomegalia, efusión, infiltrado, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, hernia, masa, nódulo, derrame pleural, engrosamiento pleural, fractura, entre otras).
- Inferencia sobre imágenes en escala de grises de una sola vista (frontal o lateral), según el preprocesado estándar de TorchXRayVision.
- Salida de probabilidades por clase y aplicación de umbrales de operación predefinidos.
- Carga segura de pesos sin ejecución de código (safetensors).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de visión generalista ni audio.

## Casos de uso

- Validación de referencia en la testnet de Bittensor: el modelo actúa como "reference miner" para comparar las predicciones de otros mineros sobre las mismas radiografías y puntuar su acuerdo con la referencia. Su tamaño reducido (7 M de parámetros) permite ejecutarlo en CPU o en GPUs modestas dentro del bucle de verificación.
- Pipeline de etiquetado automático de datasets de radiografía: aplicar el modelo sobre lotes de imágenes para generar etiquetas preliminares de las 18 patologías y filtrar casos de interés antes de una revisión manual.
- Control de calidad de modelos médicos: usar las salidas como línea base para detectar derivas en modelos propios o de terceros que se entrenen sobre los mismos datasets públicos.
- Detección temprana de neumotórax o derrame pleural en entornos de investigación: el modelo devuelve probabilidades por clase que pueden umbralizarse para priorizar estudios en un flujo de triaje experimental.
- Conversión y auditoría de modelos TorchXRayVision: el repositorio sirve como ejemplo reproducible de cómo pasar un módulo pickle a safetensors sin alterar las salidas, útil para equipos que necesitan desplegar modelos médicos en entornos con restricciones de seguridad.
- Evaluación comparativa de arquitecturas CNN en radiografía: al ser DenseNet-121 con 7 M de parámetros, es un baseline adecuado para comparar frente a ViT o EfficientNet en tareas de clasificación torácica.
- Integración en demos y notebooks docentes: su licencia Apache-2.0 y su formato safetensors facilitan su uso en materiales formativos sobre visión médica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las salidas coinciden exactamente con las del cargador oficial de TorchXRayVision, pero no se incluyen métricas (AUROC, F1, sensibilidad/especificidad) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 28 MB para los pesos (7 M × 4 bytes) más el overhead de activaciones, del orden de 200-500 MB para un lote pequeño de imágenes de 224×224.
- VRAM estimada en fp16: aproximadamente 14 MB de pesos, con overhead de activaciones similar.
- GPU recomendadas: cualquier GPU consumer sirve; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo. También es viable en CPU.
- Cabe en cualquier GPU consumer, incluidas integradas, y en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: carga directa con `torchxrayvision` y `safetensors`; exportación a ONNX o TorchScript para servir con ONNX Runtime o Triton; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera del orden de milisegundos por imagen en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant (este modelo) | 7.049.682 | Imagen 224×224 (estándar TorchXRayVision) | 18 patologías torácicas | Apache-2.0 | Hugging Face (safetensors) |
| torchxrayvision/densenet121-res224-all | 7.049.682 | Imagen 224×224 | 18 patologías torácicas | Apache-2.0 | Hugging Face (pickle) |
| torchxrayvision DenseNet-121 (subconjuntos: NIH, CheXpert, MIMIC) | ~7 M | Imagen 224×224 | Subconjunto de patologías | Apache-2.0 | Hugging Face |
| CheXpert / NIH baselines (ResNet-50, EfficientNet) | 25-66 M | Imagen 224×224 | 14-18 patologías | Variable según dataset | Repositorios de investigación |

La diferencia principal frente al modelo original de TorchXRayVision es el formato: safetensors evita la ejecución de código al cargar, mientras que el resto de especificaciones (arquitectura, parámetros, etiquetas) son idénticas. Frente a baselines tipo ResNet-50 o EfficientNet, DenseNet-121 ofrece un compromiso de parámetros y rendimiento bien conocido en radiografía torácica, aunque no se dispone de métricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: el modelo no está validado clínicamente y no debe usarse para diagnóstico ni para decisiones de tratamiento.
- Los pesos originales se entrenaron sobre datasets públicos (NIH, CheXpert, MIMIC-CXR, PadChest y otros), algunos con licencia solo para investigación; el uso comercial puede requerir revisión legal adicional aunque la licencia del artefacto sea Apache-2.0.
- Sesgos conocidos: los datasets de radiografía torácica presentan sesgos demográficos, de equipo y de centro hospitalario; el modelo puede rendir peor en poblaciones subrepresentadas.
- Riesgo de alucinación en sentido amplio: al ser un clasificador multi-etiqueta, puede producir falsos positivos y falsos negativos; los umbrales de operación del `config.json` están fijados y no se adaptan al caso.
- Limitaciones de entrada: solo admite imágenes de radiografía de tórax en el formato esperado por TorchXRayVision; no procesa texto ni otros tipos de imagen.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-16, por lo que no hay evidencia comunitaria de uso ni de reproducibilidad más allá de la afirmación de la model card.
- El tamaño del repositorio figura como 0.0 GB en los metadatos del Hub, lo que puede indicar que los pesos no están realmente subidos o que el cálculo de tamaño no se ha actualizado; conviene verificarlo antes de depender del repositorio.
- No hay información sobre el pipeline de inferencia en el Hub (`pipeline: no disponible`), por lo que la integración debe hacerse manualmente con `torchxrayvision` y `safetensors`.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5HafxG1aW8ekBfkqDcEtGKtsCCE39efXNUK1nVAvQaXv9feV-s42-be33a7
- Modelo original: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Repositorio TorchXRayVision: https://github.com/mlmed/torchxrayvision
- Paper TorchXRayVision (Cohen et al.): https://arxiv.org/abs/2111.00595
- Commit de referencia citado en la model card: `588eadcc6a744da71f8dce768bc974ec629443f5`
