# onnx-community/sam2.1-hiera-small-ONNX

## Resumen

SAM 2.1 Hiera Small es la variante compacta del modelo Segment Anything Model 2.1 de Meta AI, un sistema de segmentación de imágenes y vídeo que combina un codificador de imágenes de tipo Hiera con un módulo de memoria para el seguimiento temporal de objetos. Esta versión concreta, publicada por la comunidad onnx-community, es una conversión a formato ONNX del modelo original `facebook/sam2.1-hiera-small`, pensada para su despliegue en entornos de inferencia que no disponen de PyTorch o que buscan optimización mediante runtimes como ONNX Runtime.

El modelo resuelve tareas de segmentación promptable: dado un punto, una caja delimitadora o una máscara de entrada, devuelve la máscara del objeto correspondiente. Su variante 2.1 añade capacidades de segmentación de vídeo con propagación de máscaras a lo largo de fotogramas, lo que lo hace relevante para aplicaciones de edición, análisis y seguimiento en vídeo. El tamaño reducido de esta variante (Hiera Small) lo sitúa en el rango de modelos ligeros, con un repo de 0,6 GB que incluye los pesos en formato ONNX.

La relevancia actual de esta conversión radica en que permite ejecutar SAM 2.1 en navegador, en dispositivos con aceleración ONNX o en pipelines de producción que prefieren ONNX Runtime frente a PyTorch, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera (codificador de imágenes jerárquico) + módulo de memoria para vídeo, transformer de segmentación promptable |
| Parametros totales | no disponible (variante "small" del modelo SAM 2.1; el repo pesa 0,6 GB en ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; no procesa texto) |
| Tipos de cuantizacion | no disponible (la model card no detalla variantes cuantizadas; el tag indica "quantized" sobre el modelo base) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

SAM 2.1 emplea un codificador de imágenes basado en Hiera, una arquitectura de transformer jerárquico diseñada para visión que reduce la redundancia espacial y mejora la eficiencia frente a los ViT tradicionales. Sobre este codificador se apoya un mecanismo de atención con prompts (puntos, cajas, máscaras) y, en el caso de vídeo, un módulo de memoria que almacena información de fotogramas anteriores para propagar las máscaras de forma consistente a lo largo del tiempo. La variante Small reduce el número de parámetros y la resolución de las características para rebajar el coste computacional.

El entrenamiento del modelo original combina datos de imágenes y vídeo a gran escala, con un pipeline de segmentación promptable que incluye fases de preentrenamiento y ajuste con anotaciones de máscaras. No se dispone en la información proporcionada del número exacto de tokens, la composición del dataset ni los detalles de RLHF o DPO, que en un modelo de visión no aplican del mismo modo. La conversión a ONNX no modifica los pesos ni el entrenamiento, solo el formato de exportación para inferencia.

## Capacidades

- Segmentación de imágenes promptable mediante puntos, cajas delimitadoras o máscaras de entrada.
- Segmentación de vídeo con propagación de máscaras a través de fotogramas gracias al módulo de memoria.
- Seguimiento de objetos en secuencias de vídeo con corrección interactiva por parte del usuario.
- Generación de máscaras de alta calidad para objetos individuales y múltiples.
- Ejecución en ONNX Runtime, lo que permite despliegue en CPU, GPU y entornos web (por ejemplo, mediante ONNX Runtime Web).
- No soporta tool calling ni function calling: es un modelo de visión, no un modelo de lenguaje.
- No dispone de capacidades multilingües ni de generación de texto.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Edición de imágenes asistida: el modelo permite seleccionar objetos con un clic o una caja y generar máscaras precisas para su recorte o sustitución en herramientas de diseño, gracias a la segmentación promptable.
- Rotoscopia y postproducción de vídeo: la propagación de máscaras a lo largo de fotogramas permite aislar sujetos en secuencias sin animación manual fotograma a fotograma, adecuado para efectos visuales.
- Análisis médico o científico: segmentación de regiones de interés en imágenes (microscopía, radiología) cuando se proporcionan prompts de punto o caja, con la ventaja de ejecutarse en ONNX Runtime en entornos sin PyTorch.
- Seguimiento de objetos en vídeo de vigilancia: el módulo de memoria mantiene la identidad del objeto entre fotogramas, lo que facilita el conteo y seguimiento de personas o vehículos en secuencias.
- Automatización de anotación de datasets: generación de máscaras preliminares para acelerar el etiquetado de imágenes en proyectos de visión por computador, reduciendo el trabajo manual.
- Despliegue en navegador: al estar en formato ONNX, puede integrarse en aplicaciones web con ONNX Runtime Web para segmentación interactiva en el cliente sin enviar imágenes a un servidor.
- Procesamiento en dispositivos de borde: el tamaño reducido de la variante Small y el formato ONNX permiten ejecución en dispositivos con recursos limitados, como Raspberry Pi o móviles con aceleración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ONNX pesa 0,6 GB, por lo que la huella en memoria es moderada y cabe en GPUs con 4-6 GB de VRAM en FP32, y menos si se aplica cuantización.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA o DirectML), incluidas RTX 3060, RTX 4090, A100 o H100; también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM, como GTX 1650, RTX 3050 o superiores.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, TensorRT), ONNX Runtime Web para navegador, y cualquier framework que consuma modelos ONNX (por ejemplo, Transformers.js).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| onnx-community/sam2.1-hiera-small-ONNX | no disponible (variante small) | no aplica | apache-2.0 | ONNX | Hugging Face |
| facebook/sam2.1-hiera-small | no disponible (variante small) | no aplica | apache-2.0 | PyTorch (safetensors) | Hugging Face |
| facebook/sam2.1-hiera-tiny | no disponible (variante tiny) | no aplica | apache-2.0 | PyTorch (safetensors) | Hugging Face |
| facebook/sam2.1-hiera-large | no disponible (variante large) | no aplica | apache-2.0 | PyTorch (safetensors) | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Al ser un modelo de segmentación, no genera texto ni mantiene conversaciones; no debe usarse para tareas de lenguaje.
- La segmentación puede fallar en objetos con bordes ambiguos, oclusiones severas o imágenes de baja resolución.
- El seguimiento en vídeo puede perder la identidad del objeto si hay cambios bruscos de escena o movimientos rápidos.
- No se dispone de información sobre sesgos específicos del modelo; como todo modelo de visión entrenado con datos web, puede heredar sesgos de representación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base original en Facebook.
- La conversión a ONNX puede introducir pequeñas diferencias numéricas respecto al modelo PyTorch original; conviene validar la precisión en el caso de uso concreto.
- No se han publicado métricas de rendimiento en esta conversión, por lo que se desconoce si la cuantización aplicada afecta a la calidad de las máscaras.

## Enlaces

- Hugging Face: https://huggingface.co/onnx-community/sam2.1-hiera-small-ONNX
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-small
- Repositorio SAM 2 de Meta: https://github.com/facebookresearch/sam2
- Paper SAM 2: https://arxiv.org/abs/2408.00714
- Documentación de ONNX Runtime: https://onnxruntime.ai/
