# Serkan007/PaddleOCR_v6_small_det_safetensors

## Resumen

PaddleOCR_v6_small_det_safetensors es la conversión a formato safetensors del detector de líneas de texto PP-OCRv6_small_det, componente del sistema PP-OCRv6 desarrollado por el equipo PaddlePaddle. Se trata de un modelo especializado en detección de texto (textline detection), no en reconocimiento, por lo que su función es localizar regiones de texto en imágenes para que un modelo de reconocimiento posterior las transcriba. Con 2.475.373 parámetros, es un modelo extremadamente compacto, diseñado para ejecutarse con recursos mínimos en pipelines de OCR de producción.

La relevancia de esta ficha radica en que PP-OCRv6 se presenta como una familia de modelos que va de 1,5M a 34,5M de parámetros y que, según la model card, supera a modelos de visión-lenguaje de escala de miles de millones de parámetros en tareas de OCR. Este detector concreto forma parte de la variante "small" y está pensado para integrarse en flujos de extracción de texto donde la latencia y el coste computacional son críticos.

El modelo se distribuye con licencia Apache 2.0, soporta los idiomas inglés y chino según los metadatos, y se publica bajo la librería PaddleOCR con pipeline image-to-text. La conversión a safetensors la firma el usuario Serkan007, no el repositorio oficial de PaddlePaddle, lo que conviene tener en cuenta al evaluar su procedencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector de líneas de texto basado en PaddleOCR (PP-OCRv6_small_det); arquitectura de red concreta no disponible en la información proporcionada |
| Parámetros totales | 2.475.373 |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión para detección, no generativo de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del detector más allá de su pertenencia a la familia PP-OCRv6 y su función de detección de líneas de texto. Se trata de un modelo de visión especializado que produce mapas de regiones de texto a partir de imágenes de entrada, y que en un pipeline OCR se sitúa antes del módulo de reconocimiento. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, algo por otra parte esperable en un modelo de detección y no generativo.

La model card menciona el paper arXiv:2606.13108 como referencia del sistema PP-OCRv6, que según el título de la model card abarca desde 1,5M hasta 34,5M de parámetros y se compara con modelos de visión-lenguaje de escala de miles de millones. No se dispone de detalles sobre innovaciones técnicas concretas (tipos de backbone, estrategias de aumento de datos o funciones de pérdida) en la información proporcionada.

## Capacidades

- Detección de líneas de texto en imágenes: localiza regiones de texto para su posterior reconocimiento.
- Integración en pipelines OCR de PaddleOCR como etapa de detección previa al reconocimiento.
- Procesamiento de imágenes con texto en inglés y chino, según los idiomas declarados.
- Modelo compacto (2,47M de parámetros) adecuado para inferencia de baja latencia.
- No es un modelo generativo: no produce texto, razonamiento, código ni matemáticas.
- No dispone de soporte de tool calling ni de capacidades de agente.
- No se documentan capacidades de visión general más allá de la detección de texto.

## Casos de uso

- Digitalización de documentos escaneados: el detector localiza las líneas de texto en facturas, contratos o formularios antes de pasarlas a un reconocedor, lo que permite segmentar el contenido y mejorar la precisión del OCR global.
- Extracción de texto en capturas de pantalla y aplicaciones móviles: al ser un modelo de 2,47M de parámetros, puede ejecutarse en dispositivos con recursos limitados para localizar texto en tiempo real.
- Preprocesado en pipelines de OCR a gran escala: se usa como primera etapa para recortar regiones de texto y reducir el coste del reconocimiento posterior, ya que solo se procesan las zonas con contenido.
- Indexación de archivos PDF escaneados: combinado con un modelo de reconocimiento, permite construir índices de búsqueda sobre documentos históricos digitalizados.
- Automatización de lectura de matrículas, etiquetas o carteles en entornos controlados con texto en inglés o chino: la detección aísla las regiones relevantes para su transcripción.
- Integración en sistemas de accesibilidad: localización de texto en imágenes para su posterior lectura por voz, útil en aplicaciones de asistencia a personas con discapacidad visual.
- Procesamiento de imágenes en servidores sin GPU: gracias a su tamaño reducido, puede desplegarse en CPU con latencias aceptables para lotes moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño del modelo (2,47M de parámetros, aproximadamente 10 MB de pesos); no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere una GPU de gama alta. Una RTX 3060 o superior ofrece margen sobrado, y una A100 o H100 no aportarían ventaja significativa para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: PaddleOCR (librería nativa), PaddlePaddle; el formato safetensors permite su carga con frameworks compatibles, aunque no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos generativos).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Función | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6_small_det (este) | 2,47M | Detección de líneas de texto | en, zh | Apache 2.0 | Hugging Face (conversión de terceros) |
| PP-OCRv6 (familia completa) | 1,5M–34,5M | Detección y reconocimiento OCR | en, zh (según variante) | Apache 2.0 | Hugging Face (repositorio oficial PaddlePaddle) |
| Alternativas de detección OCR de otros frameworks | No disponible | Detección de texto | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo detecta regiones de texto; no transcribe su contenido. Requiere un modelo de reconocimiento para completar el OCR.
- Los idiomas declarados son inglés y chino; no se garantiza su funcionamiento con otros alfabetos o sistemas de escritura.
- La conversión a safetensors la realiza un usuario tercero (Serkan007), no el equipo oficial de PaddlePaddle; conviene validar la fidelidad de los pesos frente al repositorio original antes de usarla en producción.
- No se documentan sesgos específicos, pero al ser un modelo entrenado principalmente con datos en inglés y chino, puede tener un rendimiento inferior en textos con otras grafías o en dominios visuales poco representados.
- Riesgo de alucinación no aplicable en sentido estricto al no ser generativo, aunque pueden producirse falsos positivos o negativos en la detección de regiones de texto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del repositorio original de PaddlePaddle y del paper asociado.
- No se documentan requisitos de contexto ni limitaciones de ventana, al no ser un modelo de lenguaje.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Serkan007/PaddleOCR_v6_small_det_safetensors
- Repositorio oficial del modelo en Hugging Face: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_safetensors
- Repositorio oficial alternativo: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det
- Repositorio GitHub de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper de referencia: arXiv:2606.13108
- Cuenta oficial en X: https://x.com/PaddlePaddle
