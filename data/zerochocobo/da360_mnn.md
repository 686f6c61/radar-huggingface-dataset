# zerochocobo/DA360_MNN

## Resumen

DA360_MNN es una conversión no oficial a MNN del modelo DA360 Small, un modelo de estimación de profundidad diseñado específicamente para imágenes panorámicas equirectangulares de 360 grados. El modelo original fue desarrollado por el Insta360 Research Team y esta versión, publicada por el usuario zerochocobo, reempaqueta los pesos en formato MNN 3.6.1 con cuantización de 8 bits para su despliegue en dispositivos móviles y entornos con recursos limitados.

La contribución técnica de esta conversión consiste en reescribir el padding equirectangular como operaciones de slice y concatenación, dividir la atención por cabezas, ejecutar el patch embedding de 14x14 como una convolución 1x1 y almacenar los pesos en 8 bits. Se ofrecen dos grafos: uno para el backend OpenCL y otro para Vulkan, con entrada fija de 518x1036 píxeles en formato RGB normalizado.

El modelo es relevante porque cubre un nicho concreto —profundidad en panoramas 360— con un tamaño de repositorio de apenas 0,1 GB, licencia Apache 2.0 y soporte de ejecución nativa en MNN, lo que facilita su integración en aplicaciones móviles y de realidad aumentada sin depender de GPUs de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión basado en DINOv2 con cabecera de profundidad de Depth Anything V2 (detalles internos no disponibles) |
| Parametros totales | no disponible (los pesos se almacenan en 8 bits; el repositorio ocupa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 518x1036 píxeles) |
| Tipos de cuantizacion | 8 bits en los pesos |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Apache 2.0 (pesos); MIT (código de DA360) |
| Formato de pesos | MNN (OpenCL y Vulkan) |

## Arquitectura y entrenamiento

La red combina la arquitectura de Depth Anything V2 con el backbone DINOv2, ambos bajo licencia Apache 2.0. El modelo original DA360 Small parte de los pesos iniciales de Depth Anything V2 Small y añade adaptaciones específicas para panoramas equirectangulares, según indica la model card. La conversión a MNN reescribe el padding equirectangular mediante slices y concatenaciones, separa la atención por cabezas, sustituye el patch embedding de 14x14 por una convolución 1x1 y ejecuta el grafo Vulkan a una resolución interna de 728x364 con LayerNorm explicitado.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del conjunto de datos ni si el modelo original empleó técnicas de ajuste como RLHF o DPO. La conversión mantiene la revisión `a0e9d33d9bcfabd6842b255e4ce0ba728db52853` del repositorio original como referencia.

## Capacidades

- Estimación de profundidad para imágenes panorámicas equirectangulares de 360 grados completas (ratio 2:1).
- Salida de disparidad invariante a escala, donde los valores mayores corresponden a puntos más cercanos.
- Normalización ImageNet integrada en el propio modelo; la entrada espera RGB en rango 0 a 1.
- Entrada fija de 518x1036 píxeles, float32.
- Inferencia en dispositivos móviles y entornos embebidos mediante MNN 3.6.1.
- Soporte de dos backends: OpenCL y Vulkan.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo, dado que es un modelo puramente de visión.

## Casos de uso

- Realidad aumentada para consumo: insertar objetos virtuales coherentes con la profundidad real de una panorámica 360 capturada por una cámara Insta360, usando el mapa de disparidad para posicionar la geometría en la escena.
- Visores y galerías 360 en móvil: generar un mapa de profundidad que permita efecto de foco o parallax en visores de fotografía esférica sin salir del dispositivo.
- Reconstrucción de escenas y mapeo: como etapa previa en pipelines de estimación de geometría 3D a partir de panorámicas, reduciendo la carga de cómputo al ejecutarse en 8 bits y en backends móviles.
- Aplicaciones de hogar virtual y diseño de interiores: extraer automáticamente la estructura de profundidad de panorámicas de habitaciones para colocar mobiliario virtual o medir distancias aproximadas.
- Robótica doméstica y navegación asistida: obtener una señal de profundidad a partir de cámaras de gran angular o panorámicas embarcadas para la evitación de obstáculos con budget de cómputo reducido.
- Procesamiento de contenido generado por usuarios: clasificar o filtrar panorámicas 360 según su mapa de profundidad en servicios backend con GPUs modestas, gracias a los certificados de 8 bits y al repositorio de 0,1 GB.
- Herramientas de edición de imagen panorámica: segmentar primer plano y fondo directamente sobre la proyección equirectangular para aplicar desenfoque selectivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; los pesos en 8 bits ocupan un repositorio de 0,1 GB, por lo que el modelo puede cargarse en dispositivos con poca memoria (el grafo OpenCL pesa unos 29,1 MB y el Vulkan unos 27,1 MB). El pico de memoria dependerá de las activaciones a 518x1036, que no están documentadas.
- GPU recomendadas: no disponible. Al ser un formato MNN orientado a dispositivos móviles y embebidos, se espera ejecución razonable en GPUs de smartphones con soporte OpenCL o Vulkan, pero no se aportan GPU de escritorio concretas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: presumiblemente sí en cualquier GPU de consumo con soporte OpenCL o Vulkan, dado el tamaño reducido del modelo, aunque no hay datos de latencia que lo confirmen.
- Opciones de despliegue: MNN 3.6.1 (backend OpenCL o Vulkan) para dispositivos móviles y embebidos. No se documentan exportaciones oficiales a vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es un LLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo ni de sus alternativas en la información disponible, por lo que la comparación se limita a atributos estructurales.

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| DA360_MNN (esta versión) | Profundidad panorámica 360 (cuantización 8 bits) | MNN | Apache 2.0 / MIT | Hugging Face (zerochocobo/DA360_MNN) |
| DA360 Small original | Profundidad panorámica 360 | PyTorch (`DA360_small.pth`) | Apache 2.0 | Hugging Face (hljiang/DA360) |
| Depth Anything V2 Small | Profundidad monoocular (backbone base) | PyTorch, ONNX (no disponible en detalle) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es una conversión no oficial: el autor de la conversión no es el autor del modelo original, por lo que puede presentar diferencias numéricas respecto a DA360 Small en PyTorch.
- Entrada fija: la red espera exactamente un tensor float32 [1, 3, 518, 1036] RGB en rango 0 a 1; no se documenta soporte de resoluciones alternativas.
- Salida de disparidad invariante a escala: no proporciona profundidad métrica absoluta sin calibración posterior.
- Cuantización de 8 bits: puede introducir pérdida de precisión frente a los pesos originales en float32; no se han publicado mediciones del impact.
- No se documentan idiomas ni capacidades de texto: el modelo no sirve para tareas de NLP.
- Riesgo de alucinación y sesgos: no disponibles; al ser un modelo de visión predictivo, las principales fuentes de error son la calidad de la panorámica, el rango de distancias y las escenas con muy poca textura.
- Licencia Apache 2.0 para los pesos y MIT para el código de DA360: permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio, que incluye notas sobre Depth Anything V2 y DINOv2.
- No hay datos de latencia ni de memoria pico, lo que dificulta hacer estimaciones de producción sin medir en el dispositivo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/zerochocobo/DA360_MNN
- Repositorio original DA360: https://github.com/antigravity-tech/DA360
- Pesos originales: https://huggingface.co/hljiang/DA360
- MNN: https://github.com/alibaba/MNN
