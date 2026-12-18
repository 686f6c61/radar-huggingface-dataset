# Younicorn/bart-large-xsum-CT2

## Resumen

bart-large-xsum-CT2 es una conversión a CTranslate2 del modelo facebook/bart-large-xsum, un transformer encoder-decoder de 406 millones de parámetros especializado en resumen abstractivo de textos en inglés. Lo publica el usuario Younicorn y su propósito es ofrecer el modelo base en formatos cuantizados y optimizados para inferencia rápida con el motor CTranslate2, con dos carpetas que almacenan pesos en float16 e int8_float16 y permiten elegir el tipo de cómputo en tiempo de carga.

El paquete resuelve un problema práctico de despliegue: el checkpoint original de BART-large-xsum pesa alrededor de 1,6 GB en float32 y no está optimizado para servidores de inferencia. Esta conversión reduce el peso a 816 MB (float16) o 414 MB (int8_float16) y permite ejecutar el modelo en CUDA o CPU con CTranslate2, con una velocidad medida de entre 3,2 y 4,2 artículos por segundo en una RTX 4070 Ti. Es relevante para quienes necesitan resumir documentos en producción con requisitos de latencia y memoria ajustados, especialmente en entornos Rust o Python que ya usan CTranslate2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART) |
| Parametros totales | 406 millones (modelo base facebook/bart-large-xsum) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (valor habitual de BART-large; no confirmado en la model card) |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPU) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo subyacente es facebook/bart-large-xsum, un transformer encoder-decoder con 12 capas en el encoder y 12 en el decoder, dimensión oculta de 1024 y 16 cabezas de atención. BART se preentrenó con una tarea de denoising (corrupción y reconstrucción de texto) y posteriormente se ajustó en el conjunto de datos XSum, orientado a resúmenes muy abstractivos de una sola frase para artículos de la BBC. La model card de esta conversión no aporta detalles adicionales sobre el entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO.

La innovación de esta publicación no está en la arquitectura sino en el empaquetado: dos carpetas con pesos almacenados que se cargan con distintos tipos de cómputo según el hardware disponible. La carpeta float16/ puede cargarse como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16 (este último para CPU Intel), mientras que int8_float16/ ocupa la mitad del espacio y solo admite los tipos int8. El autor midió el rendimiento en una NVIDIA RTX 4070 Ti de 12 GB con CTranslate2 y CUDA.

## Capacidades

- Generación de texto y resumen abstractivo en inglés, con foco en resúmenes concisos de una frase (estilo XSum).
- Traducción implícita texto-a-texto, dado que la arquitectura BART es seq2seq.
- Inferencia en GPU CUDA y CPU mediante CTranslate2, con selección de precisión en tiempo de carga.
- Ejecución desde Rust, según las etiquetas de la model card (tag "rust").
- No dispone de tool calling, function calling, modo thinking, visión, audio ni capacidades de agente.
- Soporte multilingüe limitado al inglés; no se declaran otros idiomas.

## Casos de uso

- Resumen de titulares y noticias breves: el modelo está ajustado en XSum, por lo que genera resúmenes de una frase para artículos periodísticos, adecuado para feeds y boletines.
- Procesamiento por lotes de documentos en servidores sin GPU: la carpeta int8_float16/ ocupa 414 MB y puede ejecutarse en CPU con CTranslate2, lo que permite desplegar resumen a gran escala en infraestructura modesta.
- Integración en servicios escritos en Rust: el tag "rust" indica que la conversión está pensada para el binding de CTranslate2 en Rust, útil en microservicios de resumen de baja latencia.
- Resumen de correos y tickets en inglés: con 3,2 a 4,2 artículos por segundo en una RTX 4070 Ti, un servicio puede procesar cientos de documentos por minuto para generar vistas previas.
- Generación de resúmenes en pipelines de datos: al ser un modelo seq2seq con licencia MIT, puede incorporarse en flujos ETL que condensan registros de texto antes de indexarlos en un motor de búsqueda.
- Experimentación académica con cuantización: las dos carpetas permiten comparar calidad y velocidad entre float16 e int8 sin cambiar de modelo, útil para estudiar el impacto de la cuantización en tareas de resumen.
- Prototipado de asistentes de lectura: combinado con un recuperador de documentos, el modelo puede resumir fragmentos recuperados en inglés para un usuario final.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son los siguientes, medidos en una NVIDIA RTX 4070 Ti de 12 GB con CTranslate2 y CUDA:

| Carpeta | Tamano | Calidad (ROUGE-L en CNN/DailyMail, %) | Velocidad | Memoria |
|---|---|---|---|---|
| float16/ | 816 MB | 23,10 | 4,2 artículos/s (GPU) | 1.177 MB |
| int8_float16/ | 414 MB | 23,70 | 3,2 artículos/s (GPU) | 825 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: 1.177 MB con float16/ y 825 MB con int8_float16/, según las mediciones del autor en carga ligera.
- GPU recomendada: NVIDIA RTX 4070 Ti (12 GB) fue el hardware de referencia; cualquier GPU CUDA con al menos 2 GB de VRAM libre es suficiente para lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: CTranslate2 (CUDA y CPU), con bindings en Python y Rust; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,2 artículos/s en float16 y 3,2 artículos/s en int8_float16 sobre RTX 4070 Ti; la model card no reporta cifras para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/bart-large-xsum-CT2 | 406 M | 1024 (no confirmado) | ROUGE-L 23,10 (fp16) / 23,70 (int8) en CNN/DailyMail | MIT | Hugging Face, formato CTranslate2 |
| facebook/bart-large-xsum | 406 M | 1024 | No disponible en la información proporcionada | MIT | Hugging Face, formato PyTorch |
| facebook/bart-large-cnn | 406 M | 1024 | No disponible en la información proporcionada | MIT | Hugging Face, formato PyTorch |
| google/pegasus-xsum | 568 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, formato PyTorch |

La ventaja de esta conversión frente al checkpoint original es el tamaño reducido y la compatibilidad con CTranslate2; el modelo base facebook/bart-large-xsum ofrece la misma arquitectura sin cuantizar. No se dispone de datos comparativos de rendimiento con los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: al estar entrenado sobre noticias de la BBC (XSum), puede reflejar sesgos de ese corpus y mostrar dificultades con dominios técnicos o legales.
- Riesgo de alucinación: BART-xsum tiende a generar resúmenes muy abstractivos que pueden introducir información no presente en el texto original, por lo que conviene revisar las salidas en aplicaciones sensibles.
- Limitaciones de idioma: solo admite inglés; no se declaran otros idiomas.
- Limitación de contexto: el contexto es de 1024 tokens, insuficiente para documentos largos sin troceado previo.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero conviene conservar el aviso de copyright original.
- Caveat de producción: la calidad se midió en CNN/DailyMail (ROUGE-L 23,70 en int8), no en XSum, por lo que el rendimiento en el dominio objetivo puede diferir; además, la cuantización int8 no reduce la calidad en esa medición, pero debe validarse en el caso de uso concreto.
- La carpeta int8_float16/ solo admite tipos int8 al cargar; si se necesita float16 o bfloat16 hay que usar float16/.
- El repositorio tiene 66 descargas y 0 likes, por lo que no cuenta con validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/bart-large-xsum-CT2
- Modelo base: https://huggingface.co/facebook/bart-large-xsum
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
