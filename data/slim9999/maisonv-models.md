# slim9999/maisonv-models

## Resumen

`maisonv-models` es un repositorio de pesos en formato ONNX publicado por el usuario slim9999 que agrupa dos modelos de vision por computador utilizados por la herramienta web maisonv.xyz, orientada a la preparacion de archivos de impresion DTF y DTG directamente en el navegador. No se trata de un modelo de lenguaje ni de un modelo entrenado por el autor: son copias byte a byte de dos modelos de terceros, reempaquetadas para su ejecucion con el proveedor de ejecucion WebGPU de onnxruntime-web.

El primero es BiRefNet lite, un modelo de eliminacion de fondo (segmentacion de primer plano) con entrada fija de 1024x1024 y salida de logits. El segundo es Real-ESRGAN x4plus, una red RRDBNet de 23 bloques para superresolucion 4x. Ambos se distribuyen en precision fp16 para reducir el peso y aprovechar la aceleracion GPU en el navegador.

La relevancia del repositorio es practica: permite que una aplicacion web de procesado de imagen funcione sin enviar las imagenes a un servidor, manteniendo la privacidad del usuario y evitando la dependencia de repositorios ajenos. No incluye modelos generativos de texto, por lo que las secciones de capacidades linguisticas, tool calling o agentes no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet lite (segmentacion de primer plano) y Real-ESRGAN x4plus (RRDBNet, 23 bloques, superresolucion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | fp16 (ONNX) |
| Idiomas soportados | no aplica (procesado de imagen) |
| Licencia | MIT (BiRefNet) y BSD-3-Clause (Real-ESRGAN); el repositorio declara `mit-and-bsd-3-clause` |
| Formato de pesos | ONNX (fp16) |
| Tamano del repositorio | 0,2 GB |
| Entrada BiRefNet | `input_image` [1, 3, 1024, 1024] |
| Salida BiRefNet | `output_image` (logits) |
| Entrada Real-ESRGAN | `input` [batch, 3, altura, anchura], rango 0-1 |
| Salida Real-ESRGAN | `output` a 4x de resolucion |
| Runtime objetivo | onnxruntime-web con proveedor WebGPU |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: redistribuye pesos ya entrenados. BiRefNet lite es una variante ligera del modelo BiRefNet de ZhengPeng7, disenado para segmentacion dicotomica de alta resolucion (separacion de primer plano y fondo). La version incluida ha sido reconstruida en fp16 para ejecutarse sobre el proveedor WebGPU de onnxruntime-web, con una entrada fija de 1024x1024 y salida en forma de logits que requieren una etapa de post-proceso (por ejemplo, sigmoide y umbral) para obtener la mascara binaria.

Real-ESRGAN x4plus es una red generativa adversaria basada en la arquitectura RRDBNet con 23 bloques residuales densos, entrenada para superresolucion de imagenes reales con degradaciones complejas. La version del repositorio es un ONNX fp16 que acepta lotes de imagenes normalizadas en el rango 0-1 y devuelve la salida ampliada 4x. No se dispone de informacion sobre el numero de tokens, composicion del dataset ni procesos de RLHF/DPO, ya que no son modelos de lenguaje ni el autor documenta esos detalles.

## Capacidades

- Eliminacion de fondo: genera una mascara de primer plano a partir de una imagen de entrada de 1024x1024 mediante BiRefNet lite.
- Superresolucion 4x: amplia imagenes manteniendo detalle mediante Real-ESRGAN x4plus (RRDBNet de 23 bloques).
- Ejecucion en navegador: ambos modelos estan preparados para onnxruntime-web con WebGPU, sin envio de datos a servidor.
- Procesado por lotes: Real-ESRGAN acepta entradas con dimension de batch variable.
- Integracion en pipelines de preparacion de impresion: pensados para flujos DTF y DTG.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Preparacion de archivos DTF/DTG en el navegador: el usuario sube una imagen, BiRefNet elimina el fondo y Real-ESRGAN la amplia 4x antes de exportar, todo sin salir del dispositivo.
- Herramientas de diseno grafico web: integracion de la eliminacion de fondo como paso previo a la composicion de capas en un editor canvas.
- Superresolucion de imagenes para impresion textil: ampliacion de originales de baja resolucion para alcanzar la densidad necesaria en impresion.
- Aplicaciones de privacidad estricta: procesado de imagenes sensibles (retratos, documentos) que no pueden enviarse a servidores externos.
- Prototipado rapido de pipelines de vision: uso de los ONNX como base para experimentar con onnxruntime-web y WebGPU sin depender de repositorios de terceros.
- Automatizacion de catalogos de producto: eliminacion de fondo y ampliacion de fotos de producto en lote desde una interfaz web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; al ejecutarse en el navegador, el consumo depende de la GPU del cliente y del backend WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (por ejemplo, integradas recientes y dedicadas de gama media y alta); no se especifican modelos concretos.
- Cabe en GPU de consumo: si, al estar disenado para WebGPU en el navegador; el repositorio ocupa 0,2 GB en total.
- Opciones de despliegue: onnxruntime-web con WebGPU; tambien puede ejecutarse con otros runtimes ONNX (onnxruntime nativo, etc.) aunque no es el objetivo documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maisonv-models (BiRefNet lite + Real-ESRGAN x4plus) | Eliminacion de fondo y superresolucion 4x | no disponible | no aplica | MIT + BSD-3-Clause | ONNX fp16 en este repositorio |
| BiRefNet original (ZhengPeng7) | Eliminacion de fondo | no disponible | no aplica | MIT | Repositorio original en GitHub |
| Real-ESRGAN original (xinntao) | Superresolucion | no disponible | no aplica | BSD-3-Clause | Repositorio original en GitHub |
| runes/birefnet-lite-webgpu | Eliminacion de fondo en WebGPU | no disponible | no aplica | MIT | Repositorio fuente en Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- BiRefNet lite tiene entrada fija de 1024x1024; imagenes de otras dimensiones requieren redimensionado previo.
- La salida de BiRefNet son logits; es necesario aplicar sigmoide y umbral para obtener la mascara.
- Real-ESRGAN puede introducir artefactos o alucinacion de detalle en imagenes muy degradadas.
- El rendimiento depende del soporte WebGPU del navegador del cliente; en equipos sin WebGPU puede no funcionar o ser muy lento.
- La licencia del repositorio combina MIT (BiRefNet) y BSD-3-Clause (Real-ESRGAN); el uso comercial esta permitido bajo esas condiciones, pero conviene revisar los textos completos en LICENSE.
- El repositorio no documenta versiones, parametros exactos ni metricas de calidad; la trazabilidad depende de los SHA-256 incluidos en la model card.
- No se especifican idiomas ni sesgos porque no aplica a modelos de vision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/slim9999/maisonv-models
- Herramienta maisonv.xyz: https://maisonv.xyz
- Fuente BiRefNet lite WebGPU: https://huggingface.co/runes/birefnet-lite-webgpu
- BiRefNet original: https://github.com/ZhengPeng7/BiRefNet
- Fuente Real-ESRGAN x4plus: https://huggingface.co/skillsafe-ai/realesrgan-x4plus
- Real-ESRGAN original: https://github.com/xinntao/Real-ESRGAN
