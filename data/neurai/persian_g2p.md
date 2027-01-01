# Neurai/Persian_G2P

## Resumen

Neurai/Persian_G2P es un modelo seq2seq especializado en conversión de grafemas a fonemas (G2P) para persa (farsi). Lo desarrolla Neurai (Neura.info), con autoría de Esmaeil Zahedi, y se publica en Hugging Face bajo el identificador `Neurai/Persian_G2P`. Su función es transformar texto ortográfico persa en transcripciones fonéticas utilizables como componente de entrada en sistemas de síntesis de voz (TTS), reconocimiento automático del habla (ASR) y otras tuberías de procesamiento de lenguaje natural en persa.

El problema que aborda es específico del persa escrito: la ortografía cotidiana omite las vocales cortas (a, e, o), depende del contexto para construcciones gramaticales como el ezafe (-e / -ye) y presenta letras silenciosas (por ejemplo, la vav en «خواهر»), además de diferencias entre pronunciación formal y coloquial. El modelo se presenta como capaz de manejar tanto persa formal como conversacional y de resolver estos casos a partir del contexto de la frase.

Técnicamente, el repositorio declara el uso de `AutoModelForSeq2SeqLM` de Transformers con tags de `mbart`, un total de 611.129.542 parámetros en los metadatos del Hub y un tamaño de repositorio de 2,5 GB en formato safetensors. El pipeline declarado en el Hub es `translation` y el único idioma soportado es `fa`. Su relevancia actual radica en que cubre una pieza crítica y poco cubierta del stack de voz en persa, con un modelo neural de tamaño medio que puede desplegarse con la librería estándar de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2Seq basada en Transformers (`AutoModelForSeq2SeqLM`); los tags del repositorio indican familia mbart |
| Parametros totales | 611.129.542 (metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible; la model card recomienda `max_new_tokens=128` para generacion y trocear parrafos largos por frases |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos safetensors sin variantes cuantizadas declaradas) |
| Idiomas soportados | Persa (`fa`), incluyendo registro formal y coloquial segun la model card |
| Licencia | No disponible en los metadatos del Hub; la model card remite al archivo `LICENSE` del repositorio |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un seq2seq de Transformers cargado mediante `AutoModelForSeq2SeqLM`. Los tags del repositorio incluyen `mbart`, lo que apunta a una arquitectura de la familia mBART (encoder-decoder transformer con mecanismo de atención), aunque la model card no detalla la configuración interna (número de capas, dimensión oculta, cabezas de atención ni vocabulario). Con 611 millones de parámetros totales, se sitúa en el rango de los modelos seq2seq de tamaño medio, adecuado para inferencia en GPU de consumo y en CPU con latencia aceptable para textos cortos.

La información disponible no especifica el volumen de datos de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de ajuste como RLHF o DPO, que además no son habituales en una tarea determinista de transcripción como G2P. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La decodificación de referencia en los ejemplos de la model card es greedy (`do_sample=False`), lo que es coherente con una tarea de conversión donde se busca una salida estable y reproducible.

## Capacidades

- Conversión de grafemas a fonemas (G2P) para texto persa en escritura ortográfica estándar.
- Manejo de vocales cortas omitidas en la ortografía persa, infiriéndolas a partir del contexto.
- Resolución contextual de construcciones gramaticales como el ezafe (-e / -ye).
- Tratamiento de letras silenciosas y de formas coloquiales frente a formales.
- Procesamiento de frases completas, no solo palabras aisladas, según los ejemplos de uso.
- Generación determinista con decodificación greedy, adecuada para integrarse en tuberías de producción.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think); el modelo es exclusivamente texto a texto.
- Capacidad multilingüe limitada al persa (`fa`) según los metadatos del Hub.

## Casos de uso

- Frontend de TTS en persa: el modelo convierte la frase de entrada en una secuencia de fonemas que se pasa directamente a un sintetizador acústico o a un motor de voz. Es el uso principal declarado y encaja con la tarea de G2P, donde la precisión en vocales cortas y ezafe es determinante para la inteligibilidad.
- Normalización para ASR: en transcripción de persa, el modelo puede generar transcripciones fonéticas de referencia para alinear o entrenar modelos acústicos y para construir léxicos de pronunciación.
- Construcción de léxicos de pronunciación: dado un vocabulario de dominio (por ejemplo, un catálogo de productos o nombres propios), se puede ejecutar el modelo por lotes para obtener las transcripciones fonéticas de cada entrada.
- Aplicaciones de accesibilidad: lectura en voz alta de documentos persas, donde el modelo actúa como intermediario entre el texto y el motor de voz, gestionando tanto texto formal como conversacional.
- Sistemas de diálogo por voz en persa: integración en asistentes o IVR donde la respuesta textual del sistema debe convertirse rápidamente en fonemas para el sintetizador; el modelo es lo bastante pequeño (611 M de parámetros) para desplegarse junto al resto de la tubería.
- Investigación en fonética y procesamiento del persa: generación de transcripciones a escala para estudios de pronunciación, evaluación de reglas ortográficas o análisis de variación formal-coloquial.
- Prototipado con Gradio: la model card incluye un ejemplo completo de interfaz web local, útil para validar la calidad de las transcripciones antes de integrar el modelo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (por ejemplo, tasa de error de fonema o exactitud en conjuntos de prueba) ni comparaciones con otros sistemas de G2P en persa.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): alrededor de 2,4 GB solo para pesos, más el overhead de activaciones y del tokenizador; en la práctica, entre 3 y 4 GB.
- En fp16/bf16: alrededor de 1,2 GB de pesos, con un total estimado de 2 GB o menos para secuencias cortas.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; funcionan tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090, así como A100 o H100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, en la práctica totalidad de las GPU consumer actuales, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: la model card documenta `transformers` con `torch` y una interfaz Gradio local. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un modelo seq2seq con pesos safetensors, la ruta soportada es Transformers (eventualmente con TGI para seq2seq, aunque no está declarado).
- Latencia y throughput: no disponible; no se publican mediciones. Con 611 M de parámetros y generaciones limitadas a 128 tokens nuevos, la latencia esperada es baja en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neurai/Persian_G2P | 611.129.542 | No disponible (generacion limitada a 128 tokens nuevos en los ejemplos) | G2P persa | No disponible | Hugging Face, transformers |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (G2P para persa) con datos verificables de parámetros, contexto o rendimiento, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Longitud de secuencia: la configuración de generación de referencia usa `max_new_tokens=128`; para párrafos largos la model card recomienda dividir la entrada en frases antes de la inferencia, lo que puede fragmentar el contexto necesario para resolver homógrafos.
- Homógrafos: las palabras persas escritas de forma idéntica con distinta pronunciación dependen del contexto de la frase; fuera de ese contexto la transcripción puede ser incorrecta.
- Términos fuera de vocabulario: préstamos extranjeros poco frecuentes, jerga técnica y entidades nombradas poco comunes pueden producir aproximaciones fonéticas de reserva.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado solo en persa, no debe esperarse generalización a otros idiomas.
- Riesgo de alucinación: en una tarea determinista de transcripción el riesgo se manifiesta como pronunciaciones plausibles pero incorrectas en homógrafos y términos raros, no como contenido inventado.
- Licencia: no disponible en los metadatos del Hub; la model card remite al archivo `LICENSE` del repositorio. Antes de un uso comercial o de redistribución es necesario verificar ese archivo, ya que no se puede asumir permisividad.
- Advertencia para producción: el repositorio tiene un uso muy bajo (66 descargas y 1 like en el momento de la consulta) y no publica benchmarks ni evaluación independiente; conviene validar la calidad de las transcripciones con un conjunto propio antes de integrarlo en una tubería de TTS o ASR.
- El pipeline declarado en el Hub es `translation`, lo que puede inducir a error si se busca el modelo por esa categoría; la tarea real es G2P.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurai/Persian_G2P
- Organización Neurai en Hugging Face: https://huggingface.co/Neurai
- Sitio del desarrollador: https://neura.info
- Cita recomendada por el autor: Esmaeil Zahedi, «Neura Persian G2P: Neural Grapheme-to-Phoneme Model for Persian», 2025, Hugging Face.
