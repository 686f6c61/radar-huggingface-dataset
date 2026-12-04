# Serkan007/PaddleOCR_v6_tiny_rec_safetensors

## Resumen

PaddleOCR_v6_tiny_rec_safetensors es una conversión a formato safetensors del modelo de reconocimiento de texto PP-OCRv6_tiny_rec, perteneciente a la familia PP-OCRv6 desarrollada por el equipo PaddlePaddle (Baidu). El modelo original forma parte del toolkit PaddleOCR, un sistema de OCR de código abierto ampliamente utilizado, y esta versión concreta ha sido republicada por el usuario Serkan007 para facilitar su carga mediante la librería safetensors. Se trata de un modelo de reconocimiento de texto (text recognition), no de detección, por lo que su función es transcribir el contenido textual de recortes de imagen que ya contienen una única línea de texto.

Con solo 1.113.470 parámetros, el modelo se sitúa en la gama "tiny" de la familia, pensado para inferencia de baja latencia en entornos con recursos limitados. El título de la model card original ("From 1.5M to 34.5M Parameters, Surpassing Billion-Scale VLMs on OCR Tasks") indica que la familia PP-OCRv6 abarca desde modelos de ~1,5M hasta ~34,5M de parámetros, reivindicando superar a modelos de visión-lenguaje de escala de miles de millones en tareas de OCR. Es relevante para desarrolladores que necesitan un reconocedor de texto ligero, con licencia Apache 2.0 y compatible con el ecosistema PaddleOCR.

La información disponible sobre esta publicación concreta es escasa: la model card es fundamentalmente una copia de la del modelo oficial, con 16 descargas y sin datos de benchmarks específicos para esta conversión. Los idiomas declarados en las etiquetas son inglés y chino, aunque la model card menciona también árabe en los tags de Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para reconocimiento de texto (familia PP-OCRv6, basada en PaddleOCR; detalles internos no disponibles) |
| Parametros totales | 1.113.470 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (según etiquetas; la model card menciona también ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna de PP-OCRv6_tiny_rec en la documentación proporcionada. Por la naturaleza de la familia PP-OCR, se trata de un modelo de reconocimiento de texto que procesa una imagen de entrada (típicamente un recorte de una línea de texto) y produce la secuencia de caracteres correspondiente. El tamaño de 1,1M de parámetros es coherente con la variante "tiny" de una familia que, según el título de la model card, abarca de 1,5M a 34,5M de parámetros.

Tampoco se detallan los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. La model card original hace referencia a un artículo con identificador arXiv:2606.13108, pero no se incluye su contenido en la información disponible.

## Capacidades

- Reconocimiento de texto en imágenes (image-to-text): transcribe el contenido de recortes de imagen que contienen texto.
- Soporte de idiomas inglés y chino según las etiquetas del repositorio; la model card menciona también árabe, aunque no se especifica el alcance real por idioma.
- Integración con la librería PaddleOCR (library_name: PaddleOCR), lo que permite usarlo dentro del pipeline estándar de PaddleOCR junto con módulos de detección y clasificación de orientación.
- Formato safetensors para carga segura y eficiente de pesos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede transcribir líneas de texto recortadas de facturas, formularios o contratos, integrándose en un pipeline OCR junto con un detector de texto para procesar documentos completos.
- Extracción de texto en aplicaciones móviles o de borde: con solo 1,1M de parámetros, es adecuado para despliegue en dispositivos con recursos limitados donde un modelo de visión-lenguaje grande no cabría.
- Procesamiento de matrículas o señalética: reconocimiento de cadenas cortas de texto en imágenes de cámaras, útil en sistemas de control de acceso o logística.
- Indexación de archivos históricos: transcripción de recortes de texto en inglés o chino para construir índices de búsqueda sobre colecciones digitalizadas.
- Preprocesado en pipelines de datos: conversión de imágenes con texto en cadenas para alimentar sistemas de búsqueda, análisis o moderación, usando la licencia Apache 2.0 para uso comercial.
- Prototipado rápido con PaddleOCR: dado que se integra en la librería PaddleOCR, sirve para validar flujos de OCR en entornos de desarrollo antes de escalar a variantes mayores de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,1M de parámetros, el modelo en precisión completa ocupa del orden de unos pocos megabytes, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en dispositivos de borde.
- Opciones de despliegue: PaddleOCR (librería nativa), PaddlePaddle; al estar en safetensors, puede cargarse con herramientas compatibles, aunque la integración documentada es con PaddleOCR. No se confirma soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PaddleOCR_v6_tiny_rec_safetensors (este) | 1.113.470 | no disponible | Apache 2.0 | Hugging Face |
| PP-OCRv6_tiny_rec (oficial) | no disponible (variante tiny de la familia) | no disponible | Apache 2.0 | Hugging Face (PaddlePaddle) |
| Otras variantes PP-OCRv6 (hasta 34,5M) | hasta ~34,5M | no disponible | Apache 2.0 | Hugging Face / GitHub PaddleOCR |

No se dispone de datos de rendimiento ni de comparativas con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Modelo de reconocimiento de texto, no de detección: requiere que la imagen de entrada contenga ya un recorte de texto; no localiza regiones de texto por sí mismo.
- Idiomas limitados a inglés y chino según las etiquetas; el soporte de árabe mencionado en la model card no está confirmado ni cuantificado.
- No hay datos publicados de benchmarks, por lo que el rendimiento real frente a alternativas no puede verificarse.
- Posibles sesgos derivados de los datos de entrenamiento originales de PaddleOCR, no documentados en esta publicación.
- Riesgo de alucinación o transcripción incorrecta en imágenes de baja calidad, ruido o tipografías poco habituales, no cuantificado.
- Publicación de terceros (Serkan007) que replica el modelo oficial; conviene verificar la integridad de los pesos frente al repositorio original de PaddlePaddle.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribución de la licencia.
- Sin garantías de mantenimiento ni soporte por parte del publicador original de esta conversión.

## Enlaces

- Hugging Face (esta publicación): https://huggingface.co/Serkan007/PaddleOCR_v6_tiny_rec_safetensors
- Modelo oficial en Hugging Face: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec_safetensors
- Repositorio GitHub de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Cuenta de X de PaddlePaddle: https://x.com/PaddlePaddle
- Artículo referenciado en la model card: arXiv:2606.13108 (no disponible su contenido en la información proporcionada)
