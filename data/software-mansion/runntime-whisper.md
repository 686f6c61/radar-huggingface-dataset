# software-mansion/runntime-whisper

## Resumen

runntime-whisper es un repositorio de pesos en formato safetensors de los modelos Whisper de OpenAI (variantes tiny, base y small), reempaquetados por Software Mansion para su uso con runntime, un runtime de inferencia desarrollado por la misma organizacion. No se trata de un modelo nuevo ni de un fine-tune: los pesos son identicos a los upstream, solo se han convertido a float16 y cuantizado a int8 para facilitar el despliegue.

El objetivo es ofrecer a los usuarios de runntime un formato de pesos homogeneo y listo para cargar, con una estructura de directorios clara (`<size>/<precision>/model.safetensors`) y un tokenizer compartido. Resulta relevante para quienes quieran ejecutar reconocimiento automatico del habla (ASR) con Whisper en entornos donde runntime sea la opcion de despliegue, evitando tener que convertir manualmente los pesos originales.

Whisper es una familia de modelos encoder-decoder basados en transformer, entrenados por OpenAI para transcripcion y traduccion de voz. Las variantes incluidas cubren desde 39M parametros (tiny) hasta 244M (small), con contextos de audio de 30 segundos. La licencia Apache 2.0 heredada permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI) |
| Parametros totales | tiny: 39M; base: 74M; small: 244M (aproximado, segun variantes upstream) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (caracteristica de Whisper) |
| Tipos de cuantizacion | f16 e int8 (int8 con una escala float16 por grupo de 32 valores) |
| Idiomas soportados | no disponible en la informacion proporcionada (Whisper upstream es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (f16 e int8), tokenizer.json compartido |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder con atencion completa, disenado para tomar espectrogramas mel de audio de 30 segundos y generar tokens de texto. El encoder procesa el audio y el decoder genera la transcripcion de forma autoregresiva, con tokens especiales para idioma, tarea (transcribir o traducir) y marcas de tiempo.

Este repositorio no introduce cambios en el entrenamiento: no hay fine-tuning, RLHF ni modificaciones en los pesos. Las unicas transformaciones aplicadas son tecnicas de empaquetado: conversion de todos los tensores a float16 en la variante `f16`, y cuantizacion de las matrices de pesos a int8 con escalas float16 por grupo de 32 valores en la variante `int8` (mediante el comando `runntime quantize --bits 8 --f16`). El tokenizer.json es el original de OpenAI, sin modificar y compartido entre todas las tallas.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en las variantes tiny, base y small.
- Traduccion de voz a texto (capacidad heredada de Whisper upstream, sujeta a la variante).
- Generacion de marcas de tiempo a nivel de segmento (caracteristica de Whisper).
- Procesamiento de ventanas de audio de hasta 30 segundos.
- Soporte multilingue heredado del modelo base (no detallado en la model card).
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido.
- No se documenta soporte de vision ni audio mas alla de la entrada de voz propia de Whisper.

## Casos de uso

- Transcripcion de reuniones y notas de voz: las variantes tiny y base permiten transcribir audio en tiempo casi real en dispositivos con recursos limitados, gracias a su tamano reducido y a la cuantizacion int8.
- Subtitulado automatico de video: la generacion de marcas de tiempo de Whisper facilita la creacion de subtitulos sincronizados para plataformas de contenido.
- Asistentes de voz en aplicaciones moviles: la variante tiny (39M parametros) en int8 cabe en dispositivos de gama baja y permite dictado por voz sin conexion.
- Procesamiento por lotes de archivos de audio: la variante small ofrece mayor precision para pipelines de transcripcion masiva donde la latencia no es critica.
- Busqueda sobre contenido hablado: transcribir podcasts o grabaciones para indexar y permitir busqueda textual sobre el audio.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos donde se despliegue runntime como runtime de inferencia.
- Prototipado rapido de aplicaciones ASR: el formato reempaquetado y el tokenizer compartido simplifican la integracion en proyectos que ya usan runntime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: tiny en f16 ocupa aproximadamente 78 MB de pesos; base en f16 unos 148 MB; small en f16 unos 488 MB. En int8 el uso de memoria se reduce aproximadamente a la mitad.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 o superior, RTX 3060/4090) es suficiente para las tres variantes; para despliegues de alta concurrencia se recomienda A100 o H100.
- Cabe en GPU consumer: si, las tres variantes caben holgadamente en GPUs con 4 GB o mas de VRAM, e incluso en CPU para las variantes tiny y base.
- Opciones de despliegue: el repositorio esta disenado para el runtime runntime de Software Mansion; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI (habria que reconvertir los pesos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| runntime-whisper (tiny/base/small) | 39M / 74M / 244M | 30 s de audio | Apache 2.0 | Hugging Face (este repo) |
| openai/whisper-tiny | 39M | 30 s de audio | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74M | 30 s de audio | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244M | 30 s de audio | Apache 2.0 | Hugging Face |

La diferencia principal frente a los modelos upstream es el formato de pesos (f16/int8 reempaquetado para runntime) y la estructura de directorios; el rendimiento del modelo es identico al de los originales, ya que no hay reentrenamiento.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son identicos a los de OpenAI Whisper; cualquier limitacion de Whisper upstream aplica aqui.
- Riesgo de alucinacion en pasajes de audio con ruido, silencios largos o habla no clara, comportamiento documentado en Whisper.
- Ventana de contexto limitada a 30 segundos de audio por inferencia; audios mas largos requieren segmentacion manual.
- La model card no detalla los idiomas soportados; la cobertura depende de la variante upstream (tiny y base tienen menor calidad en idiomas distintos del ingles).
- La cuantizacion int8 puede degradar ligeramente la precision de transcripcion respecto a f16, especialmente en la variante tiny.
- Compatibilidad limitada al runtime runntime; no se garantiza su uso con otros frameworks sin reconversion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los modelos upstream por si hubiera condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/software-mansion/runntime-whisper
- Repositorio runntime: https://github.com/software-mansion/runntime
- Whisper tiny upstream: https://huggingface.co/openai/whisper-tiny
- Whisper base upstream: https://huggingface.co/openai/whisper-base
- Whisper small upstream: https://huggingface.co/openai/whisper-small
