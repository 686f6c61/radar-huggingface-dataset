# Saystroke/gigaam-v3-ctc-gguf

## Resumen

GigaAM v3 CTC GGUF es la conversión a formato GGUF, cuantizada en Q8_0, del modelo de reconocimiento automático del habla ai-sage/GigaAM-v3, publicada por el usuario Saystroke dentro de su catálogo de modelos de voz. El modelo resuelve la transcripción de audio en ruso (ru) a texto mediante un decodificador CTC, y está pensado para ejecutarse en local a través del motor transcribe.cpp, que es el runtime que consume este formato.

Se trata de un modelo compacto de unos 221 millones de parámetros (220.718.498 según los metadatos del Hub), lo que en cuantización Q8_0 ocupa aproximadamente 271,8 MB en disco. Esa relación tamaño-rendimiento lo hace adecuado para transcripción offline en equipos de consumo, sin necesidad de GPU de gama alta ni de conexión a servicios en la nube.

Su relevancia actual estriba en que permite integrar ASR de calidad (WER del 8,4% en FLEURS · ru según mediciones del repositorio upstream) en aplicaciones de escritorio y pipelines locales con una licencia MIT y una huella de memoria reducida. La conversión GGUF no altera los pesos de forma sustancial, salvo la cuantización a Q8_0 y el empaquetado para transcribe.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR con salida CTC; detalles internos no indicados) |
| Parametros totales | 220.718.498 (≈221M) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo `gigaam-v3-ctc-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo original es ai-sage/GigaAM-v3, un modelo de reconocimiento automático del habla con salida CTC (Connectionist Temporal Classification). La conversión redistribuida por Saystroke es un GGUF Q8_0 generado previamente por handy-computer y reproducido sin cambios; no se documenta la arquitectura interna (tipo de encoder, atención, capas), la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO, por lo que estos datos deben considerarse no disponibles.

El único dato técnico de entrenamiento indirecto es la evaluación reportada del repositorio upstream: un word error rate (WER) del 8,4% en el conjunto FLEURS · ru. El modelo soporta marcas de tiempo (timestamps) según la model card, aunque no se especifica el mecanismo exacto de alineación ni el tipo de decodificación empleada más allá del CTC.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso: transcripción de audio grabado a texto.
- Generación de marcas de tiempo (timestamps) asociadas a la transcripción.
- Inferencia local mediante el motor transcribe.cpp.
- Ejecución offline, sin dependencia de servicios en la nube.
- Uso en aplicaciones de escritorio (la app Saystroke lo integra desde su catálogo de modelos).
- Salida en formato GGUF optimizada para consumo de memoria reducido.
- No se documentan capacidades de visión, audio bidireccional, tool calling ni agentes.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: grabar una reunión en ruso y obtener el texto al detener la grabación, sin enviar audio a servidores externos, gracias a la ejecución con transcribe.cpp y al reducido tamaño del modelo (271,8 MB).
- Subtitulado de audio y vídeo con marcas de tiempo: el soporte de timestamps permite generar subtítulos alineados temporalmente para contenido en ruso.
- Aplicaciones de escritorio y teclado por voz: integrar el GGUF en utilidades de dictado en ruso que corren en el portátil del usuario, aprovechando que 221M de parámetros permiten inferencia en CPU o en GPU de consumo.
- Procesamiento de archivos por lotes en pipelines locales: transcribir horas de grabaciones archivadas en un equipo sin GPU dedicada, con consumo de memoria bajo y sin costes por API.
- Búsqueda indexada de audio: convertir grabaciones de voz en ruso a texto con timestamps para indexar y buscar por contenido dentro de un repositorio privado.
- Prototipado e investigación en ASR: disponer de una versión GGUF reproducible (con SHA-256 documentado) del GigaAM v3 para experimentos de evaluación o comparativas con otros motores CTC.
- Integración en aplicaciones con requisitos de privacidad: al ejecutarse completamente en local, es apto para entornos donde no se permite exportar audio a la nube (sanidad, legal, administración).

## Benchmarks y rendimiento

| Evaluacion | Word error rate |
|---|---:|
| FLEURS · ru | 8.4% |

Según la model card, la medición procede del repositorio upstream de la conversión GGUF y Saystroke no la ha reproducido de forma independiente. No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 271,8 MB en Q8_0; hay que añadir memoria para el motor transcribe.cpp y los buffers de audio, según advierte la model card.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU de consumo reciente (RTX 3060, RTX 4090) podría alojarlo con holgura, y también es viable en CPU.
- Cabe en GPU de consumo: sí, por el tamaño del GGUF (≈0,3 GB de repositorio).
- Opciones de despliegue: transcribe.cpp (runtime indicado por el autor); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM v3 CTC GGUF (este) | 221M | no disponible | WER 8,4% en FLEURS · ru | MIT | Hugging Face (Saystroke) |
| ai-sage/GigaAM-v3 (original) | 221M | no disponible | Referencia para esta cuantizacion | no disponible en la informacion | Hugging Face (ai-sage) |
| Otros modelos ASR en ru | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se han identificado como comparables el modelo base original y la conversión GGUF de handy-computer que Saystroke redistribuye sin cambios; no hay datos suficientes para listar alternativas independientes.

## Limitaciones y advertencias

- Cobertura de idioma limitada: solo ruso (ru); no está diseñado para otros idiomas.
- Sesgos: no se documentan análisis de sesgos por acento, dialecto, edad o género en la información disponible; el WER puede degradarse fuera del ruso estándar.
- Riesgo de alucinación en transcripción: como ASR CTC, puede producir inserciones o errores en audio ruidoso o con solapamiento de hablantes; el WER de referencia (8,4%) es una media y pueden existir segmentos significativamente peores.
- Licencia: el modelo GGUF se publica bajo MIT, pero la model card advierte de que el modelo original tiene su propia licencia, separada de la licencia MIT de la aplicación Saystroke; conviene revisar NOTICE y la licencia del modelo base antes de uso comercial.
- Evaluación no reproducida: Saystroke no ha verificado de forma independiente los resultados del benchmark.
- Restricción de despliegue: el único runtime confirmado es transcribe.cpp; el uso con otros motores no está garantizado.
- No se documentan mecanismos de puntuación, normalización de texto ni manejo de audio de más de un hablante (diarización).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/gigaam-v3-ctc-gguf
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v3
- Conversión GGUF upstream (handy-computer): https://huggingface.co/handy-computer/gigaam-v3-ctc-gguf/blob/c3c611444004820c21c3b68312a41c83c1e4813b/README.md
- Archivo GGUF: https://huggingface.co/Saystroke/gigaam-v3-ctc-gguf/resolve/main/gigaam-v3-ctc-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/gigaam-v3-ctc-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/gigaam-v3-ctc-gguf/blob/main/NOTICE
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil de Saystroke: https://huggingface.co/Saystroke
