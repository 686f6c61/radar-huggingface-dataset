# Z3NN001/Gemma-video-classifier-1-CoreML

## Resumen

Gemma-video-classifier-1-CoreML es un modelo de clasificación de vídeo derivado de google/embeddinggemma-2, publicado por el usuario Z3NN001 (zen-ai) bajo licencia Apache 2.0. Toma un clip corto como entrada y devuelve la acción humana reconocida entre 735 clases (procedentes de la fusión de UCF101 y Kinetics-700), junto con una descripción breve en inglés y una puntuación de confianza calibrada. Con 304 M de parámetros y un tamaño de repositorio de 0,6 GB, está empaquetado en formato Core ML para ejecutarse sobre el Apple Neural Engine en macOS 15 o superior con Apple Silicon.

Su relevancia radica en que ofrece inferencia local de clasificación de acciones a 162 ms por vídeo (6,2 vídeos por segundo en un Mac mini M4, incluyendo la decodificación), sin conexión a internet ni dependencias de PyTorch (solo cuatro dependencias pequeñas). Además, incorpora una función de few-shot: con unas cinco muestras por etiqueta se pueden definir categorías propias sin reentrenar en GPU, alcanzando un 93 % de precisión con 5 etiquetas y un 85 % con 20.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de google/embeddinggemma-2; cabezal de clasificación sobre representaciones de vídeo) |
| Parametros totales | 304 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de clip corto; número de fotogramas no especificado) |
| Tipos de cuantizacion | Core ML (formato compilado para Neural Engine); variantes MLX fp16 y PyTorch bf16 publicadas por separado |
| Idiomas soportados | No disponible (las descripciones de salida están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc), MLX fp16, PyTorch bf16 |
| Pipeline | video-classification |
| Libreria | coreml |
| Tamano del repositorio | 0,6 GB |
| Memoria en inferencia | Aproximadamente 270 MB |
| Modelo base | google/embeddinggemma-2 |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-2, un modelo de embeddings de Gemma, y le añade un cabezal de clasificación de acciones. La salida incluye un vector de clip de 768 dimensiones y 735 logits (uno por acción). El repositorio contiene dos paquetes Core ML (`vision.mlpackage` y `tronco.mlpackage`) que se compilan para el Neural Engine la primera vez que se ejecuta (~30 s a 1 min) y se cachean. La arquitectura interna del backbone no se detalla en la model card.

El entrenamiento se realizó sobre UCF101 (13.320 clips, 101 acciones) y el conjunto de validación de Kinetics-700 (33.966 clips, 700 acciones), fusionando las acciones compartidas para obtener 735 clases y un total de 47.286 clips. Los resultados publicados se midieron con un cabezal entrenado solo con los clips de entrenamiento; el cabezal publicado se entrenó con los 47.286 clips. Se aplicó calibración de probabilidades, reduciendo el error de calibración de 0,228 a 0,036. La versión Core ML coincide con el modelo a plena precisión en el 96 % de los clips.

## Capacidades

- Clasificación de acciones humanas en 735 clases: deportes, música, baile, cocina, manualidades, tareas del hogar, animales y actividades cotidianas.
- Salida de acción, descripción breve en inglés y confianza calibrada (una confianza del 80 % implica acierto aproximado en 8 de cada 10 casos).
- Aprendizaje few-shot de etiquetas propias a partir de unas cinco muestras por etiqueta, mediante centros de embeddings normalizados y similitud coseno, sin entrenamiento en GPU.
- Extracción de representaciones: vector de clip de 768 dimensiones y logits de 735 clases.
- Procesamiento por lotes de vídeos con solapamiento de decodificación e inferencia en Neural Engine.
- Ejecución completamente local y privada, sin conexión a internet ni API.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni capacidades de agente.

## Casos de uso

- Organización de una biblioteca de vídeos: etiquetar automáticamente cada clip según la acción que contiene, usando las 735 clases predefinidas, con 6,2 vídeos por segundo en un Mac mini M4.
- Clasificación con categorías propias: definir etiquetas específicas de un dominio (por ejemplo, soldadura, cerámica) mostrando unas cinco muestras por categoría y clasificar el resto mediante similitud coseno con los centros calculados.
- Búsqueda de material audiovisual: localizar clips de una acción concreta (surf, cocina, guitarra) en archivos grandes aprovechando la salida de top-5 y las probabilidades calibradas.
- Aplicaciones de deporte, fitness y aficiones: reaccionar en tiempo real a lo que hace el usuario en el dispositivo, con 162 ms por vídeo y sin enviar datos a la nube.
- Comprensión de vídeo privada en aplicaciones que no pueden subir contenido a servicios externos: el modelo funciona íntegramente en local con aproximadamente 270 MB de memoria.
- Integración en apps de macOS o iOS mediante Swift y Xcode, usando los paquetes Core ML `vision.mlpackage` y `tronco.mlpackage` directamente en el Neural Engine y liberando la GPU.
- Filtrado y moderación de contenido en archivos de vídeo: cribar clips por acción antes de su publicación o archivo, con confianza calibrada para fijar umbrales.

## Benchmarks y rendimiento

Resultados medidos en clips no vistos durante el entrenamiento:

| Test | Top-1 | Top-5 |
|---|---|---|
| UCF101 (101 acciones) | 92,2 % | 98,7 % |
| Kinetics-700 (700 acciones) | 60,0 % | 83,2 % |

Calibración y fidelidad:

| Metrica | Valor |
|---|---|
| Error de calibración (antes → después) | 0,228 → 0,036 |
| Coincidencia Core ML vs. plena precisión | 96 % de los clips |
| Coincidencia Core ML vs. GPU (MLX) | 200 de 200 vídeos de test |

Few-shot con etiquetas propias (clips no usados como ejemplos):

| Test | Precision |
|---|---|
| 5 etiquetas, 5 vídeos de ejemplo cada una | 93 % |
| 20 etiquetas, 5 vídeos de ejemplo cada una | 85 % |

Velocidad en Mac mini M4 (incluyendo decodificación de vídeo):

| Implementacion | Por video | Videos por segundo |
|---|---|---|
| MLX, GPU | 333 ms | 3,0 |
| Core ML, Neural Engine | 162 ms | 6,2 |

## Requisitos de hardware

- Memoria en inferencia: aproximadamente 270 MB en la versión Core ML.
- Hardware objetivo: Apple Silicon (Mac con Neural Engine) con macOS 15 o superior. La versión Core ML está pensada para el Neural Engine; la variante MLX fp16 para la GPU de Apple; la variante PyTorch bf16 para GPU NVIDIA, MPS de Apple o CPU.
- No cabe en GPU consumer NVIDIA mediante el formato Core ML; para NVIDIA debe usarse la variante PyTorch bf16.
- Despliegue: Core ML (Neural Engine), MLX (GPU de Apple) y PyTorch (NVIDIA/MPS/CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Primera ejecución: compilación para Neural Engine (~30 s a 1 min) con caché posterior; la carga posterior tarda unos 2 s. El primer vídeo de un nuevo grupo de relación de aspecto (576, 594 o 630 parches por fotograma) también es más lento una vez.
- Latencia y throughput: 162 ms por vídeo y 6,2 vídeos por segundo en Mac mini M4 con Core ML; 333 ms y 3,0 vídeos por segundo con MLX en GPU.
- Dependencias: cuatro dependencias pequeñas, sin PyTorch en la versión Core ML.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos de clasificación de vídeo. Las alternativas mencionadas por el autor son las otras variantes del mismo modelo, no modelos distintos:

| Variante | Formato | Hardware | Velocidad (Mac mini M4) |
|---|---|---|---|
| Gemma-video-classifier-1-CoreML | Core ML | Apple Neural Engine | 162 ms/vídeo, 6,2 vídeos/s |
| Gemma-video-classifier-1-MLX-fp16 | MLX fp16 | GPU de Apple | 333 ms/vídeo, 3,0 vídeos/s |
| Gemma-video-classifier-1-pytorch-bf16 | PyTorch bf16 | NVIDIA GPU, MPS o CPU | No disponible |

## Limitaciones y advertencias

- El modelo está restringido a clasificación de acciones de vídeo; no genera texto libre ni admite otras tareas.
- Las descripciones de salida están en inglés; no se especifican otros idiomas.
- La precisión en Kinetics-700 (60,0 % top-1) es notablemente inferior a la de UCF101 (92,2 % top-1), por lo que en dominios con muchas clases cercanas la confianza debe tratarse con cautela.
- El autor pide explícitamente no usarlo para identificar o monitorizar personas.
- Es un derivado independiente, no hecho ni respaldado por Google; Gemma es una marca de Google LLC.
- Requiere macOS 15 o superior y Apple Silicon para la versión Core ML; la primera compilación y el primer vídeo de cada grupo de relación de aspecto añaden latencia.
- El modelo base es google/embeddinggemma-2 cuantizado; no se detalla el método de cuantización ni el impacto exacto en precisión más allá del 96 % de coincidencia con plena precisión.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y avisos.
- No hay información sobre sesgos del conjunto de datos de entrenamiento ni sobre el rendimiento fuera de UCF101 y Kinetics-700.

## Enlaces

- Repositorio Core ML: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-CoreML
- Variante MLX fp16: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-MLX-fp16
- Variante PyTorch bf16: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-pytorch-bf16
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Conjunto UCF101: https://www.crcv.ucf.edu/data/UCF101.php
- Conjunto Kinetics-700: https://github.com/cvdfoundation/kinetics-dataset
