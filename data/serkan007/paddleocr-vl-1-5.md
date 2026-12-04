# Serkan007/PaddleOCR-VL-1.5

## Resumen

PaddleOCR-VL-1.5 es un modelo de visión-lenguaje (VLM) compacto de aproximadamente 0,96 mil millones de parámetros, especializado en el análisis de documentos en condiciones reales ("in-the-wild"). Lo desarrolla el equipo de PaddlePaddle (Baidu) y se distribuye con licencia Apache 2.0. Su propósito es resolver el problema del parseo estructurado de documentos complejos: extracción de texto, disposición de página (layout), tablas, fórmulas, gráficos y sellos, además de tareas de detección de texto (spotting). El repositorio de Hugging Face corresponde a una republicación del modelo oficial bajo el usuario Serkan007.

El modelo se apoya en una arquitectura propia de PaddleOCR con backbone basado en ERNIE 4.5, según indican las etiquetas de la model card, y está pensado para ejecutarse en hardware modesto gracias a su reducido tamaño (repo de 1,9 GB en safetensors). La pipeline declarada es image-text-to-text, y admite tanto tareas de OCR como de conversación multimodal.

Es relevante ahora porque los modelos de parseo documental de gran tamaño (7B-70B) resultan costosos de desplegar, mientras que esta variante de 0,9B busca un equilibrio entre calidad de extracción estructurada y viabilidad en producción. Existe una versión posterior, PaddleOCR-VL-1.6, indicada en la propia model card como `new_version`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM basada en PaddleOCR con backbone ERNIE 4.5 (según etiquetas de la model card) |
| Parámetros totales | 958.588.736 (~0,96B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado, `custom_code`) |

## Arquitectura y entrenamiento

La model card describe el modelo como un VLM multi-tarea de 0,9B orientado al parseo documental robusto. Las etiquetas indican un backbone basado en ERNIE 4.5 integrado en el ecosistema PaddleOCR/PaddlePaddle, con soporte de tareas específicas: `document-parse`, `layout`, `table`, `formula`, `chart`, `seal` y `spotting`. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Tampoco se especifican innovaciones técnicas concretas como decodificación especulativa o atención lineal. El modelo requiere `custom_code` para su carga, lo que implica que no es un transformer estándar de Hugging Face y depende de la librería PaddleOCR/PaddlePaddle para su ejecución.

## Capacidades

- Extracción de texto (OCR) en imágenes de documentos.
- Análisis de disposición de página (layout detection).
- Reconocimiento y estructuración de tablas.
- Reconocimiento de fórmulas matemáticas.
- Interpretación de gráficos (charts).
- Detección de sellos (seal recognition).
- Tareas de spotting (localización de texto en imagen).
- Conversación multimodal (pipeline image-text-to-text).
- Soporte multilingüe (inglés, chino y otros idiomas según etiqueta `multilingual`).
- No se especifica soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo puede extraer texto y tablas de documentos escaneados, estructurando los campos en formato procesable para sistemas de contabilidad.
- Procesamiento de artículos científicos: reconocimiento de fórmulas y tablas en PDFs convertidos a imagen, útil para bases de conocimiento técnico.
- Gestión documental empresarial: clasificación y extracción de contenido de contratos, informes y formularios con layout complejo.
- Análisis de documentos oficiales con sellos: detección de sellos y firmas en documentos administrativos o notariales.
- Extracción de datos de gráficos: conversión de gráficos en informes financieros a datos tabulares.
- Digitalización de archivos históricos: OCR multilingüe sobre documentos escaneados de baja calidad.
- Integración en pipelines RAG: extracción estructurada de documentos para alimentar bases vectoriales con contenido limpio y con metadatos de layout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~0,96B de parámetros, en FP16 ocuparía aproximadamente 2 GB de pesos, y en cuantizaciones de 8 bits o 4 bits podría reducirse por debajo de 1 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer como RTX 3060/4060/4090, aunque no se confirma compatibilidad.
- Cabe en GPU consumer: probable por el tamaño del modelo, pero no verificado en la información proporcionada.
- Opciones de despliegue: requiere PaddleOCR/PaddlePaddle; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PaddleOCR-VL-1.5 | ~0,96B | no disponible | Apache 2.0 | Hugging Face (republicación) |
| PaddleOCR-VL-1.6 | no disponible | no disponible | no disponible | Hugging Face / ModelScope (versión posterior) |
| Otros VLMs de parseo documental (p. ej. Donut, Nougat) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una republicación no oficial (usuario Serkan007); conviene usar el repositorio oficial `PaddlePaddle/PaddleOCR-VL-1.5`.
- Existe una versión posterior (1.6) que puede ser preferible para nuevos despliegues.
- Requiere `custom_code` y la librería PaddleOCR; no es un modelo estándar de transformers, lo que limita su portabilidad a otros frameworks.
- No se documentan sesgos conocidos ni tasas de alucinación.
- La longitud de contexto no está especificada, lo que dificulta planificar documentos de muchas páginas.
- El soporte de idiomas se limita a inglés, chino y multilingüe genérico; no se detalla la cobertura por idioma.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar que el código personalizado asociado mantenga la misma licencia.
- El número de descargas (18) y likes (0) sugiere baja adopción en esta republicación concreta.

## Enlaces

- Hugging Face (republicación): https://huggingface.co/Serkan007/PaddleOCR-VL-1.5
- Hugging Face (oficial): https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.5
- ModelScope: https://modelscope.cn/models/PaddlePaddle/PaddleOCR-VL-1.5
- Repositorio GitHub: https://github.com/PaddlePaddle/PaddleOCR
- Paper (referencia arXiv en etiquetas): arxiv:2601.21957
