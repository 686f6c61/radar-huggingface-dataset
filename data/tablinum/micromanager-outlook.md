# tablinum/MicroManager-Outlook

## Resumen

MicroManager-Outlook es un modelo experimental de clasificación tabular publicado por tablinum dentro del proyecto MicroManager (versión 0.2.0rc1). No es un modelo generativo: se trata de un clasificador ridge sobre indicadores de palabras y frases (vector de 206 características que produce cuatro puntuaciones) que decide entre dos estados binarios, Clear u Hold, para políticas de aprobación en el contexto de Microsoft Outlook. El modelo viene acompañado de Router.json, que define el perfil de aplicación, el vocabulario cerrado, las etiquetas de decisión y las entradas de guarda, y se distribuye en formatos ONNX, LiteRT (TFLite) y un GGUF personalizado para su propio lector.

Su relevancia es acotada pero concreta: sirve como motor de decisión local para flujos de automatización de oficina integrados mediante Model Context Protocol (MCP), donde el anfitrión valida vocabulario, unidades, fechas, conflictos de revisión y alcance de aprobación antes de aplicar la política. El modelo no accede al buzón, no envía correos ni crea borradores; solo evalúa evidencia estructurada que le pasa el llamador. Con 824 parámetros según los metadatos del Hub y un tamaño de repositorio de 0,0 GB, el objetivo es la inferencia local en CPU con huella mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador ridge sobre indicadores de palabras y frases (vector de 206 características, 4 puntuaciones de salida) |
| Parametros totales | 824 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada estructurada, no texto libre) |
| Tipos de cuantizacion | No disponible (se distribuyen FP32 ONNX, LiteRT CPU y GGUF personalizado) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite (LiteRT), GGUF personalizado, más Router.json obligatorio |

## Arquitectura y entrenamiento

El modelo es un clasificador ridge lineal compartido por los perfiles de Office del proyecto MicroManager. Cada perfil (Outlook, PowerPoint, Word, Excel) restringe qué estados de aplicación y fuentes de reglas son admisibles, pero todos comparten el mismo modelo base. La entrada es un vector de 206 características construido a partir de indicadores de palabras y frases, y la salida son cuatro puntuaciones cuyo orden está especificado en Router.json. El anfitrión (el cliente MCP) es quien valida el vocabulario cerrado, las unidades, las fechas, los conflictos de revisión y el alcance de aprobación antes de invocar al clasificador.

El entrenamiento se realizó sobre 104 ejemplos sintéticos en inglés de comparadores, por lo que no hay datos reales de empresa en el conjunto de entrenamiento. La evaluación publicada incluye un lote sintético de 96 órdenes de frontera que coincidió con la referencia en los modos JSON, ONNX, LiteRT, GGUF y automático, reutilizando los mismos casos entre modos. En un host Windows Snapdragon, DirectML ejecutó la matriz de comparación ONNX y coincidió en las 156 frases soportadas; la selección automática prefirió la búsqueda en CPU por ser más rápida. No se reclama ningún resultado en NPU ni TPU.

## Capacidades

- Clasificación binaria de políticas Clear u Hold sobre entradas estructuradas.
- Evaluación de políticas de aprobación en el contexto de Outlook, con perfiles que restringen estados de aplicación y fuentes de reglas.
- Verificación opcional de archivos locales EML: cuenta partes y adjuntos, sin acceso a buzón.
- Integración con Model Context Protocol mediante la herramienta `review_policy` con el parámetro `pack` configurado a Outlook.
- Ejecución local en CPU con formatos ONNX Runtime, LiteRT y un lector GGUF propio.
- Selección automática de backend con verificación de hashes antes de cargar datos.
- No soporta generación de texto, razonamiento libre, código, matemáticas, visión, tool calling genérico ni conversación multi-turno.

## Casos de uso

- Revisión de políticas de aprobación en flujos MCP: el modelo recibe el estado de Outlook y evidencia de política verificada de forma independiente, y devuelve Clear u Hold para que el anfitrión aplique la decisión sin que un mensaje citado pueda prevalecer sobre una retirada posterior.
- Preflight de archivos EML locales: el modelo cuenta partes y adjuntos de un EML en disco para alimentar la decisión de política, sin conexión al buzón ni capacidad de envío o creación de borradores.
- Automatización de oficina en entornos aislados: al ejecutarse con `HF_HUB_OFFLINE=1` y `MICROMANAGER_HOME` apuntando a un directorio extraído del ZIP, encaja en despliegues sin salida a Internet donde se requiere inferencia local verificable por hash.
- Validación de evidencias estructuradas en pipelines internos: el anfitrión valida vocabulario cerrado, unidades, fechas y conflictos de revisión antes de llamar al clasificador, por lo que el modelo actúa como última capa de decisión sobre datos ya saneados.
- Comparación de backends en entornos heterogéneos: el mismo lote de casos se evalúa en JSON, ONNX, LiteRT, GGUF y modo automático, lo que permite elegir el backend más rápido en cada host (por ejemplo, CPU lookup frente a DirectML en Snapdragon).
- Prototipado de perfiles de aplicación: al compartir un único clasificador ridge entre los perfiles de Office, se pueden probar restricciones de estado y fuentes de reglas por aplicación sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de evaluación publicados son de consistencia entre backends: un lote sintético de 96 órdenes de frontera coincidió con la referencia en JSON, ONNX, LiteRT, GGUF y modo automático, y en un host Windows Snapdragon con DirectML se coincidió en las 156 frases soportadas. No hay cifras de precisión sobre datos reales de empresa.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es de 824 parámetros y está pensado para ejecución en CPU.
- GPU recomendadas: no se especifican; el único acelerador mencionado en la documentación es DirectML en un host Windows Snapdragon.
- Cabe en cualquier GPU consumer y en CPU de gama baja por el tamaño del modelo, aunque no se publican requisitos mínimos.
- Opciones de despliegue: ONNX Runtime (classifier.onnx), LiteRT CPU (classifier.tflite), lector GGUF propio del proyecto (classifier.gguf) y modo JSON de referencia. No hay soporte de chat ni de llama.cpp.
- Latencia y throughput: no disponibles. La documentación indica que la selección automática prefirió la búsqueda en CPU por ser más rápida que DirectML en el host probado.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores tabulares binarios para políticas de automatización de oficina con integración MCP).

## Limitaciones y advertencias

- Uso restringido a políticas binarias Clear u Hold donde una condición falsa implica el estado opuesto.
- La entrada debe ser datos estructurados; el preflight de archivos no puede inferir significado de negocio.
- Las aprobaciones proporcionadas por el llamador deben verificarse de forma independiente; un mensaje nunca es autoridad por sí mismo.
- El conjunto de entrenamiento es sintético (104 ejemplos en inglés) y no se reclama precisión no asistida en empresas reales.
- Solo soporta inglés; cualquier idioma desconocido requiere interpretación previa por parte del anfitrión.
- No autoriza ediciones automáticas.
- No hay acceso a buzón, envío de correo ni creación de borradores.
- El GGUF distribuido es un tensor personalizado para el lector propio del proyecto; no es compatible con llama.cpp ni con chat.
- La licencia MIT cubre código y parámetros del modelo; el arte y la marca de Tablinum quedan fuera de esa licencia.
- Es una vista previa experimental (0.2.0rc1); la versión estable solo de PowerPoint no incluye revisión de políticas.
- No se han publicado resultados de benchmarks; la ausencia de métricas de precisión en datos reales es un riesgo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/MicroManager-Outlook
- MCP prerelease: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc1
- Office cookbook: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Página de las cinco tarjetas: https://chadstthomas-svg.github.io/MicroManager/office.html
- Descarga ZIP: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/MicroManager-Outlook.zip?download=true
- SHA-256: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/SHA256SUMS
- Router.json: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/Router.json?download=true
- classifier.onnx: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/classifier.onnx?download=true
- classifier.tflite: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/classifier.tflite?download=true
- classifier.gguf: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/classifier.gguf?download=true
- example.json: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/example.json
