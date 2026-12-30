# ttsfree/mirror-ttsfree-silero-v5-cis-base-nostress-onnx

## Resumen

Este repositorio es un espejo no modificado de los ficheros de inferencia que el proyecto TTSFree4U descarga del repositorio original `ttsfree/silero-v5-cis-base-nostress-onnx`. Contiene la conversion a ONNX en precision fp16 del modelo acustico y el vocoder de Silero v5 CIS base (variante no-stress) desarrollados por el equipo Silero. El modelo resuelve la sintesis de voz (text-to-speech) en el navegador, con la etapa de iSTFT ejecutada en JavaScript, lo que permite reproducir voces en cliente sin servidor de inferencia.

El espejo existe para garantizar que las voces sigan funcionando si el repositorio de origen se mueve o desaparece: fija una revision concreta (`84c61a26e5a4f6b920b644bb366794322c876a34`) y publica los hashes SHA-256 de los dos artefactos. La relevancia practica es la de un caso de estudio de empaquetado reproducible de TTS ligero en ONNX para despliegue web, no la de un modelo nuevo: el repositorio no introduce pesos ni entrenamiento propios.

La model card del espejo mezcla notas de atribucion de varias voces distintas del proyecto TTSFree4U (Coqui TTS, Meta MMS-TTS, Piper, RHVoice), aunque los unicos ficheros presentes en este repositorio son los dos ONNX de Silero v5 CIS base. El tamano del repositorio indicado en Hugging Face es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico + vocoder de Silero v5 (familia Silero TTS); etapa iSTFT ejecutada en JavaScript, no incluida en el grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | fp16 (conversion propia con `keep_io_types`); no se documentan otras |
| Idiomas soportados | no disponible en la informacion del repositorio (CIS base, sin detalle de lenguas) |
| Licencia | MIT (LICENSE_CIS de Silero); el codigo de exportacion de LeCogito es CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (opset 18): `acoustic.fp16.onnx` (15.219.782 bytes) y `vocoder.fp16.onnx` (29.159.925 bytes) |

## Arquitectura y entrenamiento

Se trata de una conversion a ONNX en fp16 de los pesos del modelo acustico y del vocoder de Silero v5 CIS base (no-stress) del equipo Silero. La conversion reescribe operadores personalizados a operadores estandar de ONNX opset 18 y pasa los pesos a fp16 manteniendo los tipos de entrada y salida. El grafo no incluye la etapa de iSTFT: segun la model card, esta se ejecuta en JavaScript en el navegador, por lo que el consumidor debe aportar esa parte del pipeline.

La conversion se basa en el export ONNX `LeCogito/tts-silero-v5-cis-base` (codigo de exportacion bajo CC BY-NC-SA 4.0, pesos bajo MIT). No se aportan datos de entrenamiento, numero de tokens ni proceso de ajuste (RLHF/DPO u similar) en la informacion disponible; los pesos originales proceden del equipo Silero bajo `LICENSE_CIS` (MIT).

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, en formato de dos etapas: modelo acustico y vocoder.
- Ejecucion en navegador: los ONNX estan pensados para descargarse y ejecutarse en cliente, con la iSTFT en JavaScript.
- Variante "no-stress": el modelo no predice marcas de acento lexico (stress) en la salida.
- Empaquetado verificable: ficheros con SHA-256 publicado y revision de origen fijada para distribucion reproducible.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo TTS).

## Casos de uso

- Lectura de articulos en el navegador: el ONNX acustico y el vocoder se descargan una vez y permiten sintetizar voz en cliente con la iSTFT en JavaScript, sin enviar el texto a un servidor.
- Accesibilidad web: aplicar TTS a contenido dinamico o formularios para usuarios con discapacidad visual, aprovechando la ejecucion local y el empaquetado verificado.
- Aplicaciones PWA sin backend de inferencia: integrar los dos ficheros ONNX en una aplicacion offline y determinista gracias a la revision fijada y a los hashes SHA-256.
- Distribucion reproducible de voces: usar el espejo como fuente estable en pipelines de build que validan hashes antes de empaquetar el modelo en una app.
- Demostraciones y prototipos de TTS en el navegador: validar la calidad de la voz Silero v5 CIS base sin levantar infraestructura de GPU.
- Replicacion de pipelines de conversion ONNX: servir de referencia para quien quiera reproducir la conversion fp16 con opset 18 y la separacion de la iSTFT en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en navegador (WebAssembly/WebGPU, segun el runtime que use el cliente) o en CPU con ONNX Runtime; la ejecucion no requiere GPU dedicada por los tamanos de los artefactos.
- Suma de pesos fp16 en disco: 44.379.707 bytes (aproximadamente 42,3 MiB) entre `acoustic.fp16.onnx` y `vocoder.fp16.onnx`.
- VRAM estimada para inferencia: no disponible; por tamano de ficheros, es viable en CPU en memoria de sistema.
- GPU recomendadas: no disponible; no se requiere GPU para el uso previsto.
- Opciones de despliegue: ONNX Runtime en navegador o en servidor; la iSTFT debe ejecutarse en JavaScript (o implementarse en el cliente). No se documentan recetas para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Notas |
|---|---|---|---|---|
| Silero v5 CIS base (no-stress) fp16 ONNX (este repo, espejo) | TTS (acustico + vocoder) | MIT | ONNX opset 18, fp16 | iSTFT en JS; repo de 44,4 MB |
| `LeCogito/tts-silero-v5-cis-base` | TTS Silero v5 CIS base | Pesos MIT; codigo de export CC BY-NC-SA 4.0 | ONNX | Origen de la conversion segun la model card |
| `ttsfree/silero-v5-cis-base-nostress-onnx` | TTS Silero v5 CIS base | MIT | ONNX | Repositorio de origen del espejo, revision fijada `84c61a26...` |
| Meta MMS-TTS (`facebook/mms-tts-*`) | TTS | CC BY-NC 4.0 (no comercial) | ONNX en `willwade/mms-tts-multilingual-models-onnx` | Mencionado en las notas de atribucion del proyecto, no incluido en este repo |

## Limitaciones y advertencias

- Las notas de atribucion del espejo describen varias voces con licencias distintas (Coqui TTS CC BY-SA 4.0, Meta MMS-TTS CC BY-NC 4.0, Piper hy_AM-gor GPL-2.0, RHVoice con licencia poco clara); esas voces no estan en este repositorio, por lo que no deben asumirse como disponibles aqui.
- El codigo de exportacion de `LeCogito/tts-silero-v5-cis-base` es CC BY-NC-SA 4.0; los pesos subyacentes son MIT. Conviene revisar la atribucion antes de uso comercial del pipeline de conversion.
- El grafo ONNX no incluye la iSTFT: un uso incorrecto del modelo sin implementar esa etapa en JavaScript produce salida incompleta.
- La variante "no-stress" no predice acentos; la pronunciacion en lenguas con acento lexico relevante puede ser menos precisa.
- No se documentan idiomas soportados, metricas de calidad ni evaluaciones de sesgo o alucinacion en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y su tamano declarado en Hugging Face es de 0,0 GB; conviene verificar los hashes SHA-256 antes de usarlo en produccion.

## Enlaces

- Repositorio del espejo: https://huggingface.co/ttsfree/mirror-ttsfree-silero-v5-cis-base-nostress-onnx
- Repositorio de origen: https://huggingface.co/ttsfree/silero-v5-cis-base-nostress-onnx
- Export base citado en la model card: https://huggingface.co/LeCogito/tts-silero-v5-cis-base
- Repositorio del equipo Silero: https://github.com/snakers4/silero-models
- Proyecto TTSFree4U: https://ttsfree4u.vercel.app
