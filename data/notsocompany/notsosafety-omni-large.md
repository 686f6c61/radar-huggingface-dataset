# NotSoCompany/notsosafety-omni-large

## Resumen

NotSoSafety Omni Large es un paquete (bundle) multimodal de moderacion de contenido desarrollado por NotSoCompany. No es un unico modelo de lenguaje, sino un conjunto de tres clasificadores ONNX coordinados: Vision Large (30 etiquetas visuales), Text Base (19 etiquetas de texto) y Audio Base (8 etiquetas de audio), orquestados por el SDK Python `notsosafety`. El objetivo es filtrar localmente imagenes, fotogramas muestreados de video, mensajes, pies de foto y eventos de audio sin depender de servicios en la nube.

El repositorio `NotSoCompany/notsosafety-omni-large` contiene principalmente configuracion y politica (`config.json`, `thresholds.json`) y fija por revision y SHA-256 los pesos de los tres componentes, que se descargan de repositorios enlazados. Los tres componentes en precision CPU suman 1746,9 MB, lo que permite ejecucion local en hardware modesto. El clasificador visual procesa imagenes a 384 pixeles y el conjunto cubre deteccion de contenido no seguro en varios canales.

Su relevancia actual radica en la combinacion de licencia Apache 2.0, distribucion en ONNX con calibracion de probabilidades y soporte de umbrales configurables (`standard`, `relaxed`, `strict`) para moderacion en produccion con control de falsos positivos y negativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificadores ONNX multimodales (vision, texto, audio) orquestados por SDK; arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 para Vision Large y Text Base; FP32 para Audio Base; existen exportaciones FP16 opcionales |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Resolucion de entrada visual | 384 pixeles |
| Etiquetas por componente | Vision: 30; Text: 19; Audio: 8 |
| Tamano de los componentes (CPU) | Vision Large 467,1 MB; Text Base 935,5 MB; Audio Base 344,2 MB; total 1746,9 MB |
| Uso de memoria durante la ejecucion | No disponible |
| Etiquetas de razonamiento | No disponible / no aplica |

## Arquitectura y entrenamiento

El paquete combina tres clasificadores independientes en formato ONNX: un clasificador visual de 384 pixeles con 30 etiquetas por imagen o fotograma de video muestreado, un clasificador de texto con 19 etiquetas y un clasificador de eventos de audio con 8 etiquetas. El SDK `notsosafety` actua como orquestador: selecciona los modelos segun el tipo de contenido, aplica los umbrales y anade reglas de contexto y seguridad, de modo que la decision final no depende solo de la puntuacion de un unico clasificador.

Los grafos ONNX devuelven probabilidades ya calibradas. Los umbrales se definen por componente y etiqueta en `thresholds.json`, con presets `standard` (por defecto), `relaxed` (menos alertas) y `strict` (mayor sensibilidad). Los componentes se fijan a revisiones concretas y digests SHA-256 en `config.json`. Los datos de entrenamiento, la evaluacion y la atribucion no se detallan en este bundle, que remite a los repositorios de cada componente.

## Capacidades

- Clasificacion visual con 30 etiquetas sobre imagenes y fotogramas de video muestreados a 384 pixeles.
- Clasificacion de texto con 19 etiquetas sobre mensajes, pies de foto y cadenas texto.
- Clasificacion de eventos de audio con 8 etiquetas (no proporciona transcripcion).
- Orquestacion multimodal mediante el SDK: un mismo `scan()` admite texto, imagen con pie de foto o audio.
- Decisiones con cobertura explicita (`result.coverage.{componente}.status`), para saber que canales se han evaluado.
- Umbrales configurables por etiqueta y por componente (`standard`, `relaxed`, `strict`).
- Ejecucion totalmente local/offline mediante `prefetch()` y `local_files_only=True`.
- Seleccion de variantes de modelo por tamano (`vision=`, `text=`, `audio_events=`); para Text y Audio, `large` selecciona Base.
- Planificacion previa de componentes seleccionados con `scanner.plan()`.
- Integracion como SDK Python (`pip install notsosafety[standard]`).

## Casos de uso

- Moderacion de comentarios en tiempo real: el clasificador de texto con 19 etiquetas puede evaluar cada mensaje antes de publicarlo y devolver una decision con umbral `standard` o `strict`; al ser local, no envia contenido a terceros.
- Moderacion de imagenes subidas por usuarios: el clasificador visual a 384 pixeles con 30 etiquetas permite rechazar o marcar imagenes en servidor propio, cumpliendo requisitos de privacidad de datos.
- Filtrado de video subido: el muestreo de fotogramas y la clasificacion visual permiten detectar contenido no seguro sin procesar el video completo, reduciendo coste computacional.
- Moderacion de chats de voz y notas de audio: el componente de audio clasifica eventos con 8 etiquetas en local; si bien no ofrece transcripcion, sirve para marcar contenido sensible antes de su publicacion.
- Revision de contenido generado por modelos: combinando los componentes de texto y vision, el SDK permite escanear salidas multimodales de otro modelo antes de mostrarlas al usuario.
- Despliegue en entornos sin conexion: gracias a `prefetch()` y `local_files_only=True`, el bundle puede operar en estaciones aisladas o con requisitos de confidencialidad estricta.
- Automatizacion de back-office en moderacion: con los umbrales `relaxed` y `standard` se puede construir una cola donde solo los casos cercanos al umbral pasan a revision humana, usando `coverage` para priorizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Tampoco se publican metricas de latencia, throughput, precision, recall o F1 para los tres componentes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los modelos estan pensados para CPU en ONNX. La suma de los tres componentes en disco es 1746,9 MB, lo que da una referencia del orden de memoria necesaria en carga.
- GPU recomendadas: no especificadas. Al distribuirse como ONNX, es compatible con ejecucion en CPU; el soporte GPU/ONNX Runtime no se documenta en la informacion disponible.
- Cabe en consumer GPU: si, es razonable asumirlo dado el tamano de los artefactos (menos de 2 GB totales en disco), pero no hay datos oficiales de consumo por dispositivo.
- Opciones de despliegue: SDK Python `notsosafety` sobre ONNX Runtime. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables, no es un modelo generativo).
- Latencia y throughput: no disponibles. La model card menciona que la mayoria de las ejecuciones son CPU y que la cuantizacion es INT8/FP32 segun componente.

## Comparativa con modelos similares

No hay datos suficientes en la informacion disponible para una comparativa con modelos como Llama Guard, ShieldGemma o clasificadores de moderacion equivalentes, porque no se proporcionan parametros, benchmarks ni idiomas soportados para este bundle. A modo de referencia estructural, la diferencia mas notable es que este paquete cubre tres modalidades (vision, texto y audio) en un unico SDK, mientras que muchos modelos de moderacion publicos solo cubren texto.

## Limitaciones y advertencias

- El muestreo de fotogramas de video puede perder eventos cortos; la model card advierte explicitamente de ello.
- Las puntuaciones de audio para clips rellenados con padding pueden diferir de las empleadas para fijar los umbrales.
- El componente de audio no proporciona transcripcion; solo clasifica eventos.
- La decision final del SDK incluye reglas de contexto y seguridad, por lo que una puntuacion aislada puede no explicar la decision; conviene revisar `coverage` junto a la decision.
- No se documentan idiomas soportados ni sesgos conocidos.
- Los datos de entrenamiento, evaluacion y atribucion no estan en este repositorio y se remiten a los componentes enlazados.
- El bundle no es un modelo generativo y no realiza razonamiento ni generacion de texto.
- Se recomienda probar la configuracion de umbrales sobre medios representativos de la aplicacion y revisar los resultados inciertos antes de automatizar decisiones en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias.

## Enlaces

- Repositorio principal: https://huggingface.co/NotSoCompany/notsosafety-omni-large
- Vision Large: https://huggingface.co/NotSoCompany/notsosafety-vision-large/tree/86a6f4642c308c362d2944102d020da25fd759d0
- Text Base: https://huggingface.co/NotSoCompany/notsosafety-text-base/tree/8c9f4319b2c4438679ee054e227440ede8457298
- Audio Base: https://huggingface.co/NotSoCompany/notsosafety-audio-base/tree/494524e6926aa48a57ba6bc66ab063dae1df2163
