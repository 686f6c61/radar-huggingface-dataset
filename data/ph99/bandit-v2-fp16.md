# ph99/bandit-v2-fp16

## Resumen

BandIt v2 FP16 for MarginGloss es una conversion no oficial del modelo BandIt v2, un sistema de separacion de fuentes de audio (source separation) desarrollado originalmente por Karn Watcharasupat, Chih-Wei Wu e Iroro Orife en el contexto del dataset Divide and Remaster (DnR). El modelo original esta orientado a la separacion de pistas de audio cinematografico en multiples componentes (dialogo, musica y efectos de sonido), y esta version concreta ha sido adaptada para el motor de separacion de audio WebGPU de MarginGloss.

La adaptacion, publicada por el usuario ph99 en Hugging Face, retiene unicamente las cabeceras de salida de voz (speech) y musica (music), eliminando la cabecera de efectos de sonido (SFX). Los pesos matriciales 2D se han convertido a FP16, mientras que las normas 1D, sesgos y pesos de banda de frecuencia permanecen en FP32. El resultado se empaqueta en un formato binario propietario denominado BQT2, con una salida a 48 kHz, pensado para ejecutarse en navegador mediante WebGPU.

El modelo es relevante porque demuestra un flujo de trabajo de despliegue en el cliente (edge/browser) para tareas de separacion de audio, con un tamano reducido (aproximadamente 57 MB) que lo hace viable en entornos con recursos limitados. No obstante, al tratarse de una conversion no oficial y de un formato no estandar, su uso queda restringido al runtime para el que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de separacion de audio; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | FP16 para matrices 2D; FP32 para normas 1D, sesgos y pesos de banda de frecuencia |
| Idiomas soportados | no disponible |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | BQT2 (formato binario propietario de MarginGloss; no es un checkpoint estandar de PyTorch) |

Datos adicionales del archivo:

| Parametro | Valor |
|---|---|
| Nombre del archivo | `bandit-v2-fp16.bin` |
| Tamano del archivo | 57.244.688 bytes |
| SHA-256 | `d7e2e4c71ba09219d7258e384965036001d9f0a8be5ea47b2916c242f1b81063` |
| Frecuencia de muestreo de salida | 48 kHz |
| Cabeceras de salida | speech y music (SFX eliminada) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original BandIt v2 ni los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO, etc.). Lo que si se indica es que el modelo original forma parte del trabajo "Remastering Divide and Remaster: A Cinematic Audio Source Separation Dataset with Multilingual Support", que introduce el dataset DnR para separacion de audio cinematografico con soporte multilingue.

La adaptacion realizada por ph99 consiste en: (1) retener las cabeceras de speech y music del checkpoint original `checkpoint-multi.ckpt` (MD5 `fea2868787551b0cff36cfcf7c3622a3`), podando la cabecera SFX; (2) convertir los pesos matriciales 2D a FP16, manteniendo en FP32 las normas 1D, sesgos y pesos de banda de frecuencia; y (3) empaquetar el resultado en el formato binario BQT2 para el runtime WebGPU de MarginGloss. No se detalla si hubo reentrenamiento o ajuste fino adicional; por la descripcion, se trata de una conversion y poda de pesos, no de un reentrenamiento.

## Capacidades

- Separacion de fuentes de audio en dos componentes: voz (speech) y musica (music).
- Salida de audio a 48 kHz.
- Ejecucion en navegador mediante WebGPU (motor de MarginGloss).
- Procesamiento de audio cinematografico y multilingue segun el dataset original DnR.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking.
- No se documenta soporte multilingue a nivel de texto; el soporte multilingue del modelo original se refiere al audio.

## Casos de uso

- Separacion de voz y musica en aplicaciones web: el modelo puede integrarse en un reproductor o editor de audio en navegador mediante WebGPU para extraer la pista de voz o de musica de una mezcla, con un tamano de archivo de ~57 MB adecuado para carga en cliente.
- Edicion de audio en el navegador: al ejecutarse en el cliente, permite separar pistas sin enviar el audio a un servidor, lo que reduce latencia y costes de infraestructura en herramientas de edicion o karaoke.
- Preprocesado de audio cinematografico: el modelo original esta disenado para separar dialogo y musica en contenido audiovisual, por lo que esta version puede usarse para aislar la voz en escenas con musica de fondo antes de tareas de transcripcion o doblaje.
- Extraccion de musica para aplicaciones de entretenimiento: en apps de karaoke o remix, el modelo puede aislar la pista musical a 48 kHz para su reproduccion o mezcla posterior.
- Prototipado de pipelines de audio en WebGPU: sirve como referencia para desarrolladores que quieran integrar separacion de fuentes en un runtime WebGPU, dado que el formato BQT2 y el motor MarginGloss estan pensados para ese entorno.
- Filtrado de voz en grabaciones: en herramientas de grabacion o podcasting en navegador, el modelo puede separar la voz de la musica de fondo para limpiar la senal antes de la edicion.
- Evaluacion de conversiones de modelos de audio: como ejemplo de flujo de poda y cuantizacion (FP16/FP32 mixto) de un checkpoint de separacion de audio a un formato de despliegue en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de separacion (como SDR, SI-SDR o similares) para esta conversion ni para el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El archivo de pesos ocupa 57.244.688 bytes (~54,6 MiB), por lo que el requisito de memoria es bajo en comparacion con modelos de texto, pero no se especifica la memoria total necesaria en ejecucion.
- GPU recomendadas: no disponible. El modelo esta pensado para WebGPU, por lo que requiere un navegador y una GPU compatible con WebGPU; no se detallan modelos concretos.
- Cabe en GPU de consumo: si, dado el tamano del archivo (~57 MB) y el uso de WebGPU, es viable en GPUs de consumo compatibles con WebGPU, aunque no se confirma con modelos concretos.
- Opciones de despliegue: motor WebGPU de MarginGloss (unico runtime documentado). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de audio en formato BQT2.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de esta conversion que permitan una comparativa cuantitativa con alternativas. Como referencia cualitativa:

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| BandIt v2 FP16 for MarginGloss | Separacion de audio (speech/music) | BQT2 (propietario) | CC BY-SA 4.0 | Hugging Face (ph99/bandit-v2-fp16) |
| BandIt v2 original (`kwatcharasupat/bandit-v2`) | Separacion de audio (speech/music/SFX) | Checkpoint PyTorch (`checkpoint-multi.ckpt`) | Apache-2.0 (codigo) / CC BY-SA 4.0 (pesos) | GitHub y Zenodo |
| Alternativas de separacion de audio | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Conversion no oficial: no cuenta con el respaldo de los autores originales; la model card indica explicitamente que no se implica endoso por parte de ellos.
- Formato propietario: los pesos estan en BQT2, no en un checkpoint estandar de PyTorch, por lo que no se pueden cargar directamente con frameworks habituales sin el runtime de MarginGloss.
- Poda de la cabecera SFX: esta version no separa efectos de sonido, solo voz y musica.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribucion y que las obras derivadas se distribuyan bajo la misma licencia (share-alike). Esto puede ser restrictivo para productos propietarios.
- Sin datos de benchmarks: no hay metricas publicadas de calidad de separacion para esta conversion, por lo que no se puede verificar su rendimiento frente al modelo original.
- Sin datos de sesgos: no se documentan sesgos conocidos ni comportamiento en idiomas o acentos concretos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero no se documenta la fidelidad de la separacion en condiciones de audio adversas.
- Dependencia de WebGPU: el despliegue requiere un navegador y GPU compatibles con WebGPU; no se documentan alternativas de ejecucion en servidor.
- Fecha de creacion futura en los metadatos (2026-12-15): conviene verificar la procedencia y el estado del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ph99/bandit-v2-fp16
- Repositorio original del modelo: https://github.com/kwatcharasupat/bandit-v2
- Pesos originales (Zenodo): https://doi.org/10.5281/zenodo.12701995
- MarginGloss: https://margingloss.com/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
