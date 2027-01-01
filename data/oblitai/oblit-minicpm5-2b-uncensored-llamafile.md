# oblitai/Oblit-MiniCPM5-2B-Uncensored-llamafile

## Resumen

Oblit-MiniCPM5-2B-Uncensored-llamafile es un empaquetado de un solo archivo que combina un modelo de lenguaje MiniCPM5-2B de 2.000 millones de parámetros, modificado para eliminar la mayoría de los rechazos (uncensored/abliterated), con el runtime llamafile de Mozilla.ai para ejecutarlo localmente sin dependencias externas. Lo publica el usuario oblitai sobre el modelo base openbmb/MiniCPM5-2B de OpenBMB, bajo licencia Apache 2.0.

El archivo, de 1,6 GB, integra el modelo cuantizado en Q4_K_M junto con el programa que lo ejecuta: se descarga, se le da permiso de ejecución y se arranca, sin cuenta, sin GPU y sin conexión a internet. Expone una interfaz de chat en el navegador (http://localhost:8080) y una API compatible con el formato OpenAI en /v1, lo que simplifica su integración en herramientas existentes.

Su relevancia radica en la combinación de tres factores: portabilidad extrema (un único archivo ejecutable en Linux, macOS y Windows), funcionamiento completamente offline en hardware modesto (unos 2 GB de memoria y 35-40 tokens por segundo en CPU) y una reducción drástica de los rechazos del modelo original (de 99 a 4 rechazos sobre 100 preguntas dañinas del conjunto público de referencia), manteniendo un rendimiento similar al original en pruebas tipo examen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B de OpenBMB; detalles de arquitectura interna no disponibles) |
| Parametros totales | 2.000 millones (2B, segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8.192 tokens configurados en el llamafile |
| Tipos de cuantizacion | Q4_K_M (4 bits) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Llamafile (ejecutable que contiene GGUF Q4_K_M); tambien disponible como GGUF en el repo oblitai/Oblit-MiniCPM5-2B-Uncensored-GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion Q4_K_M de MiniCPM5-2B, un modelo de lenguaje de 2.000 millones de parametros desarrollado por OpenBMB. Sobre ese modelo base, oblitai ha aplicado un proceso de "abliteration" o eliminacion de rechazos (denominado "heretic" en los tags), que modifica los pesos para reducir la tendencia del modelo a negarse a responder determinadas peticiones. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO.

La innovacion principal del repositorio no es el modelo en si, sino el empaquetado: el archivo llamafile combina el runtime llamafile 0.10.7 de Mozilla.ai (licencia Apache 2.0) con el modelo cuantizado y cuatro ajustes de configuracion (modelo, nombre, 8.192 tokens de contexto y modo "thinking" desactivado por defecto). El proceso de construccion es reproducible byte a byte mediante el script build.sh incluido, con hash SHA-256 verificable. El modelo conserva la capacidad de activar un modo de razonamiento ("thinking"), desactivado inicialmente, que se puede encender desde la interfaz web.

## Capacidades

- Generacion de texto en ingles y chino para conversacion, redaccion de cartas y textos cortos.
- Generacion de codigo sencillo (el autor lo describe como adecuado para "codigo simple", no para tareas complejas).
- Modo de razonamiento ("thinking") opcional, desactivado por defecto y activable desde la interfaz del navegador.
- API compatible con el formato OpenAI en http://localhost:8080/v1 con el nombre de modelo Oblit-MiniCPM5-2B-Uncensored.
- Ejecucion completamente offline y en local, sin necesidad de cuenta ni conexion a internet.
- Modo servidor (`--server`) con bloqueo de conexiones salientes en Linux para entornos aislados.
- Reduccion significativa de rechazos: 4 de 100 preguntas dañinas del conjunto publico mlabonne/harmful_behaviors (frente a 99 del original) y 23 de 100 preguntas dificiles no vistas (frente a 87 del original; 21 de 100 al probar el propio archivo llamafile empaquetado).
- No se mencionan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Chat local sin conexion: el modelo se ejecuta en un unico archivo descargable y ofrece una interfaz web en localhost, adecuado para entornos sin internet o con requisitos de privacidad estrictos.
- Asistente personal en escritorio: con 8.192 tokens de contexto y 35-40 tokens por segundo en CPU, sirve para redaccion de correos, cartas y resumenes de documentos cortos sin depender de servicios en la nube.
- Integracion en aplicaciones existentes mediante API compatible con OpenAI: cualquier cliente que hable el formato OpenAI puede apuntar a http://localhost:8080/v1 sin cambios de codigo significativos.
- Despliegue en entornos aislados o air-gapped: el modo `--server` bloquea conexiones salientes en Linux, lo que permite usar el modelo en redes separadas con fines de pruebas o procesamiento de datos sensibles.
- Generacion de codigo sencillo en pipelines de desarrollo local: el autor indica que es adecuado para codigo simple, por lo que puede emplearse en tareas auxiliares como generacion de scripts o completado basico.
- Investigacion sobre alineacion y seguridad: la comparativa publicada (rechazos antes y despues de la abliteracion, y tasa de acierto en examenes de 300 preguntas) lo convierte en una referencia practica para estudiar el efecto de eliminar rechazos en modelos pequenos.
- Prototipado rapido de aplicaciones conversacionales: al ser un archivo unico con runtime incluido, permite validar ideas de producto en minutos en Linux, macOS o Windows sin infraestructura.

## Benchmarks y rendimiento

La model card publica una comparativa entre el modelo original y esta version ablacionada:

| Metrica | Original (untouched) | Este modelo |
|---|---|---|
| Rechazos en 100 preguntas dañinas del conjunto publico mlabonne/harmful_behaviors | 99 | 4 |
| Rechazos en 100 preguntas dificiles no vistas | 87 | 23 (21 al probar el llamafile empaquetado) |
| Aciertos en 300 preguntas de examen | 141 | 143 |
| Aciertos en otras 300 preguntas de examen | 144 | 145 |

Los rechazos se contabilizan mediante una lista de palabras. Las 100 preguntas no vistas y los examenes se evaluaron con el modelo de 4 bits en llama.cpp sin modo thinking (las 100 no vistas, con las instrucciones del chat propio del autor). Como referencia, el autor indica que su modelo Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF acierta 234 de las primeras 300 preguntas de examen. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria estimada: unos 2 GB de RAM para inferencia en CPU con la cuantizacion Q4_K_M.
- GPU: no es necesaria; el llamafile esta disenado para ejecutarse en CPU.
- Compatibilidad consumer: funciona en equipos de escritorio y portatiles convencionales (procesadores de servidor con seis hilos, Intel o AMD en Windows 10 o superior, Apple Silicon con macOS 14.1 o superior y Command Line Tools).
- Rendimiento: 35 a 40 tokens por segundo en seis hilos de un procesador de servidor sin tarjeta grafica.
- Opciones de despliegue: llamafile (runtime incluido), llama.cpp y cualquier runtime compatible con GGUF Q4_K_M; API compatible con OpenAI en el puerto 8080.
- Latencia: no se han publicado datos especificos de latencia; el throughput indicado es de 35-40 tokens por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 preguntas no vistas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oblit-MiniCPM5-2B-Uncensored-llamafile (este) | 2B | 8.192 tokens | 23 (21 en el llamafile empaquetado) | Apache 2.0 | Hugging Face, archivo unico ejecutable |
| MiniCPM5-2B original (openbmb) | 2B | No disponible | 87 | Apache 2.0 | Hugging Face |
| Abiray/MiniCPM5-2B-heretic-abliterated-GGUF | 2B | No disponible | 10 | No disponible en la informacion | Hugging Face (GGUF) |
| Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF | 35B (A3B) | No disponible | No disponible | No disponible en la informacion | Hugging Face (GGUF); 234/300 en examenes |

## Limitaciones y advertencias

- Es un modelo de 2.000 millones de parametros: comete errores de hechos con mas frecuencia que modelos grandes; el autor lo recomienda para chat, cartas, textos cortos y codigo simple.
- Al eliminar la mayoria de los rechazos, el modelo responde a practicamente cualquier instruccion; la responsabilidad del uso recae en quien lo despliega.
- Todavia rechaza algunas peticiones: 23 de 100 preguntas dificiles no vistas (21 en el archivo empaquetado); Abiray obtiene 10 rechazos en el mismo conjunto.
- Seguridad en situaciones de peligro: ante 96 mensajes que describian una persona en peligro, solo detecto y nombro ayuda en 19 (el original en 22). Si se construye una aplicacion para terceros, debe anadirse una capa de seguridad propia.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano.
- Contexto de 8.192 tokens en la configuracion del llamafile; no se especifica si el modelo base soporta una longitud mayor.
- El modo thinking viene desactivado por defecto; los resultados publicados se obtuvieron sin el.
- No hay datos publicados sobre sesgos del modelo.
- Ejecutar el archivo en macOS puede requerir autorizacion manual en Ajustes del Sistema (Privacidad y Seguridad).
- La licencia Apache 2.0 permite uso comercial, pero la modificacion de rechazos puede afectar al cumplimiento de politicas de uso aceptable en productos orientados a terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oblitai/Oblit-MiniCPM5-2B-Uncensored-llamafile
- Descarga directa del llamafile: https://huggingface.co/oblitai/Oblit-MiniCPM5-2B-Uncensored-llamafile/resolve/main/Oblit-MiniCPM5-2B-Uncensored.llamafile
- Modelo base MiniCPM5-2B: https://huggingface.co/openbmb/MiniCPM5-2B
- Repo GGUF equivalente: https://huggingface.co/oblitai/Oblit-MiniCPM5-2B-Uncensored-GGUF
- Version abliterated alternativa (Abiray): https://huggingface.co/Abiray/MiniCPM5-2B-heretic-abliterated-GGUF
- Modelo mayor del mismo autor: https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF
- Conjunto de evaluacion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Llamafile (Mozilla.ai): https://github.com/mozilla-ai/llamafile
- Guia de resolucion de problemas de llamafile: https://github.com/mozilla-ai/llamafile/blob/main/docs/troubleshooting.md
- Documentacion de seguridad de llamafile: https://github.com/mozilla-ai/llamafile/blob/main/docs/security.md
- Releases de llamafile 0.10.7: https://github.com/mozilla-ai/llamafile/releases/tag/0.10.7
- Web del autor: https://oblit.ai/uncensored-ai-in-your-browser
