# skypro1111/lilnormalizer-es

## Resumen

lilnormalizer-es (v2) es un normalizador de texto para síntesis de voz (TTS) en español desarrollado por el usuario skypro1111. Su función es convertir texto escrito en su forma verbalizada hablada: expandir números, monedas, abreviaturas, unidades compuestas o expresiones algebraicas en la cadena que un motor TTS debe pronunciar. El modelo se presenta como puramente neuronal, sin preprocesado basado en expresiones regulares ni reglas, y sin tokens de vocabulario desconocido (unk).

La arquitectura combina un codificador de caracteres tipo transformer con segmentación por CRF, un planificador de morfología y un decodificador de caracteres autorregresivo con caché KV. El checkpoint tiene 13.097.190 parámetros (13,10 M) y un vocabulario de 1.352 tokens, con una configuración de 6+6 capas. El repositorio, de unos 0,1 GB, distribuye pesos en PyTorch y exportaciones ONNX para ejecución en CPU con onnxruntime-web.

Su relevancia radica en cubrir fenómenos morfológicos y de formato específicos del español (concordancia de género, meses abreviados, rangos de unidades compuestas, números romanos, IBAN, URLs, correos o alargamientos) en un modelo pequeño que puede ejecutarse íntegramente en el navegador mediante WebAssembly SIMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de caracteres con etiquetado CRF, planificador de morfología y decodificador de caracteres con caché KV |
| Parametros totales | 13.097.190 (13,10 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; exportaciones ONNX en FP32 (opset 17) |
| Idiomas soportados | es (español) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch/best.pt`) y ONNX (`onnx/encoder.onnx`, `onnx/spans.onnx`, `onnx/decoder_step.onnx`) |

## Arquitectura y entrenamiento

El modelo se estructura en tres partes según la model card. La parte 1 es un codificador de caracteres más un pooler de spans con una cabeza de 28 clases, que identifica qué fragmentos del texto requieren verbalización. La parte 2 es un planificador de morfología encargado de resolver la concordancia de género y número. La parte 3 es un decodificador de caracteres autorregresivo con caché KV que genera la forma hablada. El checkpoint final tiene 6+6 capas y un vocabulario de 1.352 tokens.

El entrenamiento se realizó sin preprocesado con expresiones regulares y sin tokens unk. La versión v1 partió de 360.481 filas base y 70.000 pasos de entrenamiento; la versión v2 añadió 63.300 correcciones de auditoría y de idiomas cruzados, hasta un total de 423.781 filas, con 20.000 pasos de warm-start. La model card indica cero filtración (leakage) de la evaluación en los datos de entrenamiento y detalla mejoras en clases previamente poco representadas (FRACTION, SYMBOL, SCORE, ELONGATION, ROMAN, LETTER, LETTER_BY_LETTER), así como en concordancia de femenino, meses abreviados, álgebra con letras, rangos de unidades compuestas, acrónimos con guion (DNI-electrónico, COVID-19), abreviaturas de referencia, IBANs, comillas angulares y paréntesis con números. La exportación a ONNX reporta diferencias máximas entre PyTorch y ONNX Runtime de 5,34e-5 en spans y 1,91e-5 en el decodificador.

## Capacidades

- Verbalización de texto para TTS en español: números, decimales con coma europea y separador de miles con punto, monedas (€ y $), porcentajes y puntuaciones.
- Concordancia de género y número en numerales y unidades (`un`/`una`, `doscientas páginas`, `1.er`/`2.ª`).
- Expansión de meses abreviados (`ene.`–`dic.`), abreviaturas legales y de referencia (`fig.`, `tab.`, `sec.`, `págs.`).
- Rangos de unidades compuestas (`50–100 Mbps`, `2.000-3.500 €/m²`) y acrónimos con guion (`DNI-electrónico`, `COVID-19`).
- Álgebra con letras y superíndices (`a + b > c`, `x² + y² = z²`).
- Números romanos y siglos (`siglo XXI`, `Acto IV/escena 2`).
- Normalización de IBANs, URLs, correos electrónicos, emojis, hashtags y alargamientos.
- Inferencia en PyTorch, en CPU con ONNX Runtime sin PyTorch y en navegador mediante WebAssembly SIMD.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Síntesis de voz en producción para lectores de noticias: el modelo verbaliza cifras, monedas, porcentajes y abreviaturas antes de enviar el texto al motor TTS, evitando pronunciaciones erróneas de tokens numéricos.
- Asistentes de voz y altavoces inteligentes en español: normaliza respuestas que contienen importes (`2.000-3.500 €/m²`), unidades compuestas o rangos antes de la síntesis, con una huella de 13,10 M de parámetros adecuada para dispositivos con poca memoria.
- Accesibilidad y lectura de documentos en el navegador: al ejecutarse vía ONNX Runtime Web con WebAssembly SIMD, puede integrarse en un cliente web que lea en voz alta facturas, tablas o formularios sin enviar el texto a un servidor.
- Locución de contenidos legales o administrativos: expande abreviaturas de referencia (`fig.`, `tab.`, `sec.`, `págs.`), meses abreviados y números romanos en informes y expedientes antes de la lectura automatizada.
- Generación de audiolibros y podcasts con guiones que incluyen emails, URLs, hashtags o IBANs: el normalizador convierte esas cadenas en formas pronunciables dentro de un pipeline TTS por lotes.
- Enseñanza y práctica de lectura de expresiones matemáticas: verbaliza álgebra con letras y superíndices (`x² + y² = z²`) para convertir enunciados escritos en audio didáctico.
- Poscorrección de diccionarios de locución: el decodificador devuelve la forma final verbalizada, que puede usarse como referencia para generar un léxico de pronunciación propio en un motor TTS comercial.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Spanish TTS Text Normalization | lilnormalizer-es-dataset (val, 2k frases) | Sentence Exact Match | 99,15 |
| Spanish TTS Text Normalization | lilnormalizer-es-dataset (val) | Span Boundary F1 | 99,79 |
| Spanish TTS Text Normalization | gold_eval_es (492 frases gold sin solapamiento) | Exact Match | 84,35 |
| Spanish TTS Text Normalization | benchmark_es_v1 (240 frases multidominio) | Exact Match | 88,75 |

Progresión declarada en la model card:

| Version | Datos de entrenamiento | val (2k) | gold_eval_es (492) | benchmark_es_v1 (240) |
|---|---|---:|---:|---:|
| v1 | 360.481 filas base, 70k pasos | 98,94 % | 68,50 % | 73,75 % |
| v2 | 423.781 filas (63.300 correcciones añadidas), 20k warm-start | 99,15 % | 84,35 % | 88,75 % |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: en FP32, los 13,10 M de parámetros del checkpoint PyTorch (52,46 MB) ocupan aproximadamente 0,05 GB de memoria, más el estado de las cachés KV; no se detalla la longitud máxima de secuencia, por lo que no se puede estimar el pico exacto.
- Exportaciones ONNX: 21,56 MB (encoder), 7,76 MB (spans y planificador) y 25,24 MB (decodificador paso a paso), aptas para CPU con ONNX Runtime.
- GPU: no se recomienda ninguna GPU específica en la model card; por tamaño, el modelo cabe en cualquier GPU consumer (RTX 3060, RTX 4090) y en modelos de servidor como A100 o H100 sin necesidad de ellos.
- Ejecución en navegador: soportada vía ONNX Runtime Web con WebAssembly SIMD (demo en HF Space).
- Despliegue: PyTorch (checkpoint `pytorch/best.pt`) y ONNX Runtime (integrado con exportaciones `onnx/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| lilnormalizer-es v2 | 13,10 M | no disponible | Apache-2.0 | es | HF + ONNX + demo WASM |
| lilnormalizer-en | no disponible | no disponible | Apache-2.0 | en | HF |
| lilnormalizer-uk | no disponible | no disponible | Apache-2.0 | uk | HF |
| lilnormalizer-pl | no disponible | no disponible | Apache-2.0 | pl | HF |

Los modelos de la misma familia (en, uk, pl) se citan en la model card como alternativas para otros idiomas; no se detallan sus métricas ni su rendimiento. No se han publicado comparativas con otros normalizadores TTS en la información disponible.

## Limitaciones y advertencias

- Es un modelo especializado en normalización para TTS en español: no debe usarse como generador de texto general pese a estar etiquetado como `text-generation` en el pipeline de Hugging Face.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: al generar la forma verbalizada de forma autorregresiva, existe riesgo de salidas incorrectas en entradas fuera de distribución; la exact match sobre `gold_eval_es` se queda en 84,35 %, lo que indica errores en frases sin solapamiento con los datos de entrenamiento.
- Limitaciones de idioma: solo se declara soporte de español; el normalizador no está validado en variantes regionales concretas.
- Licencia Apache-2.0: permite uso comercial con obligaciones de atribución y de inclusión de la licencia; no hay cláusulas de uso restringido documentadas.
- La longitud máxima de contexto no está publicada, por lo que conviene tratar textos largos por segmentos en entradas de producción.
- Los resultados de benchmarks están marcados como `verified: false` en el model-index; conviene reproducirlos antes de basar decisiones de producción en ellos.
- Las cifras de v1 y v2 provienen de la model card del autor y no se han contrastado con evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/lilnormalizer-es
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/skypro1111/lilnormalizer-es-dataset
- Demo en navegador (WASM): https://huggingface.co/spaces/skypro1111/lilnormalizer?lang=es
- Modelo para ucraniano: https://huggingface.co/skypro1111/lilnormalizer-uk
- Modelo para inglés: https://huggingface.co/skypro1111/lilnormalizer-en
- Modelo para polaco: https://huggingface.co/skypro1111/lilnormalizer-pl
