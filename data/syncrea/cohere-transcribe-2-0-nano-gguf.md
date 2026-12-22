# syncrea/cohere-transcribe-2.0-nano-GGUF

## Resumen

`syncrea/cohere-transcribe-2.0-nano-GGUF` es una cuantizacion en formato GGUF del encoder de audio (fichero `mmproj`) del modelo Cohere Transcribe 2.0 Nano, un sistema de reconocimiento automatico del habla (ASR) desarrollado por CohereLabs. El repositorio lo publica el usuario syncrea y contiene unicamente el proyector multimodal cuantizado a Q4_K_M, pensado para ejecutarse con llama.cpp junto al decoder correspondiente del repositorio de ggml-org.

El modelo resuelve la transcripcion de voz a texto en entornos locales y con recursos limitados, ya que el formato GGUF permite ejecutar inferencia en CPU o GPU de consumo sin depender de infraestructura en la nube. Su relevancia actual radica en que facilita el despliegue de ASR de codigo abierto con licencia Apache-2.0 en aplicaciones de produccion, aunque el repositorio solo cubre la parte del encoder y requiere descargar el decoder por separado.

La informacion disponible no detalla arquitectura interna, numero de parametros ni longitud de contexto del modelo base, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (encoder de audio + decoder, segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (encoder); el decoder Q4_K_M se distribuye en el repo de ggml-org |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mmproj, encoder de audio) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el encoder de audio del modelo Cohere Transcribe 2.0 Nano, convertido a GGUF por ggml-org y cuantizado a Q4_K_M por syncrea mediante `llama-quantize` de llama.cpp (build b13558, commit `f8437be4f0ae6876793ad85440acee0e4cdc2bf0`). El fichero resultante es `mmproj-cohere-transcribe-2.0-nano-Q4_K_M.gguf`, con SHA-256 `821fcca037af81d070b76b7750d0e9758a4ae8ab5a81ac3dcb837084eecd67e3`.

La model card no proporciona detalles sobre la arquitectura interna (tipo de transformer, atencion, capas), el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base. El unico dato tecnico verificable es el proceso de conversion y cuantizacion descrito.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) como tarea principal, segun el pipeline `automatic-speech-recognition`.
- Ejecucion local mediante llama.cpp gracias al formato GGUF.
- Cuantizacion Q4_K_M del encoder, que reduce el espacio en disco y los requisitos de memoria respecto al BF16 original.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio adicional ni modo thinking.
- El soporte multilingue no esta confirmado en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el encoder Q4_K_M permite procesar audio en equipos sin GPU dedicada usando llama.cpp, manteniendo los datos en el propio dispositivo.
- Subtitulado de video en pipelines de edicion: se puede integrar el modelo en un flujo que extraiga audio y genere transcripciones sin enviar contenido a servicios externos.
- Prototipado de asistentes de voz: al ser un modelo "nano" y con licencia Apache-2.0, es adecuado para experimentar con ASR en entornos de desarrollo con recursos limitados.
- Aplicaciones de accesibilidad: transcripcion de conversaciones en tiempo casi real en dispositivos de consumo, siempre que el decoder se descargue del repositorio de ggml-org.
- Analisis de grabaciones de atencion al cliente: procesamiento por lotes de audio almacenado para generar texto indexable, aprovechando la cuantizacion para reducir coste de memoria.
- Integracion en herramientas de escritorio: al ser GGUF, puede embeberse en aplicaciones locales basadas en llama.cpp sin dependencias de nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El tamano del repositorio es de 0,2 GB, lo que sugiere que el encoder cuantizado ocupa una fraccion pequena de esa cifra; no se dispone de datos verificados de VRAM.
- No se indica GPU recomendada ni si cabe en GPUs de consumo concretas; el formato GGUF y la cuantizacion Q4_K_M apuntan a que puede ejecutarse en CPU y en GPUs de gama media, pero es una inferencia no confirmada por el autor.
- Opciones de despliegue: llama.cpp (herramienta usada para la cuantizacion). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos alternativos de ASR en la informacion proporcionada. El unico punto de referencia directo es el repositorio `ggml-org/cohere-transcribe-2.0-nano-GGUF`, que contiene la version BF16 del encoder y el decoder Q4_K_M necesario para la inferencia completa.

## Limitaciones y advertencias

- El repositorio contiene solo el encoder (mmproj); para la inferencia completa es obligatorio descargar el decoder `cohere-transcribe-2.0-nano-Q4_K_M.gguf` del repositorio de ggml-org.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- Los idiomas soportados no estan indicados; no se puede asumir cobertura multilingue.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de CohereLabs y conviene revisar las condiciones del modelo original.
- La cuantizacion Q4_K_M puede degradar la precision de transcripcion respecto al BF16 original; no hay datos que cuantifiquen esa perdida.
- No hay informacion sobre longitud maxima de audio, muestreo requerido ni formato de entrada admitido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/syncrea/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio GGUF de ggml-org: https://huggingface.co/ggml-org/cohere-transcribe-2.0-nano-GGUF
