# sailomon/camoai-pii-minilm

## Resumen
camoai-pii-minilm es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de información personal identificable (PII), desarrollado por sailomon para el sistema de limpieza local de prompts de CamoAI. Se trata de un fine-tuning de microsoft/Multilingual-MiniLM-L12-H384 (MIT) con una nueva cabeza de clasificación de tokens BIO de 31 etiquetas y embeddings de palabra congelados. El modelo cubre 15 tipos de entidad (PERSON, CONTACT, ADDRESS, GOV_ID, FINANCIAL, SECRET, NETWORK_ID, RECORD_ID, DATE_OF_BIRTH, DATE, LOCATION, ORGANIZATION, AGE, DEMOGRAPHIC, OTHER, más la clase O).

Su relevancia radica en combinar un tamaño compacto (un modelo tipo BERT-base con hidden size 384 y 12 capas, 117,5 millones de parámetros de pesos) con soporte multilingüe (inglés estadounidense y británico, polaco, alemán, francés, español, italiano, neerlandés y portugués), lo que lo hace desplegable en entornos locales con requisitos de recursos moderados. La ventana de inferencia recomendada es de 256 tokens, por lo que la arquitectura está pensada para procesar el texto en fragmentos. El repositorio ocupa aproximadamente 0,5 GB y la licencia es MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BertForTokenClassification (BERT, hidden size 384, 12 capas, 31 etiquetas BIO) |
| Parametros totales | 117.517.855 (según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (ventana recomendada por el autor; longitud máxima del modelo base no indicada) |
| Tipos de cuantizacion | no disponible (existen exportaciones ONNX y CoreML separadas, fuera del repositorio) |
| Idiomas soportados | en-US, en-GB, pl, de, fr, es, it, nl, pt |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); exportaciones ONNX y CoreML mantenidas aparte |

## Arquitectura y entrenamiento
El modelo es un BertForTokenClassification con hidden size 384 y 12 capas, inicializado desde microsoft/Multilingual-MiniLM-L12-H384 y completado con una cabeza nueva de 31 etiquetas BIO (15 tipos de entidad más O). Los embeddings de palabra están congelados durante el ajuste. El tokenizador es XLMRobertaTokenizer (SentencePiece Unigram), no WordPiece, por lo que vocab.txt no se utiliza. El autor recomienda inferencia token a token sobre fragmentos de hasta 256 tokens.

El checkpoint evaluado corresponde a la época 3, paso 32.385 y semilla 20261028. Los datos de entrenamiento concretos (número de tokens, composición del dataset y si se aplicó RLHF o DPO) no están disponibles en la información proporcionada; el autor menciona únicamente el conjunto de entrenamiento por idiomas (en-US, en-GB, pl, de, fr, es, it, nl, pt) y advierte de comprobar las licencias de las fuentes de datos antes de cualquier redistribución o uso comercial.

## Capacidades
- Detección de PII a nivel de token mediante clasificación de entidades BIO en 15 tipos y la clase O.
- Entidades cubiertas: PERSON, CONTACT, ADDRESS, GOV_ID, FINANCIAL, SECRET, NETWORK_ID, RECORD_ID, DATE_OF_BIRTH, DATE, LOCATION, ORGANIZATION, AGE, DEMOGRAPHIC y OTHER.
- Multilingüe en nueve variantes de idioma (en-US, en-GB, pl, de, fr, es, it, nl, pt), con calidad más alta en inglés y alemán y cobertura menor en el resto.
- Diseñado para limpieza o redacción local de prompts (scrubbing de PII) antes de enviar texto a servicios externos.
- Exportaciones a ONNX y CoreML mantenidas de forma separada para despliegue en dispositivos locales, aunque no se incluyen en el repositorio.
- Tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponibles (es un modelo de clasificación de tokens, no generativo).
- Generación de texto, código, matemáticas, visión o audio: no disponible.

## Casos de uso
- Redacción local de prompts antes de enviar datos a un LLM en la nube: el modelo etiqueta spans de PII en fragmentos de 256 tokens y permite sustituirlos por marcadores, reduciendo la fuga de datos personales sobre todo en el flujo de trabajo local de CamoAI.
- Anonimización de corpus de atención al cliente: proceso por lotes sobre conversaciones multilingües (en, de, fr, es, it, nl, pt) para eliminar y reemplazar nombres, contactos, direcciones y números de documento antes de almacenar logs.
- Protección de datos en entornos sanitarios y financieros locales: inferencia en CPU o GPU de gama media con exportaciones ONNX/CoreML, adecuada para portátiles y estaciones sin conexión.
- Enmascarado de documentos de recursos humanos: detección de PERSON, DATE_OF_BIRTH, GOV_ID y CONTACT en currículos y expedientes para cumplir requisitos de privacidad por diseño.
- Detección de secretos y credenciales en código y logs: la clase SECRET permite identificar tokens de acceso y claves, aunque el autor recomienda complementarla con detectores deterministas basados en regex para identificadores estructurados.
- Preprocesado de datos para entrenamiento: etiquetado previo de datasets para filtrar PII antes de usarlos en tareas posteriores de modelado, con una ventana de 256 tokens por fragmento.
- Procesamiento multilingüe en infraestructuras europeas: los pares en, de, nl y el resto de idiomas de la unión encajan con requisitos locale de tratamiento.

## Benchmarks y rendimiento
Métricas publicadas por el autor sobre el conjunto de validación interno congelado (15.325 ventanas, época 3, paso 32.385, semilla 20261028):

| Metrica | Valor |
|---|---|
| Token recall | 0,9597 |
| Token precision | 0,9435 |
| Macro precision | 0,9548 |
| Macro F2 | 0,9702 |
| Char recall | 0,9614 |
| Precision en-US | 0,9232 (por debajo del suelo interno de 0,93) |
| Precision de | 0,9181 (por debajo del suelo interno de 0,92) |

El autor indica que el conjunto de validación no superó dos suelos internos de precisión (en-US y de). El modelo se seleccionó únicamente con estas métricas internas; el benchmark externo no se utilizó para ajustar.

Benchmark independiente de 8 corpus (ner_regex: detectores NER más regex, no es el modelo solo):

| Metrica | Valor |
|---|---|
| Macro protected | 0,9361 |
| Macro char recall | 0,8932 |
| Macro precision | 0,8593 |
| Macro F2 | 0,8774 |
| Clean protected | 0,9360 |

El autor advierte que estas cifras no son comparables directamente con métricas de modelos solo NER de otros checkpoints. El detalle completo está en eval_metrics.json del repositorio. No se han publicado resultados de benchmarks de referencia estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en FP32 los 117,5 millones de parámetros requieren en torno a 0,45 GB de pesos más activaciones; en FP16/bf16 aproximadamente 0,24 GB; la memoria efectiva con overhead se sitúa típicamente en torno a 1-2 GB en GPUs modernas. No hay datos oficiales del autor.
- GPU recomendadas: el tamaño lo hace ejecutable en GPUs consumer (RTX 3060, RTX 4090, Apple Silicon vía CoreML), además de A100/H100 para escenarios de alto volumen. No se dispone de recomendaciones concretas del autor.
- SÍ cabe en GPU consumer; la ventana de 256 tokens hace que el presupuesto de activaciones sea pequeño.
- Opciones de despliegue: pipeline token-classification de transformers, exportaciones ONNX Runtime y CoreML disponibles por separado, más los backends habituales (TF-IDF relacionado). vLLM, llama.cpp, Ollama y TGI no son opciones para un modelo de clasificación de tokens como este (no generativo).
- Latencia y throughput estimados: no disponibles. No se han publicado medidas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Idiomas | Licencia | Rendimiento frente a este | Disponibilidad |
|---|---|---|---|---|---|---|
| sailomon/camoai-pii-minilm | BERT, 117,5 M params | 256 tokens recomendados | 9 variantes de idioma | MIT | referencia | Hugging Face |
| microsoft/Multilingual-MiniLM-L12-H384 | BERT, 118 M params aprox. | 512 tokens típicos del base | multilingüe | MIT | base de la comparación; no está afinado para PII | Hugging Face |
| Modelos NER PII de propósito general (no identificados en la información disponible) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar cuantitativamente con alternativas específicas de detección PII: no se han publicado cifras homogéneas de benchmarks con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- No es perfecto: el autor declara falsos positivos y falsos negativos esperables, especialmente en fuentes de bajos recursos, como texto financiero traducido del finlandés y algunos corpus de tipo directorio.
- Precisiones internas en en-US (0,9232) y de (0,9181) por debajo de los suelos internos fijados por el autor; la calidad es menor en idiomas distintos del inglés y el alemán.
- Solo detecta PII de span directo; la información personal dependiente del contexto o implícita puede escaparse.
- Recomendado combinar con detectores deterministas basados en regex para identificadores estructurados (tarjetas bancarias, DNI/NIF, IBAN), ya que NER por sí solo no los captura con fiabilidad.
- Licencia MIT en pesos y tokenizador, pero el autor pide comprobar las licencias de las fuentes de datos de entrenamiento antes de redistribución o uso comercial.
- Es un modelo de clasificación de tokens, no generativo: no soporta tool calling, razonamiento multi-paso ni generación de texto.
- Ventana recomendada de 256 tokens: textos más largos deben trocearse y pueden perder entidades en los bordes de fragmento.
- Riesgo de alucinación en términos de predicción: no hay generación libre, pero sí pueden producirse etiquetas espurias en dominios fuera del entrenamiento.
- No se incluyen las exportaciones a ONNX ni CoreML en el repositorio; hay que obtenerlas de los artefactos separados que mantiene el autor.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/sailomon/camoai-pii-minilm
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Metadatos de evaluación: eval_metrics.json en el repositorio del modelo (no se dispone de URL directa en la información proporcionada)
- Paper, blog, repositorio de código u otros enlaces: no disponibles en la información proporcionada.
