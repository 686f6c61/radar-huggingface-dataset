# NotSoCompany/notsosafety-omni-nano

## Resumen

NotSoSafety Omni Nano es un paquete de modelos de moderación de contenido multimodal desarrollado por NotSoCompany. No es un modelo generativo único, sino un SDK que orquesta tres componentes especializados de clasificación: visión (detector de contenido explícito, gore, sugestivo y estilo fotográfico), texto (19 etiquetas de moderación) y audio (8 eventos sonoros). El paquete está diseñado para ejecutarse localmente en CPU, con pesos en formato ONNX y cuantización INT8 en visión y texto, y FP32 en audio.

La relevancia de este lanzamiento radica en su enfoque de privacidad y despliegue ligero: los tres componentes suman 495,1 MB en CPU, lo que permite moderación on-device sin enviar contenido sensible a servicios externos. El repositorio principal contiene configuración y políticas (con revisiones fijadas y hashes SHA-256), mientras que los pesos se descargan desde repositorios de componentes enlazados. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificadores multimodales exportados a ONNX) |
| Parametros totales | No disponible (tamaño en disco: 495,1 MB los tres componentes CPU) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (visión y texto), FP32 (audio); exportaciones FP16 alternativas disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El bundle combina tres clasificadores independientes: Vision Nano (4 salidas, INT8, 5,5 MB), Text Small (19 salidas, INT8, 474,9 MB) y Audio Small (8 salidas, FP32, 14,7 MB). Los grafos ONNX devuelven probabilidades calibradas, y el SDK aplica además reglas de contexto y seguridad, de modo que una puntuación individual no explica por sí sola una decisión. El repositorio principal no contiene pesos, sino configuración y políticas con revisiones fijadas, tamaños de archivo y digests SHA-256.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste (RLHF, DPO). El SDK permite seleccionar tamaños alternativos (Small, Large/Base) mediante los parámetros `vision=`, `text=` y `audio_events=`, y ofrece exportaciones FP16 además de las INT8 por defecto.

## Capacidades

- Clasificación de contenido visual en cuatro salidas: contenido explícito, gore, contenido sugestivo y estilo fotográfico.
- Clasificación de texto con 19 etiquetas de moderación.
- Detección de 8 eventos de audio (sin transcripción).
- Escaneo de imágenes, fotogramas de vídeo muestreados, mensajes, pies de foto y eventos de audio.
- Ejecución local en CPU con descarga por componente bajo demanda.
- Modo offline mediante `prefetch()` y `local_files_only=True`.
- Perfiles de umbral configurables: `standard`, `relaxed` (menos alertas) y `strict` (mayor sensibilidad).
- Inspección del plan de modelos seleccionados con `scanner.plan()`.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Moderación de imágenes en plataformas UGC: el componente Vision Nano (5,5 MB, INT8) clasifica contenido explícito, gore y sugestivo en CPU, adecuado para pre-filtrado en el borde antes de revisión humana.
- Moderación de texto en chats y comentarios: Text Small con 19 etiquetas permite filtrar mensajes en tiempo real sin salida de datos a la nube, gracias a su ejecución local.
- Detección de eventos de audio en clips: Audio Small (14,7 MB, FP32) identifica 8 eventos sonoros en audio muestreado, útil para triaje previo en plataformas de vídeo.
- Moderación de vídeo por muestreo de fotogramas: el SDK escanea fotogramas muestreados con Vision Nano; adecuado para cribado rápido, aunque puede perder eventos breves.
- Cumplimiento y privacidad on-device: el despliegue local con `local_files_only=True` tras `prefetch()` evita enviar contenido sensible a terceros, relevante en entornos regulados.
- Pipelines de confianza y seguridad en aplicaciones móviles o edge: el tamaño total de 495,1 MB y la ejecución en CPU facilitan la integración en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; los componentes suman 495,1 MB en disco (visión 5,5 MB, texto 474,9 MB, audio 14,7 MB).
- GPU recomendadas: no disponible; el diseño está orientado a CPU.
- Cabe en cualquier equipo con CPU moderna y ~500 MB de almacenamiento libre; no requiere GPU consumer.
- Opciones de despliegue: SDK de Python `notsosafety[standard]` con backend ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoría (moderación multimodal on-device) ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los fotogramas de vídeo muestreados pueden perder eventos breves.
- Las puntuaciones de audio en clips con relleno (padding) pueden diferir de las usadas para fijar los umbrales.
- Las puntuaciones de eventos de audio no proporcionan transcripción.
- Las reglas de contexto y seguridad del SDK pueden influir en la decisión final, por lo que una puntuación aislada no la explica completamente.
- Se recomienda probar los ajustes seleccionados con medios representativos de la aplicación y revisar los hallazgos inciertos.
- El repositorio principal no incluye pesos ni datos de entrenamiento; la evaluación y atribución deben consultarse en los repositorios de componentes enlazados.
- No se dispone de información sobre sesgos, idiomas soportados ni rendimiento cuantificado.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.

## Enlaces

- Repositorio principal: https://huggingface.co/NotSoCompany/notsosafety-omni-nano
- Vision Nano: https://huggingface.co/NotSoCompany/notsosafety-vision-nano/tree/d9f4a1e203301afd8c2fec8b3614bf79280cd66a
- Text Small: https://huggingface.co/NotSoCompany/notsosafety-text-small/tree/17bb1b283f7d96abe9a0a1518a5a144222f17bee
- Audio Small: https://huggingface.co/NotSoCompany/notsosafety-audio-small/tree/7a0d2297ca83eb7fdebc466a2c4500b256b2d1e1
- Licencia: https://huggingface.co/NotSoCompany/notsosafety-omni-nano/blob/main/LICENSE
- Configuración: https://huggingface.co/NotSoCompany/notsosafety-omni-nano/blob/main/config.json
- Umbrales: https://huggingface.co/NotSoCompany/notsosafety-omni-nano/blob/main/thresholds.json
