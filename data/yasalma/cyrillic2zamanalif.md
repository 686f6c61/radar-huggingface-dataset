# yasalma/cyrillic2zamanalif

## Resumen

cyrillic2zamanalif es un modelo de transliteración de texto desarrollado por yasalma que convierte oraciones completas en tártaro del alfabeto cirílico al alfabeto latino Zamanalif (la variante latina contemporánea del tártaro). Está construido como un fine-tuning de google/byt5-small, un modelo text-to-text de arquitectura T5 sin tokenizador subword, lo que le permite operar directamente sobre bytes y manejar de forma robusta alfabetos y caracteres fuera del vocabulario habitual.

El modelo cuenta con 299.637.760 parámetros y se distribuye en formatos safetensors y ONNX, con un repositorio de 2,9 GB. Está entrenado sobre el dataset yasalma/tt-cyrillic-to-latin-zamanalif, formado por pares de oraciones cirílicas y su transliteración en Zamanalif.

Su relevancia actual radica en que cubre una tarea lingüística muy específica y poco atendida: la normalización ortográfica del tártaro entre dos sistemas de escritura, con una tasa de acierto exacto del 91,96% y una tasa de error por carácter del 0,205% sobre 2.250 oraciones de validación. Es útil para pipelines de procesamiento de corpus tártaros, digitalización de textos y sistemas de búsqueda multiformato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (text-to-text, encoder-decoder) basado en google/byt5-small |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrada; generacion con max_length 1.025 |
| Tipos de cuantizacion | no disponible (repositorio en safetensors y ONNX; sin cuantizaciones publicadas) |
| Idiomas soportados | tatar (tt) |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de google/byt5-small, una variante de T5 en la que el tokenizador opera a nivel de bytes en lugar de subpalabras. Esta decisión es especialmente adecuada para la tarea: al no depender de un vocabulario fijo, ByT5 puede representar sin problemas los caracteres cirílicos tártaros (incluidas letras como ө, ү, җ, ң, һ) y los caracteres latinos diacríticos del Zamanalif (ä, ö, ü, ç, ñ, ş, ä, ı). El modelo es un encoder-decoder estándar de 299,6 millones de parámetros, sin innovaciones arquitectónicas adicionales más allá de la propia arquitectura ByT5.

El entrenamiento se realizó como fine-tuning supervisado sobre pares de oraciones del dataset yasalma/tt-cyrillic-to-latin-zamanalif. El cuaderno de entrenamiento filtra pares en los que alguna de las dos oraciones supera los 1.024 tokens, agrupa las oraciones cirílicas por texto normalizado en Unicode con minúsculas y espacios estandarizados antes de dividir el dataset, y selecciona el checkpoint con menor pérdida de validación. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Transliteración de oraciones completas de tártaro en cirílico al alfabeto latino Zamanalif.
- Procesamiento directo de texto sin preprocesado complejo: el tokenizador ByT5 acepta la frase tal cual.
- Manejo robusto de caracteres fuera del vocabulario convencional gracias a la tokenización a nivel de byte.
- Generación de texto mediante AutoModelForSeq2SeqLM con parámetros estándar de generación (num_beams, max_length).
- Ejecución en CPU, CUDA y MPS (Apple Silicon), según el ejemplo de uso del autor.
- Capacidades multilingües: limitadas al tártaro (idioma declarado: tt); no se documentan otras lenguas.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Normalización de corpus tártaros: convertir millones de oraciones almacenadas en cirílico a Zamanalif para construir corpus paralelos o diccionarios estadísticos. El modelo procesa cada oración de forma independiente y directa, lo que facilita paralelizar el trabajo por lotes.
- Digitalización de textos históricos o editoriales: al transliterar oraciones completas con una tasa de error por carácter del 0,205%, resulta adecuado para convertir libros o artículos tártaros a la ortografía latina contemporánea con revisión humana mínima.
- Sistemas de búsqueda y recuperación: almacenar documentos en cirílico y en Zamanalif y usar el modelo para normalizar consultas de usuario entre ambos alfabetos, mejorando la recuperación multiformato.
- Integración en pipelines de NLP tártaro: servir como paso previo a modelos de análisis sintáctico, corrección ortográfica o traducción automática que esperan entrada en Zamanalif.
- Generación de datos de entrenamiento: producir pares cirílico-Zamanalif sintéticos para aumentar datasets de modelos de idiomas túrquicos.
- Aplicaciones educativas y de aprendizaje de idiomas: mostrar la correspondencia entre la escritura cirílica tradicional y la latina Zamanalif en ejercicios o interfaces didácticas.
- Despliegue en entornos con recursos limitados: con 299,6 millones de parámetros y compatibilidad con ONNX y MPS, el modelo puede ejecutarse en portátiles o dispositivos sin GPU dedicada, algo útil para herramientas de escritorio de transcripción tártara.

## Benchmarks y rendimiento

El cuaderno de entrenamiento reporta los siguientes resultados sobre 2.250 oraciones de validación tras normalización NFC:

| Metrica | Resultado |
|---|---:|
| Coincidencia exacta de oracion | 91,96% |
| Tasa de error por caracter | 0,205% |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con 299,6 millones de parámetros, en precisión completa (fp32) se necesitan aproximadamente 1,2 GB solo para los pesos; en fp16/bf16, alrededor de 600 MB. La memoria adicional para activaciones y caché es moderada, por lo que cabe con holgura en GPUs de 4 GB o menos.
- GPUs recomendadas: cualquier GPU consumer moderna (RTX 2080, RTX 3060, RTX 4060, RTX 4090) o incluso integradas con suficiente RAM compartida. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, prácticamente en cualquier GPU actual, y también en Apple Silicon mediante MPS y en CPU.
- Opciones de despliegue: transformers (Python), text-generation-inference según los tags del repositorio, ONNX Runtime (el repositorio incluye formato ONNX), y cualquier pipeline compatible con modelos seq2seq de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El tamaño reducido y la tokenización a nivel de byte sugieren tiempos de generación por oración del orden de decenas de milisegundos en GPU consumer, pero no se aportan medidas verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| yasalma/cyrillic2zamanalif | 299,6 M | 1.024 tokens | no disponible | Hugging Face (safetensors, ONNX) |
| google/byt5-small | 299,6 M | 1.024 tokens | no disponible en la informacion | Hugging Face |
| Modelos de transliteracion cirilico-latino para tatar | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible otros modelos publicados específicamente para la transliteración tártaro cirílico a Zamanalif con los que comparar.

## Limitaciones y advertencias

- El modelo solo cubre el idioma tártaro (tt); no se documenta soporte para otras lenguas túrquicas ni para otros alfabetos.
- La ventana de entrada está limitada a 1.024 tokens; las oraciones que la superen son rechazadas por el ejemplo de uso del autor. No está diseñado para documentos largos directamente.
- La tasa de coincidencia exacta del 91,96% implica que alrededor de un 8% de las oraciones presentan alguna discrepancia, por lo que en producción conviene aplicar revisión humana o validación adicional.
- El modelo puede recibir texto fuera de distribución (por ejemplo, mezclas de alfabetos o erratas) y producir transliteraciones incorrectas; no se documenta comportamiento ante entradas adversarias.
- No se especifica la licencia, por lo que no puede confirmarse si el uso comercial está permitido; conviene consultar al autor antes de integrarlo en productos comerciales.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, aunque al ser un modelo de traducción de secuencias puede generar salidas plausibles pero incorrectas ante entradas ambiguas.
- Es un fine-tuning de google/byt5-small, por lo que hereda cualquier restricción o limitación asociada al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasalma/cyrillic2zamanalif
- Modelo base: https://huggingface.co/google/byt5-small
- Dataset de entrenamiento: https://huggingface.co/datasets/yasalma/tt-cyrillic-to-latin-zamanalif
- Cuaderno de entrenamiento: https://github.com/neurotatarlar/cyrillic2zamanalif/blob/main/train_zamanalif_sentences.ipynb
