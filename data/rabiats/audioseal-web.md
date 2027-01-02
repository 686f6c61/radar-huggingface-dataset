# RabiatS/audioseal-web

## Resumen

AudioSeal-web es una exportacion a ONNX del modelo AudioSeal de Meta FAIR, preparada para ejecutarse en el navegador mediante transformers.js. No es un modelo nuevo: es una copia recortada de los ficheros de `DarumaHQ/audioseal-onnx` (commit `55477a4c93a98fd9c38f59173d506c7e9a803589`) limitada a los artefactos que carga la demo web de rabiatsadiq.com/lab/audioseal, con el objetivo de que la pagina no dependa de un repositorio externo que pueda cambiar o desaparecer.

AudioSeal resuelve el problema del marcado y la deteccion de audio generado por IA: inserta una marca de agua imperceptible en una senal de audio (proceso audio-to-audio) y permite detectar despues si un audio la contiene, localizando los segmentos marcados. Es relevante porque ofrece una via de trazabilidad para contenido sintetico en un contexto de creciente preocupacion por la desinformacion y la atribucion de audio.

El modelo base es AudioSeal de 16 bits de Meta FAIR, con pesos sin modificar y licencia MIT. El repositorio ocupa aproximadamente 0,1 GB y su unica finalidad declarada es el despliegue cliente en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AudioSeal (generador/embedder y detector); exportado a ONNX para transformers.js |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene ficheros ONNX; cuantizacion concreta no declarada) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | ONNX (para transformers.js); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

AudioSeal es un modelo de marcas de agua para audio desarrollado por Robin San Roman y su equipo en Meta FAIR. Su diseno combina un generador que inserta la marca de agua de forma imperceptible en la forma de onda y un detector que la identifica e incluso localiza temporalmente. La variante utilizada aqui es la de 16 bits, y el repositorio `RabiatS/audioseal-web` no aporta pesos nuevos: reempaqueta la exportacion ONNX del modelo para su carga en el navegador.

No se han proporcionado en la informacion disponible detalles sobre el conjunto de datos de entrenamiento, el numero de tokens o muestras, ni sobre procesos de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales en esta ficha, mas alla de la conversion a ONNX y la integracion con transformers.js para ejecucion en cliente.

## Capacidades

- Marcado de agua (watermarking) de audio: inserccion imperceptible de una senal de marca de agua mediante el pipeline audio-to-audio.
- Deteccion de marcas de agua: identificacion de si un audio contiene la marca y localizacion de los segmentos marcados.
- Ejecucion en el navegador: los ficheros ONNX estan preparados para transformadores en cliente con transformers.js, sin necesidad de backend.
- Procesado de audio como senal, no como texto: no se documentan capacidades de generacion de texto, razonamiento, codigo o vision.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica ni se documentan; el modelo trabaja sobre audio, no sobre texto.

## Casos de uso

- Trazabilidad de contenido sintetico en una web: insertar la marca de agua en audios generados por IA desde una pagina que ejecuta el modelo en cliente con transformers.js, de modo que la atribucion viaje con el fichero.
- Verificacion en linea de audios sospechosos: el detector permite comprobar en el navegador si un audio recibido contiene la marca, sin enviar el fichero a un servidor, lo que resulta adecuado por privacidad y por agilidad de analisis.
- Demostraciones interactivas de watermarking: una demo web puede cargar los ficheros ONNX directamente y mostrar el efecto de marcar y detectar un audio en tiempo real.
- Analisis de segmentos en audios largos: la capacidad de localizacion del detector facilita identificar que tramos de una grabacion incorporan la marca, util en revisiones de publicaciones.
- Integracion en herramientas de publicacion: cualquier editor web puede usar el modelo como paso previo o posterior a la exportacion de audio para asegurar que los contenidos sinteticos van marcados.
- Auditoria offline en cliente: al no requerir backend, sirve en entornos con restricciones de red o de tratamiento de datos, siempre que el navegador soporte ONNX/transformers.js.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa aproximadamente 0,1 GB en disco; el consumo exacto en memoria durante la inferencia no se detalla.
- GPU recomendadas: el modelo esta pensado para ejecutarse en el navegador con transformers.js; no se especifican GPU de servidor.
- Cabida en GPU consumer: al ser una exportacion ONNX ligera para cliente, previsiblemente cabe en equipos de consumo, aunque no se dispone de cifras verificadas de VRAM o de requisitos minimos.
- Opciones de despliegue: transformers.js (navegador) es la via principal; los ficheros ONNX tambien pueden usarse con runtimes ONNX en otros entornos, aunque no se documenta una configuracion concreta para vLLM, llama.cpp o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RabiatS/audioseal-web | Watermarking de audio (ONNX, transformers.js) | no disponible | no disponible | MIT | Hugging Face |
| facebook/audioseal | Watermarking de audio (modelo base) | no disponible | no disponible | MIT | Hugging Face |
| DarumaHQ/audioseal-onnx | Exportacion ONNX del modelo base | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base y a la exportacion de la que deriva, ya que no se han proporcionado modelos comparables de la misma tarea con datos verificados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; sin embargo, la deteccion de marcas puede producir falsos positivos o falsos negativos, y no se han dado metricas al respecto.
- Limitaciones de contexto e idioma: no aplica, al trabajar sobre audio; no se documentan limites de duracion de audio soportada.
- Restricciones de licencia: licencia MIT tanto en el modelo base como en este repositorio; se permite uso comercial con la atribucion correspondiente.
- Caveat importante: el repositorio es una copia de conveniencia para una demo web concreta, recortada respecto a `DarumaHQ/audioseal-onnx`; para uso en produccion conviene referenciar el repositorio original o el modelo base, y verificar que los ficheros recortados cubren las necesidades del caso.
- No se garantiza mantenimiento: el autor no declara soporte continuado ni actualizaciones del repo.

## Enlaces

- Hugging Face: https://huggingface.co/RabiatS/audioseal-web
- Modelo base: https://huggingface.co/facebook/audioseal
- Exportacion ONNX de referencia: https://huggingface.co/DarumaHQ/audioseal-onnx
- Repositorio original de AudioSeal (Meta): https://github.com/facebookresearch/audioseal
- Demo en navegador: https://www.rabiatsadiq.com/lab/audioseal/
