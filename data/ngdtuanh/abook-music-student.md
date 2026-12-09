# NGDtuanh/abook-music-student

## Resumen

ABook music student es un analizador musical de audio puro desarrollado por el usuario NGDtuanh para el proyecto ABook, una aplicacion de audiolibros. Cuando un oyente importa su propia musica de fondo, el modelo estima el estado de animo de cada pista para emparejarla automaticamente con las escenas del audiolibro. El modelo no es un transformer generativo, sino un pipeline de extraccion de caracteristicas acusticas y cabezas lineales de regresion construido sobre el codificador de audio de CLAP.

Tecnicamente, el repositorio empaqueta la torre de audio de laion/clap-htsat-unfused (28,2 millones de parametros, almacenada en fp16) junto con una cabeza lineal entrenada por el proyecto que combina el embedding CLAP con 42 caracteristicas acusticas clasicas (tempo, modo, roughness, loudness, MFCC). El resultado por pista incluye valencia, energia (arousal) y tension en el rango -1 a 1, trece intensidades emocionales independientes en 0 a 1, una medida de lo discreta que resulta la musica bajo un narrador y una familia de estilo.

El repositorio incluye ademas variantes ONNX para dispositivos sin PyTorch, una ruta de valencia de mayor calidad basada en MuQ-MuLan-large para equipos con memoria suficiente y un componente de texto (Qwen3-0.6B truncado a 14 capas) que estima el estado de animo de las escenas del libro. Es relevante por su enfoque practico de "estudiante destilado de profesor" para un caso de uso muy concreto: alineacion automatica de banda sonora con narrativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de audio HTSAT de CLAP (laion/clap-htsat-unfused) + cabeza lineal sobre embedding CLAP y 42 caracteristicas acusticas |
| Parametros totales | 28.240.152 (torre de audio CLAP); la cabeza lineal se almacena aparte en NPZ |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3 ventanas de 10 s por pista (20 %, 50 % y 80 % de la duracion); entrada mel [batch, 1, 1001, 64] |
| Tipos de cuantizacion | fp16 (safetensors y ONNX); fp32 en la ruta MuQ (ONNX) |
| Idiomas soportados | no disponibles (modelo de audio; el componente de texto se entrena con novelas web traducidas al vietnamita) |
| Licencia | mixta: Apache-2.0 y CC BY-NC 4.0 (mixed-apache-2.0-and-cc-by-nc-4.0) |
| Formato de pesos | safetensors, ONNX (opset 17 y 18), NPZ |

## Arquitectura y entrenamiento

El nucleo es el codificador de audio HTSAT de CLAP, que produce un embedding de 512 dimensiones a partir de espectrogramas mel. El proyecto no reentrena esta torre: la reutiliza tal cual en fp16 y entrena encima una cabeza lineal que recibe la media de los embeddings de tres ventanas de 10 segundos mas 42 caracteristicas acusticas clasicas. La cabeza se entrena como "estudiante" de un "profesor" que fusiona el embedding CLAP, las caracteristicas acusticas y una lectura por LLM del texto de la pagina de cada pista (titulo, descripcion, etiquetas, comentarios). El profesor se calibro con las etiquetas humanas de "sensacion" de la biblioteca Incompetech de Kevin MacLeod.

El repositorio incorpora ademas una ruta de valencia de mayor fidelidad basada en la torre de audio de MuQ-MuLan-large exportada a ONNX (fp32, 1,27 GB, entrada wav de 240.000 muestras a 24 kHz), que se combina con vectores de texto precalculados para cuatro prompts positivos y cuatro negativos mediante una transformacion calibrada sobre 4.763 candidatos del catalogo. Para el lado del texto, se usa Qwen3-0.6B truncado a sus primeras 14 de 28 capas, con pooling medio de la salida de la capa 14 en ventanas de 2.048 tokens, y dos cabezas ridge: una por escena (centrada por capitulo) y otra por capitulo. Las etiquetas de escena proceden de 12.426 pasajes etiquetados por un LLM mas 478 escenas verificadas por humanos, sobre traducciones al vietnamita de novelas web.

## Capacidades

- Estimacion de valencia, energia (arousal) y tension por pista, cada una en el rango -1 a 1.
- Prediccion de 13 intensidades emocionales independientes en 0 a 1: peacefulness, tenderness, nostalgia, sadness, joy, playful, power, wonder, tension, fear, anger, mystery y moved.
- Medicion de lo discreta que resulta una pieza musical bajo una narracion (utilidad para musica de fondo).
- Clasificacion en una familia de estilo musical.
- Analisis de estado de animo de escenas de texto (valencia, energia, tension) mediante el componente Qwen3 truncado y cabezas ridge.
- Inferencia sin PyTorch mediante la ruta ONNX (opset 17, fp16), con front end mel reimplementable en numpy o Kotlin con precision de 1e-5 dB respecto a transformers.
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso: es un modelo de analisis, no un LLM.

## Casos de uso

- Sincronizacion automatica de banda sonora en audiolibros: el modelo analiza cada pista importada por el usuario y la empareja con escenas segun valencia y tension, gracias a la ventana de tres fragmentos de 10 s que cubre la pieza completa.
- Seleccion de musica discreta para narracion: la salida de "unobtrusiveness" permite filtrar pistas que competirian con la voz del narrador en produccion de audiolibros.
- Etiquetado emocional de catalogos musicales: procesamiento por lotes de bibliotecas completas para generar metadatos de estado de animo y estilo, con la cabeza lineal ligera como opcion de bajo coste.
- Analisis de estado de animo de texto narrativo: el componente Qwen3 truncado estima la valencia y tension de cada escena de un capitulo, util para adaptar la musica al arco narrativo.
- Despliegue en dispositivos moviles o escritorio sin PyTorch: la ruta ONNX fp16 y el front end mel en Kotlin permiten ejecutar el analisis en Android o en reproductores de escritorio ligeros.
- Investigacion en recuperacion musical por emocion: la combinacion de CLAP y MuQ-MuLan con escala de valencia calibrada sirve como linea base reproducible para tareas de music emotion recognition.
- Prototipado de sistemas de recomendacion musical: las 13 dimensiones emocionales y la familia de estilo permiten construir espacios de similitud afectiva entre pistas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| AUC del estudiante frente al profesor (10 clases emocionales, pistas Incompetech retenidas) | 0,880 vs 0,904 (97 % del profesor) |
| AUC de la cabeza ONNX respecto al profesor | 97,7 % |
| Correlacion de Pearson en bandas sonoras de cine (valencia) | 0,664 |
| Correlacion de Pearson en bandas sonoras de cine (energia) | 0,740 |
| Correlacion de Pearson en bandas sonoras de cine (tension) | 0,767 |
| Valencia combinada CLAP + MuQ en 1.185 pistas MTG-Jamendo (happy/sad) | r 0,672 (CLAP sola: 0,511) |
| Coincidencia de la ruta ONNX con la ruta PyTorch en 20 pistas | 0,0005 en todas las salidas |
| Coincidencia del front end mel con transformers | 1e-5 dB |
| Correlacion media intra-capitulo (valencia y tension, 20 capitulos de 4 libros) | 0,27 (frente a 0,14 de qwen3.5:4b) |
| Rendimiento de MuQ-MuLan en CPU | 0,93 s por clip de 10 s con 4 hilos, pico de 1,5 GiB de RAM |
| Rendimiento del componente de texto | ~840 tokens/s en 6 hilos de CPU en bf16 (~18 s por hora de audio) |

## Requisitos de hardware

- Torre CLAP en fp16: aproximadamente 56 MB de pesos (28,2 M de parametros), inferencia viable en CPU y en cualquier GPU consumer.
- Ruta MuQ-MuLan: ONNX fp32 de 1,27 GB, con pico de 1,5 GiB de RAM y 0,93 s por clip de 10 s en 4 hilos de CPU; recomendable en equipos con memoria suficiente, no imprescindible.
- Componente de texto Qwen3-0.6B truncado a 14 capas en bf16: cabe holgadamente en GPU consumer de 8 GB o menos, y funciona en CPU a ~840 tokens/s con 6 hilos.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU con al menos 4-8 GB de VRAM es suficiente para la ruta completa.
- Opciones de despliegue: transformers (ruta PyTorch), ONNX Runtime (ruta sin torch para escritorio y Android), reimplementacion del front end mel en numpy o Kotlin.
- Latencia: la ruta ONNX de audio es la mas ligera; la ruta MuQ anade ~1 s por clip de 10 s en CPU. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ABook music student | 28,2 M (CLAP) + cabeza | 3 ventanas de 10 s | Music emotion recognition y estilo | Mixta Apache-2.0 / CC BY-NC 4.0 | Hugging Face, ONNX |
| laion/clap-htsat-unfused | ~150 M (torre completa) | audio de 10 s | Embeddings audio-texto zero-shot | Apache-2.0 | Hugging Face |
| OpenMuQ/MuQ-MuLan-large | no disponible | clips de 10 s a 24 kHz | Representacion musical autosupervisada | CC BY-NC 4.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6 B | 32.768 tokens (modelo completo) | LLM generativo | Apache-2.0 | Hugging Face |

La comparativa es aproximada: ABook music student no compite en la misma categoria que CLAP o MuQ, sino que los reutiliza como extractores y anade cabezas de regresion especificas para el estado de animo. No se dispone de datos de benchmarks comparativos directos con otros sistemas de music emotion recognition en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un analizador de emocion musical, no un LLM: no genera texto, codigo ni mantiene conversaciones.
- La licencia es mixta: la torre CLAP es Apache-2.0, pero la ruta MuQ-MuLan-large es CC BY-NC 4.0 y restringe el uso a fines no comerciales. Cualquier despliegue comercial debe evitar la ruta MuQ o negociar licencia.
- La cabeza lineal se entrena sobre etiquetas derivadas de un profesor con lectura por LLM y calibracion en la biblioteca Incompetech, lo que puede introducir sesgos hacia el estilo y la produccion de ese catalogo.
- Las etiquetas de escena de texto proceden de traducciones al vietnamita de novelas web; la generalizacion a otros idiomas y generos no esta validada.
- La correlacion intra-capitulo de valencia y tension es modesta (0,27), por lo que las predicciones deben tratarse como senal orientativa, no como ground truth.
- El componente de texto usa Qwen3-0.6B truncado a 14 capas con la normalizacion final sustituida por identidad; no es equivalente al modelo completo y puede degradarse en textos fuera de dominio.
- No se publican resultados de benchmarks en la informacion disponible para tareas estandar de MIR (por ejemplo, clasificacion de genero o estado de animo en MTG-Jamendo mas alla de la valencia).
- El repositorio tiene 36 descargas y 0 likes en el momento de la consulta; es un proyecto de nicho con mantenimiento dependiente de un unico autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NGDtuanh/abook-music-student
- Modelo base CLAP: https://huggingface.co/laion/clap-htsat-unfused
- Modelo base MuQ-MuLan-large: https://huggingface.co/OpenMuQ/MuQ-MuLan-large
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del proyecto ABook: https://github.com/ntanhpro1221/ABook
- Biblioteca Incompetech (Kevin MacLeod): https://incompetech.com
- Paper de MuQ (Zhu et al., 2025): no disponible como enlace directo en la informacion proporcionada
