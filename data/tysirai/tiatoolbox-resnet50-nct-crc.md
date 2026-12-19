# tysirai/TIAToolbox-ResNet50-NCT-CRC

## Resumen

TIAToolbox-ResNet50-NCT-CRC es un modelo de clasificación multiclase de imágenes histopatológicas, publicado por TysirAI bajo el identificador `tysirai/TIAToolbox-ResNet50-NCT-CRC`. Se trata de un empaquetado en formato `hosted` (librería `tysirai`) de los pesos ResNet50 preentrenados por TIAToolbox, reentrenados sobre el conjunto NCT-CRC-HE-100K-NONORM para clasificar parches de tejido colorrectal teñido con H&E en nueve clases tisulares (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR y TUM).

El modelo no es un modelo de lenguaje: es un clasificador de visión por computador orientado a patología digital. Su relevancia radica en que ofrece una interfaz estandarizada (entrada `images`, salidas `cls:logits`, `cls:probs` y `cls:label`) con fidelidad verificada frente al pipeline original de TIAToolbox (diferencias de 0.0e+00 en el conjunto de fidelidad), lo que facilita su integración en flujos de análisis de tejidos.

El modelo cuenta con 23.579.593 parámetros y un tamaño de repositorio de 0,1 GB, lo que lo hace muy ligero y desplegable en hardware modesto. Está marcado explícitamente como de uso exclusivo en investigación y no apto para diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (red neuronal convolucional residual) |
| Parametros totales | 23.579.593 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 224 x 224 píxeles a 0,5 mpp) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 (pesos y datos de entrenamiento); código Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ResNet50, una red convolucional residual de 50 capas con conexiones de salto, ampliamente utilizada en clasificación de imágenes. La entrada es un parche RGB de 224 x 224 píxeles a una resolución de 0,5 mpp (micrones por píxel), escalado al rango [0, 1] mediante `ToTensor` y sin normalización adicional, siguiendo el preprocesamiento predefinido de TIAToolbox. Los parches de otro tamaño se redimensionan de forma bilineal y se recortan al centro a 224 x 224.

El entrenamiento se realizó sobre el conjunto NCT-CRC-HE-100K-NONORM (la versión sin normalización de color), que clasifica tejido colorrectal en nueve clases: ADI (tejido adiposo), BACK (fondo), DEB (debris), LYM (linfocitos), MUC (moco), MUS (músculo liso), NORM (tejido normal), STR (estroma) y TUM (tumor). No se dispone de información sobre el número de épocas, hiperparámetros, técnicas de aumento de datos ni si se aplicó algún tipo de regularización o ajuste fino adicional. Los pesos originales provienen de TIACentre/TIAToolbox_pretrained_weights (commit eb2f3115) y el modelo se publica con fidelidad verificada frente al pipeline original.

## Capacidades

- Clasificación multiclase de parches histopatológicos de tejido colorrectal en nueve clases tisulares.
- Procesamiento de imágenes RGB de 224 x 224 píxeles a 0,5 mpp, con redimensionado y recorte central automático para otras resoluciones.
- Salida de logits y probabilidades por clase (`cls:logits`, `cls:probs`) y etiqueta predicha (`cls:label`).
- Integración mediante la librería `tysirai` con una interfaz de carga y ejecución estandarizada.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni visión general más allá de la clasificación de parches histológicos.

## Casos de uso

- Análisis automatizado de biopsias colorrectales en investigación: el modelo clasifica parches de tejido en las nueve clases de Kather et al., permitiendo cuantificar la proporción de tumor, estroma, linfocitos y tejido normal en una muestra. Es adecuado porque está entrenado específicamente sobre NCT-CRC-HE-100K-NONORM con la misma resolución y preprocesamiento.
- Segmentación tisular a nivel de parche en pipelines de patología digital: al procesar una imagen completa dividida en parches de 224 x 224 a 0,5 mpp, se puede construir un mapa de clases tisulares para su posterior análisis morfométrico.
- Extracción de características para modelos de supervivencia o predicción de biomarcadores: los logits y probabilidades por clase pueden servir como entrada a modelos secundarios de análisis clínico en investigación.
- Control de calidad de datasets histológicos: el modelo puede emplearse para verificar la coherencia de etiquetas en conjuntos de parches anotados, detectando posibles errores de clasificación.
- Experimentos de transferencia de aprendizaje en patología computacional: al ser un ResNet50 ligero (23,6 M de parámetros), puede servir como punto de partida para ajuste fino en tareas relacionadas con tejido colorrectal.
- Evaluación comparativa de pipelines de preprocesamiento: dado que el modelo tiene fidelidad verificada frente al pipeline original de TIAToolbox, es útil como referencia para validar implementaciones propias de preprocesamiento y clasificación.
- Docencia y prototipado en análisis de imagen médica: su tamaño reducido (0,1 GB) y su interfaz simple permiten desplegarlo en entornos de aprendizaje sin requisitos de hardware elevados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para un lote pequeño en precisión FP32, dado el tamaño de 23,6 M de parámetros (aproximadamente 94 MB en FP32). En FP16 o cuantización, el consumo sería aún menor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe en GPUs de consumo como GTX 1650, RTX 3050, RTX 4060 o superiores. También puede ejecutarse en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 2 GB o más de VRAM.
- Opciones de despliegue: la librería `tysirai` (carga mediante `tysirai.load("hf://tysirai/TIAToolbox-ResNet50-NCT-CRC@v1")`); al estar en formato safetensors, también puede cargarse con PyTorch u otras librerías compatibles. No se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI, que no están orientados a modelos de visión de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIAToolbox-ResNet50-NCT-CRC | 23,6 M | 224 x 224 px a 0,5 mpp | Clasificación de 9 clases tisulares colorrectales | CC-BY-4.0 (pesos) | Hugging Face (tysirai) |
| ResNet50 original (TIAToolbox, kather100k) | 23,6 M | 224 x 224 px | Clasificación de 9 clases tisulares | Según datos de entrenamiento (CC-BY-4.0) | TIACentre/TIAToolbox_pretrained_weights |
| Otros clasificadores de parches histológicos (p. ej. basados en EfficientNet o ViT) | no disponible | no disponible | Clasificación tisular | variable | no disponible |

No se dispone de datos comparativos de rendimiento (exactitud, F1, AUC) en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Uso exclusivo en investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse para diagnóstico clínico ni toma de decisiones médicas.
- Diferencia de normalización de color: el entrenamiento usa NCT-CRC-HE-100K-NONORM (sin normalización), mientras que el conjunto de test CRC-VAL-HE-7K está normalizado con Macenko, por lo que la tinción difiere de la de entrenamiento y puede afectar al rendimiento en datos reales.
- Orden de clases: las salidas siguen el orden de histo/crc (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM), que difiere del orden que usa TIAToolbox (BACK, NORM, DEB, TUM, ADI, MUC, MUS, STR, LYM). Es imprescindible mapear correctamente las etiquetas para evitar errores.
- Preprocesamiento específico: requiere escalado a [0, 1] sin normalización y redimensionado bilineal con recorte central a 224 x 224; desviarse de este preprocesamiento puede degradar la fidelidad de las predicciones.
- Sesgos conocidos: no se dispone de información sobre sesgos demográficos, de centro hospitalario o de tipo de escáner en los datos de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificación errónea en parches ambiguos o con artefactos de tinción.
- Restricciones de licencia: los pesos y los datos de entrenamiento están bajo CC-BY-4.0, lo que permite uso comercial con atribución; el código está bajo Apache-2.0. No obstante, la restricción de "research use only" de la model card debe respetarse.
- Limitaciones de contexto: el modelo solo procesa parches de 224 x 224 a 0,5 mpp; no está diseñado para imágenes de mayor resolución sin un pipeline de división en parches.
- Caveat de producción: al ser un modelo de investigación con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de validación externa ni de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet50-NCT-CRC
- Paper de TIAToolbox: Pocock et al., TIAToolbox as an end-to-end library for advanced tissue image analytics, Communications Medicine, 2022
- Código original: https://github.com/TissueImageAnalytics/tiatoolbox
- Pesos originales: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet50-kather100k.pth
- Documentación de pesos preentrenados de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
- Dataset de entrenamiento: NCT-CRC-HE-100K-NONORM (Kather et al., 2019)
