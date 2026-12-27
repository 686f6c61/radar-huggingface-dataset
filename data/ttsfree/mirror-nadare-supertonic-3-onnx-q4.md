# ttsfree/mirror-nadare-supertonic-3-onnx-q4

## Resumen
`ttsfree/mirror-nadare-supertonic-3-onnx-q4` es un espejo de los ficheros de ejecucion del modelo de sintesis de voz Supertonic 3 en formato ONNX y cuantizacion Q4, publicado por el usuario `ttsfree` (proyecto TTSFree4U). No es un modelo original: replica sin modificaciones el repositorio de origen `nadare/supertonic-3-onnx-q4`, fijado a la revision `0831a17d4f7de14ade46364ec447d50e24ff1f82`, con todos los ficheros verificados por SHA-256.

El objetivo del espejo es puramente operativo: garantizar que el servicio TTSFree4U pueda seguir descargando los ficheros de inferencia si el repositorio de origen se mueve o desaparece. El modelo subyacente es Supertonic 3, desarrollado por Supertone, Inc., y el derivado cuantizado Q4 lo firma `nadare`. Todo el peso de derechos recae en los autores originales.

Su relevancia es practica para despliegues de text-to-speech locales y autocontenidos: el repositorio pesa 0,1 GB y contiene el pipeline completo en ONNX (predictor de duracion, codificador de texto, estimador de vectores y vocoder), ademas de diez estilos de voz predefinidos (F1-F5 femeninos, M1-M5 masculinos) en ficheros JSON.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline TTS por etapas en ONNX: text_encoder, duration_predictor, vector_estimator y vocoder) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (segun el nombre del repositorio y del derivado de nadare) |
| Idiomas soportados | No disponible |
| Licencia | OpenRAIL-M (BigScience Open RAIL-M, 18 de agosto de 2022) |
| Formato de pesos | ONNX (ficheros `.onnx`) mas JSON para configuracion y estilos de voz |

## Arquitectura y entrenamiento
El repositorio no documenta la arquitectura interna del modelo, sino el desglose de artefactos de inferencia: `onnx/duration_predictor.onnx` (3.700.147 bytes), `onnx/text_encoder.onnx` (36.416.150 bytes), `onnx/vector_estimator.onnx` (51.663.166 bytes) y `onnx/vocoder.onnx` (40.688.430 bytes), acompanados de `onnx/tts.json` (configuracion) y `onnx/unicode_indexer.json` (tabla de indexacion de caracteres Unicode). La presencia de un `vector_estimator` y de un predictor de duracion separado es consistente con un modelo generativo de difusion o flow-matching para sintesis de voz, aunque la model card no lo confirma.

No hay informacion sobre volumen de datos de entrenamiento, composicion del dataset, proceso de alineamiento o ajuste fino (RLHF/DPO u otros). La unica innovacion documentada es la propia cuantizacion Q4 realizada por `nadare`, que comprime el modelo hasta un total de 0,1 GB, y la verificacion por SHA-256 de cada fichero respecto a la revision fijada del origen.

## Capacidades
- Sintesis de voz (text-to-speech) a partir de texto y de un estilo de voz predefinido.
- Diez estilos de voz incluidos como ficheros JSON (`voice_styles/F1.json` a `F5.json` y `M1.json` a `M5.json`), con parametros de estilo de 290 a 292 KB cada uno.
- Ejecucion en local mediante runtime ONNX, sin dependencia de una API externa.
- Control de la duracion mediante el componente `duration_predictor` del pipeline.
- Indexacion Unicode para el preprocesado del texto de entrada (`unicode_indexer.json`).
- No se documentan capacidades de clonacion de voz, traduccion, tool calling, agentes, vision ni audio de entrada.

## Casos de uso
- Locucion automatizada de avisos y notificaciones en backend: el pipeline ONNX permite generar audio corto a partir de texto en un servidor sin GPU dedicada, usando los estilos F1-F5 o M1-M5 para variar la voz por tipo de aviso.
- Servicios de lectura de articulos o boletines: el tamano total de 0,1 GB hace viable empaquetar el modelo dentro de una imagen de contenedor y generar narraciones bajo demanda.
- Prototipos de asistentes de voz locales: el runtime ONNX se integra en aplicaciones de escritorio o moviles sin conexion, y los estilos de voz JSON permiten seleccionar una voz coherente por usuario.
- Espejo de respaldo para servicios en produccion: el proposito declarado del repo es servir de copia verificada por SHA-256, de modo que TTSFree4U pueda seguir descargando los ficheros si el origen cambia de ubicacion.
- Generacion de contenido accesible: conversion de textos largos a audio para lectores de pantalla o materiales de formacion, seleccionando un estilo de voz fijo y controlando la duracion con el predictor de duracion.
- Evaluacion comparativa de cuantizacion: al conservar los hashes de origen, sirve como referencia reproducible para medir la perdida de calidad entre el modelo original y el derivado Q4.
- Doblaje de contenidos cortos con voces predefinidas: asignando distintos ficheros de estilo a personajes o secciones, siempre que el uso cumpla las restricciones de OpenRAIL-M (por ejemplo, contenido generado por maquina claramente divulgado).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada; el repositorio ocupa 0,1 GB, lo que sugiere una huella de memoria muy reducida para un modelo TTS cuantizado a Q4.
- GPU recomendadas: no disponible.
- Ejecucion en GPU de consumo: no disponible; por tamano, es plausible en tarjetas de gama media o baja, pero no hay confirmacion del autor.
- Opciones de despliegue: runtime ONNX Runtime (el repositorio solo incluye ficheros `.onnx`, JSON de configuracion y estilos de voz); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-nadare-supertonic-3-onnx-q4` | no disponible | no disponible | no disponible | OpenRAIL-M | Repositorio HF, 0 descargas, 0 likes |
| `nadare/supertonic-3-onnx-q4` (origen) | no disponible | no disponible | no disponible | OpenRAIL-M | Repositorio HF de origen |
| Supertonic 3 (Supertone, Inc.) | no disponible | no disponible | no disponible | OpenRAIL-M | Modelo base del derivado |
| Otros pipelines TTS ONNX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria (parametros, contexto y rendimiento no estan publicados en la informacion disponible).

## Limitaciones y advertencias
- Es un espejo, no un modelo nuevo: no aporta licencia propia, mejoras ni mantenimiento independiente; los derechos y la responsabilidad recaen en Supertone, Inc. y en `nadare`.
- La licencia OpenRAIL-M permite uso comercial, pero impone restricciones de uso que deben trasladarse a los usuarios posteriores: prohibido suplantar identidades sin consentimiento, generar deepfakes no consentidos o contenido generado por maquina sin divulgacion.
- Los nombres visibles de las voces han sido asignados por el proyecto TTSFree4U, no por los autores originales.
- No se documentan idiomas soportados, sesgos conocidos ni evaluaciones de calidad; el rendimiento real del derivado Q4 frente al modelo original no esta medido en la card.
- Riesgo de artefactos y perdida de fidelidad auditiva por la cuantizacion Q4 no cuantificado publicamente.
- El repositorio registra 0 descargas y 0 likes y fue creado el 2026-12-27, por lo que no hay evidencia de uso en produccion ni soporte de la comunidad.
- Cualquier redistribucion debe conservar los avisos de atribucion y la licencia OpenRAIL-M integra.

## Enlaces
- Repositorio del espejo: https://huggingface.co/ttsfree/mirror-nadare-supertonic-3-onnx-q4
- Repositorio de origen: https://huggingface.co/nadare/supertonic-3-onnx-q4
- Servicio TTSFree4U: https://ttsfree4u.vercel.app
- Licencia BigScience Open RAIL-M: incluida de forma verbatim en la model card del repositorio.
