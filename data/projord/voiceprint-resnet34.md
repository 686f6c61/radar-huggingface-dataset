# projord/voiceprint-resnet34

## Resumen

`projord/voiceprint-resnet34` es un modelo de verificacion de locutor (speaker verification) en formato ONNX, publicado por Projord y derivado del ResNet34-LM de WeSpeaker entrenado sobre VoxCeleb. Su proposito es alimentar la funcion opcional "solo responder a mi voz" de la aplicacion Panoram, ejecutandose de forma local en el ordenador del usuario sin enviar huellas de voz a servidores externos.

Tecnicamente es una red convolucional ResNet34 con pooling de estadisticas (LM, "large margin") adaptada para aceptar una entrada fija de un segundo de audio representado como 80 bandas de filterbank y 100 tramas, es decir, un tensor de forma (1, 1, 80, 100). Projord ha modificado el grafo original de sherpa-onnx extrayendo las capas de pooling y la capa final fuera del grafo ONNX, dejandolas como inicializadores (`head.weight`, `head.bias` y `head.mean`) para que el consumidor pueda aplicar su propia logica de comparacion de embeddings.

El modelo es relevante para desarrolladores que necesitan verificacion de locutor ligera, offline y con licencia permisiva (CC BY 4.0), integrable en aplicaciones de escritorio o pipelines de audio sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet34-LM (CNN con pooling de estadisticas), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 1 segundo (tensor 1x1x80x100) |
| Tipos de cuantizacion | no disponible (el repo solo publica ONNX en precision original) |
| Idiomas soportados | no disponible (independiente del idioma; opera sobre caracteristicas acusticas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`voiceprint.onnx`) |

## Arquitectura y entrenamiento

El modelo es un ResNet34-LM de WeSpeaker, una red convolucional residual de 34 capas disenada para extraccion de embeddings de locutor. La variante LM incorpora pooling de estadisticas (mean y standard deviation sobre el eje temporal) y una capa de normalizacion/afinidad con margen grande, orientada a tareas de verificacion de locutor. Fue entrenado sobre VoxCeleb, el corpus de referencia para reconocimiento de locutor en habla espontanea.

Projord ha realizado una modificacion estructural sobre el ONNX publicado por sherpa-onnx: fija la entrada a un segundo de audio (1, 1, 80, 100 tramas de filterbank) y extrae del grafo las capas de pooling y la capa final, que quedan como inicializadores (`head.weight`, `head.bias`, `head.mean`). El script de exportacion esta en `training/voiceprint/export.py` del repositorio de Panoram. El SHA-256 del archivo `voiceprint.onnx` es `bf1f14816c3e7b9bb07b71d5e40661bb9d29bda7b86101598a31e48e09d1129c`.

## Capacidades

- Extraccion de embeddings de locutor a partir de un segundo de audio (filterbank de 80 bandas, 100 tramas).
- Verificacion de locutor (comparacion de embeddings mediante similitud coseno o distancia euclidea).
- Ejecucion local en el dispositivo del usuario mediante ONNX Runtime, sin dependencia de red.
- Independencia del idioma: opera sobre caracteristicas acusticas, no sobre texto.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Desbloqueo por voz en aplicaciones de escritorio: el modelo genera un embedding del locutor registrado y lo compara con el del audio entrante para conceder o denegar acceso, todo en local.
- Funcion "solo responder a mi voz" en asistentes personales: Panoram lo usa para filtrar comandos de voz y evitar que terceros activen el asistente.
- Autenticacion en aplicaciones de banca o salud con requisitos de privacidad: al no salir la huella de voz del dispositivo, cumple con politicas de minimizacion de datos.
- Diarizacion ligera en grabaciones de reuniones: segmentar audio por locutor combinando el modelo con un detector de actividad vocal y clustering de embeddings.
- Control de acceso fisico en kioscos o tornos: verificacion en tiempo real con latencia baja al ejecutarse sobre CPU con ONNX Runtime.
- Filtrado de audio en pipelines de transcripcion: descartar segmentos que no correspondan al locutor objetivo antes de enviarlos a un ASR.
- Pruebas de concepto de biometria de voz en investigacion: punto de partida reproducible con licencia CC BY 4.0 y exportacion documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; al ser un ResNet34 en ONNX, la huella de memoria es reducida (del orden de decenas de MB), pero no se especifica.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU via ONNX Runtime.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer, aunque no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, JS), sherpa-onnx, integracion directa en aplicaciones de escritorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| projord/voiceprint-resnet34 | ResNet34-LM | 1 s fijo (80x100) | CC BY 4.0 | ONNX | Hugging Face |
| WeSpeaker ResNet34-LM (original) | ResNet34-LM | variable | CC BY 4.0 | ONNX / PyTorch | GitHub WeSpeaker |
| sherpa-onnx speaker-recognition | ResNet34-LM y otros | variable | CC BY 4.0 | ONNX | GitHub sherpa-onnx |

La diferencia principal frente al modelo original de WeSpeaker y al de sherpa-onnx es la entrada fija de un segundo y la extraccion de la cabeza fuera del grafo, lo que simplifica la integracion en aplicaciones que comparan embeddings por su cuenta.

## Limitaciones y advertencias

- Entrada fija de un segundo: audios mas largos deben segmentarse o promediarse; audios mas cortos requieren padding, lo que puede degradar la precision.
- Sesgos conocidos: al entrenarse sobre VoxCeleb, puede tener peor rendimiento con hablantes fuera de la distribucion del corpus (acentos, edades, condiciones acusticas no representadas).
- Riesgo de falsos positivos y negativos en entornos ruidosos; no se documentan tasas EER ni umbrales recomendados.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; es necesario citar a Projord, WeSpeaker y VoxCeleb.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni pruebas de produccion publicadas.
- No se publican parametros totales, cuantizaciones ni benchmarks, lo que dificulta estimar rendimiento frente a alternativas.
- La model card no documenta el procedimiento de comparacion de embeddings (umbral, metrica), que debe implementar el consumidor.

## Enlaces

- Hugging Face: https://huggingface.co/projord/voiceprint-resnet34
- Repositorio de Panoram: https://github.com/PROJORD-LLC/panoram
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
- sherpa-onnx (modelos de reconocimiento de locutor): https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-recongition-models
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
