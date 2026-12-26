# tysirai/TIAToolbox-ResNet50-PCam

## Resumen

TIAToolbox-ResNet50-PCam es un modelo de clasificación multiclase para imágenes histopatológicas, publicado por el usuario tysirai dentro del catálogo TysirAI como un "rebuild" del modelo original de TIAToolbox. Se trata de una ResNet-50 entrenada para detectar tejido metastásico en parches de PatchCamelyon (secciones de ganglios linfáticos) de 96 x 96 píxeles a 1.0 mpp, con dos clases de salida: no tumor y tumor.

El modelo se distribuye con la librería propia `tysirai`, no con transformadores estándar, y expone una interfaz de entrada `images` y salidas `cls:logits`, `cls:probs` y `cls:label`. Los pesos provienen de TIACentre/TIAToolbox_pretrained_weights (commit eb2f3115) y se han empaquetado como `model.safetensors` sin modificar el comportamiento: la fidelidad respecto al pipeline original es de 0.0e+00 en el conjunto de fidelidad.

Su relevancia es limitada y de nicho: sirve como referencia reproducible y ligera para pipelines de análisis de imagen tisular en investigación, no como modelo de propósito general. Es un modelo de visión pura, sin capacidades de texto, razonamiento ni tool calling, y su uso está restringido a investigación, no a diagnóstico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN de clasificación de imágenes), reconstruida para la librería TysirAI |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen de 96 x 96 píxeles) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | CC0-1.0 para los pesos y los datos de entrenamiento; Apache-2.0 para el código |
| Formato de pesos | safetensors (`model.safetensors`, con la misma SHA-256 que la versión v2) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50, una red neuronal convolucional residual de 50 capas con bloques bottleneck, adaptada por TIAToolbox a la clasificación binaria de parches histopatológicos. La entrada es un parche RGB de 96 x 96 píxeles a 1.0 mpp (micrómetros por píxel), escalado a [0, 1] con ToTensor y sin normalización, tal como define el preprocesamiento predefinido de TIAToolbox; los parches de otro tamaño se redimensionan de forma bilineal y se recortan al centro a 96 píxeles.

Los pesos proceden del repositorio TIACentre/TIAToolbox_pretrained_weights (commit eb2f3115), que TIAToolbox publica bajo la licencia de sus datos de entrenamiento. El conjunto de datos de entrenamiento declarado es `tysirai/PatchCamelyon-Cls@v1` (train), derivado de PatchCamelyon (Veeling et al., 2018), un corpus de parches de ganglios linfáticos con etiquetas de tumor o no tumor. No se dispone de información sobre número de tokens, composición detallada del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales; el proceso de reconstrucción v3 simplemente reempaqueta los pesos originales en safetensors y descarga el archivo original la primera vez que se carga.

## Capacidades

- Clasificación binaria (multiclase de dos etiquetas) de parches histopatológicos de 96 x 96 píxeles: las salidas son `cls:logits` (tensor B x C), `cls:probs` (opcional) y `cls:label` (opcional, int64).
- Orden de salida: no tumor, tumor, coherente con TIAToolbox y con histo/pcam.
- Preprocesamiento integrado: escalado a [0, 1] con ToTensor sin normalización; redimensionado bilineal y recorte central para parches de otro tamaño.
- Inferencia por lotes (`B` es la dimensión de lote en las salidas).
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, audio, tool calling, function calling, agentes ni capacidades multilingües; es un modelo de clasificación de imagen especializado.
- Fidelidad verificada: las probabilidades coinciden con el pipeline original con una diferencia de 0.0e+00 en el conjunto `fidelity`.

## Casos de uso

- Investigación en patología computacional: el modelo clasifica parches de ganglios linfáticos como tumor o no tumor, adecuado como línea base reproducible en estudios de detección de metástasis sobre PatchCamelyon a 96 x 96 píxeles y 1.0 mpp.
- Pipeline de preprocesado y anotación automática: se puede integrar en un flujo que trocea una imagen whole-slide en parches, aplica el redimensionado y recorte central que exige el modelo y obtiene etiquetas por parche con `cls:label`.
- Validación de pipelines propios: al ser un rebuild con fidelidad de 0.0e+00 frente al original, sirve para comprobar que una implementación de TIAToolbox reproduce exactamente los resultados de la librería original.
- Docencia y experimentación: coste de descarga reducido (repositorio de 0.1 GB) y carga con una sola llamada dentro de la librería `tysirai`, útil para demostrar clasificación de imagen médica sin infraestructura compleja.
- Benchmarking de modelos de patología: como punto de comparación cuantitativo (logits y probabilidades) frente a clasificadores más recientes sobre el mismo conjunto de parches.
- Prototipado de sistemas de triaje de parches: filtrar parches candidatos a tumor para revisión humana posterior, siempre en contexto de investigación y nunca como decisión clínica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con datos verificados; el repositorio pesa 0.1 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible; una ResNet-50 de clasificación a 96 x 96 píxeles es un modelo ligero que previsiblemente funciona en GPU de consumo, aunque no hay mediciones publicadas que lo confirmen.
- Si cabe en GPU de consumo y en cuáles: no disponible con datos verificados.
- Opciones de despliegue: carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/TIAToolbox-ResNet50-PCam@v3")`), que requiere una versión de TysirAI posterior a v0.1.6; las versiones anteriores cargan la v2. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIAToolbox-ResNet50-PCam (este modelo) | ResNet-50 | Parche RGB 96 x 96, 1.0 mpp | 2 (no tumor, tumor) | Pesos CC0-1.0, código Apache-2.0 | Librería `tysirai`, catálogo TysirAI |
| ResNet50-PCam original de TIAToolbox | ResNet-50 | Parche RGB 96 x 96, 1.0 mpp | 2 | Licencia de los datos de entrenamiento de TIAToolbox | TIACentre/TIAToolbox_pretrained_weights (pesos `.pth`) |
| Otros clasificadores de PatchCamelyon | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia principal frente al original de TIAToolbox es el empaquetado: pesos en safetensors con SHA-256 idéntica a la v2 y descarga del archivo original en la primera carga, sin cambios en las salidas.

## Limitaciones y advertencias

- Uso exclusivo en investigación; el propio autor indica que no es apto para diagnóstico.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos en la clasificación de parches: no se han publicado métricas de precisión, sensibilidad ni especificidad en la información disponible.
- Dominio muy restringido: solo parches de ganglios linfáticos de PatchCamelyon a 96 x 96 píxeles y 1.0 mpp; otros tejidos, resoluciones o modalidades quedan fuera de su ámbito.
- El preprocesamiento es obligatorio y específico: escalado a [0, 1] sin normalización, con redimensionado bilineal y recorte central para tamaños distintos; aplicar otra normalización altera las salidas.
- Licencia CC0-1.0 en pesos y datos de entrenamiento y Apache-2.0 en código, pero TIAToolbox advierte de que sus pesos siguen la licencia de sus datos de entrenamiento; conviene revisar esa condición antes de un uso comercial.
- Dependencia de una librería propia (`tysirai`) y de una versión posterior a v0.1.6; las versiones anteriores cargan la v2.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre el equilibrio de clases.
- El recuento de parámetros no está verificado, por lo que no deben hacerse estimaciones de recursos a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet50-PCam
- Pesos originales de TIAToolbox: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet50-pcam.pth
- Código original de TIAToolbox: https://github.com/TissueImageAnalytics/tiatoolbox
- Documentación de pesos preentrenados de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
- Paper: Pocock et al., TIAToolbox as an end-to-end library for advanced tissue image analytics, Communications Medicine, 2022
