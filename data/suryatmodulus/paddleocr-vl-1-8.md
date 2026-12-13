# suryatmodulus/PaddleOCR-VL-1.8

## Resumen

PaddleOCR-VL-1.8 es un modelo de visión-lenguaje especializado en el análisis y extracción de contenido de documentos, desarrollado por el equipo de PaddlePaddle (Baidu). El modelo se distribuye en Hugging Face bajo el identificador `suryatmodulus/PaddleOCR-VL-1.8` y forma parte de la familia PaddleOCR-VL, cuya versión oficial se publica en el espacio `PaddlePaddle/PaddleOCR-VL-1.8`. Su propósito es resolver el problema del parseo estructurado de documentos: convertir imágenes de páginas en texto y estructuras (layout, tablas, fórmulas, gráficos, sellos) de forma fiable.

Con aproximadamente 958 millones de parámetros totales, es un modelo compacto que combina un codificador visual con un decoder de lenguaje basado en la arquitectura ERNIE 4.5, según las etiquetas de la model card. Está diseñado para tareas image-to-text y image-text-to-text, con soporte para conversación multi-turno y capacidades multilingües (inglés, chino y otros idiomas). Su relevancia actual radica en la demanda creciente de pipelines de digitalización documental automatizados, donde la precisión en tablas, fórmulas y maquetación compleja es crítica.

El modelo se enmarca en la tradición de PaddleOCR, una de las librerías de OCR más utilizadas en la comunidad, y esta versión 1.8 se presenta como una mejora en precisión, velocidad de inferencia y cobertura lingüística respecto a versiones anteriores (1.0, 1.5, 1.6). La licencia Apache 2.0 facilita su adopción tanto en investigación como en producción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (encoder visual + decoder ERNIE 4.5) |
| Parámetros totales | 958.588.736 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 1.9 GB |
| Librería | PaddleOCR |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La información disponible indica que PaddleOCR-VL-1.8 emplea una arquitectura de visión-lenguaje con un componente de decoder basado en ERNIE 4.5, según las etiquetas del repositorio. El modelo se distribuye con código personalizado (`custom_code`) dentro de la librería PaddleOCR, lo que implica que su carga requiere el entorno PaddlePaddle y las utilidades específicas del proyecto. El tamaño de 958 millones de parámetros y un repositorio de 1.9 GB en safetensors son coherentes con un modelo compacto orientado a inferencia eficiente.

Respecto al entrenamiento, la model card menciona (en comentarios internos del autor) que el entrenamiento de la versión 1.8 parte de PaddleOCR-VL-1.6, aunque no se detallan el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal. La model card hace referencia a un paper con identificador arXiv:2612.04209, pero no se incluyen sus contenidos en la información proporcionada. Cualquier dato sobre datos de entrenamiento debe considerarse no disponible.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos, con extracción de texto en inglés, chino y otros idiomas.
- Parseo de estructura de documentos: detección de layout, bloques de texto, tablas, fórmulas matemáticas, gráficos y sellos.
- Extracción de tablas con preservación de estructura y relaciones entre celdas.
- Reconocimiento de fórmulas matemáticas y conversión a representación textual.
- Detección y lectura de sellos y marcas documentales (seal, spotting).
- Generación de texto conversacional en modalidad image-text-to-text, con soporte multi-turno.
- Capacidades multilingües limitadas a los idiomas declarados (en, zh, multilingual).
- No se documenta soporte explícito de tool calling ni de razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Digitalización masiva de archivos administrativos: el modelo puede procesar imágenes de documentos escaneados y extraer texto, tablas y sellos, lo que permite convertir fondos documentales en bases de datos estructuradas sin intervención manual.
- Extracción de tablas financieras: adecuado para informes anuales y estados contables donde la estructura de las tablas es compleja, gracias a su capacidad específica de parseo de tablas y layout.
- Procesamiento de documentación técnica y científica: la detección de fórmulas y gráficos permite convertir papers y manuales en texto reutilizable para motores de búsqueda o sistemas de gestión del conocimiento.
- Automatización de la entrada de datos en back-office: integrado en un pipeline de PaddleOCR, el modelo puede alimentar sistemas ERP o CRM extrayendo campos de facturas, albaranes y formularios.
- Análisis de documentos multilingües: con soporte para inglés, chino y otros idiomas, resulta útil en entornos corporativos internacionales que manejan documentación en varios idiomas.
- Verificación de sellos y firmas en procesos de compliance: la capacidad de detección de sellos permite automatizar comprobaciones de autenticidad documental en flujos de onboarding o auditoría.
- Indexación de archivos históricos: al ser un modelo compacto (menos de 1.000 millones de parámetros), puede desplegarse en infraestructura moderada para digitalizar grandes volúmenes de documentos sin depender de GPUs de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 958 millones de parámetros en precisión FP16, se estiman aproximadamente 2 GB de VRAM para los pesos, más overhead del encoder visual y del runtime de PaddlePaddle; en FP32, alrededor de 4 GB. Estas cifras son estimaciones basadas en el tamaño del modelo, no datos oficiales.
- GPU recomendadas: tarjetas consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) son suficientes para inferencia en FP16. Para despliegues de alto throughput, se recomiendan A100 o H100.
- Cabe en GPU consumer: sí, el modelo es lo bastante compacto para ejecutarse en GPUs de gama media con al menos 6-8 GB de VRAM.
- Opciones de despliegue: la librería nativa es PaddleOCR con PaddlePaddle; no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI en la información disponible, dado que el modelo requiere `custom_code` y el runtime de Paddle.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| PaddleOCR-VL-1.8 | ~958 M | no disponible | Apache 2.0 | OCR y parseo documental |
| PaddleOCR-VL-1.6 | no disponible | no disponible | Apache 2.0 | OCR y parseo documental (versión base) |
| Modelos OCR-VL genéricos (p. ej., Donut, Nougat) | variable (200 M - 1 B) | variable | variable | OCR y conversión documento a texto |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada. PaddleOCR-VL-1.8 se posiciona como una evolución de la familia PaddleOCR-VL, con mejoras declaradas en precisión, velocidad y cobertura lingüística frente a las versiones 1.0, 1.5 y 1.6, pero sin datos numéricos publicados en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse presumiblemente con datos de documentos, puede presentar sesgos hacia formatos y tipografías comunes en los corpus de entrenamiento.
- Riesgo de alucinación: como todo modelo generativo de visión-lenguaje, puede producir texto o estructuras plausibles pero incorrectas en documentos con baja calidad de imagen, ruido o layouts atípicos.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada; los idiomas declarados son inglés, chino y multilingüe genérico, sin garantía de cobertura para idiomas específicos no listados.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y se indique si se han realizado cambios.
- Caveats para producción: el modelo requiere `custom_code` y la librería PaddleOCR, lo que puede complicar su integración en stacks basados en PyTorch o Transformers estándar; además, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una copia reciente o no verificada del modelo oficial, por lo que se recomienda contrastar con la versión publicada en `PaddlePaddle/PaddleOCR-VL-1.8`.
- La model card contiene comentarios internos del autor (marcados como TODO) sobre la licencia y el modelo base, lo que indica que la documentación no está completamente finalizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/suryatmodulus/PaddleOCR-VL-1.8
- Repositorio oficial en Hugging Face: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio en GitHub: https://github.com/PaddlePaddle/PaddleOCR
- Modelo en ModelScope: https://modelscope.cn/models/PaddlePaddle/PaddleOCR-VL-1.8
- Paper referenciado: arXiv:2612.04209 (no se incluye contenido en la información disponible)
