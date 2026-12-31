# tozuo/tinyasr-gguf

## Resumen

TinyASR es un modelo de reconocimiento automático del habla (ASR) desarrollado por Telegram (TelegramMessenger) y empaquetado en formato GGUF por el usuario tozuo. El modelo resuelve el problema de la transcripción de voz multilingüe con un coste computacional reducido: el checkpoint original contiene 60,9 millones de parámetros, lo que lo sitúa en la categoría de modelos ligeros aptos para despliegue en CPU y dispositivos con poca memoria.

Esta conversión concreta, `tozuo/tinyasr-gguf`, ofrece los pesos cuantizados a Q8_0 en formato GGUF para la librería `transcribe.cpp`, con el objetivo de facilitar la ejecución local del modelo sin necesidad de infraestructura GPU. Se publican distintos ficheros por grupo de idiomas, cubriendo 30 idiomas que incluyen inglés, español, alemán, francés, árabe, coreano, vietnamita y varias lenguas eslavas y escandinavas.

Es relevante ahora porque Telegram ha liberado TinyASR bajo licencia Apache 2.0, un permiso permisivo que facilita su integración en productos comerciales, y porque la disponibilidad de conversiones GGUF simplifica la adopción en entornos de inferencia sin depender de frameworks de Python pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automático del habla; arquitectura concreta no especificada en la información proporcionada) |
| Parametros totales | 60.919.484 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (único formato publicado en esta conversión) |
| Idiomas soportados | 30 idiomas: en, ru, uk, es, it, pt, pl, cs, sk, fr, de, nl, sv, no, da, is, af, hu, fi, et, lt, lv, ro, sq, bg, sr, hr, bs, sl, mk, el, ar, ko, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para transcribe.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se sabe que el modelo original fue entrenado por Telegram (TelegramMessenger) y que los autores informan de un entrenamiento principalmente sobre el conjunto de datos YODAS v3 (ESPnet, licencia CC BY 3.0). No se han publicado en la información proporcionada datos sobre número de tokens, composición exacta del dataset, ni si se emplearon técnicas de RLHF, DPO o similar.

La conversión publicada incluye 13 ficheros GGUF, uno por grupo de idiomas, generados a partir de dos fuentes distintas: los checkpoints en float32 o los pesos del modelo cuantizado de runtime (`models/<pack>.tzf.gz`) de la revisión `0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239` del repositorio upstream. Según el autor de la conversión, los packs `hu-fi-et`, `lt-lv`, `ro-sq` y `ko` derivados de pesos de runtime presentan más errores en streaming que los checkpoints, por lo que se recomienda su uso en transcripción offline.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 30 idiomas.
- Cobertura multilingüe amplia: lenguas germánicas (en, de, nl, sv, no, da, is, af), eslavas (ru, uk, pl, cs, sk, bg, sr, hr, bs, sl, mk), romances (es, it, pt, fr, ro, sq), urálicas (hu, fi, et), bálticas (lt, lv), además de griego (el), árabe (ar), coreano (ko) y vietnamita (vi).
- Empaquetado específico para la familia `tinyasr` de transcribe.cpp, pensado para inferencia local ligera.
- Modo de transcripción en streaming en determinados packs, con la salvedad de los cuatro packs mencionados en el apartado de arquitectura.
- No se indican capacidades adicionales como tool calling, agentes, visión, modo de razonamiento estructural o audio bidireccional.

## Casos de uso

- Subtitulado y transcripción de voz en local: el modelo puede ejecutarse en CPU mediante transcribe.cpp sin GPU, lo que lo hace adecuado para generar transcripciones de vídeos o notas de voz en equipos personales.
- Aplicaciones de mensajería con dictado multilingüe: el soporte de 30 idiomas permite integrar transcripción de audio en chats con usuarios de distintos países usando un único modelo ligero.
- Procesamiento offline de grabaciones: los packs derivados de runtime como `hu-fi-et`, `lt-lv`, `ro-sq` y `ko`, que tienen más errores en streaming, son adecuados para transcribir ficheros completos ya almacenados.
- Sistemas embebidos y dispositivos de borde: los 60,9 millones de parámetros y el formato GGUF Q8_0 reducen el requisito de memoria, facilitando la integración en hardware con recursos limitados.
- Prototipado de pipelines de datos de audio: investigadores que necesitan transcribir grandes volúmenes de audio multilingüe pueden usar los ficheros por grupo de idiomas para cargar solo el pack relevante.
- Enriquecimiento de contenido archivado en lenguas minoritarias: la disponibilidad de packs para islandés, afrikáans, esloveno, macedonio, albanés o estonio permite transcribir material en idiomas con menos recursos sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Con 60,9 millones de parámetros y cuantización Q8_0, el peso de los ficheros GGUF se sitúa en el orden de decenas de megabytes; el tamaño total del repositorio es de 0,9 GB al incluir los 13 packs.
- GPU recomendadas: no se indican en la información disponible.
- Compatibilidad con GPU de consumo: no se confirma explícitamente, pero el tamaño del modelo y el soporte de CPU típico de transcribe.cpp sugieren que puede ejecutarse sin GPU dedicada.
- Opciones de despliegue: transcribe.cpp con la familia `tinyasr` habilitada. No se mencionan otros backends (llama.cpp, Ollama, vLLM, TGI) en la información disponible para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni arquitectura detallada de modelos comparables.

## Limitaciones y advertencias

- Los packs `hu-fi-et`, `lt-lv`, `ro-sq` y `ko` derivados de pesos de runtime presentan más errores en streaming que los checkpoints; se recomienda usarlos solo en transcripción offline.
- Se requiere una build de transcribe.cpp que incluya la familia `tinyasr`; no se garantiza compatibilidad con otras herramientas de inferencia GGUF.
- El modelo es específico de ASR: no es un modelo de propósito general y no se le atribuyen capacidades de razonamiento, generación de texto libre o agentes.
- No se dispone de datos sobre sesgos lingüísticos, dominio de entrenamiento ni rendimiento por idioma, por lo que la calidad puede variar de forma significativa entre las 30 lenguas.
- No se han publicado benchmarks, por lo que cualquier evaluación de calidad debe realizarse de forma empírica con el propio corpus del usuario.
- La licencia Apache 2.0 permite uso comercial, pero los autores upstream atribuyen el entrenamiento a YODAS v3 (CC BY 3.0), por lo que conviene revisar las obligaciones de atribución aplicables al dataset.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y de uso poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/tozuo/tinyasr-gguf
- Modelo base en Hugging Face: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Licencia Creative Commons BY 3.0: https://creativecommons.org/licenses/by/3.0/
