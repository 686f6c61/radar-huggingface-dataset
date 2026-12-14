# silvermoon1573/test-celebrity-ip-final-20261203

## Resumen

test-celebrity-ip-final-20261203 es un modelo multimodal de tipo image-text-to-text publicado por el usuario silvermoon1573 en Hugging Face. Se trata de un fine-tuning del modelo base Qwen/Qwen3.8-27B, al que se le ha fusionado (merge en bf16) un adaptador LoRA orientado al reconocimiento de celebridades y de propiedad intelectual (IP) en imágenes. El resultado es un modelo único con pesos completos que conserva la cabeza MTP (multi-token prediction) original del modelo base en un fichero separado, model-mtp.safetensors.

El modelo resuelve una tarea concreta: dada una imagen, identificar nombres de celebridades o de franquicias de propiedad intelectual, devolviendo la salida en formato JSON válido. Según la model card, en un conjunto de validación de 627 imágenes alcanza una precisión del 82,9 % y un recall del 84,4 % en celebridades, y del 91,0 % y 92,0 % respectivamente en IP, con las 627 salidas en JSON válido y una coincidencia del 96,8 % (607/627) respecto al modelo base sin fusionar más el LoRA.

Es relevante como ejemplo de pipeline de especialización mediante LoRA fusionado sobre un modelo multimodal grande, con instrucciones de inferencia muy concretas (thinking desactivado, decodificación greedy, imágenes redimensionadas a un máximo de 589.824 píxeles). No obstante, la información pública es escasa: no se declaran licencia, idiomas ni detalles de entrenamiento, y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (derivada de Qwen/Qwen3.8-27B); incluye cabeza MTP conservada en model-mtp.safetensors |
| Parametros totales | 27B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16); fichero adicional model-mtp.safetensors |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 55,6 GB |
| Modelo base | Qwen/Qwen3.8-27B (fine-tune con LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal de 27.000 millones de parámetros según la denominación del modelo base, y le incorpora un adaptador LoRA especializado en reconocimiento de celebridades y de propiedad intelectual. El adaptador (qwen38-27b-celebrity-ip-final-20261203) se ha fusionado en los pesos en precisión bf16, de modo que el repositorio contiene un modelo autónomo que no requiere cargar el LoRA por separado. La cabeza MTP del modelo base se mantiene intacta y sin fusionar en el fichero model-mtp.safetensors, lo que sugiere que el entrenamiento del LoRA no afectó a ese componente.

No se han publicado detalles sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni otras innovaciones técnicas más allá de la fusión del LoRA. La model card únicamente especifica el protocolo de evaluación: thinking desactivado, decodificación greedy y redimensionado de imágenes a un máximo de 589.824 píxeles (equivalente a 768×768). La coincidencia del 96,8 % entre las predicciones del modelo fusionado y las del modelo base más LoRA indica que la fusión en bf16 introduce una degradación mínima.

## Capacidades

- Reconocimiento de celebridades en imágenes: identifica nombres de personas famosas a partir de una imagen de entrada.
- Reconocimiento de propiedad intelectual: identifica franquicias, personajes o marcas de IP presentes en la imagen.
- Salida estructurada en JSON: las 627 salidas del conjunto de validación fueron JSON válido, lo que facilita su integración en pipelines automatizados.
- Procesamiento multimodal image-text-to-text: acepta imágenes y texto como entrada y genera texto como salida.
- Modo thinking desactivable: la evaluación se realizó con thinking off, lo que reduce latencia y coste de tokens.
- Decodificación greedy recomendada: comportamiento determinista en la generación.
- Capacidades heredadas del modelo base Qwen3.8-27B: no documentadas en la información disponible para este fine-tune concreto.
- Soporte de tool calling, agentes, multilingüismo o audio: no disponible en la información proporcionada.

## Casos de uso

- Moderación de contenido con derechos de imagen: el modelo puede detectar si una imagen subida por un usuario contiene una celebridad o una IP protegida, devolviendo un JSON con los nombres detectados para que el sistema aplique las políticas correspondientes.
- Etiquetado automático de catálogos multimedia: en plataformas de vídeo o fotografía, permite generar metadatos de celebridades e IP para facilitar búsqueda, recomendación y gestión de derechos.
- Verificación de licencias en agencias de stock: dado que la precisión en IP alcanza el 91,0 % y el recall el 92,0 %, puede usarse como primera pasada para marcar imágenes que requieran revisión legal antes de su publicación comercial.
- Enriquecimiento de archivos periodísticos: los medios pueden procesar grandes volúmenes de imágenes históricas y obtener etiquetas estructuradas de personajes y franquicias para sus sistemas de documentación.
- Detección de infracciones en marketplaces: identificación de productos o imágenes que reproduzcan personajes o marcas registradas, con salida JSON lista para integrarse en flujos de revisión.
- Análisis de contenido en redes sociales: clasificación automática de publicaciones con imágenes de famosos o franquicias para estudios de audiencia, publicidad o cumplimiento normativo.
- Automatización de tareas de catalogación con requisitos de determinismo: la recomendación de decodificación greedy y thinking off hace que el modelo sea adecuado para pipelines donde se prioriza la reproducibilidad sobre la creatividad.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de validación de 627 imágenes. Un acierto se cuenta si cualquiera de los nombres de ese tipo es correcto.

| Categoria | Precision | Recall |
|---|---|---|
| Celebridades | 82,9 % | 84,4 % |
| IP | 91,0 % | 92,0 % |

Datos adicionales de la evaluación:

| Metrica | Valor |
|---|---|
| Salidas en JSON valido | 627/627 (100 %) |
| Predicciones identicas al base + LoRA sin fusionar | 607/627 (96,8 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 54-56 GB solo para pesos, más overhead de activaciones y del procesador de visión; se recomienda al menos 60-70 GB de VRAM para inferencia cómoda.
- VRAM estimada con cuantización a 8 bits: en torno a 27-30 GB, más overhead; a 4 bits, en torno a 14-16 GB, más overhead. Estas cifras son estimaciones a partir del tamaño del repositorio y del número de parámetros del modelo base, no datos publicados por el autor.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantización a 8 bits; RTX 4090 24 GB solo con cuantización agresiva a 4 bits y posible offload.
- Cabe en GPU de consumo: únicamente con cuantización a 4 bits y aceptando compromisos de latencia; no es viable en bf16 en tarjetas de 24 GB o menos.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servir el modelo con pesos safetensors; llama.cpp u Ollama requerirían conversión a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| test-celebrity-ip-final-20261203 | 27B (según nombre del base) | no disponible | Reconocimiento de celebridades e IP en imágenes | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-27B | 27B | no disponible | Multimodal general image-text-to-text | no disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas especializadas en reconocimiento de celebridades | no disponible | no disponible | Reconocimiento facial/de entidades | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de la misma categoría en parámetros, contexto o rendimiento. Los datos de la fila del modelo base proceden únicamente de la referencia incluida en la model card.

## Limitaciones y advertencias

- Información muy escasa: no se declaran licencia, idiomas, contexto ni detalles de entrenamiento, lo que dificulta evaluar su idoneidad para producción.
- Licencia no disponible: no puede confirmarse el uso comercial; además, el reconocimiento de celebridades e IP tiene implicaciones legales sobre derechos de imagen y propiedad intelectual que deben evaluarse antes de desplegarlo.
- Riesgo de alucinación: con una precisión del 82,9 % en celebridades, aproximadamente una de cada seis predicciones positivas puede ser incorrecta; no debe usarse como única fuente para decisiones legales o de moderación.
- Dependencia de la configuración de evaluación: los resultados publicados se obtuvieron con thinking off, decodificación greedy y un límite de 589.824 píxeles; desviarse de estas condiciones puede alterar el rendimiento.
- Degradación por la fusión del LoRA: el 3,2 % de las predicciones difieren del modelo base más LoRA sin fusionar, por lo que la fusión no es completamente neutra.
- Sesgos no documentados: no se ha publicado información sobre la composición del dataset ni sobre posibles sesgos de representación demográfica o cultural.
- Validación limitada: el conjunto de validación tiene 627 imágenes, un tamaño reducido que limita la confianza estadística de las métricas.
- Sin tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción ni de revisión independiente.
- Recuento de parámetros no verificado: el tamaño de 27B procede del nombre del modelo base y no de un recuento oficial; no debe inferirse VRAM directamente de ese dato sin comprobación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silvermoon1573/test-celebrity-ip-final-20261203
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil del autor: https://huggingface.co/silvermoon1573
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
