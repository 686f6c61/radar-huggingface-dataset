# Yizou/STAR-9B

## Resumen

STAR-9B (publicado en Hugging Face como STAR-Qwen3.5-9B) es un modelo de lenguaje y vision (image-text-to-text) obtenido mediante fine-tuning supervisado del modelo Qwen3.5-9B de Alibaba Qwen. Lo desarrolla el usuario Yizou y su proposito declarado es mejorar la capacidad de razonamiento visual de grano fino, es decir, responder preguntas cuya respuesta correcta depende de detalles locales de la imagen (texto pequeno, objetos poco visibles, regiones concretas) y no solo del contenido global de la escena. El modelo conserva la arquitectura, el tokenizador y el procesador de imagenes del modelo base, por lo que su integracion tecnica es directa para quien ya use Qwen3.5.

El entrenamiento se apoya en una destilacion con profesor congelado sobre 6.176 pares de imagenes originales y sus versiones editadas localmente, donde cada par comparte la misma pregunta pero exige respuestas distintas. El resultado es un estudiante de 9.409.813.744 parametros (aproximadamente 9,4 mil millones) que responde directamente a partir de la imagen y la pregunta, sin necesidad de recortes de evidencia ni de modulos auxiliares en inferencia. La relevancia actual reside en que aborda un punto debil conocido de los modelos vision-language de escala media: la perdida de detalle en regiones pequenas de la imagen.

La publicacion incluye los pesos completos en BF16 correspondientes al paso de entrenamiento 80, junto con el tokenizador, el procesador de imagenes y la plantilla de chat. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las del modelo base. El modelo es muy reciente y tiene una adopcion todavia muy baja (28 descargas y 0 likes en el momento de la consulta), por lo que debe evaluarse con cautela antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) heredada de Qwen3.5-9B; detalles internos de capas y atencion no disponibles |
| Parametros totales | 9.409.813.744 (~9,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la evaluacion se realizo con un limite de salida de 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (la evaluacion incluye benchmarks en ingles y chino, MME-RealWorld EN/CN) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con tokenizer, image processor y chat template |
| Modelo base | Qwen/Qwen3.5-9B (relacion: finetune) |
| Tipo de pipeline | image-text-to-text |
| Tamano del repositorio | 18,8 GB |
| Libreria | transformers (verificado con Transformers 5.20.1) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen3.5-9B, un transformer multimodal que procesa imagenes y texto de forma conjunta. STAR-9B no introduce un cambio de arquitectura: reutiliza el encoder visual, el proyector y el decodificador del modelo base, y solo se ajustan los pesos mediante entrenamiento supervisado. La innovacion esta en el procedimiento de datos y de destilacion, no en el diseno de la red.

El conjunto de entrenamiento consta de 6.176 pares de imagenes: una original y otra editada localmente, de modo que ambas comparten la misma pregunta pero tienen respuestas correctas distintas. Un profesor congelado recibe un recorte de evidencia y su control de color medio para generar objetivos de destilacion especificos por token. El estudiante aprende asi a fijarse en la region discriminante sin que en inferencia se le proporcione ningun recorte ni pista auxiliar: responde directamente desde la imagen completa y la pregunta. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron fases de RLHF o DPO. Los pesos liberados corresponden al paso 80 del entrenamiento.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (visual question answering) en modo conversacional.
- Razonamiento visual de grano fino: lectura de detalles locales, texto pequeno y objetos poco prominentes en la imagen, que es el objetivo central del fine-tuning.
- Procesamiento de imagenes de alta resolucion, segun los benchmarks reportados (HR-Bench 4K y 8K).
- Soporte multilingue parcial: los benchmarks incluyen MME-RealWorld en ingles y en chino, aunque no se declara una lista oficial de idiomas.
- Modo de generacion con y sin razonamiento explicito: la plantilla de chat admite el parametro `enable_thinking`, lo que permite desactivar el modo de pensamiento para respuestas directas.
- Integracion con el ecosistema Transformers mediante `AutoModelForImageTextToText` y `AutoProcessor`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inspeccion de documentos y facturas: el modelo puede responder preguntas sobre campos concretos, importes o clausulas en letra pequena de un escaneo, aprovechando su mejora en detalle local frente a Qwen3.5-9B (V* de 93,72 frente a 85,86).
- Analisis de imagenes medicas o tecnicas de apoyo: para tareas de descripcion y localizacion de hallazgos visibles en radiografias, capturas de pantalla de instrumentacion o fotografias de componentes, con supervision humana obligatoria dado el riesgo del dominio.
- Control de calidad visual en industria: verificacion de defectos, etiquetas o componentes en imagenes de alta resolucion, apoyandose en los resultados de HR-Bench 8K (84,50) para imagenes de gran tamano.
- Accesibilidad: generacion de descripciones detalladas de imagenes para personas con discapacidad visual, incluyendo la identificacion de elementos pequenos que otros modelos de escala similar pasan por alto.
- Asistencia en comercio electronico: respuesta a preguntas de clientes sobre productos a partir de fotografias (color, material, texto de etiquetas, detalles de acabado), desplegable con vLLM o TGI sobre una unica GPU de 24 GB en BF16.
- Analisis de capturas de pantalla y UI: extraccion de informacion de interfaces, graficos o tableros densos en informacion, donde el detalle local es determinante.
- Investigacion en destilacion multimodal: el modelo sirve como referencia reproducible para estudiar destilacion con profesor congelado y control de color medio en tareas de razonamiento visual fino.

## Benchmarks y rendimiento

Resultados reportados por el autor, en porcentaje de acierto, evaluacion greedy sin modo de pensamiento y con limite de salida de 8.192 tokens. Avg6 es la media no ponderada de las seis metricas.

| Modelo | V* | Zoom | HR-Bench 4K | HR-Bench 8K | MME-RealWorld EN | MME-RealWorld CN | Avg6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-9B | 85,86 | 52,31 | 86,50 | 80,38 | 71,31 | 67,69 | 74,01 |
| STAR-Qwen3.5-9B | 93,72 | 62,25 | 87,00 | 84,50 | 73,50 | 72,50 | 78,91 |

La mejora mas pronunciada se da en V* (+7,86 puntos) y Zoom (+9,94 puntos), coherente con el objetivo de detalle local. Las ganancias en HR-Bench 4K son marginales (+0,50) y mayores en 8K (+4,12). No se han publicado en la informacion disponible resultados de benchmarks de texto puro como MMLU, HumanEval o GSM8K, por lo que no puede evaluarse si el fine-tuning ha degradado las capacidades linguisticas del modelo base.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda una GPU de 24 GB o superior para inferencia comoda.
- Cuantizacion a 8 bits: alrededor de 10-11 GB de pesos, viable en GPUs de 16 GB como RTX 4080 o RTX 4060 Ti de 16 GB.
- Cuantizacion a 4 bits: alrededor de 6-7 GB de pesos, potencialmente ejecutable en GPUs de 8-12 GB, aunque no se han publicado pesos cuantizados oficiales y habria que generarlos.
- GPUs recomendadas: A100 40/80 GB o H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) para uso individual en BF16; RTX 3090 (24 GB) como alternativa.
- Despliegue: la model card solo documenta el uso con Transformers (`AutoModelForImageTextToText`, `device_map="auto"`). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; dado que el modelo base es Qwen3.5, es probable que requiera versiones recientes de estos motores con soporte para dicha arquitectura, pero debe verificarse.
- Latencia y throughput: no disponibles.
- Nota: el ejemplo de la model card se verifico con Transformers 5.20.1, por lo que versiones anteriores pueden no cargar el modelo correctamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg6 (benchmarks del autor) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| STAR-Qwen3.5-9B | ~9,4 B | no disponible | 78,91 | Apache 2.0 | Hugging Face (Yizou/STAR-9B) |
| Qwen3.5-9B | ~9 B (no confirmado) | no disponible | 74,01 | segun modelo base (no confirmado) | Hugging Face (Qwen/Qwen3.5-9B) |
| Otros modelos vision-language de ~9-10 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa solo es posible con el modelo base, ya que la informacion proporcionada no incluye resultados de otros modelos de la misma categoria en los mismos benchmarks. La ventaja de STAR-9B sobre Qwen3.5-9B es consistente en las seis metricas, pero conviene contrastarla de forma independiente antes de asumirla en produccion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar el modelo base, es previsible que arrastre sus sesgos, pero no se han publicado analisis especificos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de calibracion; en tareas de detalle visual el modelo puede inventar contenido cuando la region relevante es ambigua o esta degradada.
- El fine-tuning se realizo sobre un conjunto relativamente pequeno (6.176 pares) y especifico de ediciones locales; puede haber sobreajuste a ese tipo de tarea y degradacion en otras capacidades del modelo base no evaluadas (texto puro, codigo, matematicas).
- Idiomas: no se declara una lista oficial; la evaluacion cubre ingles y chino, y el rendimiento en castellano no esta verificado.
- Longitud de contexto: no documentada; el limite de 8.192 tokens corresponde al maximo de salida durante la evaluacion, no necesariamente a la ventana de contexto.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia y los terminos del modelo base Qwen3.5-9B, ya que el fine-tuning hereda sus condiciones.
- Adopcion muy baja (28 descargas, 0 likes) y publicacion muy reciente: no hay validacion independiente de los resultados reportados.
- El checkpoint liberado es el paso 80 de entrenamiento; no se documenta si es el mejor checkpoint ni su curva de validacion.
- Soporte de motores de inferencia de alto rendimiento (vLLM, TGI) no confirmado; verificar antes de planificar un despliegue a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yizou/STAR-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo: https://huggingface.co/Yizou/STAR-9B/blob/main/LICENSE
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
