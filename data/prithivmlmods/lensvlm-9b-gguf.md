# prithivMLmods/LensVLM-9B-GGUF

## Resumen

LensVLM-9B es un modelo de visión-lenguaje de 9.000 millones de parámetros desarrollado por Apple, construido sobre Qwen3.5-9B e introducido en el artículo "LensVLM: Selective Context Expansion for Compressed Visual Representation of Text". Su mecanismo principal consiste en escanear una representación visual comprimida del texto —con ratios de compresión configurables de 5x, 10x o 15x— y expandir de forma selectiva solo las páginas relevantes para una pregunta dada a su forma sin comprimir mediante herramientas aprendidas, lo que permite procesar documentos muy largos sin mantener todo el texto descomprimido en el contexto.

Esta ficha cubre la versión cuantizada en GGUF publicada por prithivMLmods, que facilita la ejecución del modelo en entornos con llama.cpp y clientes compatibles. El modelo está orientado a tareas de lectura de documentos extensos, recuperación de información sobre páginas concretas y razonamiento visual sobre texto renderizado como imagen.

La relevancia actual reside en su enfoque híbrido: combina compresión visual del texto con expansión selectiva bajo demanda, lo que reduce el coste de contexto en documentos de gran extensión. La licencia Apple Machine Learning Research Model License restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3.5-9B con compresión visual de texto y expansión selectiva mediante herramientas aprendidas |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q3_K_L, Q3_K_M, Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S, Q6_K, mmproj-bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apple Machine Learning Research Model License (apple-amlr) |
| Formato de pesos | GGUF, safetensors (modelo base) |

## Arquitectura y entrenamiento

LensVLM-9B se construye sobre Qwen3.5-9B y añade un mecanismo de representación visual comprimida del texto. El modelo escanea una imagen comprimida del texto a ratios de 5x, 10x o 15x y, cuando necesita información detallada, invoca herramientas aprendidas como `read_page` para expandir páginas concretas a su forma original. Este diseño permite manejar documentos extensos sin cargar todo el texto descomprimido en la ventana de contexto.

El código de referencia se distribuye en el repositorio `ml-lensvlm` de Apple, con un script de demostración que acepta un archivo de texto y una pregunta. Para clientes GGUF, el modelo debe emparejarse con el proyector multimodal (`mmproj-bf16.gguf`) e implementar el bucle de búsqueda de páginas descrito en el artículo en la aplicación anfitriona. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento sobre contenido visual de documentos.
- Comprensión de imagen-texto a texto (pipeline image-text-to-text).
- Compresión visual de texto con ratios configurables de 5x, 10x y 15x.
- Expansión selectiva de páginas mediante llamada a herramientas (`read_page`).
- Soporte de conversación multi-turno (tag conversational).
- Procesamiento de documentos largos sin mantener todo el texto descomprimido en contexto.
- Soporte multilingüe limitado al inglés.
- Compatible con llama.cpp, transformers y text-generation-inference.

## Casos de uso

- Análisis de contratos y documentos legales extensos: el modelo comprime el texto a imagen y expande solo las cláusulas relevantes para cada consulta, reduciendo el consumo de contexto.
- Revisión de informes financieros de varias decenas de páginas: permite preguntar por cifras concretas y recuperar únicamente las páginas que las contienen.
- Atención al cliente sobre manuales técnicos: el bucle de `read_page` permite responder preguntas localizando la página exacta del manual sin cargar todo el documento.
- Extracción de información en pipelines de digitalización: integrado en flujos que convierten PDF a imagen y consultan el modelo para extraer campos específicos.
- Asistencia a la investigación documental: búsqueda de referencias y citas dentro de artículos científicos renderizados como imagen.
- Verificación de documentos regulatorios: comprobación de cumplimiento de requisitos sobre normativas extensas con expansión selectiva de secciones.
- Evaluación de calidad documental en entornos con recursos limitados: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecución en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: BF16 aproximadamente 17,9 GB de pesos; Q6_K 7,36 GB; Q5_K_M 6,47 GB; Q4_K_M 5,63 GB; Q3_K_M 4,62 GB. Añadir aproximadamente 922 MB para el proyector multimodal `mmproj-bf16.gguf`.
- GPU recomendadas: A100, H100 o RTX 4090 para BF16; RTX 3090, RTX 4080 o superiores para cuantizaciones Q5 y Q6.
- Cabe en GPU de consumo: sí, en cuantizaciones Q3 a Q5 en GPUs con 8-12 GB de VRAM (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB); Q4_K_M es la opción recomendada para la mayoría de casos.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference y transformers. Para clientes GGUF es necesario emparejar el modelo con el proyector multimodal e implementar el bucle de búsqueda de páginas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LensVLM-9B-GGUF | 9B | No disponible | apple-amlr | Hugging Face (GGUF) |
| Modelo base apple/LensVLM-9B | 9B | No disponible | apple-amlr | Hugging Face (safetensors) |
| Qwen3.5-9B (base arquitectónica) | 9B | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Licencia Apple Machine Learning Research Model License: restringe el uso comercial; es necesario revisar los términos completos antes de cualquier despliegue en producción.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La longitud de contexto no está documentada en la información disponible.
- El funcionamiento con GGUF requiere implementar manualmente el bucle de expansión de páginas (`read_page`) en la aplicación anfitriona; no funciona de forma autónoma sin ese código.
- Riesgo de alucinación inherente a modelos de lenguaje de 9B; la expansión selectiva puede omitir información relevante si la compresión es demasiado agresiva.
- Las cuantizaciones Q3 tienen calidad reducida y pueden degradar el rendimiento en tareas de recuperación precisa.
- Es necesario emparejar siempre el modelo con el proyector multimodal para tareas de visión.
- No se han publicado resultados de benchmarks que permitan estimar el rendimiento real en producción.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/LensVLM-9B-GGUF
- Modelo base: https://huggingface.co/apple/LensVLM-9B
- Licencia: https://huggingface.co/apple/LensVLM-9B/blob/main/LICENSE
- Artículo: https://arxiv.org/abs/2605.07019
- Repositorio de código: https://github.com/apple-aiml-research/ml-lensvlm
- llama.cpp: https://github.com/ggml-org/llama.cpp
