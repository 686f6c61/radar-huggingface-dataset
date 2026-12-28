# turkishai/TurkishBERTweet

## Resumen
TurkishBERTweet es un modelo de lenguaje enmascarado (MLM) basado en la arquitectura RoBERTa, especializado en el análisis de texto de redes sociales en turco. Lo desarrolla originalmente el laboratorio VRLLab (ViralLab) de la Universidad de Boğaziçi; la ficha evaluada pertenece a la organización turkishai, que redistribuye los pesos originales bajo licencia MIT sin modificarlos.

El modelo resuelve el problema de procesar el turco informal de Twitter —emojis, hashtags, jerga, abreviaturas y URLs—, un dominio en el que los modelos multilingües genéricos rinden peor por la morfología aglutinante del turco y por la distribución de los datos de redes sociales. Con 163 millones de parámetros y una longitud máxima de 128 tokens, es un encoder compacto pensado para extracción de características y clasificación mediante adaptadores LoRA.

Es relevante ahora porque se publica junto con un preprocesador específico para tweets y adaptadores LoRA entrenados para análisis de sentimiento y detección de discurso de odio, lo que permite reproducir una tubería completa de análisis de contenido en turco con una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa base (encoder Transformer, MLM) |
| Parametros totales | 163 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en punto flotante estándar; admite cuantizaciones genéricas de PyTorch/JAX no documentadas) |
| Idiomas soportados | turco (monolingüe) |
| Licencia | MIT |
| Formato de pesos | PyTorch y JAX (repositorio de 1,3 GB) |

## Arquitectura y entrenamiento
Se trata de un RoBERTa base con 163 millones de parámetros, entrenado mediante modelado de lenguaje enmascarado sobre 894 millones de tuits en turco en minúsculas (entrenamiento *uncased*). La ficha no documenta detalles de los hiperparámetros, la composición exacta del corpus ni el itinerario de entrenamiento (número de pasos, batch size, hardware). El pipeline de preprocesado publicado transforma emojis en marcadores `<emoji> ... </emoji>`, hashtags en `<hashtag> ... </hashtag>` y URLs en `<http> ... </http>`, de modo que el modelo aprende representaciones consistentes de ese vocabulario de redes sociales.

Sobre la base se publican dos adaptadores LoRA: uno de análisis de sentimiento entrenado con 42.476 tuits (F1 de test 0,692) y otro de detección de discurso de odio entrenado con 4.683 tuits (F1 de test 0,831). No se menciona uso de RLHF ni de DPO, algo coherente con un encoder MLM.

## Capacidades
- Extracción de características y embeddings de texto en turco para tareas posteriores (clasificación, agrupamiento, búsqueda semántica).
- Rellenado de texto enmascarado (*fill-mask*), como sugiere el widget de ejemplo con `<mask>`.
- Clasificación de sentimiento mediante el adaptador LoRA `TurkishBERTweet-Lora-SA`.
- Detección de discurso de odio mediante el adaptador LoRA `TurkishBERTweet-Lora-HS`.
- Preprocesado especializado de tweets (emojis, hashtags, URLs) mediante el script `Preprocessor`.
- No es un modelo generativo: no dispone de chat, tool calling ni razonamiento multi-paso.

## Casos de uso
- Monitorización de opinión en redes sociales: clasificar tuits en turco sobre una marca o evento con el adaptador de sentimiento y agregar resultados por franja temporal; el preprocesador evita que emojis y hashtags degraden la señal.
- Moderación de contenidos: aplicar el adaptador de detección de discurso de odio como primera fase de filtrado en un sistema de reportes, revisando manualmente los casos con probabilidad intermedia.
- Búsqueda semántica de publicaciones: usar los embeddings del modelo para indexar tuits turcos y recuperar mensajes similares a una consulta en un panel interno de soporte.
- Análisis de quejas de clientes: extraer representaciones de mensajes de atención al cliente y entrenar un clasificador ligero de temas (facturación, envíos, producto) sobre esas características.
- Investigación en ciencias sociales computacionales: analizar el discurso político de 894 millones de tuits de dominio turco y comparar la evolución temática con embeddings del modelo.
- Clasificación de titulares de noticias: combinar el modelo con el conjunto BilTweetNews–Sentiment Analysis para separar comentarios positivos y negativos y medir la tasa de error por clase.
- Enriquecimiento de datos para entrenamiento: generar etiquetas preliminares con los adaptadores LoRA y filtrar por umbral de confianza antes de la anotación humana.

## Benchmarks y rendimiento
La información disponible solo incluye resultados de los adaptadores LoRA, no del modelo base frente a terceros.

| Modelo / adaptador | F1 train | F1 dev | F1 test | Tamaño del conjunto |
|---|---|---|---|---|
| TurkishBERTweet-Lora-SA | 0,799 | 0,687 | 0,692 | 42.476 tuits turcos |
| TurkishBERTweet-Lora-HS | 0,915 | 0,796 | 0,831 | 4.683 tuits turcos |

No se han publicado resultados de benchmarks generales (MMLU, GLUE turco, etc.) en la información disponible.

## Requisitos de hardware
- Inferencia con 163 millones de parámetros: aproximadamente 0,65 GB de VRAM en FP32 y alrededor de 0,33 GB en FP16/BF16, con overhead de activaciones reducido por la ventana de 128 tokens.
- Cabe sin dificultad en cualquier GPU de consumo (GTX 1060 con 6 GB, RTX 3050, RTX 4090) y también en CPU para lotes pequeños.
- Despliegue con `transformers` (PyTorch o JAX), `peft` para los adaptadores LoRA y exportación a ONNX u otras herramientas de inferencia estándar.
- Latencia y throughput: no disponibles en la información proporcionada.
- Para entrenamiento de adaptadores LoRA sobre 42.476 ejemplos, una GPU única de 8-12 GB de VRAM resulta suficiente por el tamaño del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TurkishBERTweet (VRLLab) | 163M | 128 | 894M tuits turcos | MIT | Hugging Face, código en GitHub |
| turkishai/TurkishBERTweet | 163M | 128 | Pesos idénticos al original | MIT | Hugging Face (copia redistribuida) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Longitud máxima de 128 tokens: los textos largos se truncan, por lo que no es adecuado para documentos, hilos extensos ni noticias completas sin segmentación previa.
- Monolingüe en turco: su rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: entrenado exclusivamente con tuits en minúsculas, puede heredar sesgos demográficos y dialectales del corpus de Twitter, no documentados.
- Riesgo de alucinación en el sentido clásico no aplica (es un encoder), pero las clasificaciones puntuales con los adaptadores LoRA pueden ser erróneas en contextos irónicos, dialectales o muy cortos.
- La copia de turkishai mantiene los pesos del repositorio original `VRLLab/TurkishBERTweet`; para citas y trazabilidad debe referenciarse el trabajo original. El README original está en turco y contiene ilustraciones y datos del blog de Turkish AI no verificables como partes del modelo.
- Para análisis de sentimiento o discurso de odio se necesita un cabezal o adaptador adicional; el modelo base por sí solo no es clasificador.
- Aunque la licencia es MIT y permite uso comercial, no se documentan evaluaciones de seguridad ni auditorías éticas del modelo.

## Enlaces
- Modelo evaluado: https://huggingface.co/turkishai/TurkishBERTweet
- Modelo original: https://huggingface.co/VRLLab/TurkishBERTweet
- Revisión concreta del original: https://huggingface.co/VRLLab/TurkishBERTweet/tree/b7a3f263649e6f7889d665555762a9aa827c860b
- Adaptador de sentimiento: https://huggingface.co/VRLLab/TurkishBERTweet-Lora-SA
- Adaptador de discurso de odio: https://huggingface.co/VRLLab/TurkishBERTweet-Lora-HS
- Código y preprocesador: https://github.com/ViralLab/TurkishBERTweet
- Conjunto de datos BilTweetNews–Sentiment-Analysis: https://huggingface.co/datasets/boun-tabilab/BilTweetNews-Sentiment-Analysis
- Artículo arXiv: https://arxiv.org/abs/2311.18063
- Licencia MIT: https://opensource.org/license/mit
- Fichas y blog de Turkish AI (no verificado): https://turkishai-blog.static.hf.space/modeller.html
