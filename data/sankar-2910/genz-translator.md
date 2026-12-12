# Sankar-2910/genz-translator

## Resumen

GenZ Translator es un modelo de lenguaje compacto de aproximadamente 29,6 millones de parámetros, desarrollado por el usuario Sankar-2910 y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito es muy específico: traducir jerga y abreviaturas de la generación Z (expresiones como "WYD", "tbh" u "omw") a inglés estándar, preservando el significado, la emoción y el contexto original. No es un asistente generalista, sino un traductor especializado de un solo turno.

El modelo emplea una arquitectura transformer decoder-only de estilo Llama, con 7 capas, tamaño oculto de 448, 7 cabezas de atención y un vocabulario personalizado de 8.000 tokens mediante tokenizador BPE a nivel de byte. Su ventana de contexto es de solo 384 tokens, coherente con su tarea: procesar mensajes cortos de redes sociales o chats.

Su relevancia radica en el tamaño reducido, que permite inferencia local en dispositivos con recursos limitados (el autor muestra una demo en un móvil con 4 GB de RAM y latencias inferiores a 50 ms), y en su especialización en un dominio lingüístico que los modelos generalistas suelen tratar de forma superficial. La versión actual (v2) introduce una etapa de fine-tuning continuado orientada a mejorar abreviaturas comunes y preguntas sobre el significado de expresiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Capas | 7 |
| Tamano oculto | 448 |
| Cabezas de atencion | 7 |
| Cabezas KV | 7 |
| Tamano intermedio | 1.792 |
| Vocabulario | 8.000 tokens |
| Tokenizador | BPE a nivel de byte personalizado |
| Framework | PyTorch / Transformers |
| Tarea prevista | Traduccion de jerga de un solo turno |
| Tamano del repositorio | 3,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con 7 capas, tamaño oculto de 448 y 7 cabezas de atención (con 7 cabezas KV, es decir, sin grouped-query attention). El tamaño intermedio de la capa feed-forward es de 1.792. Una particularidad técnica es que utiliza embeddings de entrada y pesos de la cabeza de salida separados (`tie_word_embeddings=False`), lo que incrementa ligeramente el recuento de parámetros respecto a una configuración con pesos atados.

El entrenamiento parte de una base de estilo Llama y se afina sobre el dataset `Sankar-2910/genz-to-english`, propiedad del mismo autor. La versión v2 añade una etapa de fine-tuning continuado centrada en abreviaturas comunes y jerga contextual. Los datos de validación reportados durante esa etapa muestran una reducción de la pérdida de validación curada de 1,3334 a 0,2168, y de la pérdida combinada de 0,9301 a 0,3704. No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Traducción de abreviaturas de internet y jerga de la generación Z a inglés estándar.
- Reformulación de mensajes informales en inglés conversacional claro.
- Respuesta a preguntas sobre el significado de expresiones de jerga.
- Procesamiento de pies de foto y mensajes cortos de redes sociales.
- Preservación de polaridad y emoción del mensaje original (evaluada en el benchmark del autor).
- Traducción de un solo turno; no está diseñado para conversación multi-turno.
- Sin soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Moderación de contenido en foros y redes sociales: el modelo puede normalizar mensajes escritos en jerga antes de pasarlos a un clasificador de toxicidad o a un sistema de revisión, de modo que el pipeline posterior trabaje con texto estándar y no con abreviaturas ambiguas.
- Atención al cliente en canales informales: integrado como preprocesador, traduce mensajes de usuarios jóvenes a inglés claro para que un agente o un sistema de tickets los entienda sin perder matices emocionales.
- Análisis de sentimiento en redes sociales: al convertir jerga en inglés estándar, mejora la calidad de entrada para modelos de análisis de opinión que no han sido entrenados con vocabulario informal.
- Accesibilidad lingüística: ayuda a padres, educadores o lectores no nativos a interpretar mensajes de adolescentes o publicaciones virales escritas en jerga.
- Investigación sociolingüística: permite normalizar corpus de lenguaje informal para estudios de evolución del léxico juvenil, con la ventaja de ejecutarse localmente y a bajo coste.
- Aplicaciones móviles offline: gracias a sus ~30 M de parámetros y a la demo del autor en un dispositivo con 4 GB de RAM, puede embeberse en apps de mensajería para ofrecer traducción de jerga sin conexión y con latencia inferior a 50 ms.
- Preprocesamiento en pipelines de datos: normalización masiva de corpus web informales antes de usarlos en tareas de etiquetado o búsqueda.

## Benchmarks y rendimiento

El autor publica dos evaluaciones propias. La primera es un benchmark artesanal con reglas específicas por categoría; la segunda, un conjunto de validación reservado.

Benchmark artesanal (tasas de aprobación, v1 frente a v2):

| Categoria | Ejemplos | v1 | v2 |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82% | 100% |
| Abreviaturas contextuales | 16 | 88% | 94% |
| Preguntas de significado | 11 | 27% | 100% |
| Desbordamiento | 1 | 100% | 100% |
| Parrafos | 5 | 100% | 100% |
| Passthrough | 8 | 75% | 75% |
| Polaridad | 10 | 90% | 90% |
| Preservacion de significado | 7 | 57% | 71% |
| Robustez | 37 | 86% | 92% |
| Jerga | 34 | 91% | 88% |
| **Total categorias puntuadas** | — | **80,2%** | **92,4%** |

Benchmark sobre dataset reservado:

| Metrica | v1 | Modelo actual |
|---|---:|---:|
| Exact match | 15,2% | 14,5% |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100% | 100% |
| Jerga restante en la salida | 0,0% | 0,1% |
| Salidas en estilo definicion | 0,1% | 0,0% |
| Latencia, batch de 32 | 4,1 ms/prompt | 4,7 ms/prompt |

El propio autor advierte de que el benchmark artesanal mide el cumplimiento de reglas por categoría y no constituye una tasa de precisión universal de traducción, y que el exact match es estricto y penaliza reformulaciones válidas. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 120 MB para los pesos (29,6 M de parámetros × 4 bytes), más el overhead de activaciones y del runtime de PyTorch.
- En FP16/BF16: alrededor de 60 MB de pesos; en cuantización de 8 bits, unos 30 MB; en 4 bits, unos 15 MB.
- GPU recomendadas: cualquier GPU consumer moderna es sobradamente suficiente; una RTX 3060, RTX 4060 o superior ofrece margen amplio. También funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles; el autor demuestra ejecución en un teléfono con 4 GB de RAM compartida con otras aplicaciones.
- Opciones de despliegue: Transformers (PyTorch), text-generation-inference (el modelo está etiquetado como compatible con endpoints), y presumiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta en la información disponible.
- Latencia reportada: 4,7 ms por prompt con batch de 32 en la evaluación del autor; en la demo móvil, menos de 50 ms por petición.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos de la misma categoría en la información proporcionada. Como referencia de contexto, se incluyen alternativas genéricas de traducción y modelos compactos, sin datos de rendimiento comparables:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| GenZ Translator | 29,6 M | 384 | Apache 2.0 | Traduccion especializada de jerga |
| Helsinki-NLP/opus-mt-en-es (referencia) | ~77 M | 512 | CC-BY 4.0 | Traduccion general EN-ES |
| Modelos decoder-only compactos tipo TinyLlama | ~1,1 B | 2.048 | Apache 2.0 | Proposito general |
| NLLB-200 distilled (600M) | 600 M | 512 | CC-BY-NC 4.0 | Traduccion multilingue |

La comparación directa de rendimiento no está disponible porque GenZ Translator evalúa una tarea (normalización de jerga) para la que no existen benchmarks públicos estandarizados.

## Limitaciones y advertencias

- El exact match sobre el dataset reservado es bajo (14,5%) y no mejora respecto a v1 (15,2%); el token F1 se mantiene prácticamente igual (0,699 frente a 0,701). La mejora de v2 se concentra en el benchmark artesanal, no en la evaluación reservada.
- La ventana de contexto de 384 tokens limita la entrada a mensajes cortos; no admite conversaciones largas ni documentos extensos.
- Solo procesa inglés; el texto con mezcla de idiomas, URLs o caracteres repetidos degrada la calidad según el propio autor.
- Riesgo de alucinación y de perder detalles del mensaje original; la categoría de preservación de significado obtiene un 71% en el benchmark artesanal.
- No es apto para conversación general, razonamiento matemático, generación de código ni recuperación de conocimiento.
- La jerga evoluciona rápidamente; el modelo puede fallar con expresiones regionales o de reciente aparición no presentes en su dataset de entrenamiento.
- El conjunto de validación curado contiene solo 82 ejemplos, por lo que las cifras de pérdida deben interpretarse con cautela.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías sobre la calidad en dominios no previstos.
- No se documentan sesgos específicos ni evaluaciones de seguridad; al tratarse de un modelo de 30 M de parámetros, su conocimiento factual es muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sankar-2910/genz-translator
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en vídeo (incluida en el repositorio): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia de la arquitectura Llama (arXiv 2302.13971): https://arxiv.org/abs/2302.13971
