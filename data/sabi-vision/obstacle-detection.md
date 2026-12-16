# sabi-vision/obstacle-detection

## Resumen

SabiVision obstacle-detection (MOD-01) es un modelo de deteccion de objetos en vision por computador desarrollado por el proyecto sabi-vision, pensado para un sistema de vision asistida dirigido a personas ciegas o con discapacidad visual. El modelo se integra en una aplicacion Flutter con inferencia en el dispositivo (on-device) y forma parte de un conjunto de modulos de percepcion del sistema SabiVision.

Tecnicamente es un detector YOLOv8n (variante nano) con entrada de 320x320 pixeles y 83 clases, destilado a partir de un YOLOv8m mas grande y convertido a TFLite para su despliegue en Android. La configuracion incluye umbrales de distancia (1,5 m para "cerca" y 3,0 m para "aviso"), un umbral de confianza de 0,55 y una ventana de supresion de avisos de 2,0 segundos, lo que sugiere una capa de logica de avisos orientada a la seguridad del usuario.

Su relevancia radica en el enfoque de eficiencia: destilacion de conocimiento desde un modelo mediano a uno nano, cuantizacion y formato TFLite permiten ejecutar deteccion de obstaculos en tiempo real en moviles de gama media sin conexion a la nube, un requisito critico en tecnologia asistencial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 320x320) |
| Tipos de cuantizacion | cuantizacion (tag "quantization"); precision exacta no disponible |
| Idiomas soportados | en (etiquetas de clases en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite |
| Numero de clases | 83 |
| Modelo profesor (destilacion) | YOLOv8m |
| Umbral de confianza | 0,55 |
| Umbrales de distancia | 1,5 m (cerca) / 3,0 m (aviso) |
| Supresion de avisos | 2,0 s |
| Version | 1.0.0 |
| Modulo | MOD-01 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLOv8n, un detector de objetos de una sola etapa con backbone CSP y cabeza de deteccion sin anclas (anchor-free). La entrada es de 320x320 pixeles, resolucion reducida respecto al estandar de 640x640 de YOLOv8, lo que disminuye el coste computacional a cambio de menor precision en objetos pequenos.

El entrenamiento emplea destilacion de conocimiento (knowledge distillation) desde un YOLOv8m, segun indica la configuracion ("distilled_from": "YOLOv8m"). No se dispone de informacion sobre el numero de imagenes, la composicion del dataset, el numero de epocas ni si se aplicaron tecnicas de aumento de datos o ajuste fino adicional. El modelo se distribuye en formato TFLite, presumiblemente cuantizado para reducir el tamano y acelerar la inferencia en CPU/NPU moviles; la configuracion incluye un campo `tflite_checksum` (SHA-256) para verificar la integridad del archivo antes de activarlo o reemplazarlo en caliente, aunque en la version publicada figura como `null`.

## Capacidades

- Deteccion de objetos en imagenes de camara con 83 clases (el listado de clases no esta disponible en la informacion proporcionada).
- Inferencia en el dispositivo (on-device) mediante TFLite, sin dependencia de servicios en la nube.
- Logica de avisos por proximidad: umbral de 1,5 m para obstaculos cercanos y 3,0 m para avisos, con supresion de repeticiones durante 2,0 segundos.
- Integracion con Flutter mediante `tflite_flutter` para aplicaciones Android.
- Verificacion de integridad del modelo por SHA-256 antes de la carga o el hot-swap.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues; es exclusivamente un modelo de vision.

## Casos de uso

- Navegacion asistida para personas ciegas: el modelo procesa fotogramas de la camara del movil y genera avisos cuando detecta obstaculos por debajo de 1,5 m o 3,0 m, con supresion de 2,0 s para evitar saturar al usuario con alertas repetidas.
- Deteccion de obstaculos en interiores: identificacion de mobiliario, puertas y personas en entornos domesticos o de oficina gracias a las 83 clases del detector.
- Aplicaciones moviles sin conexion: al ejecutarse en TFLite sobre Android, funciona en lugares sin cobertura, un requisito habitual en tecnologia asistencial.
- Integracion en pipelines Flutter existentes: el modelo se carga con `tflite_flutter` y puede sustituirse en caliente verificando el checksum SHA-256, lo que facilita actualizaciones de modelo sin publicar una nueva version de la app.
- Prototipado de sistemas de vision asistida: el bajo coste de un YOLOv8n destilado permite iterar rapidamente en investigacion aplicada a accesibilidad con hardware movil economico.
- Seguimiento de proximidad en tiempo real: los umbrales de distancia y la ventana de supresion permiten construir una capa de alertas por voz o vibracion calibrada para la seguridad del usuario.
- Evaluacion de tecnicas de destilacion y cuantizacion: el par YOLOv8m a YOLOv8n en TFLite sirve como referencia para estudiar el compromiso entre precision y latencia en dispositivos moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo TFLite de tipo YOLOv8n con entrada 320x320, el consumo de memoria es bajo (del orden de decenas de MB en RAM), aunque no se proporciona una cifra exacta.
- GPU recomendadas: no disponible. El despliegue previsto es en Android mediante TFLite, con posible aceleracion por GPU delegada o NPU del dispositivo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU moderna, aunque el objetivo declarado es la ejecucion en movil.
- Opciones de despliegue: TFLite (via `tflite_flutter` en Flutter/Android); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| SabiVision obstacle-detection (YOLOv8n destilado) | no disponible | 320x320 | 83 | Apache 2.0 | TFLite | Destilado desde YOLOv8m, orientado a movil |
| YOLOv8n (Ultralytics) | ~3,2 M (dato general del modelo base) | 640x640 por defecto | 80 (COCO) | AGPL-3.0 / licencia comercial Ultralytics | PyTorch, ONNX, TFLite | Modelo base del que deriva; no es el mismo entrenamiento |
| YOLOv8m (Ultralytics) | ~25,9 M (dato general del modelo base) | 640x640 por defecto | 80 (COCO) | AGPL-3.0 / licencia comercial Ultralytics | PyTorch, ONNX | Profesor usado en la destilacion; mayor precision y coste |

Los datos de parametros de YOLOv8n y YOLOv8m corresponden al modelo base publico de Ultralytics y no a la configuracion exacta de este modelo, cuyos parametros no se detallan en la informacion disponible.

## Limitaciones y advertencias

- El listado de las 83 clases no esta disponible, por lo que no se puede verificar que cubra los obstaculos relevantes para el usuario final.
- La resolucion de entrada reducida (320x320) penaliza la deteccion de objetos pequenos o lejanos.
- No hay benchmarks publicados que permitan evaluar la precision del modelo destilado frente al profesor YOLOv8m.
- El campo `tflite_checksum` figura como `null` en la version publicada, de modo que la verificacion de integridad descrita en la model card no puede aplicarse tal cual.
- El modelo solo soporta etiquetas en ingles; no se declara soporte multilingue.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones derivadas del modelo base YOLOv8 de Ultralytics si el entrenamiento o la destilacion se realizaron con su codigo o pesos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion, critico en una aplicacion de seguridad para personas con discapacidad visual.
- No se especifican sesgos del dataset de entrenamiento ni su composicion demografica o de escenarios.

## Enlaces

- Hugging Face: https://huggingface.co/sabi-vision/obstacle-detection
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
