# Suraponn/typhoon-ocr2-2b-GGUF

## Resumen

Typhoon OCR V2 2B GGUF es la versión cuantizada en formato GGUF del modelo Typhoon OCR V2 2B, un parser de documentos desarrollado por Typhoon AI (SCB 10X) especializado en tailandés e inglés. El modelo base es un modelo multimodal de tipo image-text-to-text que, dada una imagen de una página, devuelve sus elementos de maquetación en orden de lectura, cada uno con una categoría, un bounding box y su texto: las tablas se emiten como HTML, las fórmulas como LaTeX y el resto como Markdown. Esta versión GGUF, publicada por el usuario Suraponn, permite ejecutar el modelo con llama.cpp y herramientas derivadas sin necesidad de vLLM.

El modelo base cuenta con 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) y está publicado bajo licencia Apache 2.0, aunque el uso del modelo está sujeto a los OpenTyphoon Terms and Conditions. La versión GGUF ocupa 7,7 GB en el repositorio e incluye tanto los pesos cuantizados como el codificador de imagen (mmproj) en f16, necesario para el procesamiento visual.

La relevancia de esta ficha radica en que ofrece una vía práctica de despliegue local de un OCR especializado en tailandés, un idioma con escasa cobertura en modelos OCR open source, manteniendo una precisión muy cercana a la de los pesos originales en bf16 según los resultados publicados en MDPBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal image-text-to-text (detalles de arquitectura no disponibles en la información proporcionada) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 40.960 tokens en la configuración recomendada (16.384 para imagen + 16.384 para respuesta) |
| Tipos de cuantizacion | f16 (16-bit float), Q8_0 (8-bit), Q4_K_M (4-bit k-quant medium); codificador de imagen en f16 |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 (sujeta a OpenTyphoon Terms and Conditions) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal image-text-to-text: procesa imágenes de páginas y genera una salida estructurada en JSON con elementos de maquetación. El modelo incorpora un codificador de imagen separado (mmproj) que en esta versión GGUF se distribuye en precisión f16 con un tamaño de 668 MB. El informe técnico referenciado (arXiv:2611.27494) describe el método y la evaluación, pero los detalles concretos sobre composición del dataset de entrenamiento, número de tokens o uso de RLHF/DPO no están disponibles en la información proporcionada.

Una innovación destacable es el esquema de tokenización de imagen: cada token de imagen cubre 32×32 píxeles, y con el parámetro `--image-max-tokens 16384` una página puede procesarse hasta 16,7 MP. El modelo fue entrenado sin bloque de razonamiento (thinking), por lo que se recomienda desactivarlo con `--reasoning off`. El prompt de extracción es fijo y el modelo fue entrenado sobre un conjunto cerrado de prompts, lo que implica que debe usarse exactamente el prompt documentado para el parsing de página completa.

## Capacidades

- Parsing de documentos: extrae elementos de maquetación (header, title, text, figure, table, formula, captions, footnotes, footer) con bounding boxes en una rejilla 0–1000 relativa al ancho y alto de la página.
- Conversión de tablas a HTML y de fórmulas a LaTeX; el resto del texto se emite en Markdown.
- Ordenación de elementos en orden de lectura humano.
- Respuesta a preguntas sobre un documento.
- Extracción de información clave en formato JSON.
- Procesamiento bilingüe tailandés-inglés.
- Soporte de endpoints compatibles con OpenAI a través de `llama-server`.
- No dispone de tool calling ni de capacidades de agente multi-paso según la información disponible.
- No dispone de modo de razonamiento (thinking); el modelo fue entrenado sin él.

## Casos de uso

- Digitalización de archivos administrativos tailandeses: el modelo convierte imágenes de páginas escaneadas en Markdown estructurado con bounding boxes, lo que permite reconstruir el layout original y alimentar sistemas de gestión documental.
- Extracción de tablas financieras: al emitir tablas como HTML, se puede integrar en pipelines que convierten estados de cuenta o informes en estructuras tabulares procesables sin post-procesado manual.
- Procesamiento de documentos científicos con fórmulas: la conversión de fórmulas a LaTeX facilita la reutilización en publicaciones, bases de conocimiento matemático o motores de búsqueda académica.
- Preguntas y respuestas sobre documentos: el modelo responde consultas sobre el contenido de una página, útil para asistentes de atención al ciudadano o sistemas de consulta de contratos.
- Extracción de información clave como JSON: permite poblar bases de datos a partir de facturas, formularios o certificados, con salida estructurada directamente consumible por APIs.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse con llama.cpp y cuantización Q4_K_M (1,27 GB), puede correr en hardware modesto sin enviar documentos sensibles a servicios en la nube.
- Digitalización de documentación bilingüe tailandés-inglés en empresas con operaciones en Tailandia, aprovechando la cobertura nativa de ambos idiomas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre MDPBench (320 páginas tailandesas e inglesas, digitales y fotografiadas), ejecutados con `llama-server` (build a691b23, CUDA, NVIDIA H100), decodificación greedy, thinking off y presupuesto de imagen de 16.384 tokens:

| Archivo | Precisión | Tamaño | MDPBench ↑ | MDPBench Thai ↑ |
|---|---|---|---|---|
| Pesos originales (bf16, vLLM) | – | – | 79,8 | 81,3 |
| `typhoon-ocr2-2b-f16.gguf` | 16-bit float | 3,78 GB | 79,5 | 80,8 |
| `typhoon-ocr2-2b-Q8_0.gguf` | 8-bit | 2,01 GB | 79,5 | 80,4 |
| `typhoon-ocr2-2b-Q4_K_M.gguf` | 4-bit k-quant medium | 1,27 GB | 78,4 | 79,7 |
| `mmproj-typhoon-ocr2-2b-f16.gguf` | Codificador de imagen f16 | 668 MB | – | – |

El autor indica que diferencias de unas décimas entre archivos están dentro de la variación entre ejecuciones y recomienda Q8_0 por igualar a f16 con la mitad de tamaño; Q4_K_M pierde aproximadamente 1 punto y se reserva para entornos con memoria ajustada.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 1,27 GB de pesos más 668 MB del codificador de imagen; Q8_0 alrededor de 2,01 GB más 668 MB; f16 unos 3,78 GB más 668 MB. A ello hay que sumar la memoria para el contexto (hasta 40.960 tokens) y el procesamiento de imágenes de hasta 16,7 MP.
- GPU recomendadas: los benchmarks se ejecutaron en NVIDIA H100 con CUDA. Por tamaño, el modelo cabe en GPUs de consumo como RTX 4090, RTX 3090 o incluso tarjetas con 8 GB de VRAM en cuantización Q4_K_M, aunque no se han publicado mediciones específicas en estas GPU.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M o Q8_0 con holgura en tarjetas de 8 GB o más.
- Opciones de despliegue: llama.cpp mediante `llama-server` con endpoint compatible con OpenAI; el autor documenta el uso con `-hf` para descarga automática del modelo y del mmproj correspondiente.
- Latencia y throughput: no disponibles en la información proporcionada; solo se documenta el hardware de evaluación (H100) sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Typhoon OCR V2 2B GGUF (esta ficha) | 1,88 mil millones | Hasta 40.960 tokens en configuración recomendada | th, en | Apache 2.0 (sujeta a OpenTyphoon T&C) | GGUF |
| Typhoon OCR V2 2B (base) | 1,88 mil millones | No disponible | th, en | Apache 2.0 (sujeta a OpenTyphoon T&C) | safetensors |
| Otros modelos OCR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos alternativos de la misma categoría para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo fue entrenado sobre un conjunto fijo de prompts; para el parsing de página completa debe usarse exactamente el prompt documentado, lo que limita la flexibilidad de instrucciones.
- Requiere ampliar la imagen para que su lado largo sea de al menos 1.600 píxeles antes de enviarla; con imágenes pequeñas el rendimiento cae, especialmente en tailandés.
- Sin `--image-max-tokens 16384`, llama.cpp reduce la resolución de páginas grandes y el texto pequeño se vuelve difícil de leer.
- El modelo fue entrenado sin bloque de razonamiento; debe desactivarse el thinking con `--reasoning off`.
- Cobertura lingüística limitada a tailandés e inglés; no se documenta soporte para otros idiomas.
- Riesgo de alucinación en la transcripción de texto no está cuantificado en la información disponible; el prompt exige que la salida sea exactamente el texto original, sin traducción ni reescritura.
- Los sesgos conocidos no están documentados en la información proporcionada.
- La licencia Apache 2.0 del repositorio está sujeta a los OpenTyphoon Terms and Conditions, que deben revisarse antes de un uso comercial.
- El autor advierte que las diferencias de unas décimas de punto entre cuantizaciones están dentro de la variación entre ejecuciones, por lo que las comparaciones finas entre archivos no son concluyentes.

## Enlaces

- Repositorio Hugging Face (esta versión GGUF): https://huggingface.co/Suraponn/typhoon-ocr2-2b-GGUF
- Modelo base en Hugging Face: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b
- Informe técnico (arXiv): https://arxiv.org/abs/2611.27494
- llama.cpp: https://github.com/ggml-org/llama.cpp
- OpenTyphoon Terms and Conditions: https://opentyphoon.ai/tac
