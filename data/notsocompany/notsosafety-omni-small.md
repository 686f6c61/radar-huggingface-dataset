# NotSoCompany/notsosafety-omni-small

## Resumen

NotSoSafety Omni Small es un paquete de moderacion de contenido multimodal publicado por NotSoCompany el 23 de diciembre de 2026. No contiene pesos propios: es un repositorio de configuracion y politica que el SDK `notsosafety` utiliza para descargar y orquestar tres componentes ONNX independientes (vision, texto y audio) desde repositorios vinculados con revisiones fijadas y hashes SHA-256.

El bundle combina un clasificador visual de 256 pixeles que devuelve 30 etiquetas por imagen o fotograma de video muestreado, un modelo de texto con 19 salidas orientadas a mensajes y subtitulos, y un modelo de eventos de audio con 8 salidas. La suma de los tres componentes en CPU ocupa 593,3 MB (vision INT8 de 106,8 MB, texto INT8 de 471,8 MB y audio FP32 de 14,7 MB), excluyendo el paquete Python, herramientas opcionales y modelos OCR.

Es relevante porque propone una moderacion completamente local y sin dependencia de la nube: el SDK descarga cada componente en el primer uso, permite precarga offline con `prefetch()` y posterior apertura con `local_files_only=True`, y aplica reglas de contexto y seguridad ademas de las probabilidades calibradas de los grafos ONNX. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales exportadas a ONNX (clasificador visual de 256 px + clasificadores de texto y de eventos de audio) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (vision y texto en CPU), FP32 (audio en CPU); catalogo de exportaciones FP16 alternativas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (componentes obtenidos de repositorios vinculados: vision, text y audio) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos: `config.json` fija para cada componente una revision concreta, un tamano de fichero y un resumen SHA-256 con el que validar la descarga. Los grafos ONNX existentes devuelven probabilidades calibradas, y la definicion de umbrales reside en el propio bundle. Tres niveles de umbral (`standard`, `relaxed` y `strict`) se pueden seleccionar por interseccion componente-parametro.

En terminos funcionales, el paquete agrega tres clasificadores especializados: vision devuelve 30 etiquetas por imagen o fotograma de video, texto devuelve 19 etiquetas y audio devuelve 8 etiquetas de eventos. El SDK combina las puntuaciones con reglas adicionales de contexto y seguridad, de modo que la puntuacion aislada de una etiqueta no explica necesariamente la decision final. El bundle admite tanto la configuracion `small` por defecto como variantes de tamano alternativas mediante los argumentos `vision=`, `text=` y `audio_events=`; para texto y audio, el valor `"large"` selecciona Base. Los detalles de datos de entrenamiento, evaluacion y atribucion se remiten a los repositorios de los componentes.

## Capacidades

- Moderacion de contenido en imagenes: 30 etiquetas visuales por imagen a 256 pixeles de resolucion de entrada.
- Moderacion de fotogramas de video muestreados: aplica el mismo clasificador visual sobre los fotogramas seleccionados.
- Moderacion de texto: 19 salidas sobre mensajes, subtitulos y texto capturado junto a una imagen.
- Deteccion de eventos de audio: 8 salidas sobre senales de audio, sin transcripcion.
- Clasificacion multimodal combinada: `scanner.scan("photo.jpg", text="Train platform")` evalua imagen y texto en una unica llamada.
- Inspeccion de cobertura y planificacion: `result.coverage.text.status` reporta la cobertura obtenida y `scanner.plan()` muestra los modelos seleccionados.
- Ejecucion local sin conexion: `prefetch()` en linea seguido de `local_files_only=True`.
- Ajuste de sensibilidad mediante umbrales (`standard`, `relaxed`, `strict`).
- No se documentan capacidades de generacion de texto, razonamiento generativo, tool calling ni soporte de agentes.

## Casos de uso

- Moderacion de base de datos de imagenes de usuario: procesar subidas por lotes con el clasificador visual INT8 y revisar manualmente solo las imagenes que superen el umbral configurado. Es adecuado porque el componente pesa 106,8 MB y se ejecuta en CPU.
- Revision de comentarios y mensajes en una plataforma comunitaria: escanear texto con el componente de 19 salidas antes de publicar, con umbral `standard` por defecto y `strict` en espacios infantiles.
- Moderacion de subtitulos y textos alternativos: combinaciones de imagen y texto mediante `scanner.scan("foto.jpg", text="...")` permiten evaluar captions junto a la propia imagen en una unica llamada.
- Vigilancia de fotogramas muestreados en video: aplicar el clasificador visual a fotogramas seleccionados de un video nuevo para filtrar contenido antes de su transcodificacion, aceptando el riesgo documentado de perder eventos cortos.
- Deteccion de eventos de audio en clips de corta duracion: usar el componente de audio (8 etiquetas, 14,7 MB en FP32) para señalar segmentos problematicos y enviarlos a escucha humana, dado que no ofrece transcripcion.
- Despliegue en entornos sin salida a internet: precargar los tres componentes con `prefetch()` y operar despues con `local_files_only=True`, por ejemplo en instalaciones on-premise o entornos regulados.
- Filtrado previo en pipelines de entrada: ejecutar el escaneo local antes de reenviar contenido a modelos generativos o a servicios externos, reduciendo exposicion y coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recuerdo, F1 ni evaluaciones comparativas; remite a los repositorios de los componentes (vision, text y audio) para datos de evaluacion.

## Requisitos de hardware

- VRAM: no requiere GPU; los componentes incluidos se describen con precision CPU (INT8 en vision y texto, FP32 en audio).
- Huella en disco de los tres componentes en CPU: 593,3 MB, mas el paquete Python, herramientas opcionales y modelos OCR.
- Componente de texto aislado: 471,8 MB; con tan solo el componente Text es suficiente para escaneos de solo texto.
- Componente de vision: 106,8 MB; componente de audio: 14,7 MB.
- GPU recomendadas: no disponibles. Existen exportaciones FP16 alternativas en el catalogo, pero no se documentan requisitos de VRAM.
- Opciones de despliegue: el SDK Python `notsosafety` (extras `notsosafety[standard]`) sobre ONNX Runtime en CPU; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se publican tiempos por imagen, mensaje o clip de audio.

## Comparativa con modelos similares

No disponible: no se han identificado en la informacion proporcionada modelos directamente comparables con el mismo alcance (bundle multimodal local de moderacion sobre ONNX). Las alternativas dentro del propio catalogo del autor son las variantes de tamano seleccionables con `vision=`, `text=` y `audio_events=`, incluida la opcion `"large"` que mapea al componente Base para texto y audio.

## Limitaciones y advertencias

- Los fotogramas de video muestreados pueden pasar por alto eventos de corta duracion; la moderacion de video es inherentemente parcial.
- Las puntuaciones de audio de clips con relleno (padding) pueden diferir de las empleadas para fijar los umbrales.
- Las puntuaciones de eventos de audio no proporcionan transcripcion: no sirven para reconstruir lo dicho.
- La decision final combina las probabilidades con reglas de contexto y seguridad del SDK; una puntuacion individual puede no explicar la decision, lo que complica la trazabilidad y la auditoria.
- Es obligatorio revisar `coverage` junto a cada decision y probar los umbrales elegidos sobre medios representativos del caso de uso.
- No hay datos publicados de idiomas soportados, por lo que la cobertura linguistica del componente de texto es una incognita.
- No hay benchmarks publicados; el rendimiento real de deteccion y falsos positivos debe medirse internamente antes de produccion.
- El repositorio solo contiene configuracion y politica: la integridad depende de que las revisiones fijadas y los hashes SHA-256 de los repositorios de componentes sigan siendo validos y accesibles.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones y atribucion de los componentes vinculados deben verificarse en sus repositorios respectivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-omni-small
- Componente de vision (revision fijada): https://huggingface.co/NotSoCompany/notsosafety-vision-small/tree/ada246be334c88ed68efa75c2552ac2f244753dd
- Componente de texto (revision fijada): https://huggingface.co/NotSoCompany/notsosafety-text-small/tree/61a32a90eb5c8296c059de5dbc71fb0ead941b17
- Componente de audio (revision fijada): https://huggingface.co/NotSoCompany/notsosafety-audio-small/tree/7a0d2297ca83eb7fdebc466a2c4500b256b2d1e1
- Licencia: https://huggingface.co/NotSoCompany/notsosafety-omni-small/blob/main/LICENSE
