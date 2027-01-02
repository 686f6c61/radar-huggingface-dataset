# phanlipo/inaturalist-small-onnx

## Resumen
iNaturalist Vision Small 2 – ONNX es una conversión no oficial del modelo de clasificación de imágenes de iNaturalist (release v25.01.15), empaquetado en formato ONNX para su uso con ONNX Runtime. El modelo original, INatVision_Small_2_fact256_8bit.tflite, está orientado a la identificación de especies de flora y fauna a partir de imágenes, y se distribuye aquí con pesos cuantizados y un fichero labels.json que mapea las 507 salidas a identificadores de taxonomía (leaf_class_id).

La pieza clave es que se trata de una conversión sin reentrenamiento: el autor no ha ajustado ni validado el modelo, solo ha transformado los pesos de TFLite a ONNX (opset 17) manteniendo la cuantización mediante operadores DequantizeLinear y aritmética en coma flotante. El repositorio ocupa 0.0 GB según Hugging Face, tiene 0 descargas y 1 like, y se publicó el 29 de diciembre de 2026.

Es relevante ahora porque facilita ejecutar el clasificador de especies de iNaturalist en ecosistemas .NET, C++, Rust, Java o JavaScript a través de ONNX Runtime, sin depender del runtime TFLite. No obstante, la model card advierte de que el modelo no está validado para decisiones de consumo y de que ofrece sugerencias incluso para objetos desconocidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de clasificación de imágenes de iNaturalist; fuente TFLite INatVision_Small_2_fact256_8bit) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen fija 299x299x3) |
| Tipos de cuantización | Pesos cuantizados (8 bits) con DequantizeLinear; operaciones en coma flotante; formato ONNX Opset 17 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx) + labels.json |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo: solo indica que proviene de INatVision_Small_2_fact256_8bit.tflite, un fichero TFLite de iNaturalist. La conversión a ONNX se realizó sin reentrenamiento y sin modificación de la cuantización, generando un grafo ONNX opset 17 con pesos cuantizados y dequantización en tiempo de ejecución.

La interfaz del modelo es la siguiente: la entrada 0 es un tensor float32 de forma [1, 3, 299, 299], un recorte cuadrado centrado en RGB con valores de 0 a 255; la normalización definida en labels.json convierte valores RGB en rango [0, 1] a [0, 255]. La salida 237 es un softmax de forma [1, 507], cuyas 507 salidas siguen el identificador leaf_class_id. El modelo no incluye modelo de localización geográfica ni información de entrenamiento sobre número de tokens, composición del dataset o técnicas de alineación.

## Capacidades
- Clasificación de imágenes en 507 clases de taxonomía (leaf_class_id).
- Salida softmax sobre las 507 clases, útil para obtener probabilidad de cada especie.
- Entrada de imagen fija 299x299 RGB con normalización según labels.json.
- Ejecución con ONNX Runtime en múltiples plataformas y lenguajes.
- No soporta tool calling, agentes, razonamiento multilingüe ni generación de texto.
- No incorpora modo thinking, visión generalista, audio ni otras modalidades distintas de la clasificación de imágenes.
- No dispone de modelo de geolocalización ni de reentrenamiento sobre datos adicionales.

## Casos de uso
- Aplicaciones móviles de identificación de flora y fauna: el modelo clasifica un recorte 299x299 introducido por el usuario y devuelve una distribución de probabilidad sobre 507 taxones, integrable mediante ONNX Runtime en Android, iOS o escritorio.
- Etiquetado semiautomático en proyectos de ciencia ciudadana: los desarrolladores pueden preclasificar lotes de imágenes de iNaturalist y revisar manualmente las predicciones de baja confianza, acelerando la curación de observaciones.
- Backend de clasificación en producción con .NET o Java: al ser ONNX, puede servirse desde ASP.NET Core o Spring Boot con ONNX Runtime sin dependencia de TensorFlow Lite, simplificando el despliegue en entornos corporativos.
- Herramientas de escritorio de análisis de biodiversidad: un programa en C++ o Rust puede cargar model.onnx y ejecutar inferencia local sobre carpetas de fotos para generar inventarios preliminares de especies.
- Pipelines de investigación en Python: integrar el modelo en scripts con onnxruntime para clasificar datasets de imágenes y comparar la salida con clasificadores basados en TFLite.
- Educación y demostraciones: usar el modelo en talleres de visión por computador para ilustrar la conversión de TFLite a ONNX y la ejecución multiplataforma, dado su tamaño pequeño y su licencia MIT.
- Prototipado de filtros de contenido en aplicaciones de observación naturalista: prefiltrar imágenes que probablemente contienen fauna o flora antes de enviarlas a un modelo más pesado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta un test cualitativo: en 11 de 12 imágenes de prueba el primer resultado propuesto fue idéntico entre LiteRT y ONNX Runtime, y solo una de las ocho imágenes de haya roja (Rotbuche) devolvió haya roja en primera posición. El autor aclara que esta prueba mide coincidencia entre runtimes, no tasa de acierto. También se indica que el jengibre (Zingiber officinale) no está entre las clases cubiertas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamaño de pesos no se publica y el repositorio indica 0.0 GB en Hugging Face. Por la naturaleza del modelo (TFLite Small con cuantización de 8 bits), se espera un consumo bajo, pero no hay cifras confirmadas.
- GPU recomendadas: no disponible; al ser un modelo ONNX de clasificación de imagen de tamaño reducido, puede ejecutarse en CPU sin problemas y potencialmente en GPU consumer (RTX 4090, RTX 3060, etc.) mediante ONNX Runtime con el proveedor de ejecución CUDA.
- Cabe en GPU consumer: no confirmado por el autor; por el tipo de modelo es razonable esperar que sí, aunque los requisitos reales no están documentados.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, JavaScript), con proveedores CPU, CUDA, DirectML o TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye referencias a otros modelos con los que comparar parámetros, contexto, rendimiento o disponibilidad. Como referencia cualitativa, el propio fichero origen INatVision_Small_2_fact256_8bit.tflite es la alternativa directa en formato TFLite, pero no se aportan datos comparativos de rendimiento entre ambos.

## Limitaciones y advertencias
- El modelo original ofrece propuestas incluso para objetos desconocidos: no incluye clase "desconocido" ni umbral de rechazo, por lo que puede devolver una clase con confianza inesperada ante imágenes fuera de dominio.
- Solo cubre 507 clases: por ejemplo, Zingiber officinale no está incluida, y especies no presentes en el taxonomy.csv devolverán la más parecida.
- La conversión puede producir diferencias respecto a la cuantización dinámica de TFLite, según advierte el autor.
- No se ha realizado reentrenamiento ni validación: no hay garantías de precisión medidas; la prueba de coincidencia entre runtimes no es una medida de tasa de acierto.
- No incluye modelo de localización geográfica; la precisión puede mejorar si se combina con información de ubicación, pero el modelo no la aprovecha.
- Licencia MIT del proyecto original y del fichero publicado, con copyright de iNaturalist 2025: en principio permite uso comercial, pero conviene conservar el aviso de licencia del proyecto fuente.
- El autor advierte explícitamente de que el modelo no debe usarse para decisiones de consumo (por ejemplo, si una planta es comestible).
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/phanlipo/inaturalist-small-onnx
- Pesos ONNX: https://huggingface.co/phanlipo/inaturalist-small-onnx/resolve/main/model.onnx
- Etiquetas: https://huggingface.co/phanlipo/inaturalist-small-onnx/resolve/main/labels.json
- Repositorio de ficheros de iNaturalist: https://github.com/inaturalist/model-files
- Release v25.01.15: https://github.com/inaturalist/model-files/releases/tag/v25.01.15
