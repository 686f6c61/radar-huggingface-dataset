# yafitzdev/opsis-v1-nano-g3

## Resumen

opsis-v1-nano-g3 es un modelo de visión-lenguaje de muy pequeño tamaño (256,5 millones de parámetros) desarrollado por yafitzdev, especializado en la ingesta visual para sistemas de recuperación aumentada (RAG). No es un asistente conversacional general: actúa como un coprocesador local que recibe un recorte de imagen o documento y devuelve, o bien una descripción factual etiquetada, o bien una tabla en Markdown, de modo que el contenido visual pueda indexarse junto a su fuente. Se distribuye como un fine-tune del checkpoint previo opsis-v1-nano-g2 y está pensado para ejecutarse en CPU sin depender de APIs de visión alojadas.

El modelo emplea la arquitectura Idefics3, con un codificador visual acoplado a un decodificador de lenguaje de pequeño tamaño, y publica grafos ONNX en FP32 divididos en tres componentes (codificador visual, embeddings de tokens y decodificador fusionado). Su relevancia actual radica en la demanda de pipelines de ingesta documental que permanezcan íntegramente en local, con requisitos de memoria moderados: 2,4 GiB de pico de proceso y una latencia mediana de 3,635 segundos por imagen en el entorno de referencia del autor.

La salida está estrictamente acotada por un contrato de formato: una única cadena etiquetada con envoltorios de descripción o de tabla. Esto lo aleja de los modelos de propósito general y lo acerca a un componente de infraestructura para extracción de metadatos visuales. El modelo solo declara soporte de inglés y su licencia es una licencia personalizada de vista previa de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Idefics3 (codificador visual + decodificador de lenguaje, transformer multimodal) |
| Parámetros totales | 256.484.928 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen con borde más largo de 1024 píxeles; generación limitada a 768 tokens nuevos en el ejemplo del autor) |
| Tipos de cuantización | FP32 (grafos ONNX publicados); INT8 mixto evaluado por el autor pero no incluido en el repositorio |
| Idiomas soportados | inglés |
| Licencia | mixed-source-research-preview (licencia personalizada, etiquetada como "other") |
| Formato de pesos | safetensors y ONNX (vision_encoder.onnx, embed_tokens.onnx, decoder_model_merged.onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Idefics3, un diseño multimodal que combina un codificador de imágenes con un modelo de lenguaje autorregresivo. El repositorio publica los grafos ONNX separados en codificador visual, tabla de embeddings y decodificador fusionado, lo que facilita su integración con ONNX Runtime en entornos sin GPU. El procesador se configura con `size={"longest_edge": 1024}`, de modo que la imagen se redimensiona manteniendo una resolución legible para el codificador.

El checkpoint es un fine-tune de yafitzdev/opsis-v1-nano-g2, orientado específicamente a la tarea de ingesta visual: descripción factual de imágenes, gráficos y diagramas, y conversión de tablas a Markdown. La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor sí documenta un conjunto de evaluación de 600 casos revisados visualmente, sin solapamiento con el entrenamiento, que incluye tablas, gráficos, diagramas, imágenes ordinarias y recortes derivados de PDF. La innovación principal no es arquitectónica sino de contrato de salida: el modelo devuelve una cadena etiquetada con envoltorios de descripción o de tabla, lo que simplifica el parseo determinista en pipelines de indexación.

## Capacidades

- Generación de descripciones factuales y concisas de imágenes ordinarias, gráficos y diagramas, con inclusión de texto visible relevante.
- Conversión de imágenes de tablas compactas a tablas Markdown con filas y celdas recuperables.
- Registro de etiquetas, valores y tendencias visibles en gráficos.
- Registro de nodos etiquetados y relaciones en diagramas.
- Salida estructurada mediante contrato de envoltorios: descripción o tabla, sin prosa libre de asistente.
- Ingesta visual local en sistemas CPU-only, sin llamadas a APIs de visión alojadas.
- Enriquecimiento de regiones visuales extraídas de PDF con texto nativo fiable.
- No soporta tool calling ni function calling según la información disponible.
- No soporta razonamiento multi-paso ni modo de pensamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Indexación de imágenes en un sistema RAG: el modelo recibe cada imagen del corpus y devuelve una descripción factual que se almacena junto al vector de la imagen, permitiendo búsquedas semánticas sobre contenido visual sin depender de servicios externos.
- Conversión de tablas en capturas o recortes a Markdown: en pipelines de documentación técnica o informes, las tablas que no pueden extraerse de forma nativa se envían al modelo para obtener una tabla Markdown indexable, con la advertencia de que la coincidencia exacta de celdas es baja (3,0%).
- Enriquecimiento de PDF con texto nativo: se extrae el texto nativo de forma convencional y solo las regiones de tabla, imagen, gráfico o diagrama se enrutan a Opsis, reduciendo el coste computacional y preservando la fidelidad del texto original.
- Procesamiento de gráficos financieros o de negocio: el modelo registra etiquetas, valores y tendencias visibles en un gráfico de líneas o barras, generando metadatos de búsqueda para informes periódicos.
- Catalogación de diagramas de arquitectura o de flujo: el modelo nombra los nodos etiquetados y sus relaciones, lo que permite indexar documentación técnica visual y recuperarla por términos presentes en el diagrama.
- Ingesta documental en entornos air-gapped o con requisitos de privacidad: al ejecutarse en CPU con grafos ONNX FP32 y un pico de memoria de 2,4 GiB, puede desplegarse en servidores sin GPU y sin salida de datos a terceros.
- Generación de metadatos para catálogos de productos o bibliotecas de activos: cada imagen recibe una descripción corta y factual que alimenta motores de búsqueda internos.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 600 casos revisados visualmente, con inferencia ONNX FP32 greedy en el entorno CPU de referencia y borde más largo de 1024 píxeles:

| Métrica | Resultado |
|---|---:|
| Precisión de tipo de imagen | 99,5% |
| Tablas Markdown válidas | 98,8% |
| Coincidencia exacta de tablas | 3,0% |
| Latencia mediana en CPU | 3,635 s |
| Memoria pico del proceso | 2,4 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La benchmark del autor evalúa la tarea específica de ingesta visual, no capacidades generales de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo CPU documentado; con 256,5 millones de parámetros en FP32, el peso de los tensores ronda 1 GB y el pico de proceso medido es de 2,4 GiB.
- GPU recomendadas: no disponibles en la información proporcionada; el autor documenta exclusivamente ejecución en CPU con ONNX Runtime FP32.
- Cabe en GPU de consumo: sí, por tamaño (256,5 millones de parámetros), aunque no hay datos publicados de rendimiento en GPU para este checkpoint.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` y `AutoProcessor`; ONNX Runtime con los tres grafos divididos del repositorio. No se publica un runner ONNX de línea de comandos independiente.
- Latencia y throughput: latencia mediana de 3,635 segundos por imagen en el entorno CPU de referencia del autor; no se documenta throughput agregado ni latencia en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría. A continuación se comparan únicamente características declaradas.

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opsis-v1-nano-g3 | 256,5 M | no disponible | Ingesta visual para RAG, salida etiquetada | mixed-source-research-preview | Hugging Face, ONNX FP32 |
| opsis-v1-nano-g2 | no disponible | no disponible | Checkpoint base del que deriva g3 | no disponible | Hugging Face |
| Alternativas de VLM pequeño para documentos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información disponible modelos comparables de terceros con datos verificables de parámetros, contexto y rendimiento para esta categoría específica.

## Limitaciones y advertencias

- La coincidencia exacta de tablas es del 3,0%: el modelo produce tablas Markdown válidas en el 98,8% de los casos, pero no reproduce fielmente las celdas, por lo que no debe usarse para verificación de valores exactos.
- El modelo no devuelve bounding boxes, confianza de OCR, coordenadas de origen, bloques de texto de PDF ni hechos numéricos verificados; debe conservarse la imagen o el recorte fuente cuando la evidencia visual exacta sea relevante.
- No está diseñado para sustituir la extracción nativa fiable de tablas, ni para parsear páginas escaneadas completas como motor de maquetación, ni para verificar mediciones de alto riesgo.
- La calidad de salida depende directamente de la calidad del recorte y de la resolución legible de la imagen de entrada.
- Solo declara soporte de inglés; no se documentan capacidades en otros idiomas.
- La licencia es personalizada (mixed-source-research-preview), etiquetada como "other" y orientada a vista previa de investigación; no se especifican en la información disponible los términos para uso comercial, por lo que debe revisarse el texto completo de la licencia antes de un despliegue en producción.
- La cuantización INT8 mixta redujo la validez de las tablas Markdown en la evaluación del autor y no se incluye en el repositorio; los únicos grafos publicados son FP32.
- No se documentan sesgos conocidos ni tasas de alucinación medidas; el contrato de salida restringe el formato, pero no garantiza la veracidad del contenido descrito.
- El modelo no soporta tool calling, agentes ni razonamiento multi-paso, lo que limita su integración a pipelines de una sola pasada por imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yafitzdev/opsis-v1-nano-g3
- Modelo base (opsis-v1-nano-g2): https://huggingface.co/yafitzdev/opsis-v1-nano-g2
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos asociados al modelo.
