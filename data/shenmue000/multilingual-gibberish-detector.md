# shenmue000/multilingual-gibberish-detector

## Resumen

El detector multilingüe de gibberish de shenmue000 es un modelo de clasificación de texto basado en una adaptación de mmBERT-small (jhu-clsp/mmBERT-small) con 140,6 millones de parámetros. Su función es etiquetar fragmentos cortos de texto en una de cuatro categorías: `clean`, `mild gibberish`, `noise` o `word salad`. Resuelve un problema concreto: los detectores existentes, como el popular autonlp-Gibberish-Detector, están entrenados solo en inglés y tienden a marcar como basura cualquier texto no inglés o incluso inglés informal.

El modelo cubre 22 idiomas, entre ellos español, inglés, francés, alemán, chino, japonés, árabe, hindi y ruso, y está pensado para limpiar entradas de formularios, mensajes de chat, texto raspado de la web y datos de entrenamiento. Reutiliza la misma taxonomía de etiquetas que el detector inglés de referencia, por lo que puede sustituirlo directamente sin cambiar los pipelines existentes.

La relevancia actual radica en que el filtrado de datos de baja calidad es una etapa crítica en la construcción de corpus de entrenamiento y en la validación de entradas en producción. Un detector multilingüe que no penalice el código mezclado, los typos ni las abreviaturas de chat evita falsos positivos que descartan datos válidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, variante mmBERT-small) |
| Parametros totales | 140.643.076 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens en entrenamiento (máximo del modelo base no especificado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantización estándar de transformers aplicable) |
| Idiomas soportados | 22: en, es, fr, de, it, pt, nl, sv, pl, ru, uk, tr, ar, he, hi, bn, zh, ja, ko, vi, id, th |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder transformer de la familia ModernBERT adaptado a múltiples idiomas. Sobre esa base se aplica un fine-tuning de clasificación con cuatro clases de salida. El entrenamiento se realizó durante una sola época, en CPU, con una longitud máxima de 64 tokens, lo que refleja el enfoque en entradas cortas (mensajes de chat, títulos, campos de formulario).

Los datos de entrenamiento combinan texto limpio procedente de Tatoeba (CC BY 2.0 FR) y de reseñas y tuits reales del dataset clapAI/MultiLingualSentiment en 15 idiomas, junto con reescrituras informales, abreviaturas de chat, code-switching y cadenas técnicas como código, URL, correos e identificadores. El gibberish se generó a partir de esas mismas frases mediante barajado de palabras, inserción de palabras inventadas, machaqueo de teclado, letras aleatorias del alfabeto de cada idioma y mojibake por codificación incorrecta. La partición entre entrenamiento y test se hizo por identificador de frase o hash de texto, de modo que ninguna variante de una frase de test aparece en entrenamiento.

## Capacidades

- Clasificación de texto corto en cuatro etiquetas: `clean`, `mild gibberish`, `noise` y `word salad`.
- Detección de machaqueo de teclado, caracteres repetidos y símbolos sin sentido.
- Detección de mojibake (texto con codificación rota, por ejemplo `Ã©tÃ©`).
- Detección de ensalada de palabras: palabras reales en orden sin significado.
- Tolerancia a slang, abreviaturas de chat, typos, code-switching y texto técnico, que clasifica como `clean`.
- Soporte multilingüe en 22 idiomas con alfabetos latino, cirílico, árabe, hebreo, devanagari, chino, japonés, coreano, tailandés y vietnamita.
- No dispone de tool calling, capacidades de agente, visión ni audio: es un clasificador de texto puro.
- Compatible con la API `pipeline("text-classification")` de transformers.

## Casos de uso

- Limpieza de corpus de entrenamiento: antes de indexar o entrenar con texto raspado de la web, se pasa cada documento por el clasificador y se descartan las etiquetas `noise` y `word salad`, reduciendo ruido en el dataset sin eliminar texto informal legítimo.
- Validación de entradas en formularios: en un backend multilingüe se comprueba que el campo de nombre o comentario no sea machaqueo de teclado antes de persistirlo, usando el modelo como filtro previo a la base de datos.
- Moderación de chat: en una aplicación de mensajería con usuarios de varios países, se detectan mensajes basura o mojibake generado por codificaciones incorrectas y se marcan para revisión.
- Filtrado de reseñas falsas o de relleno: las reseñas compuestas por palabras reales sin orden coherente se etiquetan como `word salad` y se excluyen de los agregados de valoración.
- Normalización de pipelines de scraping: al extraer títulos de producto o descripciones de tiendas, se descartan los campos que contienen basura de renderizado o caracteres corruptos antes de alimentar un buscador.
- Preprocesado para modelos generativos: en un RAG, se filtra el contexto recuperado para no inyectar fragmentos de ruido en el prompt, mejorando la calidad de las respuestas.
- Detección de codificación rota en migraciones: al importar datos de sistemas legacy, se identifican los registros con mojibake para reprocesar la conversión de caracteres.

## Benchmarks y rendimiento

Resultados publicados en la model card. El test sintético contiene 14.108 textos en 22 idiomas generados de la misma forma que los datos de entrenamiento, por lo que la precisión en el mundo real será inferior. El test real-world consta de 81 mensajes escritos a mano antes del entrenamiento y nunca usados para ajuste.

| Modelo | Accuracy (sintético) | Macro F1 (sintético) | Texto normal mal marcado (sintético) | Mensajes normales mal marcados (real-world) | Basura aceptada como limpia (real-world) |
|---|---|---|---|---|---|
| Este modelo | 97,9% | 0,974 | 1,0% | 2/58 (3%) | 1/23 |
| madhurjindal/autonlp-Gibberish-Detector | 29,0% | 0,250 | 74,5% | 48/58 (83%) | 1/23 |

La precisión por idioma de este modelo oscila entre el 96,1% (neerlandés) y el 99,3% (japonés). El autor advierte que la muestra real-world es pequeña y que los números deben tomarse como indicativos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: unos 0,56 GB (140,6 M de parámetros × 4 bytes); en fp16, unos 0,28 GB. El repositorio ocupa 0,6 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas para alto throughput: A100, H100 o L4 si se procesan millones de documentos; para uso moderado, RTX 4090 o RTX 3090.
- Despliegue mediante transformers (pipeline de text-classification), y por extensión con TGI o vLLM si se exporta el encoder; también es posible convertirlo a ONNX para inferencia en CPU.
- En CPU conviene procesar en lotes, tal como recomienda el autor, dado que el modelo tiene 140 M de parámetros frente a los 67 M del detector inglés de referencia.
- Latencia y throughput concretos: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto de entrenamiento | Licencia | Accuracy reportada |
|---|---|---|---|---|---|
| shenmue000/multilingual-gibberish-detector | 140,6 M | 22 | 64 tokens | MIT | 97,9% (sintético), 3% falsos positivos (real-world) |
| madhurjindal/autonlp-Gibberish-Detector-492513457 | no disponible (≈67 M según la model card) | inglés | no disponible | no disponible | 29,0% (sintético), 83% falsos positivos (real-world) |
| Alternativas multilingües de detección de gibberish | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa solo es posible con el detector inglés de referencia, que comparte taxonomía de etiquetas. No se han identificado en la información proporcionada otros detectores multilingües de gibberish comparables.

## Limitaciones y advertencias

- Las etiquetas describen la forma del texto, no su significado: el spam gramaticalmente correcto o el sinsentido bien redactado pasan como `clean`.
- Los idiomas fuera de los 22 listados no han sido evaluados; su comportamiento es incierto.
- Entradas de 1 a 2 caracteres y entradas compuestas solo por números son poco fiables.
- El modelo se entrenó con un máximo de 64 tokens; textos más largos requieren truncado y pueden perder información relevante.
- Los resultados del test sintético están inflados porque se generaron con el mismo procedimiento que los datos de entrenamiento; la precisión real-world es menor, como muestra el test manual (3% de falsos positivos sobre 58 mensajes, muestra pequeña).
- Riesgo de sesgo hacia las variedades lingüísticas presentes en Tatoeba y clapAI/MultiLingualSentiment; el español de España frente al de Latinoamérica, o el árabe de distintos registros, pueden tener coberturas desiguales.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y no hay garantía del autor.
- Al ser un clasificador de cuatro clases, no ofrece puntuaciones de confianza calibradas más allá de la salida softmax estándar; para producción conviene validar umbrales sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shenmue000/multilingual-gibberish-detector
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Detector inglés de referencia: https://huggingface.co/madhurjindal/autonlp-Gibberish-Detector-492513457
- Dataset de sentimiento multilingüe: https://huggingface.co/datasets/clapAI/MultiLingualSentiment
- Tatoeba: https://tatoeba.org
- Código de entrenamiento: carpeta `training/` del repositorio del modelo
- Test real-world incluido en el repositorio: `realworld-holdout.tsv`
