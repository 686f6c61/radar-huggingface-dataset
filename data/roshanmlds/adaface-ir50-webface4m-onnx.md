# roshanmlds/adaface-ir50-webface4m-onnx

## Resumen

AdaFace-IR50-WebFace4M-ONNX es una exportación a formato ONNX del modelo AdaFace con backbone IR-50 (ResNet de 50 capas adaptado a reconocimiento facial) entrenado sobre el conjunto WebFace4M. Lo publica el usuario roshanmlds en Hugging Face y está pensado para la tarea de extracción de características de imagen (`image-feature-extraction`), en concreto para generar embeddings faciales que permitan verificación e identificación de rostros mediante similitud coseno.

No es un modelo generativo ni un LLM: es un extractor de embeddings de 512 dimensiones (cabecera estándar en los modelos de reconocimiento facial basados en ArcFace/AdaFace). Su interés radica en que implementa la idea de AdaFace (publicada en el paper arXiv:2204.00964), que pondera la pérdida de margen en función de la calidad de la imagen, de forma que las muestras de baja calidad (borrosas, mal iluminadas, de baja resolución) no penalizan tanto durante el entrenamiento y el modelo resulta más robusto en condiciones reales.

El repositorio pesa 0,2 GB y contiene pesos en ONNX, lo que facilita su despliegue en entornos de inferencia sin necesidad de PyTorch, tanto en servidor como en dispositivos con runtime ONNX. El acceso está restringido (gated) y la licencia se etiqueta como `training-data-terms`, por lo que su uso comercial exige revisar las condiciones del conjunto de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (backbone IR-50, variante de ResNet-50 adaptada a reconocimiento facial) con pérdida AdaFace |
| Parametros totales | no disponible (el tamaño del repo es de 0,2 GB, compatible con un modelo de decenas de millones de parámetros en ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en ONNX; podría cuantizarse con las herramientas estándar de ONNX Runtime, pero no se documentan variantes publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | training-data-terms (`license:other`) |
| Formato de pesos | ONNX |
| Dimensión del embedding | no disponible en la model card (la configuración habitual de IR-50 con AdaFace es de 512 dimensiones) |
| Tarea | image-feature-extraction / face-recognition |
| Dataset de entrenamiento | WebFace4M (según el nombre del modelo) |

## Arquitectura y entrenamiento

El modelo sigue la línea clásica de reconocimiento facial profundo: un backbone convolucional IR-50 que extrae un vector de características a partir de una cara alineada y recortada, entrenado con una función de pérdida de margen angular. La aportación de AdaFace (arXiv:2204.00964) es reemplazar el margen fijo de ArcFace por un margen adaptativo que depende de la norma de la característica de la imagen, que actúa como proxy de su calidad: las imágenes con poca calidad reciben un margen menor y no dominan el gradiente.

El autor indica que el entrenamiento se realizó sobre WebFace4M, un conjunto de aproximadamente 4 millones de imágenes faciales de identidades web, lo que suele traducirse en un buen equilibrio entre precisión de verificación y ligereza del modelo. No se documentan en la información disponible los hiperparámetros concretos (tamaño de entrada, resolución, número de épocas, composición exacta del dataset, uso de augmentation o de técnicas de RLHF/DPO, que no aplican a este tipo de modelos).

La exportación a ONNX es la única transformación explícita documentada; el repositorio no incluye información sobre precisión de la exportación (FP32, FP16) ni sobre optimizaciones aplicadas al grafo.

## Capacidades

- Extracción de embeddings faciales: produce un vector de características por imagen de rostro, usable para verificación (1:1) e identificación (1:N) mediante similitud coseno o distancia euclídea.
- Robustez ante imágenes de baja calidad: la pérdida AdaFace está diseñada para mejorar el rendimiento en caras borrosas, con poca luz, oclusiones parciales o baja resolución.
- Reconocimiento facial a gran escala: adecuado para búsqueda en galerías y clustering de identidades.
- Inferencia con ONNX Runtime: no requiere PyTorch en producción y puede ejecutarse en CPU, GPU o aceleradores compatibles con ONNX.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión.
- No se documentan capacidades de detección de caras, alineación facial ni atributos faciales; el modelo es un extractor de embeddings que asume un recorte de cara alineado.

## Casos de uso

- Verificación de identidad en onboarding digital: se compara el embedding de una selfie con el del documento de identidad; el modelo es adecuado porque la pérdida AdaFace reduce la penalización de las capturas de baja calidad típicas de cámaras de móvil.
- Control de acceso y presencia: comparar el embedding de la imagen de cámara con una galería interna de empleados o residentes; ONNX permite desplegar en dispositivos edge sin dependencias de PyTorch.
- Búsqueda y agrupación de fotos en una galería: calcular embeddings de todas las caras de un archivo fotográfico y agruparlas por similitud coseno para etiquetar personas.
- Deduplicación de identidades en bases de datos de clientes o usuarios: detectar registros duplicados comparando embeddings en lugar de nombres o documentos, lo que ayuda a combatir el fraude de identidad.
- Análisis de calidad y supervisión en entornos multitudinarios: contar o seguir personas en grabaciones de tiendas, aeropuertos o eventos, siempre que se cumpla la normativa de protección de datos aplicable.
- Moderación de contenido y verificación de cuentas en plataformas sociales: comprobar si una cuenta publica fotos de la misma persona en contextos de suplantación, usando el modelo como componente de similitud en un pipeline de revisión.
- Preprocesado para sistemas de re-identificación o pipelines de visión más amplios: el embedding facial puede servir como característica de entrada en modelos posteriores (por ejemplo, para vincular una cara entre varias cámaras).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio no incluye métricas de verificación (LFW, CFP-FP, AgeDB-30), ni resultados de identificación (IJB-B, IJB-C) que permitan comparar la exportación ONNX con el modelo original en PyTorch.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; con un tamaño de repositorio de 0,2 GB los pesos en ONNX ocupan aproximadamente esa cifra en memoria, por lo que la inferencia cabe en cualquier GPU consumer con holgura (menos de 1 GB de VRAM adicional para activaciones con batch pequeño).
- GPU recomendadas: no es necesario hardware de datacenter; una RTX 4090, RTX 3060 o incluso una GTX 1650 son suficientes. Para procesamiento por lotes a gran escala, A100 o H100 permitirían mayor throughput, aunque la ganancia está limitada por el tamaño reducido del modelo.
- GPU consumer: sí, cabe fácilmente; el modelo está pensado para ejecutarse en equipos modestos y en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT y otros execution providers), Triton Inference Server con backend ONNX, y conversión adicional a otros formatos si se necesita. No es compatible tal cual con vLLM, llama.cpp u Ollama porque no es un LLM.
- Latencia y throughput: no disponibles; dependen del hardware y del tamaño de entrada, que la información disponible no especifica.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Contexto / entrada | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AdaFace-IR50-WebFace4M-ONNX (este) | IR-50 | no disponible | imagen facial | ONNX | training-data-terms (gated) | Hugging Face, acceso restringido |
| AdaFace (repositorio original del paper) | IR-50, IR-101, etc. | decenas de millones | imagen facial | PyTorch | MIT (según el repositorio original) | GitHub y Hugging Face |
| ArcFace / InsightFace (IR-50 y variantes) | IR-50, IR-100 | decenas de millones | imagen facial | ONNX/PyTorch | MIT para el código; datasets propios | InsightFace model zoo |
| no disponible | - | - | - | - | - | - |

Los valores de parámetros y rendimiento de los modelos comparables no se detallan en la información proporcionada; se recomienda consultar la página del modelo original de AdaFace y el model zoo de InsightFace para una comparación numérica con métricas de LFW, CFP-FP o IJB-C.

## Limitaciones y advertencias

- El modelo no detecta ni alinea rostros; espera recortes de cara alineados y su rendimiento cae si la alineación es incorrecta.
- Sesgos: entrenado con WebFace4M, un dataset de imágenes web que puede sobrerrepresentar ciertas demografías; los sistemas de reconocimiento facial son propensos a sesgos de precisión por género, etnia y edad, y este repositorio no publica análisis de subgrupos.
- Riesgo de falsos positivos en identificación 1:N con galerías grandes; deben usarse umbrales calibrados sobre datos propios.
- Licencia `training-data-terms` y acceso gated: es obligatorio aceptar las condiciones en Hugging Face y revisar los términos del conjunto de datos de entrenamiento antes de cualquier uso comercial.
- La condición gated y la falta de una model card detallada complican la auditoría y reproducibilidad; no se documenta la versión exacta del backbone ni el proceso de exportación.
- Cumplimiento normativo: el reconocimiento facial está sujeto a regulación estricta en la UE (RGPD, Reglamento de IA); el uso en espacios públicos o para identificación biométrica requiere base jurídica y evaluación de impacto.
- El modelo es un componente de un sistema más amplio: la precisión final depende del detector, alineador y umbral elegidos, no solo del extractor de embeddings.
- No hay métricas publicadas de precisión, por lo que se recomienda validar con un conjunto propio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roshanmlds/adaface-ir50-webface4m-onnx
- Paper AdaFace (arXiv:2204.00964): https://arxiv.org/abs/2204.00964
- Repositorio original de AdaFace: no disponible en la información proporcionada
- Repositorio de InsightFace: no disponible en la información proporcionada
