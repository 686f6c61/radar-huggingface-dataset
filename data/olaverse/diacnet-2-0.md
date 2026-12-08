# olaverse/diacnet-2.0

## Resumen

diacnet-2.0 es un modelo de restauración de diacríticos, marcas de tono y vocales árabes (tashkeel) desarrollado por Olaverse. Se trata de un encoder-decoder a nivel de byte (byte-level) afinado a partir de google/byt5-base, con 582 millones de parámetros, que unifica en un único modelo la diacritización de 11 idiomas: yoruba, igbo, hausa, vietnamita, polaco, turco, portugués, español, francés, italiano y árabe. El problema que resuelve es concreto: gran parte del texto digital en estos idiomas se escribe sin marcas diacríticas o de tono, lo que introduce ambigüedad léxica y dificulta la lectura, la síntesis de voz o el procesamiento posterior.

La relevancia de esta versión radica en dos avances medibles frente a diacnet-1.1: la tasa de error en yoruba baja de 0,174 a 0,070 (2,5 veces menor) y se incorpora el árabe con diacritización completa (DER 0,095 en árabe clásico) y un modo sin vocales finales de caso (DER 0,072). Además, el modelo incluye un helper de alineación que garantiza que el texto de entrada nunca se modifica: solo se añaden las marcas, lo que da un cumplimiento del 100 % por construcción.

El modelo está pensado para integrarse en pipelines de normalización de texto, motores TTS, correctores ortográficos y sistemas de búsqueda en estos idiomas, y se distribuye con licencia Apache 2.0 tanto en Hugging Face como a través de una API gestionada sin necesidad de GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ByT5-base (encoder-decoder byte-level, transformer) |
| Parámetros totales | 581.653.248 (582M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | aproximadamente 300 caracteres por llamada (el helper divide textos más largos) |
| Tipos de cuantización | no disponible (pesos publicados en fp32 safetensors; la model card sugiere bf16 en GPU) |
| Idiomas soportados | yo, ig, ha, vi, pl, tr, pt, es, fr, it, ar (etiquetas `<yor>`, `<ibo>`, `<hau>`, `<vie>`, `<pol>`, `<tur>`, `<por>`, `<spa>`, `<fra>`, `<ita>`, `<ara>`, `<ara-nocase>`, `<auto>`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 2,3 GB; repo de 3,5 GB) |

## Arquitectura y entrenamiento

diacnet-2.0 es un modelo ByT5-base: 18 capas de encoder y 6 de decoder, dimensión de modelo 1536 y 12 cabezas de atención. Al operar a nivel de byte en lugar de a nivel de token, evita problemas de tokenización con alfabetos y signos diacríticos poco representados, algo especialmente relevante para yoruba (con letras como ẹ, ọ, ṣ y tonos) y para el árabe con sus marcas vocálicas. El entrenamiento parte de google/byt5-base y se afina sobre el dataset olaverse/diacnet-1.1-train, con evaluación en olaverse/diacbench.

Las innovaciones destacables de esta versión son: (1) un helper de alineación basado en difflib que conserva cada letra de la entrada y toma únicamente las marcas del output, de modo que el texto original nunca se altera; (2) la etiqueta `<auto>` para detección automática de idioma, con una tasa de error que se mantiene dentro de 0,0005 respecto a la etiqueta explícita; (3) las pistas de significado con la sintaxis `[g: palabra=significado]`, que elevan la precisión en palabras ambiguas del vietnamita de 0,63 a 0,90; y (4) el modo `<ara-nocase>` para diacritización árabe sin vocales finales de caso. La model card no detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Restauración de diacríticos y marcas de tono en 11 idiomas desde un único modelo de 582M.
- Diacritización completa del árabe (tashkeel) y modo sin vocales finales de caso.
- Detección automática de idioma mediante la etiqueta `<auto>`.
- Pistas de significado para palabras cuya diacritización depende del contexto semántico.
- Entrada parcial: conserva las marcas ya presentes (99,9–100 %) y rellena el resto.
- Alineación de salida que garantiza que el texto de entrada no se modifica.
- El output en bruto (sin alineación) corrige además erratas tipográficas.
- Procesamiento por lotes de entradas de longitud similar con padding="longest" en GPU en bf16.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Normalización de texto para TTS en yoruba, igbo y hausa: el modelo añade tonos y diacríticos que los motores de síntesis necesitan para pronunciar correctamente; con una tasa de error de 0,070 en yoruba, la calidad de la señal de entrada mejora de forma sustancial.
- Preprocesado de corpus para NLP en árabe: aplicar diacritización completa o el modo `<ara-nocase>` antes de tareas de análisis morfológico o búsqueda, reduciendo la ambigüedad léxica del texto sin vocales.
- Corrección ortográfica y de acentos en español, francés, italiano y portugués: el helper de alineación permite añadir tildes y acentos sin tocar ninguna letra del texto original, lo que lo hace apto para pipelines de publicación donde no se toleran alteraciones.
- Enriquecimiento de datasets multilingües: procesar por lotes textos sin diacríticos de los 11 idiomas para generar versiones anotadas destinadas a entrenamiento de otros modelos.
- Motores de búsqueda y recuperación de información: normalizar consultas y documentos con diacríticos para mejorar el matching en idiomas donde la omisión de marcas genera formas homógrafas.
- Integración en aplicaciones sin GPU: la API `POST /v1/diacritize` de Olaverse permite usar el modelo como servicio gestionado, útil para prototipos o entornos sin infraestructura de inferencia.
- Desambiguación semántica en vietnamita: usar pistas `[g: palabra=significado]` en palabras ambiguas para elevar la precisión de 0,63 a 0,90 en la restauración de marcas de tono.

## Benchmarks y rendimiento

| Métrica | diacnet-2.0 | Referencia |
|---|---|---|
| Tasa de error yoruba (DER) | 0,070 | diacnet-1.1: 0,174; diactag-2.0: superior |
| Frases yoruba exactamente correctas | 12 % | diacnet-1.1: 0,8 % |
| DER árabe clásico (`<ara>`) | 0,095 | no disponible para comparación |
| DER árabe sin vocales de caso (`<ara-nocase>`) | 0,072 | no disponible para comparación |
| Diferencia de error `<auto>` vs etiqueta explícita | ≤ 0,0005 | no aplica |
| Precisión vietnamita con pistas de significado | 0,90 | sin pistas: 0,63 |
| Retención de marcas ya presentes en la entrada | 99,9–100 % | no aplica |

La model card afirma que diacnet-2.0 es el diacritizador de Olaverse más preciso en 8 de los 10 idiomas evaluados (yoruba, hausa, polaco, turco, portugués, español, francés e italiano) frente a diactag-2.0, pero no se publican cifras concretas de esos ocho idiomas en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en fp32 ocupan 2,3 GB; en bf16 aproximadamente 1,2 GB, más el overhead de activaciones y KV cache. Una GPU con 4–6 GB de VRAM es suficiente para inferencia en bf16.
- GPU recomendadas: cualquier GPU moderna con al menos 6 GB (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo es pequeño y no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: sí, en tarjetas con 4–6 GB o más; también puede ejecutarse en CPU en float32, aunque con mayor latencia.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), text-generation-inference (el repo incluye el tag), y la API gestionada de Olaverse; no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; la model card recomienda batching de entradas de longitud similar y bf16 en GPU para mejorar el rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diacnet-2.0 | 582M | 11 (yo, ig, ha, vi, pl, tr, pt, es, fr, it, ar) | ~300 caracteres por llamada | Apache 2.0 | Hugging Face + API |
| diacnet-1.1 | no disponible | subconjunto (sin árabe) | no disponible | no disponible | Hugging Face |
| diactag-2.0 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La información disponible no incluye parámetros, contexto ni licencia de diacnet-1.1 y diactag-2.0, por lo que la comparación se limita a las métricas de error citadas en la model card. No se dispone de datos de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- La ventana de entrada es de aproximadamente 300 caracteres por llamada; textos más largos requieren troceado mediante el helper, lo que puede introducir inconsistencias en los límites entre fragmentos.
- El modelo está especializado exclusivamente en diacritización; no es un modelo generativo general y no debe usarse para otras tareas de texto.
- El output en bruto puede corregir erratas tipográficas, lo que puede ser indeseado si se requiere fidelidad literal; para evitarlo debe usarse el helper de alineación.
- La precisión en vietnamita sin pistas de significado es de 0,63, insuficiente para producción en palabras ambiguas; es necesario aportar hints `[g: palabra=significado]`.
- No se documentan sesgos específicos ni tasas de alucinación, pero al ser un modelo de restauración puede producir marcas incorrectas en palabras fuera de distribución o en texto con errores graves.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datasets de entrenamiento.
- No se publican resultados de benchmarks para ocho de los diez idiomas evaluados, lo que limita la verificación independiente del rendimiento fuera de yoruba y árabe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/diacnet-2.0
- Modelo base: https://huggingface.co/google/byt5-base
- Versión anterior: https://huggingface.co/olaverse/diacnet-1.1
- Modelo comparable de Olaverse: https://huggingface.co/olaverse/diactag-2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/olaverse/diacnet-1.1-train
- Dataset de evaluación: https://huggingface.co/datasets/olaverse/diacbench
- Consola de desarrollador de Olaverse: https://console.olaverselab.com
- Documentación de la API de diacríticos: https://docs.olaverselab.com/api/diacritics/
