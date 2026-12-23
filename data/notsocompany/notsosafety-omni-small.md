# NotSoCompany/notsosafety-omni-small

## Resumen

NotSoSafety Omni Small es un paquete de moderacion de contenido multimodal distribuido por NotSoCompany bajo el identificador `NotSoCompany/notsosafety-omni-small`. No es un modelo unico, sino un bundle de configuracion y politicas que orquesta tres clasificadores ONNX independientes: Vision Small (clasificador visual de 256 pixeles con 30 etiquetas), Text Small (19 etiquetas) y Audio Small (8 etiquetas de eventos de audio). El SDK descarga cada componente bajo demanda desde repositorios vinculados y fija revision, tamano y SHA-256 en `config.json`.

El problema que resuelve es la moderacion local de imagenes, fotogramas de video muestreados, mensajes, subtitulos y eventos de audio sin depender de servicios en la nube. Los tres componentes en CPU suman 596,4 MB (Vision Small 106,8 MB en INT8, Text Small 474,9 MB en INT8 y Audio Small 14,7 MB en FP32), lo que permite ejecucion en portatiles y entornos sin GPU. La licencia es Apache 2.0, lo que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (grafos ONNX de clasificacion; clasificador visual de 256 px, clasificador de texto y clasificador de eventos de audio) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 en CPU para Vision Small y Text Small; FP32 para Audio Small; exportaciones FP16 alternativas listadas en el catalogo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos calibrados); el repositorio contiene configuracion y politicas, no los pesos |

## Arquitectura y entrenamiento

El bundle no contiene pesos propios: `config.json` fija revisiones, tamanos de archivo y digests SHA-256 de tres repositorios de componentes (`notsosafety-vision-small`, `notsosafety-text-small` y `notsosafety-audio-small`), y el SDK los descarga en el primer uso. Cada componente es un grafo ONNX independiente que devuelve probabilidades calibradas por etiqueta: 30 etiquetas visuales por imagen o fotograma muestreado, 19 etiquetas de texto y 8 etiquetas de eventos de audio.

Sobre esas probabilidades, el SDK aplica reglas de contexto y seguridad y umbrales definidos en `thresholds.json`, con tres perfiles (`standard`, `relaxed` y `strict`). Por eso una puntuacion individual no explica por si sola una decision. El catalogo permite seleccionar tamanos alternativos mediante los parametros `vision=`, `text=` y `audio_events=`, y en Text y Audio el valor `"large"` selecciona la variante Base. No se han publicado datos sobre arquitectura interna, tokens de entrenamiento, composicion del dataset ni tecnicas de ajuste (RLHF/DPO) en la informacion disponible; la model card remite a los repositorios de cada componente para datos de entrenamiento, evaluacion y atribucion.

## Capacidades

- Clasificacion visual de contenido con 30 etiquetas por imagen o fotograma de video muestreado, a resolucion de 256 pixeles.
- Clasificacion de texto con 19 etiquetas sobre mensajes y subtitulos.
- Deteccion de eventos de audio con 8 etiquetas; no genera transcripciones.
- Escaneo multimodal combinado: `scanner.scan("photo.jpg", text="...")` evalua imagen y texto en una misma llamada.
- Decision agregada con estado de cobertura por modalidad (`result.decision`, `result.coverage.text.status`).
- Perfiles de sensibilidad configurables (`standard`, `relaxed`, `strict`) por componente y etiqueta.
- Ejecucion local en CPU con descarga bajo demanda por componente; modo offline mediante `prefetch()` y `local_files_only=True`.
- Inspeccion previa de modelos seleccionados con `scanner.plan()`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente: es un sistema de clasificacion, no un modelo generativo.

## Casos de uso

- Moderacion de imagenes subidas por usuarios: el componente Vision Small clasifica cada imagen en 30 etiquetas con inferencia INT8 en CPU, adecuado para prefiltrar antes de revision humana.
- Moderacion de chat y comentarios: Text Small evalua mensajes con 19 etiquetas; un escaneo solo de texto requiere descargar unicamente el componente Text (474,9 MB).
- Revision de fotogramas de video: el muestreo de fotogramas permite analizar video sin decodificar todas las imagenes, con la advertencia de que los eventos breves pueden escaparse.
- Moderacion de audio en llamadas o grabaciones: Audio Small (14,7 MB en FP32) detecta 8 tipos de eventos de audio en local, sin enviar el audio a terceros.
- Filtrado combinado de publicaciones con imagen y pie: `scanner.scan("photo.jpg", text="...")` evalua ambas modalidades y agrega la decision con reglas de contexto.
- Despliegue en entornos sin GPU o air-gapped: el bundle completo ocupa 596,4 MB y funciona en CPU; `prefetch()` permite precargar en conectividad y operar despues con `local_files_only=True`.
- Ajuste de sensibilidad por caso de uso: los perfiles `relaxed` y `strict` permiten reducir falsos positivos o aumentar la sensibilidad segun la politica del producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: disenado explicitamente para CPU; Vision Small y Text Small en INT8 y Audio Small en FP32.
- Almacenamiento: 596,4 MB para los tres componentes, incluidos metadatos y tokenizadores; excluye el paquete Python, herramientas opcionales y modelos OCR.
- Memoria RAM: no disponible de forma explicita; el mayor componente individual (Text Small) pesa 474,9 MB en disco.
- GPU: no se especifican GPU recomendadas ni requisitos de VRAM; el catalogo menciona exportaciones FP16 alternativas, pero no se detallan requisitos.
- Despliegue: paquete Python `notsosafety[standard]` con la clase `Scanner`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de moderacion multimodal ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Los fotogramas de video muestreados pueden perder eventos breves; la cobertura debe revisarse junto a cada decision.
- Las puntuaciones de audio en clips con relleno (padding) pueden diferir de las usadas para fijar los umbrales.
- Las puntuaciones de eventos de audio no proporcionan transcripcion.
- La decision final combina probabilidades, reglas de contexto y umbrales; una puntuacion aislada puede no explicar el resultado.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion (es un clasificador, no un generador).
- Se recomienda probar los ajustes seleccionados con material representativo de la aplicacion y revisar los hallazgos inciertos.
- Licencia Apache 2.0: permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio no contiene los pesos; la reproducibilidad depende de que los repositorios de componentes sigan accesibles en las revisiones fijadas.

## Enlaces

- Repositorio del bundle: https://huggingface.co/NotSoCompany/notsosafety-omni-small
- Vision Small (revision fijada): https://huggingface.co/NotSoCompany/notsosafety-vision-small/tree/001a9fefa40f47857cd2ee31e4cfefd6e9e313f7
- Text Small (revision fijada): https://huggingface.co/NotSoCompany/notsosafety-text-small/tree/17bb1b283f7d96abe9a0a1518a5a144222f17bee
- Audio Small (revision fijada): https://huggingface.co/NotSoCompany/notsosafety-audio-small/tree/7a0d2297ca83eb7fdebc466a2c4500b256b2d1e1
- Configuracion: https://huggingface.co/NotSoCompany/notsosafety-omni-small/blob/main/config.json
- Umbrales: https://huggingface.co/NotSoCompany/notsosafety-omni-small/blob/main/thresholds.json
- Licencia: https://huggingface.co/NotSoCompany/notsosafety-omni-small/blob/main/LICENSE
