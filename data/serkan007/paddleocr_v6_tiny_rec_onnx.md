# Serkan007/PaddleOCR_v6_tiny_rec_onnx

## Resumen

PaddleOCR_v6_tiny_rec_onnx es la exportación a formato ONNX del modelo de reconocimiento de texto PP-OCRv6 en su variante "tiny", parte de la familia PP-OCRv6 desarrollada por el equipo PaddlePaddle (Baidu). Se trata de un modelo especializado en OCR (reconocimiento óptico de caracteres), concretamente en la subtarea de reconocimiento de texto (text recognition), que convierte recortes de imagen que contienen una línea de texto en la cadena de caracteres correspondiente. No es un modelo generativo de propósito general, sino un componente de un pipeline OCR clásico de dos etapas (detección + reconocimiento).

La relevancia de esta ficha radica en su reducido tamaño: la familia PP-OCRv6 se presenta, según el título de la model card, con un rango de 1,5M a 34,5M de parámetros, planteándose como alternativa a modelos de visión-lenguaje de escala de miles de millones de parámetros en tareas OCR. La variante "tiny" se sitúa en el extremo inferior de ese rango. El modelo está pensado para despliegue en producción con requisitos de cómputo muy bajos, incluida la inferencia en CPU.

El repositorio es una publicación de un tercero (usuario Serkan007) que redistribuye el modelo oficial de PaddlePaddle en formato ONNX, con muy baja tracción (6 descargas, 0 likes en el momento de la consulta). La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para reconocimiento de texto (familia PP-OCRv6, variante tiny); detalles internos no disponibles |
| Parametros totales | No disponible con cifra exacta para la variante tiny; la familia PP-OCRv6 se documenta en un rango de 1,5M a 34,5M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de reconocimiento de línea de texto, no generativo) |
| Tipos de cuantizacion | No disponible (el artefacto publicado es ONNX; no se documentan variantes cuantizadas en la informacion proporcionada) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo más allá de su pertenencia a la familia PP-OCRv6 y su naturaleza de red de reconocimiento de texto. Los modelos PP-OCR de PaddleOCR emplean habitualmente una columna vertebral convolucional ligera seguida de un cabezal de reconocimiento con decodificación CTC o atención, pero no se confirma en la informacion proporcionada qué variante concreta usa esta versión tiny. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con datos sintéticos.

Como innovación destacable a nivel de familia, la model card enmarca PP-OCRv6 como una propuesta que busca superar a modelos de visión-lenguaje de escala de miles de millones de parámetros en tareas OCR con dos o tres órdenes de magnitud menos de parámetros. El artefacto publicado es una exportación ONNX, lo que permite su ejecución con runtimes de inferencia estándar (ONNX Runtime) sin dependencia del framework PaddlePaddle en el momento de la inferencia.

## Capacidades

- Reconocimiento de texto en imágenes: convierte recortes de imagen con una línea de texto en la cadena de caracteres correspondiente.
- Soporte de inglés y chino como idiomas declarados.
- Ejecución mediante ONNX Runtime, lo que facilita el despliegue multiplataforma (CPU, GPU, edge).
- Integración en pipelines OCR de dos etapas junto a un modelo de detección de texto.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, agentes, visión general, audio ni modo de razonamiento extendido; se trata de un modelo discriminativo especializado, no de un modelo generativo.

## Casos de uso

- Digitalización de documentos escaneados: el modelo reconoce las líneas de texto recortadas por un detector previo y permite reconstruir el contenido textual de facturas, contratos o formularios en inglés o chino.
- Extracción de texto en aplicaciones móviles: al ser una variante tiny exportada a ONNX, puede ejecutarse en dispositivos con recursos limitados para leer matrículas, carteles o tickets en tiempo real.
- Procesamiento por lotes de archivos PDF: integrado en un pipeline con un detector, permite indexar grandes volúmenes de documentos para motores de búsqueda internos.
- Automatización de entrada de datos: reconocimiento de campos en formularios impresos para sustituir la transcripción manual en flujos administrativos.
- Moderación y análisis de contenido visual: extracción del texto presente en imágenes subidas por usuarios para su clasificación o filtrado posterior.
- Preprocesamiento para pipelines de NLP: convertir imágenes de texto en cadenas que alimenten etapas posteriores de análisis lingüístico, traducción o resumen.
- Digitalización de archivos históricos o técnicos en chino e inglés con requisitos de cómputo mínimos en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; por el rango de parámetros de la familia (1,5M a 34,5M), el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU. No se dispone de cifras exactas para la variante tiny en la informacion proporcionada.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 3060 o superiores); el modelo no requiere GPU de centro de datos.
- Cabe en GPU consumer: sí, con enorme margen; también es viable en CPU y en dispositivos edge.
- Opciones de despliegue: ONNX Runtime (principal), y potencialmente otros runtimes compatibles con ONNX; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PaddleOCR_v6_tiny_rec_onnx (este) | Rango familia 1,5M-34,5M | en, zh | ONNX | Apache 2.0 | Exportacion de tercero del modelo oficial |
| PP-OCRv6_tiny_rec (oficial PaddlePaddle) | Rango familia 1,5M-34,5M | en, zh | Pesos Paddle | Apache 2.0 | Version oficial sin exportar a ONNX |
| Tesseract LSTM (referencia OCR clasica) | No disponible | Multiples | Propio | Apache 2.0 | Motor OCR clasico, no basado en aprendizaje profundo moderno |
| Modelos VLM de escala billonaria para OCR | Miles de millones | Multiples | Safetensors/GGUF | Variables | Mayor coste computacional; la familia PP-OCRv6 se posiciona como alternativa ligera |

Los datos de rendimiento comparado no están disponibles en la informacion proporcionada; la comparativa se limita a parámetros, idiomas, formato y licencia.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en reconocimiento de líneas de texto; no realiza detección de texto por sí solo ni tareas generativas.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en otros alfabetos no está documentado.
- Publicado por un tercero (Serkan007), no por el equipo oficial de PaddlePaddle; conviene verificar la fidelidad de la exportación ONNX frente a los pesos originales antes de usarlo en producción.
- Tracción muy baja (6 descargas, 0 likes): no hay evidencia comunitaria de validación ni reportes de errores.
- No se documentan datos de entrenamiento, sesgos ni evaluación de robustez ante imágenes degradadas, rotadas o con ruido.
- Riesgo de errores de reconocimiento en textos manuscritos, tipografías inusuales o imágenes de baja resolución; no cuantificado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar los términos completos del repositorio oficial.
- No apto para despliegue en frameworks de modelos generativos (vLLM, TGI, Ollama); requiere un runtime ONNX.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/PaddleOCR_v6_tiny_rec_onnx
- Modelo oficial de referencia: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec
- Version oficial ONNX: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec_onnx
- Repositorio GitHub de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Perfil en X de PaddlePaddle: https://x.com/PaddlePaddle
- Paper referenciado en los tags (arXiv:2606.13108): https://arxiv.org/abs/2606.13108
