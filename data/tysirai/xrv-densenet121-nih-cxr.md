# tysirai/XRV-DenseNet121-NIH-CXR

## Resumen

XRV-DenseNet121-NIH-CXR es un modelo de clasificación multilabel de radiografías de tórax entrenado sobre el conjunto NIH ChestX-ray14 y publicado por el usuario tysirai bajo el formato del ecosistema TysirAI. No es un modelo de lenguaje: se trata de una red convolucional DenseNet-121 con 7.049.682 parámetros que recibe imágenes y devuelve, para cada una, un vector de probabilidades y logits por clase (las 14 patologías torácicas del dataset NIH).

Los pesos provienen del proyecto TorchXRayVision de Joseph Paul Cohen et al. (MIDL 2020 y MIDL 2022), donde se entrenó una DenseNet-121 con aumento de datos (rotación ±45°, traslación 15%, escalado 15%) sobre NIH ChestX-ray14. Esta versión v3 los redistribuye en formato safetensors con los valores sin modificar, empaquetados como modelo "hosted" con una interfaz declarada de entrada `images` y salidas `multilabel:probs` y `multilabel:logits`.

Su relevancia es doble: por un lado, ofrece un punto de partida reproducible para clasificación de patologías en radiografía de tórax; por otro, su model card advierte explícitamente de que el split de entrenamiento no es el oficial de NIH, lo que invalida cualquier comparación directa con métricas publicadas sobre el split de test estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN, clasificación multilabel) |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | CC-BY-4.0 (pesos); Apache-2.0 (código); datos de entrenamiento: mixed |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una DenseNet-121, una red convolucional con conexiones densas entre bloques, adaptada a clasificación multilabel sobre las 14 etiquetas de NIH ChestX-ray14 (atelectasia, cardiomegalia, efusión, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, hernia y derrame pleural). El modelo produce simultáneamente logits y probabilidades por clase (`Tensor(B, K)`).

El entrenamiento se realizó con el script `scripts/train_model.py` de TorchXRayVision usando un split aleatorio 80/20 por paciente (`GroupShuffleSplit`, semilla 0), no el split oficial del dataset. Los datos de entrenamiento proceden del repositorio `tysirai/NIH-ChestXray14-Cls` (split de train). El preprocesado incluyó aumentos de rotación hasta ±45°, traslación del 15% y escalado del 15%. Esta versión v3 solo convierte los pesos originales a safetensors y los renombra según el nodo de red del grafo; los valores numéricos son idénticos a los pesos originales de TorchXRayVision.

## Capacidades

- Clasificación multilabel de radiografías de tórax en las 14 patologías de NIH ChestX-ray14.
- Salida dual: probabilidades (`multilabel:probs`) y logits (`multilabel:logits`) por clase, aptas para umbralización o post-procesado.
- Procesamiento por lotes (`Tensor(B, K)`), lo que permite inferencia sobre batches de imágenes.
- Integración con el runtime `tysirai` mediante `tysirai.load("hf://tysirai/XRV-DenseNet121-NIH-CXR@v3")`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un clasificador de imagen.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Triage automatizado en radiografía de tórax: usar las probabilidades por clase para priorizar estudios con alta probabilidad de neumotórax, efusión o cardiomegalia en un flujo de lectura asistida.
- Etiquetado asistido de datasets: pre-anotar grandes volúmenes de radiografías para reducir el coste de revisión manual, aplicando umbrales por clase ajustables sobre `multilabel:probs`.
- Investigación en clasificación multilabel médica: servir como baseline reproducible para comparar arquitecturas o estrategias de aumento de datos sobre NIH ChestX-ray14.
- Detección de hallazgos secundarios: aprovechar las 14 salidas simultáneas para señalar patologías coexistentes que podrían pasar desapercibidas en una lectura centrada en un único hallazgo.
- Evaluación de robustez y generalización entre dominios: al estar basado en TorchXRayVision, es adecuado para estudiar el comportamiento del modelo frente a imágenes de otras fuentes, siempre que se respete la advertencia sobre el split.
- Prototipado de pipelines de visión médica: integrar el modelo en un servicio que reciba imágenes y devuelva logits/probabilidades para alimentar sistemas de alerta o dashboards clínicos.
- Docencia y formación: ilustrar el funcionamiento de una DenseNet-121 en clasificación multilabel con datos reales de radiografía torácica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas (AUC por clase, precisión, recall) ni comparaciones numéricas, y advierte de que el split de entrenamiento no es el oficial, por lo que cualquier métrica obtenida sobre el test oficial de NIH ChestX-ray14 estaría contaminada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (7,05 M de parámetros, aproximadamente 28 MB en FP32 y 14 MB en FP16), más el coste de activaciones de DenseNet-121 para el tamaño de lote y resolución de entrada; no se proporcionan cifras exactas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, sin restricciones prácticas por memoria.
- Opciones de despliegue: runtime `tysirai` (interfaz declarada en la model card); al proceder de TorchXRayVision, los pesos originales son compatibles con PyTorch, lo que permite exportar a ONNX u otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XRV-DenseNet121-NIH-CXR (este) | 7,05 M | Clasificación multilabel CXR (14 clases) | Imagen | CC-BY-4.0 (pesos) | Hugging Face (tysirai) |
| TorchXRayVision DenseNet-121 NIH (original) | 7,05 M | Clasificación multilabel CXR | Imagen | CC-BY-4.0 | GitHub (mlmed/torchxrayvision) |
| Otras DenseNet-121 de TorchXRayVision (p. ej. CheXpert, MIMIC) | ~7 M | Clasificación multilabel CXR | Imagen | CC-BY-4.0 | GitHub (mlmed/torchxrayvision) |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la única diferencia documentada frente al modelo original de TorchXRayVision es el formato (safetensors frente a `.pt`) y el renombrado de capas, sin cambios en los valores de los pesos.

## Limitaciones y advertencias

- Contaminación del split: el entrenamiento usó un split aleatorio 80/20 por paciente con semilla 0, no el split oficial de NIH ChestX-ray14; es probable que imágenes del test oficial estén en los datos de entrenamiento, por lo que las métricas sobre ese test no son válidas.
- Sesgos de datos: NIH ChestX-ray14 presenta desequilibrio entre clases y sesgos demográficos e institucionales propios del dataset; el modelo los hereda.
- Riesgo de alucinación en sentido amplio: como clasificador, puede producir falsos positivos y falsos negativos; no debe usarse como diagnóstico autónomo sin validación clínica.
- Limitación de dominio: es un modelo de radiografía de tórax frontal; no está validado para otras modalidades ni para poblaciones fuera de la distribución de entrenamiento.
- Licencia: pesos bajo CC-BY-4.0 (requiere atribución), código bajo Apache-2.0 y datos de entrenamiento con licencias mixtas ("mixed"), lo que puede condicionar el uso comercial de los datos subyacentes.
- Sin información sobre cuantizaciones ni sobre rendimiento en producción; la model card no documenta latencias ni métricas.
- El repositorio tiene tamaño 0.0 GB según los metadatos del Hub, lo que puede indicar que los pesos no están almacenados íntegramente en el repo o que se sirven de forma "hosted".

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/XRV-DenseNet121-NIH-CXR
- Dataset de entrenamiento: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
- Código original (TorchXRayVision): https://github.com/mlmed/torchxrayvision
- Pesos originales: https://github.com/mlmed/torchxrayvision/releases/download/v1/nih-densenet121-d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt
- Paper TorchXRayVision (MIDL 2022): https://arxiv.org/abs/2111.00595
- Paper generalización cross-domain en X-ray (MIDL 2020): https://arxiv.org/abs/2002.02497
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
