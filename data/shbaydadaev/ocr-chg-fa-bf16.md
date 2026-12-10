# shbaydadaev/ocr-chg-fa-bf16

## Resumen

OCR-CHG-FA-BF16 es un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) sobre documentos históricos en chagatai (chg) y persa (fa). Lo desarrolla el usuario independiente shbaydadaev a partir de un ajuste fino supervisado (LoRA fusionado) sobre el modelo base llamaindex/OCRia-1, que a su vez emplea la arquitectura Qwen3.5 con pipeline image-text-to-text. El objetivo es resolver un problema poco cubierto por los OCR comerciales: la transcripción fiable de manuscritos y textos impresos antiguos en escritura árabe-persa, con ortografía histórica y tipografías no normalizadas.

El modelo pesa 5.174.964.736 parámetros (aproximadamente 5,17 mil millones) y se distribuye en precisión bf16 con pesos en safetensors, lo que da un repositorio de unos 10,4 GB. Se ha entrenado sobre el dataset propio shbaydadaev/ocr-chg-fa-dataset y se publica con la licencia ocria-1-license, heredada del modelo base, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face.

Es relevante ahora porque la digitalización de corpus persas y chagatais sigue dependiendo en gran medida de transcripción manual, y las soluciones genéricas de OCR fallan con estas escrituras. Un modelo dedicado, con pesos abiertos y licencia definida, permite integrar la transcripción en pipelines de humanidades digitales sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5) |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | chagatai (chg), persa (fa) |
| Licencia | ocria-1-license |
| Formato de pesos | safetensors |
| Modelo base | llamaindex/OCRia-1 |
| Metodo de ajuste | LoRA fusionado (merged) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 10,4 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de llamaindex/OCRia-1, etiquetada en Hugging Face como qwen3_5, es decir, un transformer multimodal de tipo image-text-to-text que combina un codificador visual con un decodificador de lenguaje. El ajuste se realizó mediante LoRA sobre el modelo base y posteriormente se fusionaron los adaptadores en los pesos finales (tag "merged"), publicándose en bf16. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

El corpus de ajuste es el dataset shbaydadaev/ocr-chg-fa-dataset, orientado a documentos históricos en chagatai y persa. El tag "conversational" sugiere que el entrenamiento se formuló como diálogo instruccional imagen-pregunta-respuesta, típico de los OCR basados en VLM. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento óptico de caracteres sobre imágenes de documentos históricos en chagatai y persa.
- Generación de texto conversacional a partir de una imagen y una instrucción (formato image-text-to-text).
- Transcripción de escritura árabe-persa con variantes ortográficas históricas.
- Procesamiento de documentos escaneados o fotografiados de manuscritos e impresos antiguos.
- Respuesta a prompts de tipo pregunta-respuesta sobre el contenido de la imagen.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües más allá de chg y fa: no disponible.
- Modo thinking, visión adicional, audio: no disponible.

## Casos de uso

- Digitalización de archivos persas: el modelo transcribe páginas escaneadas de manuscritos persas y devuelve texto plano listo para indexar en repositorios de humanidades digitales, evitando el paso manual de tecleo.
- Corpus chagatai para estudios turcológicos: investigadores pueden pasar lotes de imágenes de textos chagatais y obtener transcripciones base sobre las que aplicar corrección filológica.
- Construcción de datasets paralelos imagen-texto: al generar transcripciones automáticas se pueden crear pares alineados para entrenar o evaluar otros modelos de OCR histórico.
- Búsqueda full-text sobre fondos antiguos: una vez transcritos los documentos, se puede montar un motor de búsqueda sobre el texto extraído, algo inviable sin OCR especializado en estas escrituras.
- Preservación y catalogación: bibliotecas y archivos pueden enriquecer metadatos y generar resúmenes de contenido a partir de las transcripciones del modelo.
- Asistencia a filólogos: el modelo sirve como primer borrador de transcripción que el especialista revisa, reduciendo el tiempo por página frente a la transcripción desde cero.
- Prototipado de aplicaciones de OCR histórico: al ser un modelo transformers con pesos safetensors, se puede integrar en un servicio de inferencia propio para validar productos de digitalización antes de invertir en soluciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: alrededor de 10-11 GB solo para pesos, más el overhead del codificador visual, caché KV y activaciones; en la práctica se recomienda un mínimo de 16-24 GB de VRAM para inferencia cómoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para despliegue en producción; RTX 4090 (24 GB) para desarrollo y pruebas.
- GPU de consumo: cabe en RTX 4090 y, con cuantización a 8 bits o 4 bits (no publicada oficialmente, habría que generarla), podría ajustarse en GPUs de 12-16 GB como RTX 4080 o RTX 4070 Ti Super.
- Opciones de despliegue: transformers (librería declarada), con posibilidad de servir mediante vLLM o TGI si la arquitectura qwen3_5 está soportada; llama.cpp/Ollama requerirían conversión a GGUF no disponible en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ocr-chg-fa-bf16 | 5,17 B | no disponible | chg, fa | ocria-1-license | gated en HF |
| llamaindex/OCRia-1 (base) | no disponible | no disponible | no disponible | ocria-1-license | HF |
| OCR genéricos tipo Tesseract | no aplica (motor clásico) | no aplica | multilingüe, sin chg | Apache 2.0 | abierto |
| VLMs generalistas (p. ej. Qwen-VL) | variable | variable | multilingüe, sin especialización histórica | variable | abierto |

La comparación cuantitativa de rendimiento no está disponible; la ventaja diferencial de este modelo frente a OCR clásico y VLMs generalistas es la especialización en chagatai y persa históricos, a costa de un alcance lingüístico muy limitado.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia ocria-1-license: es una licencia "other" heredada del modelo base; hay que revisar sus términos antes de cualquier uso comercial, que puede estar restringido.
- Cobertura lingüística muy estrecha: solo chagatai y persa; no debe usarse como OCR general.
- Sin datos publicados de benchmarks, contexto máximo ni composición del dataset, lo que dificulta estimar su calidad real.
- Riesgo de alucinación inherente a los VLM: puede generar texto plausible que no aparezca en la imagen, especialmente con documentos degradados.
- Sesgos potenciales derivados del corpus de entrenamiento (periodo, tipografía, calidad de escaneo) no documentados.
- Sin cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.
- Comunidad mínima (8 descargas, 0 likes en el momento de la consulta): soporte y mantenimiento inciertos.
- No hay información sobre tool calling ni integración con frameworks de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shbaydadaev/ocr-chg-fa-bf16
- Dataset de entrenamiento: https://huggingface.co/datasets/shbaydadaev/ocr-chg-fa-dataset
- Modelo base: https://huggingface.co/llamaindex/OCRia-1
