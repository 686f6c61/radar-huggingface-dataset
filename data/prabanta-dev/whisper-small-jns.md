# prabanta-dev/whisper-small-JNS

## Resumen

whisper-small-JNS es una conversion de formato del modelo openai/whisper-small, el sistema de reconocimiento automatico del habla (ASR) desarrollado por OpenAI y publicado originalmente en 2022. El autor del repositorio, prabanta-dev, ha reempaquetado los pesos en JNS, el formato propietario del motor de inferencia Janas-LLM, escrito en C y orientado a ejecucion local tanto en CPU como en GPU. No se ha reentrenado ni cuantizado el modelo: las matrices se conservan en media precision tal y como las publico OpenAI.

El modelo resuelve el problema de transcribir y traducir audio a texto sin depender de servicios en la nube, integrándose en el ecosistema Janas (aplicacion de escritorio Brebus y servidor janas-server con endpoints compatibles con /v1/audio/transcriptions y /v1/audio/translations). Su relevancia es practica: ofrece una via de despliegue local para dictado y transcripcion en equipos de consumo, con verificacion de equivalencia numerica frente a whisper.cpp (coseno de 1.000000 en los logits por token).

La arquitectura subyacente es la de Whisper small: un transformer encoder-decoder con aproximadamente 244 millones de parametros, entrenado sobre audio de 16 kHz con representacion mel y una ventana de contexto de 30 segundos de audio. El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) con representacion mel de 80 canales |
| Parametros totales | aproximadamente 244 millones (heredados de openai/whisper-small) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (Whisper small) |
| Tipos de cuantizacion | no disponible; los pesos se conservan en media precision (fp16) |
| Idiomas soportados | no disponible en la informacion proporcionada (Whisper small original soporta multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato propietario de Janas-LLM); convertido desde safetensors de openai/whisper-small |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura de Whisper small: un encoder transformer que procesa espectrogramas mel de 80 canales extraidos de audio a 16 kHz, y un decoder autorregresivo que genera tokens de texto condicionados por el audio y por tokens especiales de tarea e idioma. La ventana de procesamiento es de 30 segundos de audio, con padding o segmentacion para entradas mas largas. No hay innovaciones arquitectonicas propias de este repositorio.

No se ha realizado ningun entrenamiento adicional, ajuste fino ni cuantizacion. La conversion mediante la herramienta hf2jns_whisper reordena las matrices al esquema que espera Janas-LLM, conserva el tokenizer y los filtros mel, y es determinista (dos conversiones producen los mismos bytes). El entrenamiento original de Whisper small por parte de OpenAI consistio en aprendizaje supervisado sobre un corpus multilingue de audio y transcripciones, con datos debilmente supervisados a gran escala; los detalles exactos de composicion del dataset no se recogen en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) sobre audio de hasta 30 segundos por segmento.
- Traduccion de audio a texto en ingles (tarea de traduccion de Whisper) mediante el endpoint /v1/audio/translations de janas-server.
- Deteccion de idioma y transcripcion multilingue heredada del modelo base (los idiomas concretos no se detallan en la informacion disponible).
- Ejecucion local en CPU y GPU sin dependencia de la nube.
- Integracion con la aplicacion de escritorio Brebus (acceso desde el microfono del campo de chat y desde Ajustes, seccion Voice).
- Servicio HTTP compatible con los endpoints de transcripcion y traduccion de la API de OpenAI.
- Verificacion de integridad de descarga mediante huella SHA-256.
- No dispone de tool calling, capacidades de agente, vision ni audio generativo; es exclusivamente un modelo ASR.

## Casos de uso

- Dictado en aplicaciones de escritorio: el modelo se integra en Brebus para transcribir voz a texto en el campo de chat, aprovechando su tamano reducido para respuesta casi inmediata en equipos de consumo.
- Transcripcion de reuniones y notas de voz: con segmentacion de audio en ventanas de 30 segundos, se pueden procesar grabaciones completas localmente sin enviar datos a terceros, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de contenido audiovisual: el endpoint /v1/audio/transcriptions permite generar subtitulos en pipelines automatizados sobre servidores propios.
- Traduccion de audio a ingles: mediante /v1/audio/translations se puede convertir discurso en otros idiomas a texto en ingles, util para documentacion multilingue.
- Prototipado de asistentes de voz: al exponer una API compatible con OpenAI, se puede sustituir un servicio en la nube por janas-server sin cambiar el codigo cliente.
- Procesamiento por lotes en CPU: al ejecutarse en CPU sin GPU, es adecuado para tareas de transcripcion en segundo plano en servidores sin acelerador.
- Investigacion y evaluacion de motores de inferencia: la equivalencia numerica con whisper.cpp (coseno 1.000000) lo convierte en referencia para validar implementaciones ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la equivalencia numerica con whisper.cpp sobre los mismos pesos y audio: coseno medio de 1.000000 en los logits de cada token.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB para los pesos en fp16; el consumo adicional depende del motor Janas-LLM y de la longitud del audio procesado.
- GPU recomendadas: no se especifican en la informacion disponible; cualquier GPU con al menos 1-2 GB de memoria libre deberia ser suficiente para los pesos.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna de consumo puede alojar los 0,5 GB de pesos.
- Ejecucion en CPU: soportada de forma explicita (etiqueta cpu-inference); el modelo esta disenado para ordenadores sin GPU.
- Opciones de despliegue: Janas-LLM mediante ./janas-server --speech-model whisper-small.jns, y la aplicacion de escritorio Brebus.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-JNS | aprox. 244 M | 30 s por segmento | Apache 2.0 | JNS | Hugging Face, solo Janas-LLM |
| openai/whisper-small | aprox. 244 M | 30 s por segmento | Apache 2.0 | safetensors, PyTorch | Hugging Face, transformers |
| openai/whisper-base | aprox. 74 M | 30 s por segmento | Apache 2.0 | safetensors, PyTorch | Hugging Face, transformers |
| openai/whisper-medium | aprox. 769 M | 30 s por segmento | Apache 2.0 | safetensors, PyTorch | Hugging Face, transformers |

La diferencia principal frente a openai/whisper-small es el formato: los pesos son identicos en precision, pero solo pueden leerse con Janas-LLM. Frente a whisper-base ofrece mayor precision a costa de mas computo; frente a whisper-medium es mas ligero y rapido, con menor calidad esperada.

## Limitaciones y advertencias

- El formato JNS es propietario de Janas-LLM: los pesos no se pueden cargar directamente con transformers, llama.cpp ni otras herramientas estandar.
- No se ha realizado cuantizacion; no hay variantes GGUF ni de menor precision en el repositorio.
- La ventana de audio es de 30 segundos por segmento; audios mas largos requieren segmentacion externa.
- Hereda los sesgos y errores de whisper-small, incluida la tendencia a alucinar texto en silencios o ruido, aunque la informacion proporcionada no detalla sesgos concretos.
- El rendimiento por idioma no se especifica; la lista de idiomas soportados no esta disponible en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion a OpenAI y al autor de la conversion.
- La fecha de creacion del repositorio (2026-11-18) es posterior a la fecha habitual de publicacion de whisper-small; conviene verificar la integridad del archivo con el SHA-256 indicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/whisper-small-JNS
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio de Janas: https://github.com/prabanta-dev/janas
- Releases de Janas-LLM: https://github.com/prabanta-dev/janas/releases
