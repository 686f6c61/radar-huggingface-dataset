# Sefaria/BERURIA

## Resumen

BERURIA (BERT English Representations for Usage in Rabbinic Information and Analysis) es un encoder de tipo ModernBERT-base desarrollado por Sefaria, la biblioteca digital de textos judíos. Se trata de un ajuste por continuacion del preentrenamiento de tipo masked language modeling sobre el corpus en ingles de Sefaria, con el objetivo de que el modelo comprenda el vocabulario especifico de los textos judios: nombres de sabios y libros, terminos hebreos y arameos transliterados al ingles, y convenciones de cita y comentario.

El modelo parte de `answerdotai/ModernBERT-base` (22 capas, tamano oculto 768, 8.192 posiciones maximas) y anade 6.000 tokens BPE en hebreo al tokenizador para no fragmentar las citas hebreas incrustadas en prosa inglesa. Con 154,3 millones de parametros, esta pensado como punto de partida para fine-tuning en tareas de PNL sobre texto judio en ingles, como NER, clasificacion, recuperacion o enlazado de citas, donde los encoders genericos de ingles rinden peor por falta de cobertura de este dominio.

Es relevante porque cubre un nicho mal atendido por los modelos generalistas: la terminologia rabinica y las convenciones de la biblioteca judia. No es un modelo de lenguaje generativo ni un modelo en hebreo, sino un encoder de relleno de mascaras (fill-mask) especializado en dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base) |
| Parametros totales | 154.269.232 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 posiciones (heredada de ModernBERT-base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (entrenamiento principal); hebreo solo como vocabulario incrustado en texto ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria: transformers) |
| Objetivo | Masked language modeling (probabilidad de mascara del 30%) |
| Modelo base | answerdotai/ModernBERT-base |
| Tamano del repositorio | 0,6 GB |
| Tokenizador | ModernBERT + 6.000 tokens BPE en hebreo; matriz de embeddings de 56.368 filas |
| Requisito de libreria | transformers >= 4.48 |

## Arquitectura y entrenamiento

BERURIA es un encoder ModernBERT-base con 22 capas, tamano oculto de 768 y soporte de hasta 8.192 posiciones. El preentrenamiento por masked language modeling se continuo sobre el corpus en ingles de Sefaria: 266.654 documentos y aproximadamente 209 millones de palabras, empaquetados en ventanas de 1.024 tokens. El entrenamiento duro 10 epocas (unos 2.900 millones de tokens), con learning rate pico de 6e-4, decaimiento lineal, 5% de warmup y batch global de 512 secuencias, ejecutado en una A100 de 40 GB con FlashAttention 2. La perdida final de evaluacion MLM fue de 1,176.

La innovacion principal es el tokenizador: se extendio el de ModernBERT con 6.000 tokens BPE en hebreo, con las marcas vocales eliminadas por el normalizador. La tokenizacion del ingles no cambia respecto al modelo base y los embeddings nuevos se inicializaron con la media de sus subtokens originales. Esto permite leer citas hebreas intercaladas en prosa inglesa sin fragmentarlas, aunque el modelo no esta entrenado como modelo de lengua hebrea. No se indica en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion, algo poco habitual en encoders.

## Capacidades

- Relleno de mascaras (fill-mask) en ingles sobre vocabulario de dominio judio.
- Representaciones contextuales de texto en ingles con terminologia rabinica, nombres de sabios, libros y citas.
- Manejo de citas y terminos hebreos incrustados en texto ingles gracias a los 6.000 tokens BPE anadidos.
- Base para fine-tuning en tareas de clasificacion, etiquetado de secuencias (NER), recuperacion y enlazado de citas.
- Contexto largo de hasta 8.192 posiciones, util para documentos extensos y pasajes con muchas referencias.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni modo de razonamiento, por ser un encoder de tipo fill-mask.

## Casos de uso

- Reconocimiento de entidades nombradas en textos judios en ingles: fine-tuning con `AutoModelForTokenClassification` para detectar personas (sabios), libros y citas, aprovechando que el tokenizador no fragmenta terminos como *Mishneh Torah* o *Tosafot*.
- Clasificacion de documentos y comentarios: categorizar pasajes de la biblioteca de Sefaria o de hojas de estudio por tema, genero o tradicion usando las representaciones del encoder.
- Recuperacion y busqueda semantica: indexar pasajes en ingles de la biblioteca judia y mejorar la relevancia frente a encoders genericos que no conocen la terminologia del dominio.
- Enlazado de citas y referencias: identificar referencias a libros y comentarios dentro de prosa inglesa para enlazarlas automaticamente a la biblioteca de Sefaria.
- Rellenado asistido de mascaras en edicion y estudio: completar terminos en pasajes de estudio o hojas de fuentes durante la redaccion o la correccion de textos.
- Analisis de corpus para investigacion: extraer representaciones de los 266.654 documentos del corpus para estudios cuantitativos sobre vocabulario, citas y estructura del texto.
- Preprocesamiento en pipelines de PNL: servir como encoder de dominio en sistemas de moderacion, deduplicacion o agrupacion de documentos de tematica judia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida final de evaluacion MLM de 1,176 sobre el corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos; en fp16/bf16, alrededor de 0,3 GB, mas el overhead de activaciones y del contexto.
- GPU recomendadas: el modelo se entreno en una A100 de 40 GB, pero para inferencia cabe en cualquier GPU consumer moderna (RTX 3090, RTX 4090, RTX 4080) e incluso en GPUs de gama media con cuantizacion o en CPU para lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen; el cuello de botella es la longitud de contexto de 8.192 posiciones si se procesan documentos largos.
- Opciones de despliegue: transformers (>= 4.48) con `pipeline("fill-mask")` o `AutoModelForTokenClassification`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, y al ser un encoder de tipo fill-mask no son el formato habitual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sefaria/BERURIA | 154,3 M | 8.192 | Fill-mask (MLM) en dominio judio | no disponible | Hugging Face |
| answerdotai/ModernBERT-base | ~149 M (base) | 8.192 | Encoder general en ingles | no disponible en esta ficha | Hugging Face |
| Encoders BERT/RoBERTa genericos en ingles | 110-355 M | 512 | Encoder general en ingles | variable | Hugging Face |

BERURIA se diferencia de ModernBERT-base por el vocabulario extendido con 6.000 tokens hebreos y por el preentrenamiento adicional sobre 209 millones de palabras del corpus de Sefaria. Frente a encoders genericos como BERT o RoBERTa, ofrece contexto mucho mayor (8.192 frente a 512) y cobertura de terminologia judia, a costa de un dominio mas estrecho. No se dispone de datos de benchmarks que permitan comparar rendimiento numerico con estas alternativas.

## Limitaciones y advertencias

- Es un encoder preentrenado, no un modelo de tarea: debe hacerse fine-tuning para el caso de uso concreto.
- El entrenamiento es en ingles; el rendimiento en hebreo o arameo puros no es el objetivo del modelo, y la model card lo advierte explicitamente.
- Ha absorbido los puntos de vista y el registro del corpus de entrenamiento, mayoritariamente texto y comentario judio tradicional, lo que puede introducir sesgos de dominio.
- Riesgo de alucinacion: al ser un modelo de fill-mask, las predicciones de tokens pueden ser incorrectas o anacronicas en contextos no vistos.
- La licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial sin consultar el repositorio.
- El tokenizador modificado anade 6.000 tokens hebreos; hay que usar el tokenizador del modelo y no el de ModernBERT-base para mantener la coherencia de embeddings.
- Requiere transformers >= 4.48; versiones anteriores pueden no cargar el checkpoint correctamente.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia distintos de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sefaria/BERURIA
- Dataset de entrenamiento: https://huggingface.co/datasets/Sefaria/BERURIA-training-data
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Sefaria (biblioteca de textos judios): https://www.sefaria.org/
- Sefaria en frances: https://www.sefaria.org/translations/fr
- Sefaria Voices (hojas de estudio): https://voices.sefaria.org/getstarted/
- Sefaria Voices (acceso): https://voices.sefaria.org/login
- Sefaria Kehot: https://kehot.sefaria.org/
