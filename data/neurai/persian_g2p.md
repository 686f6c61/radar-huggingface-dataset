# Neurai/Persian_G2P

## Resumen

Neurai/Persian_G2P es un modelo seq2seq basado en la arquitectura mBART de tipo encoder-decoder (clase `AutoModelForSeq2SeqLM` de Transformers) desarrollado por Neurai, cuyo propósito es convertir texto en persa (farsi) escrito, es decir, grafemas, en transcripciones fonéticas, es decir, fonemas. La ortografía persa omite las vocales cortas (a, e, o), depende fuertemente del contexto para el Ezafe (-e / -ye), contiene letras mudas y presenta variantes coloquiales, lo que complica la conversión automática de grafemas a fonemas.

El modelo actúa como componente de frontend en pipelines de síntesis de voz (TTS), reconocimiento automático de voz (ASR) y procesamiento del lenguaje natural en persa. Con aproximadamente 611 millones de parámetros y pesos en formato safetensors, se distribuye a través de Hugging Face y se usa con la librería transformers.

Su relevancia actual radica en el vacío de recursos abiertos específicos de G2P persa para TTS, donde la conversión correcta de grafemas a fonemas es un paso crítico para generar habla natural y inteligible. El modelo está entrenado para manejar tanto persa formal como conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2Seq encoder-decoder basada en mBART (AutoModelForSeq2SeqLM) |
| Parametros totales | 611.129.542 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (generación configurada por defecto con max_new_tokens=128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder-decoder (seq2seq) basada en mBART, con un total de 611,1 millones de parámetros. La configuración de inferencia documentada por el autor fija `max_new_tokens=128` y decodificación determinista (`do_sample=False`). La entrada es texto en persa y la salida es una secuencia de fonemas.

El modelo está diseñado explícitamente para resolver los problemas característicos de la conversión de grafemas a fonemas en persa: la omisión de vocales cortas en la escritura cotidiana, la desambiguación deconstructos gramaticales como el Ezafe (-e / -ye) a partir del contexto, las letras mudas (por ejemplo, la letra vav en «خواهر») y las pronunciaciones coloquiales. En la model card no se detallan los volúmenes de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Conversión de grafemas a fonemas (G2P) para texto persa en ortografía formal y coloquial.
- Transcripción fonética de frases y oraciones completas, con desambiguación contextual de homógrafos.
- Generación seq2seq determinista orientada a transcripción, no a generación libre de texto.
- Uso como frontend para pipelines de TTS y ASR.
- Procesamiento de texto conversacional (ejemplos coloquiales en la model card, como «نه بابا چی میگی این عدده نه هزار رو پانصد و بیست و نه هست»).
- No dispone de soporte documentado de tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Frontend de TTS en persa: el modelo transforma el texto ortográfico en fonemas antes de alimentar un sintetizador neuronal, resolviendo las vocales cortas omitidas que de otro modo producen pronunciaciones erróneas.
- Normalización para ASR: en pipelines de reconocimiento de voz se usa para mapear la transcripción a una representación fonética consistente y alinear palabras con el léxico fonético.
- Sistemas de lectura por voz para accesibilidad: convierte documentos y noticias en persa en transcriptcones fonéticas que un TTS puede leer en voz alta, manejando tanto registro formal como coloquial.
- Asistente de voz conversacional: integrado en un pipeline de diálogo por voz, aporta la capa de conversión grafema-fonema para las respuestas generadas en persa antes de la síntesis.
- Enriquecimiento de corpus lingüísticos: transcripción automática de corpus de texto persa a fonemas para investigación en fonética, entrenamiento de modelos acústicos o creación de diccionarios de pronunciación.
- Evaluación y corrección de pronunciación en herramientas de aprendizaje de idiomas: permite comparar la transcripción esperada de una palabra o frase persa con la producción del usuario.
- Preprocesado en doblaje y locución automatizada: fragmentación de guiones en oraciones y conversión a fonemas (respetando el límite de 128 tokens de generación) antes de la síntesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 611 millones de parámetros en precisión fp32, el modelo ocupa aproximadamente 2,5 GB de pesos; en fp16/bf16, alrededor de 1,3 GB, más la memoria de activaciones y caché de atención.
- GPU recomendadas: cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4070 o RTX 4090 (inferencia en fp16 o fp32), y en GPUs de centro de datos como A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM en fp32 y menos de 2 GB en fp16; también puede ejecutarse en CPU con latencias mayores.
- Opciones de despliegue: inferencia directa con transformers y PyTorch (documentada con `AutoModelForSeq2SeqLM`), demo local con Gradio, y despliegue en servidores compatibles con el pipeline de transformers (el tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints).
- Latencia y throughput estimados: no disponibles; el tamaño de secuencia está acotado a 128 tokens generados por llamada, lo que limita el coste por oración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neurai/Persian_G2P | 611,1 M | no disponible (generacion 128 tokens) | G2P persa (seq2seq) | no disponible | Hugging Face (15 descargas) |
| Modelos G2P basados en reglas / diccionarios | no disponible | no disponible | G2P persa | variable | ampliamente disponibles fuera de Hugging Face |
| Modelos G2P multilingues basados en seq2seq | no disponible | no disponible | G2P multilingue | no disponible | repositorios academicos |

No se han encontrado en la informacion disponible modelos comparables publicados con parametros, contexto y licencia verificables; la comparativa anterior es orientativa y no debe interpretarse como un benchmark de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado únicamente en persa (fa), su uso fuera de ese idioma no está garantizado.
- Riesgo de alucinación: en palabras homógrafas la pronunciación depende del contexto de la oración; con contexto insuficiente, la desambiguación puede fallar.
- Limitaciones de contexto: la generación está configurada con `max_new_tokens=128`; para párrafos largos el autor recomienda dividir la entrada en oraciones. La longitud máxima de entrada no está documentada.
- Vocabulario fuera de dominio: préstamos extranjeros poco frecuentes, jerga técnica y entidades nombradas raras pueden generar aproximaciones fonéticas de respaldo.
- Licencia: la licencia no está disponible en los metadatos del Hub; el autor remite al archivo LICENSE del repositorio. No debe asumirse uso comercial hasta verificar ese archivo.
- Producción: el modelo tiene un repositorio con 15 descargas y 0 likes, sin benchmarks ni evaluación publicada; conviene validarlo con un conjunto de prueba propio antes de integrarlo en TTS o ASR en producción.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/Neurai/Persian_G2P
- Perfil del autor Neurai en Hugging Face: https://huggingface.co/Neurai
- Sitio del autor: https://huggingface.co/Neurai (referencia Neura.info citada en la model card; no se ha podido verificar el enlace externo)
