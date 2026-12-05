# softsay/Qwen3-ASR-1.7B-gguf

## Resumen

Qwen3-ASR-1.7B-gguf es una conversión a formato GGUF del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Esta versión concreta la publica el usuario softsay como parte de la infraestructura del producto SoftSay, una aplicación de transcripción para Macs con Apple Silicon. No se trata de un modelo reentrenado ni ajustado: los pesos originales se convierten y cuantizan a Q8_0 sin modificación de los parámetros.

El modelo resuelve la tarea de transcripción de voz a texto (ASR) con un tamaño de aproximadamente 2.038 millones de parámetros, lo que lo sitúa en la gama compacta y permite ejecución local en hardware de consumo. Su relevancia radica en que ofrece una alternativa de transcripción de alta precisión que corre íntegramente en el dispositivo, sin depender de servicios en la nube, y se distribuye bajo licencia Apache 2.0.

La conversión está pensada para la librería transcribe.cpp, un runtime de inferencia específico para modelos de voz, lo que limita su portabilidad a otros entornos de despliegue habituales como llama.cpp u Ollama. El repositorio ocupa 2,2 GB y contiene un único archivo GGUF cuantizado a Q8_0 de 2.185.030.752 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR; arquitectura concreta no detallada en la informacion) |
| Parametros totales | 2.038.078.608 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qwen3-ASR-1.7B-Q8_0.gguf) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3-ASR-1.7B en la documentacion proporcionada. Se trata de un modelo de la familia Qwen3 orientado a reconocimiento automático del habla, con unos 2.038 millones de parametros. Al ser una conversion directa de los pesos originales sin reentrenamiento, las caracteristicas de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) corresponden al modelo original publicado por el equipo Qwen y no se detallan en esta ficha.

La unica intervencion tecnica documentada es la conversion a GGUF en el commit `7278e1e70fe206f11671096ffdd38061171dd6e5` del modelo original y la cuantizacion a Q8_0. No se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) como tarea principal.
- Transcripcion de audio conversacional (etiqueta "conversational" en el repo).
- Ejecucion local en Apple Silicon mediante la aplicacion SoftSay.
- Integracion con la libreria transcribe.cpp para inferencia.
- No se documentan capacidades de generacion de texto general, codigo, matematicas, vision, tool calling ni agentes.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones en local: el modelo puede convertir audio de reuniones en texto sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Subtitulado de contenido audiovisual: util para generar subtitulos de videos o podcasts ejecutando la inferencia en un Mac con Apple Silicon.
- Dictado por voz en aplicaciones de escritorio: integrable en herramientas de productividad que necesiten conversion de voz a texto en tiempo real o diferido.
- Accesibilidad: transcripcion de audio para personas con discapacidad auditiva, ejecutandose en el dispositivo del usuario.
- Analisis de llamadas de atencion al cliente: procesamiento por lotes de grabaciones para extraer transcripciones sin coste de API en la nube.
- Investigacion en ASR: base para experimentos de reconocimiento de voz que requieran un modelo compacto y de licencia permisiva ejecutable en hardware de consumo.
- Prototipado de asistentes de voz: componente de transcripcion en pipelines locales de asistentes conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q8_0 ocupa aproximadamente 2,19 GB, por lo que se necesita al menos esa cantidad de memoria disponible para cargar los pesos, mas el overhead del runtime.
- GPU recomendadas: no se especifican; el modelo esta orientado a Apple Silicon (Macs) segun la model card.
- Cabe en GPU de consumo: si, dado el tamano del archivo (unos 2,2 GB), es viable en GPUs de consumo con suficiente memoria, aunque la model card solo menciona Apple Silicon.
- Opciones de despliegue: transcribe.cpp (libreria indicada en el repo) y la aplicacion SoftSay. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni referencias a modelos comparables que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de error del modelo.
- Riesgo de alucinacion en transcripciones: no cuantificado en la informacion disponible.
- Idiomas soportados no especificados; no se puede garantizar cobertura multilingue.
- Longitud de contexto y manejo de audios largos no documentados.
- La cuantizacion Q8_0 puede introducir una ligera perdida de precision respecto a los pesos originales, aunque no se cuantifica.
- Compatibilidad limitada: pensado para transcribe.cpp y SoftSay; no se confirma funcionamiento en otros runtimes.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los archivos LICENSE y NOTICE del repo y las condiciones del modelo base.
- Repositorio con pocas descargas (206) y sin likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/softsay/Qwen3-ASR-1.7B-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- SoftSay: https://softsay.ai
