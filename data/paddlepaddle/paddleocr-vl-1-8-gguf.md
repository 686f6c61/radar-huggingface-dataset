# PaddlePaddle/PaddleOCR-VL-1.8-GGUF

## Resumen

PaddleOCR-VL-1.8-GGUF es la versión cuantizada en formato GGUF del modelo PaddleOCR-VL-1.8, un sistema de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) y análisis de documentos desarrollado por PaddlePaddle. El modelo resuelve el problema del parseo estructurado de documentos complejos: extrae texto, conserva el layout, interpreta tablas, fórmulas matemáticas, gráficos y sellos, y además realiza detección de texto (*spotting*) sobre imágenes. Está construido sobre una base ERNIE 4.5, lo que le aporta capacidad de comprensión multimodal más allá del OCR clásico.

Con 466.654.208 parámetros totales (aproximadamente 467 millones), es un modelo compacto diseñado para despliegue eficiente, y esta variante GGUF facilita su ejecución en entornos con recursos limitados, incluyendo CPU y GPU de consumo. El contexto y la arquitectura exacta no están detallados en la información disponible, pero la pipeline `image-text-to-text` y la librería PaddleOCR indican un enfoque multimodal de imagen a texto.

Es relevante ahora porque el ecosistema GGUF permite integrar OCR de documentos de alta calidad en pipelines locales y privados sin depender de servicios en la nube, con licencia Apache 2.0 que facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (base ERNIE 4.5, multimodal imagen-texto) |
| Parámetros totales | 466.654.208 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (BF16 según el título de la model card; otras cuantizaciones no detalladas) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se apoya en ERNIE 4.5 como base y pertenece a la familia PaddleOCR-VL, orientada a la comprensión de documentos. La pipeline es `image-text-to-text`, lo que sugiere un codificador visual acoplado a un modelo de lenguaje para generar representaciones estructuradas del contenido de la imagen. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El modelo base PaddleOCR-VL-1.8 se asocia al dataset `opendatalab/OmniDocBench`, un benchmark de parseo de documentos, lo que indica que el entrenamiento y la evaluación están orientados a tareas de layout, tablas, fórmulas y gráficos. Esta variante GGUF es una conversión cuantizada del modelo original, pensada para inferencia eficiente; no se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Parseo de layout: identificación y preservación de la estructura del documento.
- Extracción e interpretación de tablas.
- Reconocimiento de fórmulas matemáticas.
- Interpretación de gráficos y diagramas.
- Detección de sellos (*seal*).
- *Spotting*: localización de texto en la imagen además de su transcripción.
- Generación de texto descriptivo a partir de imágenes (image-to-text).
- Conversación multimodal (tag `conversational`).
- Soporte multilingüe, con inglés y chino como idiomas principales.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Digitalización de archivos administrativos: el modelo extrae texto y estructura de escaneos, incluyendo sellos oficiales, lo que permite indexar expedientes en sistemas de gestión documental.
- Procesamiento de facturas y recibos: al interpretar tablas y campos estructurados, puede alimentar pipelines de contabilidad automatizada con datos extraídos de imágenes.
- Conversión de documentos científicos a Markdown: el reconocimiento de fórmulas y layout facilita la transformación de PDFs escaneados en texto estructurado para repositorios técnicos.
- Extracción de datos de informes financieros: la capacidad de leer tablas y gráficos permite poblar bases de datos con cifras provenientes de documentos corporativos.
- Accesibilidad documental: transcripción de material impreso a texto para lectores de pantalla o sistemas de síntesis de voz, aprovechando el OCR multilingüe.
- Despliegue local en entorno privado: al estar en formato GGUF y con licencia Apache 2.0, puede ejecutarse en infraestructura propia para procesar documentos sensibles sin enviarlos a servicios externos.
- Automatización de entrada de datos en back office: integración en flujos de RPA para leer formularios, albaranes o contratos y volcar la información a sistemas ERP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 466 millones de parámetros, en BF16 el peso ocupa aproximadamente 0,9 GB; en cuantizaciones de 8 bits rondaría 0,5 GB y en 4 bits unos 0,25 GB, sin contar overhead de activaciones y del codificador visual (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente para inferencia en cuantización baja; modelos como RTX 3060, RTX 4060 o superiores son adecuados. Para lotes grandes o mayor throughput, A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPU consumer modernas con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio); la librería nativa es PaddleOCR. No se confirma soporte de vLLM o TGI para esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-GGUF | 466.654.208 | no disponible | OCR y parseo de documentos | apache-2.0 | GGUF |
| PaddleOCR-VL-1.8 (base) | 466.654.208 | no disponible | OCR y parseo de documentos | apache-2.0 | safetensors |
| Alternativas OCR-VL de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de otros proveedores para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los sesgos conocidos no están documentados en la información disponible; al estar entrenado principalmente con datos en inglés y chino, el rendimiento en otros idiomas puede ser inferior.
- Riesgo de alucinación inherente a los modelos generativos: puede transcribir texto inexistente o malinterpretar tablas y fórmulas en imágenes de baja calidad.
- La longitud de contexto no está especificada, lo que limita la planificación de documentos de muchas páginas en una sola pasada.
- La model card contiene una nota interna del autor indicando que la cadena de licencia debe confirmarse; aunque el Hub declara apache-2.0, conviene verificar los términos antes de un uso comercial crítico.
- Esta variante GGUF puede presentar pequeñas degradaciones de precisión respecto al modelo base en BF16, especialmente en fórmulas y tablas densas.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, por lo que no es adecuado como agente generalista.
- El repositorio tiene muy pocas descargas (2 en el momento de la consulta), lo que sugiere poca validación comunitaria de esta conversión concreta.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8-GGUF
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- ModelScope: https://modelscope.cn/models/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio GitHub: https://github.com/PaddlePaddle/PaddleOCR
- Dataset de evaluación: https://huggingface.co/datasets/opendatalab/OmniDocBench
