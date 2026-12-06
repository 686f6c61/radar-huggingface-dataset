# onnx-community/sam2.1-hiera-base-plus-ONNX

## Resumen

SAM 2.1 Hiera Base Plus es un modelo de segmentación de imágenes y vídeo desarrollado originalmente por Meta AI (Facebook) como parte de la familia Segment Anything Model 2.1. Esta ficha concreta corresponde a la conversión a formato ONNX publicada por la comunidad `onnx-community`, que facilita su despliegue en entornos que no dependen de PyTorch, como navegadores, aplicaciones de escritorio o servicios en lenguajes distintos de Python.

El modelo resuelve el problema de la segmentación promptable: dado un punto, una caja, una máscara o una combinación de ellos, genera la máscara del objeto correspondiente, y puede propagar esa segmentación a lo largo de un vídeo manteniendo la identidad del objeto. La variante Hiera Base Plus emplea un backbone jerárquico Hiera, lo que reduce el coste computacional frente a los ViT planos de la primera generación de SAM.

La relevancia de esta versión ONNX radica en su portabilidad: permite ejecutar el modelo con ONNX Runtime en CPU, GPU o aceleradores web (WebGPU/WebAssembly), sin necesidad de CUDA ni de un entorno Python completo. El repositorio ocupa aproximadamente 0,9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Segment Anything Model 2.1 con backbone jerárquico Hiera (image encoder + prompt encoder + mask decoder + memory attention para vídeo) |
| Parámetros totales | no disponible (variante "Base Plus" del backbone Hiera; cifra exacta no publicada en la información disponible) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica en el sentido de LLM; el modelo procesa imágenes y secuencias de vídeo, con memoria de objetos a lo largo de fotogramas |
| Tipos de cuantización | el repositorio incluye pesos en formato ONNX; el tag `quantized` aparece en `base_model` pero no se detallan los esquemas de cuantización aplicados (no disponible) |
| Idiomas soportados | no aplica (modelo de visión, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 0,9 GB); el modelo base original está en PyTorch/safetensors |

## Arquitectura y entrenamiento

SAM 2.1 sigue la arquitectura de SAM 2, compuesta por un codificador de imagen (backbone Hiera en esta variante), un codificador de prompts que transforma puntos, cajas y máscaras en embeddings, un decodificador de máscaras que fusiona ambas señales y, para vídeo, un módulo de atención sobre memoria que propaga la información entre fotogramas. La variante "Base Plus" se sitúa entre las versiones pequeña y grande del backbone, ofreciendo un compromiso entre precisión y coste de inferencia.

Los detalles concretos de entrenamiento del modelo original (número de imágenes, tokens, composición del dataset SA-V y técnicas de aumento de datos) no se recogen en la información proporcionada. Esta publicación es una conversión de pesos a ONNX, no un reentrenamiento: los pesos provienen de `facebook/sam2.1-hiera-base-plus` y conservan sus características. La innovación principal de esta ficha es la exportación a ONNX, que habilita ejecución con ONNX Runtime y despliegue en navegador mediante WebGPU/WebAssembly.

## Capacidades

- Segmentación de imágenes promptable mediante puntos, cajas delimitadoras o máscaras previas.
- Segmentación de vídeo con propagación de máscaras a lo largo de fotogramas y memoria de objetos.
- Seguimiento de múltiples objetos simultáneamente en secuencias de vídeo.
- Refinamiento iterativo de máscaras añadiendo prompts positivos o negativos.
- Generación automática de máscaras (modo "segment everything") sobre una imagen.
- Ejecución en navegador y en entornos sin PyTorch gracias al formato ONNX.
- No incluye capacidades de texto, tool calling, agentes ni razonamiento lingüístico: es un modelo puramente visual.

## Casos de uso

- Edición de imagen asistida en el navegador: integrar el modelo vía ONNX Runtime Web para que el usuario seleccione un objeto con un clic y obtenga una máscara precisa sin enviar la imagen a un servidor.
- Rotoscopia y postproducción de vídeo: propagar la máscara de un actor o producto a lo largo de una secuencia para separar primer plano y fondo, aprovechando la memoria de objetos entre fotogramas.
- Anonimización de personas en vídeo: detectar y segmentar caras o cuerpos para aplicar desenfoque automático en pipelines de privacidad, con despliegue en CPU mediante ONNX Runtime.
- Análisis médico o científico de imágenes: segmentar regiones de interés (células, tejidos, lesiones) en flujos donde no se dispone de GPU NVIDIA y se prefiere un runtime portable.
- Automatización de catalogación de producto: extraer el objeto principal de fotografías de e-commerce para generar fondos transparentes o imágenes normalizadas por lotes.
- Herramientas de escritorio multiplataforma: aplicaciones en C#, Rust o JavaScript que necesiten segmentación sin embeber Python, usando ONNX Runtime como backend.
- Robótica y visión embebida: segmentación en dispositivos con aceleradores compatibles con ONNX, como parte de un pipeline de percepción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión no incluye métricas de IoU, J&F ni comparativas numéricas con otras variantes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo pesa 0,9 GB, por lo que la inferencia en FP32 en GPU requiere del orden de 1-2 GB de memoria, y menos si se aplican cuantizaciones.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA, DirectML, ROCm); para vídeo largo conviene una GPU con al menos 4-8 GB de VRAM.
- GPU de consumo: cabe en tarjetas consumer modernas (RTX 3060 en adelante) e incluso en iGPU mediante DirectML.
- Despliegue: ONNX Runtime (Python, C++, C#, JavaScript), ONNX Runtime Web con WebGPU o WebAssembly, y transformadores compatibles con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del backend, del tamaño de imagen y de si se procesa imagen suelta o vídeo.

## Comparativa con modelos similares

| Modelo | Backbone | Modalidad | Formato | Licencia |
|---|---|---|---|---|
| sam2.1-hiera-base-plus-ONNX (esta ficha) | Hiera Base Plus | Imagen y vídeo | ONNX | Apache 2.0 |
| facebook/sam2.1-hiera-base-plus | Hiera Base Plus | Imagen y vídeo | PyTorch/safetensors | Apache 2.0 |
| facebook/sam2.1-hiera-large | Hiera Large | Imagen y vídeo | PyTorch/safetensors | Apache 2.0 |
| facebook/sam2.1-hiera-tiny | Hiera Tiny | Imagen y vídeo | PyTorch/safetensors | Apache 2.0 |

La diferencia principal frente a las variantes de Meta es el formato: esta publicación ofrece pesos ONNX listos para runtimes no PyTorch, mientras que las originales requieren el ecosistema de PyTorch. Frente a las variantes Large y Tiny, Base Plus ocupa una posición intermedia en coste y precisión, aunque no se dispone de cifras comparativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto ni mantiene conversaciones; no debe evaluarse como un LLM.
- Riesgo de máscaras imprecisas en objetos muy pequeños, oclusiones severas, bordes ambiguos o imágenes de baja resolución.
- La propagación en vídeo puede derivar (drift) en secuencias largas o con cambios bruscos de apariencia.
- No se detallan sesgos del dataset de entrenamiento en la información disponible; como todo modelo de visión, puede rendir peor en dominios poco representados (imágenes médicas, satelitales, etc.).
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original de Meta por si hubiera términos adicionales.
- Al ser una conversión comunitaria, no hay garantía de paridad numérica exacta con los pesos originales; conviene validar la calidad de las máscaras en el dominio de aplicación.
- El tag `quantized` sugiere alguna forma de cuantización, pero no se especifica el esquema; verificar el comportamiento antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onnx-community/sam2.1-hiera-base-plus-ONNX
- Modelo base original: https://huggingface.co/facebook/sam2.1-hiera-base-plus
- Repositorio oficial de SAM 2 (Meta): https://github.com/facebookresearch/sam2
- ONNX Runtime: https://onnxruntime.ai/
