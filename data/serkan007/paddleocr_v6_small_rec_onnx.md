# Serkan007/PaddleOCR_v6_small_rec_onnx

## Resumen

PaddleOCR_v6_small_rec_onnx es la exportación a formato ONNX del modelo de reconocimiento de texto (text recognition) de la familia PP-OCRv6 de PaddleOCR, publicada por el usuario Serkan007. Se trata de un modelo de visión por computador especializado en la tarea image-to-text: recibe una imagen de texto (normalmente un recorte de línea ya detectado por un módulo de detección) y devuelve la cadena de caracteres correspondiente. Forma parte del pipeline PP-OCRv6, que combina un detector de líneas de texto con este reconocedor.

El modelo es relevante por su relación entre tamaño y rendimiento: según la model card, la familia PP-OCRv6 abarca desde 1,5M hasta 34,5M de parámetros y, según el autor, supera a modelos de visión-lenguaje (VLM) de escala de miles de millones de parámetros en tareas de OCR. Esta variante "small" está pensada para despliegues ligeros donde el coste computacional y la latencia importan más que la precisión máxima.

La publicación es una exportación comunitaria (no oficial) a ONNX, lo que permite ejecutar el modelo fuera del ecosistema PaddlePaddle, por ejemplo con ONNX Runtime. El repositorio es de tamaño prácticamente nulo (0,0 GB según Hugging Face) y tiene un uso muy reducido (10 descargas, 0 likes), por lo que debe tratarse como un artefacto de conveniencia más que como una distribución de referencia. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional/recurrente para reconocimiento de texto (familia PP-OCRv6); detalles internos no disponibles |
| Parametros totales | No disponible (la variante "small" de PP-OCRv6 se sitúa en el rango bajo de la familia, que va de 1,5M a 34,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de reconocimiento de líneas de texto, no generativo) |
| Tipos de cuantizacion | No disponible; el artefacto publicado es ONNX, admite cuantización posterior con herramientas ONNX Runtime si el grafo lo permite |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la información proporcionada. Por la naturaleza de la tarea (reconocimiento de texto en imágenes) y la familia a la que pertenece (PP-OCRv6), se trata de un modelo discriminativo de image-to-text, no de un transformer generativo con ventana de contexto. La model card menciona el rango de parámetros de la familia (1,5M a 34,5M) y una comparación con VLM de escala de miles de millones, pero no detalla la composición del dataset de entrenamiento, el número de tokens de imagen vistos ni si se aplicaron técnicas de destilación, cuantización con conciencia de entrenamiento o ajuste fino específico.

Tampoco se especifica en la información disponible si hubo fases de RLHF, DPO o ajuste supervisado posteriores, ni innovaciones técnicas concretas como atención lineal o decodificación especulativa. El artefacto es una exportación a ONNX del modelo original de PaddlePaddle, presumiblemente sin cambios en los pesos más allá de la conversión de formato.

## Capacidades

- Reconocimiento de texto en imágenes (image-to-text): convierte recortes de líneas de texto en cadenas de caracteres.
- Soporte de inglés y chino simplificado/tradicional según los idiomas declarados.
- Integración en pipelines OCR de dos etapas: detección de líneas (detector) seguida de reconocimiento (este modelo).
- Ejecución mediante ONNX Runtime, lo que permite despliegue en entornos sin PaddlePaddle.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión general, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Digitalización de documentos escaneados: extraer el texto de facturas, contratos o formularios en inglés o chino combinando un detector de líneas con este reconocedor ONNX, ejecutándolo en servidores sin dependencia de PaddlePaddle.
- Procesamiento por lotes en CPU: al ser una variante "small" exportada a ONNX, encaja en pipelines de extracción masiva de texto donde no hay GPU disponible y el throughput agregado prima sobre la latencia por imagen.
- Preprocesamiento para RAG sobre documentos: convertir PDFs e imágenes en texto indexable antes de pasarlo a un modelo de embeddings, usando este reconocedor como paso intermedio del pipeline OCR.
- Lectura de matrículas, etiquetas o señalética: reconocimiento de cadenas cortas en imágenes controladas, con la ventaja de un modelo de pocos parámetros que cabe en dispositivos de borde.
- Integración en aplicaciones móviles o de escritorio: al exportarse a ONNX, puede embeberse en runtimes ligeros (ONNX Runtime Mobile) para OCR local sin conexión.
- Automatización de archivo histórico: procesar colecciones de imágenes de documentos en inglés y chino para generar índices de búsqueda, aprovechando la licencia Apache 2.0 para uso comercial interno.
- Verificación de digitalizaciones: comparar el texto reconocido con el esperado en flujos de control de calidad de escaneos, usando la salida del modelo como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita el paper arXiv:2606.13108 y afirma que la familia PP-OCRv6 supera a VLM de escala de miles de millones en tareas OCR, pero no se incluyen tablas numéricas (precisión, F1, CER/WER) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el rango de parámetros de la familia (1,5M a 34,5M) y el formato ONNX, la huella de memoria es muy reducida, del orden de decenas a pocos cientos de MB según la variante exacta.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama de entrada sobran para este modelo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), integración en pipelines PaddleOCR con backend ONNX, y contenedores ligeros. No se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PaddleOCR_v6_small_rec_onnx (este) | No disponible (familia 1,5M-34,5M) | en, zh | ONNX | Apache 2.0 | Exportación comunitaria, 10 descargas |
| PP-OCRv6_small_rec (oficial) | No disponible (familia 1,5M-34,5M) | en, zh | Paddle | Apache 2.0 | Versión oficial en PaddlePaddle |
| PP-OCRv6 (otras variantes) | Hasta 34,5M | en, zh | Paddle/Safetensors | Apache 2.0 | Variantes de mayor tamaño de la misma familia |

No se dispone de datos de rendimiento comparativo numérico en la información proporcionada para contrastar con alternativas como Tesseract, EasyOCR o TrOCR.

## Limitaciones y advertencias

- Modelo especializado en reconocimiento de líneas de texto: no realiza detección de texto por sí solo, requiere un detector previo en el pipeline.
- Idiomas limitados a inglés y chino; no cubre castellano ni otras lenguas de forma declarada.
- Publicación comunitaria no oficial: el autor es un usuario individual, no el equipo de PaddlePaddle, por lo que la trazabilidad y el soporte son limitados.
- Uso muy bajo (10 descargas, 0 likes): poca validación por parte de la comunidad, mayor riesgo de artefactos o configuraciones no verificadas.
- Tamaño de repositorio reportado como 0,0 GB: conviene verificar la integridad de los archivos antes de usarlo en producción.
- Riesgo de errores de reconocimiento en imágenes de baja calidad, rotadas, con ruido o con tipografías no vistas en entrenamiento; no se documentan métricas de error (CER/WER).
- Licencia Apache 2.0 permite uso comercial, pero al ser una exportación derivada conviene revisar los términos del modelo original de PaddlePaddle.
- No apto para tareas generativas, razonamiento, tool calling ni agentes; su uso está acotado al reconocimiento de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Serkan007/PaddleOCR_v6_small_rec_onnx
- Modelo oficial de referencia: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- Exportación oficial ONNX: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper citado en los tags: https://arxiv.org/abs/2606.13108
- Cuenta de X de PaddlePaddle: https://x.com/PaddlePaddle
