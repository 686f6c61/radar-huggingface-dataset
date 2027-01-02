# Saystroke/moonshine-base-vi-gguf

## Resumen

Moonshine Base Vietnamese es un modelo de reconocimiento automático del habla (ASR) para vietnamita, derivado de Moonshine Base de Moonshine AI y distribuido en formato GGUF por Saystroke. El modelo cuenta con aproximadamente 62 millones de parámetros y está pensado para transcripción local en el dispositivo: el flujo de uso previsto es grabar audio y obtener la transcripción al detener la grabación, con inferencia ejecutada en el ordenador del usuario.

Esta ficha corresponde específicamente a la cuantización GGUF Q8_0 de 77,5 MB (tamaño en disco), redistribuida sin cambios a partir de la conversión GGUF de Handy del modelo original UsefulSensors/moonshine-base-vi. Se ejecuta mediante el runtime transcribe.cpp, que permite desplegar ASR en entornos con recursos limitados sin depender de infraestructura en la nube.

Su relevancia radica en ofrecer un modelo ASR vietnamita compacto, ejecutable en CPU y con un consumo de memoria reducido, con una tasa de error de palabra (WER) del 9,96 % en el conjunto de evaluación FLEURS para vietnamita según mediciones upstream. La licencia comunitaria de Moonshine AI restringe el uso comercial a los términos de registro y elegibilidad establecidos por el titular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base de Moonshine; la informacion disponible no detalla la arquitectura interna) |
| Parametros totales | 61.513.920 (aproximadamente 62 M) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada en este repositorio) |
| Idiomas soportados | vietnamita (codigo vi) |
| Licencia | moonshine-community-license (uso no comercial; requisitos de registro y elegibilidad para uso comercial) |
| Formato de pesos | GGUF (fichero moonshine-base-vi-Q8_0.gguf) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, mecanismos de atencion o componentes especificos), ni los datos de entrenamiento empleados: numero de tokens, composicion del corpus, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El modelo es una conversión cuantizada a GGUF Q8_0 del original UsefulSensors/moonshine-base-vi, realizada por Handy y redistribuida sin cambios por Saystroke.

El único dato técnico verificable sobre el entrenamiento o evaluación es la medición upstream de calidad: WER del 9,96 % en FLEURS para vietnamita. Saystroke declara explícitamente que no ha reproducido de forma independiente estas puntuaciones. La cuantización Q8_0 reduce el tamaño en disco a 77,5 MB, con el objetivo de ejecución local mediante transcribe.cpp.

## Capacidades

- Reconocimiento automático del habla en vietnamita (pipeline automatic-speech-recognition).
- Transcripción de audio grabado: el flujo de la aplicación Saystroke transcribe al detener la grabación.
- Inferencia local en el dispositivo del usuario, sin necesidad de servicios en la nube.
- Ejecución mediante el runtime transcribe.cpp con pesos en formato GGUF.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, modo thinking, audio generativo ni multilingüismo más allá del vietnamita.

## Casos de uso

- Transcripción de reuniones en vietnamita: el modelo procesa el audio grabado localmente y devuelve el texto al finalizar la grabación, sin enviar datos a servidores externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de vídeos y pódcasts en vietnamita: al ejecutarse sobre CPU con un fichero GGUF de 77,5 MB y Q8_0, puede integrarse en pipelines de postproducción para generar borradores de subtítulos que después se revisan manualmente.
- Notas de voz en aplicaciones móviles o de escritorio: el tamaño reducido (62 M de parámetros) permite incrustar la transcripción en aplicaciones de toma de notas que operan sin conexión.
- Documentación clínica o legal dictada: la transcripción local evita la salida de datos sensibles a terceros, con la advertencia de que el WER del 9,96 % en FLEURS exige revisión humana en contextos de alta criticidad.
- Accesibilidad y dictado por voz: integración en herramientas de entrada de texto para usuarios vietnamitas que dictan contenido en lugar de teclearlo.
- Procesamiento por lotes de archivos de audio históricos: al no requerir GPU, puede ejecutarse en servidores CPU para transcribir archivos de audio almacenados y construir índices de búsqueda textual sobre ellos.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| FLEURS · vi | Word error rate (WER) | 9,96 % |

La medición procede de la documentación upstream de la conversión GGUF de Handy, citada por Saystroke; esta entidad no ha reproducido los resultados de forma independiente. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero GGUF Q8_0 ocupa 77,5 MB en disco; el autor indica que hay que reservar memoria adicional para el motor transcribe.cpp y los búferes de audio. No se especifica una cifra total de memoria.
- GPU recomendadas: no disponible; el modelo está diseñado para inferencia local y su tamaño permite ejecución en CPU.
- Cabe en GPU de consumo: sí, por tamaño (77,5 MB de pesos), aunque no hay datos publicados sobre rendimiento en GPU concretas (RTX 4090, etc.).
- Opciones de despliegue: transcribe.cpp (runtime indicado por el autor) y la aplicación Saystroke; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLEURS vi WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/moonshine-base-vi-gguf (esta ficha) | 62 M | no disponible | 9,96 % (medicion upstream) | moonshine-community-license | GGUF Q8_0 en Hugging Face |
| UsefulSensors/moonshine-base-vi | 62 M (modelo base) | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face (modelo original) |
| handy-computer/moonshine-base-vi-gguf | 62 M (conversion GGUF de origen) | no disponible | 9,96 % segun su README | no disponible en la informacion proporcionada | Hugging Face |

No se dispone en la información proporcionada de otros modelos ASR vietnamitas comparables (por ejemplo, de otras familias) con datos verificables.

## Limitaciones y advertencias

- Licencia: moonshine-community-license. El uso comercial está sujeto a requisitos de registro y elegibilidad de Moonshine AI; la licencia del modelo es independiente de la licencia MIT de la aplicación Saystroke.
- Idioma: el modelo solo cubre vietnamita (vi); no hay soporte documentado para otros idiomas.
- Calidad: el WER del 9,96 % en FLEURS implica errores de transcripción que requieren revisión humana en usos sensibles; Saystroke no ha reproducido de forma independiente esta medición.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al no detallarse los datos de entrenamiento, no es posible evaluar su composición ni posibles sesgos.
- Alucinación: no hay información sobre el comportamiento del modelo ante audio ruidoso, silencios o segmentos no inteligibles.
- Contexto: no se especifica la longitud máxima de audio procesable.
- Repositorio: el modelo registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia comunitaria de uso en producción.
- Producción: no hay datos publicados de latencia, throughput ni estabilidad del runtime transcribe.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/moonshine-base-vi-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/moonshine-base-vi-gguf/resolve/main/moonshine-base-vi-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/moonshine-base-vi-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/moonshine-base-vi-gguf/blob/main/NOTICE
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil de Saystroke: https://huggingface.co/Saystroke
- Modelo original: https://huggingface.co/UsefulSensors/moonshine-base-vi
- Conversión GGUF de origen (Handy): https://huggingface.co/handy-computer/moonshine-base-vi-gguf/blob/9350464011cc379a91bfdcff6b63c150681320ec/README.md
