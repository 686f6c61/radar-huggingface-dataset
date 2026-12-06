# OpenFormosa/blackbear-asr

## Resumen

blackbear-asr es un modelo de reconocimiento automatico del habla (ASR) desarrollado por OpenFormosa, orientado especificamente a variedades linguisticas de Taiwan: mandarin taiwanes (zh) y hokkien taiwanes (nan). El modelo se distribuye bajo licencia Apache 2.0 y esta pensado tanto para transcripcion por lotes como para reconocimiento en streaming, una combinacion poco habitual en modelos ASR de codigo abierto centrados en lenguas minorizadas.

El repositorio ocupa 5.4 GB y se publica en formato PyTorch con pesos safetensors. La model card lo etiqueta con capacidades de instruction-following, lo que sugiere que acepta instrucciones en lenguaje natural para condicionar la transcripcion (por ejemplo, seleccion de idioma o estilo de salida), aunque no se detalla el mecanismo concreto. El acceso es restringido: requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.

Su relevancia radica en cubrir el hokkien taiwanes, una lengua con escasisimos recursos ASR abiertos, y en hacerlo con una licencia permisiva que permite uso comercial. No se dispone de informacion publica sobre arquitectura interna, numero de parametros ni volumen de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (mandarin taiwanes), nan (hokkien taiwanes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (tipo de encoder, decoder o arquitectura hibrida), el numero de parametros ni la composicion del dataset de entrenamiento en la informacion disponible. La presencia de la etiqueta "streaming" indica que el modelo admite inferencia incremental sobre audio en tiempo real, pero se desconoce la tecnica concreta empleada (chunking, atencion con mascara causal, etc.).

Tampoco hay datos sobre el proceso de alineacion (RLHF, DPO) ni sobre el volumen de horas de audio utilizadas. La etiqueta "instruction-following" sugiere un entrenamiento con pares instruccion-transcripcion, posiblemente para controlar el idioma de salida o el formato de la transcripcion, pero no se detalla.

## Capacidades

- Transcripcion de voz a texto en mandarin taiwanes y hokkien taiwanes.
- Reconocimiento en streaming, adecuado para subtitulado en vivo y asistentes de voz.
- Instruction-following: el modelo acepta instrucciones para condicionar la salida (seleccion de idioma, formato), segun las etiquetas del repositorio.
- Soporte multilingue limitado a las dos variedades indicadas (zh, nan).
- No consta soporte de tool calling, vision, audio generation ni modos de razonamiento extendido.

## Casos de uso

- Subtitulado en directo de television y actos publicos en Taiwan: el modo streaming permite generar subtitulos incrementales en mandarin y hokkien sin esperar al final del audio.
- Transcripcion de archivos audiovisuales de archivo: util para digitalizar material historico en hokkien taiwanes, una lengua con pocos recursos ASR disponibles.
- Atencion al cliente telefonica: transcripcion de llamadas en mandarin taiwanes para analisis de calidad y cumplimiento, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Investigacion linguistica: generacion de corpus transcritos de hokkien para estudios de fonetica y sociolinguistica.
- Accesibilidad: subtitulado automatico de reuniones y clases en entornos donde se mezclan mandarin y hokkien.
- Integracion en asistentes de voz locales: el modo streaming y la licencia permisiva facilitan su despliegue en productos comerciales sin restricciones de redistribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio (5.4 GB) sugiere que los pesos en precision original podrian caber en GPUs consumer de 8-12 GB, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: probable por el tamano del repo, pero sin confirmacion oficial.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo ASR en PyTorch, lo esperable es usarlo con la libreria Transformers o un runtime propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia cualitativa, los modelos ASR multilingues genericos (por ejemplo, Whisper) cubren mandarin pero no hokkien taiwanes de forma fiable, lo que situa a blackbear-asr en un nicho especifico sin competencia directa documentada.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones en Hugging Face para descargar los pesos.
- Cobertura linguistica limitada a zh y nan; no se recomienda para otras lenguas.
- No hay informacion publica sobre sesgos, tasa de alucinacion en transcripcion ni comportamiento con audio ruidoso.
- Se desconoce el rendimiento en dominios especializados (medico, legal, jerga tecnica).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones adicionales del acceso gated.
- Sin datos de benchmarks, la evaluacion en produccion requiere validacion propia con audio representativo del caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/OpenFormosa/blackbear-asr
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
