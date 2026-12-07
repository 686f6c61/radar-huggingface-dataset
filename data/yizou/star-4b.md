# Yizou/STAR-4B

## Resumen

STAR-Qwen3.5-4B es un modelo de lenguaje y visión (vision-language) desarrollado por Yizou como un ajuste fino (fine-tune) del modelo base Qwen3.5-4B de Alibaba Qwen. Se trata de un modelo "estudiante" entrenado mediante un proceso de destilación de conocimiento a partir de un modelo "profesor" congelado, orientado especificamente a tareas de razonamiento visual de alta resolucion y respuesta a preguntas sobre imagenes (visual question answering). El modelo mantiene la arquitectura y el tokenizador del Qwen3.5-4B original, pero incorpora un procesador de imagenes y una plantilla de chat adaptados para inferencia multimodal.

El modelo resuelve el problema del razonamiento visual fino: la capacidad de responder preguntas que dependen de detalles locales en imagenes de alta resolucion, donde modelos de su tamano suelen fallar. Para ello, el entrenamiento utiliza pares de imagenes originales y editadas localmente que comparten una misma pregunta pero con respuestas correctas distintas, lo que fuerza al estudiante a atender a la evidencia visual concreta en lugar de a sesgos del lenguaje. El checkpoint publicado corresponde al paso 60 de entrenamiento y contiene los pesos completos en BF16.

Con 5.174.964.736 parametros reales (segun safetensors) y una licencia Apache 2.0, el modelo es relevante para desarrolladores que necesitan un VLM compacto, desplegable en infraestructura moderada, con mejoras sustanciales en benchmarks de razonamiento visual de alta resolucion respecto a su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), derivada de Qwen3.5-4B |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (el modelo base Qwen3.5 soporta multiples idiomas, pero la model card no lo especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5-4B, un transformer multimodal que combina un codificador de vision con un modelo de lenguaje. El ajuste fino conserva el tokenizador, el procesador de imagenes y la plantilla de chat del modelo base, anadiendo la capacidad de procesar pares imagen-texto mediante `AutoModelForImageTextToText` de Transformers. La inferencia se realiza directamente a partir de la imagen y la pregunta, sin necesidad de recortes de evidencia en tiempo de ejecucion.

El entrenamiento se realizo sobre 6.176 pares de imagenes originales y editadas localmente. Cada par comparte una pregunta, pero la respuesta correcta difiere entre la imagen original y la editada. Un modelo profesor congelado utiliza un recorte de evidencia y su control de color medio para generar objetivos de destilacion especificos por token. Esta estrategia obliga al estudiante a discriminar la evidencia visual relevante y a no depender de correlaciones superficiales entre pregunta y respuesta. El checkpoint publicado corresponde al paso 60 de entrenamiento. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (visual question answering).
- Razonamiento visual de alta resolucion, incluyendo imagenes de hasta 8K en los benchmarks reportados.
- Comprension de detalles locales en imagenes (local detail reasoning), entrenado especificamente para ello mediante pares de imagenes editadas.
- Procesamiento multimodal imagen-texto en un unico turno de inferencia directa.
- Soporte de plantilla de chat conversacional con `apply_chat_template`.
- Modo de generacion sin "thinking" (etiquetas think desactivadas) en la evaluacion reportada.
- Capacidades multilingues: no disponibles de forma explicita en la model card, aunque heredadas potencialmente del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inspeccion de imagenes de alta resolucion en entornos industriales: el modelo puede analizar fotografias de 4K u 8K para detectar detalles locales (defectos, etiquetas, componentes) gracias a su entrenamiento especifico en razonamiento visual fino, superando al modelo base en HR-Bench 4K y 8K.
- Asistencia en documentacion tecnica y diagramas: interpretar esquemas, planos o capturas de pantalla y responder preguntas sobre elementos concretos, usando el procesador de imagenes y la plantilla de chat del modelo.
- Verificacion visual en comercio electronico: comprobar si una imagen de producto coincide con la descripcion o detectar diferencias entre imagen original y editada, aprovechando el entrenamiento con pares de imagenes.
- Analisis de imagenes medicas o cientificas de alta resolucion (con las cautelas oportunas): responder preguntas sobre regiones especificas de la imagen donde el detalle local es critico.
- Moderacion de contenido visual: identificar cambios locales en imagenes (ediciones, manipulaciones) comparando la evidencia visual con la pregunta planteada.
- Educacion y tutoria multimodal: responder preguntas de estudiantes sobre figuras, mapas o graficos complejos en los que la respuesta depende de un detalle concreto de la imagen.
- Integracion en pipelines de CI/CD para validacion visual: desplegar el modelo con `AutoModelForImageTextToText` en Transformers para comprobar capturas de pantalla de interfaces y detectar regresiones visuales.

## Benchmarks y rendimiento

Resultados reportados por el autor bajo evaluacion greedy, sin "thinking" y con limite de 8.192 tokens de salida. La precision se expresa en porcentaje; Avg6 es la media no ponderada de los seis benchmarks.

| Modelo | V* | Zoom | HR-Bench 4K | HR-Bench 8K | MME-RealWorld EN | MME-RealWorld CN | Avg6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B | 81,68 | 49,35 | 86,25 | 82,75 | 63,81 | 63,77 | 71,27 |
| STAR-Qwen3.5-4B | 94,76 | 60,95 | 87,50 | 84,38 | 77,76 | 70,51 | 79,31 |

Las mejoras mas pronunciadas se observan en V* (+13,08 puntos), MME-RealWorld EN (+13,95) y Zoom (+11,60), lo que confirma la orientacion del ajuste hacia el razonamiento visual de detalle local.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 10,4 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 16 GB de VRAM para inferencia comoda.
- En cuantizacion de 8 bits: aproximadamente 5-6 GB de pesos, viable en GPUs consumer de 8-12 GB.
- En cuantizacion de 4 bits: aproximadamente 3 GB de pesos, viable en GPUs consumer de 6-8 GB.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en BF16 sin problemas; RTX 4080/4070 Ti (16 GB) para BF16 ajustado o 8 bits.
- Cabe en GPU consumer: si, en RTX 4090/3090 en BF16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` (verificado con Transformers 5.20.1), Accelerate con `device_map="auto"`. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg6 (benchmarks del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STAR-Qwen3.5-4B | 5,17 B | no disponible | 79,31 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4 B (nominal) | no disponible | 71,27 | segun modelo base | Hugging Face |
| Alternativas VLM de ~4-7 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base muestra una mejora de +8,04 puntos en Avg6 y de +13,08 en V*. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se entrena exclusivamente con pares de imagenes originales y editadas localmente; su rendimiento fuera de ese dominio (imagenes naturales sin edicion, video, documentos escaneados) no esta validado en la informacion disponible.
- Riesgo de alucinacion: como todo VLM, puede generar respuestas plausibles pero incorrectas cuando la evidencia visual es ambigua o insuficiente.
- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3.5-4B, puede heredar sesgos del modelo base y del dataset de destilacion.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; los idiomas soportados no estan documentados, aunque el benchmark MME-RealWorld CN sugiere capacidad en chino.
- El checkpoint publicado corresponde al paso 60 de entrenamiento; no se indica si es el checkpoint final ni si existen versiones posteriores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen3.5-4B y sus terminos adicionales.
- Requiere Transformers con soporte para Qwen3.5 (verificado con 5.20.1); versiones anteriores pueden no cargar el modelo correctamente.
- Solo se publican pesos en BF16; no se ofrecen versiones cuantizadas oficiales (GGUF, AWQ, GPTQ).
- El modo de evaluacion reportado es sin "thinking" y con limite de 8.192 tokens; el comportamiento con "thinking" activado no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yizou/STAR-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentacion de Transformers para `AutoModelForImageTextToText`: https://huggingface.co/docs/transformers/model_doc/auto#transformers.AutoModelForImageTextToText
