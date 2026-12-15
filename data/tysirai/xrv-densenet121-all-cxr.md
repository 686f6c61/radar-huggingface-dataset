# tysirai/XRV-DenseNet121-All-CXR

## Resumen

XRV-DenseNet121-All-CXR es un modelo de clasificación multilabel de radiografías de tórax publicado por el usuario tysirai en Hugging Face bajo el formato "rebuild" de la librería tysirai. Se trata de una reconstrucción de los pesos DenseNet-121 de TorchXRayVision (Cohen et al., MIDL 2020/2022) entrenados sobre un corpus agregado de siete conjuntos de datos clínicos: NIH ChestX-ray14, PadChest, CheXpert, MIMIC-CXR-JPG, las etiquetas de Google sobre NIH, OpenI y RSNA Pneumonia. El modelo no genera texto ni es un modelo de lenguaje: es un clasificador de imagen médica que devuelve probabilidades y logits por patología torácica.

Su relevancia radica en que empaqueta en un único artefacto reproducible un modelo de referencia en radiología torácica asistida por IA, con una interfaz declarada (`images` como entrada, `multilabel:probs` y `multilabel:logits` como salidas) y una ficha de fidelidad numérica frente a los pesos originales. La arquitectura es una CNN DenseNet-121 con 121 capas y aproximadamente 7-8 millones de parámetros, orientada a clasificación de imágenes de rayos X en escala de grises.

El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, con tamaño de repositorio de 0.0 GB, lo que indica que los pesos no están alojados directamente en el repositorio sino referenciados desde el release de TorchXRayVision. La licencia de los pesos figura como "unknown".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (red convolucional densa) |
| Parametros totales | No disponible de forma explícita; DenseNet-121 estándar ronda los 7-8 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Código Apache-2.0; pesos "unknown"; datos de entrenamiento "mixed" |
| Formato de pesos | No disponible en el repositorio (0.0 GB); referencia a checkpoint `.pt` de TorchXRayVision |

## Arquitectura y entrenamiento

El modelo emplea una DenseNet-121, una red convolucional con conexiones densas entre capas que concatenan los mapas de características de todas las capas previas dentro de cada bloque denso. Esta arquitectura es la adoptada por TorchXRayVision como referencia para clasificación de radiografías de tórax, y en este caso se reempaqueta como un artefacto "rebuild" de la librería tysirai con una interfaz tipada de entrada/salida.

El entrenamiento se realizó sobre un agregado de siete fuentes: NIH ChestX-ray14, PadChest, CheXpert, MIMIC-CXR-JPG, las etiquetas de Google sobre NIH, OpenI y RSNA Pneumonia. La model card indica explícitamente que se usaron particiones aleatorias por paciente de TorchXRayVision, no la partición oficial de test de NIH, por lo que es probable que imágenes del split oficial de test de NIH estén presentes en los datos de entrenamiento. La ficha de fidelidad declara una tolerancia de `atol=1e-05` y `rtol=0` para la salida `multilabel:probs` frente a los pesos originales de los autores, cuyo SHA-256 se registra en la tarjeta.

## Capacidades

- Clasificación multilabel de radiografías de tórax: devuelve un tensor de probabilidades y otro de logits de forma `(B, K)` por imagen.
- Detección simultánea de múltiples hallazgos patológicos por estudio, al tratarse de una tarea multilabel.
- Inferencia por lotes (`B` en la forma de salida) sobre imágenes en escala de grises.
- Interfaz programática mediante `tysirai.load("hf://tysirai/XRV-DenseNet121-All-CXR@v1")` y llamada `model(images=images)`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Triaje automatizado en radiología torácica: el clasificador puede priorizar estudios con alta probabilidad de hallazgos críticos en un flujo de lectura, aprovechando la salida `multilabel:probs` para ordenar la cola de revisión por riesgo.
- Segunda lectura asistida en entornos de urgencias: se ejecuta como capa de cribado sobre radiografías de tórax para señalar posibles hallazgos que el radiólogo debe revisar con atención.
- Investigación retrospectiva sobre cohortes: al estar entrenado sobre NIH, PadChest, CheXpert, MIMIC-CXR, OpenI y RSNA, permite etiquetar de forma homogénea estudios de distintas fuentes para estudios epidemiológicos.
- Validación de pipelines de imagen médica: sirve como referencia reproducible con fidelidad numérica declarada (`atol=1e-05`) para comprobar que una implementación de inferencia reproduce los pesos originales de TorchXRayVision.
- Docencia y formación: permite ilustrar el comportamiento de un clasificador multilabel sobre casos reales de conjuntos públicos de rayos X de tórax.
- Integración en sistemas de información hospitalaria: la interfaz tipada `images → multilabel:probs/logits` facilita el encadenamiento con otros módulos de un pipeline clínico de procesamiento de imagen.
- Análisis de sesgo y generalización cross-domain: al combinar múltiples dominios de datos, es útil para estudiar la variabilidad de predicciones entre fuentes (por ejemplo, NIH frente a MIMIC-CXR).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara una ficha de fidelidad numérica frente a los pesos originales (`multilabel:probs` con `atol=1e-05`, `rtol=0`), no métricas clínicas como AUC por patología.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño típico de DenseNet-121 (7-8 millones de parámetros), la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: no especificadas en la información disponible; por tamaño del modelo, cualquier GPU consumer con unos pocos GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (no confirmado en la información proporcionada).
- Opciones de despliegue: la librería `tysirai` con `tysirai.load(...)`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| XRV-DenseNet121-All-CXR (este) | DenseNet-121 | Imagen de rayos X de tórax | Código Apache-2.0; pesos unknown | Hugging Face (rebuild, pesos referenciados) |
| TorchXRayVision DenseNet-121 original | DenseNet-121 | Imagen de rayos X de tórax | Pesos no declarados por TorchXRayVision | Release de GitHub de mlmed/torchxrayvision |
| Otros modelos TorchXRayVision (p. ej. ResNet, DenseNet variantes) | CNN | Imagen de rayos X de tórax | No disponible en la información | Release de GitHub de mlmed/torchxrayvision |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Fuga de datos potencial: el entrenamiento usó particiones aleatorias por paciente de TorchXRayVision en lugar del split oficial de NIH, por lo que imágenes del test oficial de NIH pueden estar en los datos de entrenamiento; cualquier métrica evaluada sobre ese split estaría contaminada.
- Licencia de pesos "unknown": la model card indica que TorchXRayVision no declara la licencia de los pesos y que se ha preguntado al respecto en el issue mlmed/torchxrayvision#206; el uso comercial de los pesos no está garantizado.
- Licencia de datos de entrenamiento "mixed": los conjuntos agregados (NIH, PadChest, CheXpert, MIMIC-CXR, OpenI, RSNA) tienen condiciones de uso distintas y algunos requieren acuerdos de acceso; su redistribución o uso derivado debe revisarse caso por caso.
- Riesgo de alucinación en sentido clínico: como clasificador, puede producir falsos positivos y falsos negativos; no debe usarse como diagnóstico autónomo.
- Sesgos conocidos: no documentados en la información disponible; la combinación de múltiples dominios de datos puede inducir sesgos específicos por fuente.
- Repositorio de 0.0 GB: los pesos no están alojados en el repositorio de Hugging Face, sino referenciados desde el release de TorchXRayVision; la disponibilidad depende de ese enlace externo.
- Sin métricas clínicas publicadas: no hay AUC ni curvas ROC por patología en la información disponible, lo que impide evaluar su rendimiento clínico real.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües; cualquier expectativa en ese sentido es incorrecta.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/XRV-DenseNet121-All-CXR
- Paper TorchXRayVision (MIDL 2022): https://arxiv.org/abs/2111.00595
- Paper límites de generalización cross-domain (MIDL 2020): https://arxiv.org/abs/2002.02497
- Código original TorchXRayVision: https://github.com/mlmed/torchxrayvision
- Pesos originales (release v1): https://github.com/mlmed/torchxrayvision/releases/download/v1/nih-pc-chex-mimic_ch-google-openi-kaggle-densenet121-d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt
- Issue sobre licencia de pesos: https://github.com/mlmed/torchxrayvision/issues/206
