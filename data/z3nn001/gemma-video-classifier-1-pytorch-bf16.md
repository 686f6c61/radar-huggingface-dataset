# Z3NN001/Gemma-video-classifier-1-pytorch-bf16

## Resumen

Gemma-video-classifier-1-pytorch-bf16 es un modelo de clasificación de acciones en vídeo desarrollado por Z3NN001 (zen-ai), construido a partir de Google EmbeddingGemma 2 como base. Con 304,5 millones de parámetros, el modelo recibe un clip corto y devuelve la acción reconocida entre 735 categorías humanas (deportes, música, danza, cocina, manualidades, tareas del hogar, animales y actividades cotidianas), junto con una descripción breve en inglés y una puntuación de confianza calibrada.

Su relevancia radica en que ofrece reconocimiento de acciones con calibración de probabilidades (error de calibración reducido de 0,228 a 0,036) y ejecución completamente local, sin API ni conexión a internet, lo que permite procesar vídeo privado en el dispositivo. Además de la clasificación preentrenada, el modelo permite enseñar etiquetas propias con unos 5 vídeos de ejemplo por clase sin entrenamiento en GPU, y dispone de cabezas adicionales para expresiones faciales y actividades cotidianas.

El modelo se distribuye en formato PyTorch bf16 (safetensors) para GPU NVIDIA, Apple MPS o CPU, con variantes Core ML y MLX fp16 publicadas por el mismo autor para Apple Neural Engine y GPU de Apple respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión + tronco de texto basado en EmbeddingGemma 2, con cabezas de clasificación (actions, expressions, activities) |
| Parametros totales | 304.545.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación por clip, no generativo) |
| Tipos de cuantizacion | bfloat16 (versión PyTorch); fp16 en la variante MLX; Core ML en la variante Apple Neural Engine |
| Idiomas soportados | No disponible (etiquetas y descripciones en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, heads/actions.safetensors, heads/readout.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-2 como modelo base y añade cabezas de clasificación específicas sobre el embedding de clip de 768 dimensiones. La arquitectura combina un encoder de visión y un tronco de texto (ambos en bfloat16) con una cabeza de 735 acciones, una cabeza de expresiones faciales de 7 clases y una cabeza de actividades cotidianas de 12 etiquetas. Los ficheros de configuración incluyen temperaturas de calibración (τ = 0,6 para la cabeza de acciones, T = 92,5 para opciones personalizadas) y coeficientes para preguntas sí/no.

El entrenamiento se realizó sobre los conjuntos UCF101 (101 acciones) y Kinetics-700 (700 acciones), según las etiquetas declaradas en la model card. No se detalla en la información disponible el número total de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la calibración de probabilidades, que reduce el error de calibración de 0,228 a 0,036, de modo que una confianza del 80 % corresponde aproximadamente a un acierto en 8 de cada 10 casos.

## Capacidades

- Clasificación de acciones en vídeo entre 735 categorías humanas, con etiqueta, descripción breve en inglés y confianza calibrada.
- Clasificación de imágenes (el modelo también funciona sobre imágenes fijas).
- Aprendizaje de etiquetas personalizadas con unos 5 vídeos de ejemplo por clase, sin entrenamiento en GPU (93 % de precisión con 5 etiquetas, 85 % con 20).
- Búsqueda de vídeos similares mediante embeddings de clip de 768 dimensiones (72 % de acierto al encontrar una acción igual entre los 5 primeros resultados).
- Reconocimiento de expresiones faciales en primer plano (7 clases: feliz, triste, enfadado, sorprendido, asustado, asqueado, neutro), fotograma a fotograma.
- Cabeza adicional de actividades cotidianas con 12 etiquetas.
- Lectura de texto en pantalla, que puede alterar la respuesta de clasificación.
- Ejecución completamente local sin conexión ni API.
- No dispone de tool calling, function calling, modo agente ni generación de texto libre en esta versión PyTorch; las funciones de búsqueda por texto, localización de momentos y preguntas sí/no están implementadas en la variante MLX.

## Casos de uso

- Organización de videotecas: el modelo etiqueta automáticamente cada clip según la acción que contiene, aprovechando las 735 categorías preentrenadas y la confianza calibrada para filtrar resultados dudosos.
- Categorización con taxonomía propia: mostrando unos 5 vídeos de ejemplo por categoría, el modelo archiva el resto de la colección (93 % de precisión con 5 etiquetas), lo que resulta útil para archivos con categorías específicas de empresa o proyecto.
- Búsqueda de material audiovisual: dado un clip de referencia, el modelo devuelve vídeos de la misma acción entre los primeros resultados (72 % de acierto en el top 5), aplicable a búsqueda de planos de surf, cocina o guitarra en un archivo.
- Seguimiento de reacciones faciales: en vídeos de primer plano, la cabeza de expresiones produce una salida cada 0,5 s, adecuada para estudiar cambios de expresión en estudios de usabilidad o análisis de audiencia.
- Aplicaciones de deporte y fitness: la clasificación en tiempo casi real (162 ms por vídeo en Core ML sobre Mac mini M4) permite que la app reaccione a lo que hace el usuario sin enviar vídeo a la nube.
- Comprensión de vídeo privada en el dispositivo: aplicaciones que no pueden subir vídeo a la nube (salud, educación, entornos regulados) pueden clasificar localmente con unos 270 MB de memoria en la variante Core ML.
- Clasificación de imágenes sueltas: el mismo modelo sirve para etiquetar fotogramas o imágenes fijas en pipelines de visión por computador.

## Benchmarks y rendimiento

Resultados medidos sobre clips no vistos durante el entrenamiento, según la model card:

| Test | Top-1 | Top-5 |
|---|---|---|
| UCF101 (101 acciones) | 92,2 % | 98,7 % |
| Kinetics-700 (700 acciones) | 60,0 % | 83,2 % |

Funciones adicionales, también sobre clips no usados como ejemplo:

| Test | Resultado |
|---|---|
| Etiquetas propias, 5 vídeos por clase, 5 etiquetas | 93 % de precisión |
| Etiquetas propias, 5 vídeos por clase, 20 etiquetas | 85 % de precisión |
| Vídeos similares: uno de la misma acción en los 5 primeros | 72 % |
| Expresiones faciales, 7 clases (700 caras FER2013 pequeñas) | 56 % (mejor en neutro, sorpresa y feliz) |
| Error de calibración (antes / después) | 0,228 / 0,036 |

Velocidad en Mac mini M4, incluyendo decodificación de vídeo:

| Variante | Por vídeo | Vídeos por segundo |
|---|---|---|
| MLX, GPU | 333 ms | 3,0 |
| Core ML, Neural Engine | 162 ms | 6,2 |

La variante Core ML coincide con la de GPU en 200 de 200 vídeos de prueba y usa unos 270 MB de memoria.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,9 GB y los pesos están en bfloat16 con 304,5 M de parámetros; la inferencia cabe holgadamente en GPUs de consumo, aunque no se publica una cifra exacta de VRAM.
- GPU recomendadas: NVIDIA con CUDA, Apple MPS o CPU. La model card cita como referencia un Mac mini M4 para las variantes MLX y Core ML.
- Cabe en GPU de consumo: sí, por tamaño de pesos (304 M en bf16); no se especifican modelos concretos de tarjeta.
- Opciones de despliegue: PyTorch con transformers >= 5.23 (con soporte embedding_gemma2), script decision_gemma.py incluido en el repositorio, y variantes Core ML (Apple Neural Engine) y MLX fp16 (GPU de Apple). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 333 ms por vídeo (3,0 vídeos/s) en MLX GPU y 162 ms (6,2 vídeos/s) en Core ML Neural Engine sobre Mac mini M4, con decodificación incluida. No hay datos para GPU NVIDIA.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos de clasificación de acciones en vídeo. Como referencia de la misma categoría, la model card cita los conjuntos de evaluación UCF101 y Kinetics-700, pero no ofrece resultados de modelos alternativos. Datos comparables: no disponible.

## Limitaciones y advertencias

- Las expresiones faciales solo funcionan de forma fiable en primeros planos; en planos generales el modelo atiende a la escena completa y no a la cara. La precisión en FER2013 es del 56 %, con peor rendimiento en clases distintas de neutro, sorpresa y feliz.
- El modelo lee texto en pantalla, por lo que un rótulo o subtítulo puede cambiar la respuesta de clasificación.
- La clasificación de acciones en Kinetics-700 baja al 60,0 % de top-1, lejos del 92,2 % de UCF101; en escenarios con muchas clases la precisión es menor.
- No se especifican sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar sesgos demográficos o culturales.
- Las etiquetas y descripciones están en inglés; no hay información sobre soporte multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de google/embeddinggemma-2 y conviene verificar las condiciones de la licencia del modelo base.
- Esta versión PyTorch no incluye búsqueda por texto, localización de momentos ni preguntas sí/no; esas funciones solo están en la variante MLX.
- Requiere transformers >= 5.23 con soporte embedding_gemma2, lo que puede limitar la compatibilidad con entornos más antiguos.
- No se han publicado datos de latencia ni de VRAM en GPU NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-pytorch-bf16
- Variante Core ML: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-CoreML
- Variante MLX fp16: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-MLX-fp16
- Modelo base: https://huggingface.co/google/embeddinggemma-2
