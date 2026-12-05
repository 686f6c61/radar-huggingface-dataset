# typhoon-ai/typhoon-ocr2-0.8b-MLX-bf16

## Resumen

Typhoon OCR V2 0.8B MLX bf16 es la conversión a formato MLX del modelo Typhoon OCR V2 0.8B, un parser de documentos desarrollado por Typhoon AI (SCB 10X) para tailandés e inglés. Dada una imagen de página, el modelo devuelve los elementos de maquetación en orden de lectura, cada uno con su categoría, su caja delimitadora (bbox) y su texto: las tablas como HTML, las fórmulas como LaTeX y el resto como Markdown. Además, responde preguntas sobre un documento y extrae información clave en JSON.

Este repositorio concreto contiene los pesos en bfloat16 sin cuantización, convertidos con mlx-vlm, y está pensado para ejecutarse con la librería MLX de Apple (aunque los resultados publicados se obtuvieron en la build CUDA de MLX sobre una NVIDIA H100). El modelo base tiene 852.985.920 parámetros (unos 0,85 mil millones) y una arquitectura derivada de la familia Qwen3.5 con capacidades de visión.

Su relevancia radica en que ofrece un parser de documentos ligero y de licencia Apache 2.0 con buen rendimiento en tailandés, un idioma poco cubierto por los modelos OCR generalistas, y en que la versión de 8 bits del mismo modelo iguala la precisión del bf16 con la mitad de tamaño, lo que lo hace apto para despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), familia qwen3_5 |
| Parametros totales | 852.985.920 (≈0,85 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el servidor de ejemplo usa max-tokens 16384) |
| Tipos de cuantizacion | bf16 (este repo, sin cuantización); 8-bit affine grupo 64 y 4-bit affine grupo 64 en repos hermanos |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache 2.0 (sujeto a los OpenTyphoon Terms and Conditions) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo imagen-texto (pipeline image-text-to-text) construido sobre la arquitectura qwen3_5, con un codificador visual que procesa la imagen de la página y un decodificador de lenguaje que genera la salida estructurada. El modelo base Typhoon OCR V2 0.8B fue entrenado específicamente como parser de documentos para tailandés e inglés; la model card remite al informe técnico (arXiv:2611.27494) para los detalles de método y evaluación, y a la model card principal para los detalles de entrenamiento, que no se reproducen en este repositorio.

Este repositorio concreto no aporta entrenamiento nuevo: es una conversión de pesos a MLX en bfloat16 sin cuantización, realizada con mlx-vlm. La innovación práctica del modelo está en su formato de salida: un único objeto JSON con elementos de maquetación ordenados en orden de lectura, con categorías fijas (header, title, text, figure, table, formula, figure_caption, table_caption, formula_caption, figure_footnote, table_footnote, page_footnote, footer) y con el texto de tablas en HTML, fórmulas en LaTeX y resto en Markdown. El modelo se entrenó con un conjunto fijo de prompts, por lo que la model card insiste en usar el prompt de parsing exactamente como se especifica.

## Capacidades

- Parsing de documentos página completa: extrae elementos de maquetación con bbox, categoría y texto en orden de lectura.
- Conversión de tablas a HTML y de fórmulas a LaTeX; el resto de texto en Markdown.
- Respuesta a preguntas sobre el contenido de un documento (document QA).
- Extracción de información clave en formato JSON.
- Procesamiento de documentos digitales y fotografías de páginas.
- Soporte bilingüe tailandés-inglés, con especial atención al tailandés.
- Modo thinking disponible en la infraestructura (mlx-vlm) pero desaconsejado para este modelo: debe mantenerse desactivado.
- Entrada de imagen de hasta 16,7 MP (16.777.216 píxeles) para mejorar la lectura de texto pequeño.

## Casos de uso

- Digitalización de archivos administrativos tailandeses: el modelo convierte fotografías o escaneos de páginas en Markdown estructurado con orden de lectura correcto, adecuado para corpus en tailandés donde los OCR generalistas fallan.
- Extracción de tablas financieras: al devolver las tablas como HTML, se pueden parsear directamente con librerías como pandas o BeautifulSoup para poblar bases de datos sin post-procesado manual de la estructura.
- Conversión de documentación técnica con fórmulas: las fórmulas salen en LaTeX, lo que permite integrarlas en pipelines de publicación científica o wikis sin retipear.
- Document QA sobre contratos o informes: el modelo responde preguntas concretas sobre una página o documento, útil para asistentes internos de consulta documental.
- Extracción de campos clave en JSON: para pipelines de ingesta (facturas, formularios, fichas) que necesitan datos estructurados listos para validación automática.
- Procesamiento local en Mac con MLX: al ser una conversión MLX, permite ejecutar OCR en equipos Apple Silicon sin depender de servicios en la nube, útil para datos sensibles.
- Preprocesado para RAG: la salida Markdown con orden de lectura y tablas en HTML facilita el chunking y la indexación de documentos escaneados en sistemas de recuperación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre MDPBench (320 páginas tailandesas e inglesas, digitales y fotografiadas), con decodificación greedy, thinking desactivado e imágenes de hasta 16,7 MP:

| Pesos | Tamano | MDPBench ↑ | MDPBench Thai ↑ |
|---|---|---|---|
| Pesos originales (bf16, vLLM) | – | 77,4 | 77,2 |
| Este repo (bfloat16, sin cuantización) | 1,73 GB | 76,3 | 77,1 |
| MLX 8-bit (affine, grupo 64) | 1,02 GB | 77,4 | 77,6 |
| MLX 4-bit (affine, grupo 64) | 645 MB | 67,6 | 64,3 |

Las diferencias de unas décimas entre versiones están dentro de la variación entre ejecuciones. La model card recomienda la versión de 8 bits (igual rendimiento que bf16 con la mitad de tamaño) y desaconseja la de 4 bits para documentos en tailandés, donde pierde unos 13 puntos.

## Requisitos de hardware

- VRAM estimada: el repo pesa 1,7 GB en bf16; en la práctica se necesita algo más para el codificador visual y las activaciones, especialmente con imágenes de hasta 16,7 MP.
- GPU recomendadas: los resultados publicados se obtuvieron en una NVIDIA H100 con la build CUDA de MLX; en el ecosistema Apple, cualquier Mac con Apple Silicon y memoria unificada suficiente.
- Cabe en GPU de consumo: sí, por tamaño de pesos; la limitación real es la memoria para procesar imágenes grandes.
- Opciones de despliegue: `mlx_vlm.server` (endpoint compatible con OpenAI), la API Python de mlx-vlm, y vLLM para los pesos originales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MDPBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Typhoon OCR V2 0.8B MLX bf16 (este) | ≈0,85 B | no disponible | 76,3 (thai 77,1) | Apache 2.0 | Hugging Face |
| Typhoon OCR V2 0.8B MLX 8-bit | ≈0,85 B | no disponible | 77,4 (thai 77,6) | Apache 2.0 | Hugging Face |
| Typhoon OCR V2 0.8B original (vLLM) | ≈0,85 B | no disponible | 77,4 (thai 77,2) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre tailandés e inglés; otros idiomas no están soportados de forma fiable.
- Requiere ampliar la imagen para que el lado largo tenga al menos 1.600 píxeles; con imágenes pequeñas la precisión cae, especialmente en tailandés.
- El procesador del repo limita las imágenes a 4 MP por defecto; hay que pasar `--max-pixels 16777216` para aprovechar la resolución completa.
- Está entrenado con un conjunto fijo de prompts; usar un prompt distinto del especificado puede degradar la salida.
- El modo thinking debe permanecer desactivado para este modelo.
- La versión de 4 bits pierde unos 13 puntos en tailandés; no se recomienda para ese idioma.
- Riesgo de alucinación en la transcripción de texto: la model card exige que la salida sea exactamente el texto original, pero no hay garantía formal.
- El uso está sujeto a los OpenTyphoon Terms and Conditions además de la licencia Apache 2.0; conviene revisarlos antes de un uso comercial.
- Los resultados de MLX se validaron en la build CUDA sobre H100; no se han verificado las salidas en hardware Apple.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-bf16
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b
- Versión MLX 8-bit: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-8bit
- Versión MLX 4-bit: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-4bit
- Informe técnico: https://arxiv.org/abs/2611.27494
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Términos y condiciones OpenTyphoon: https://opentyphoon.ai/tac
