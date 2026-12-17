# speediedan/venngram-qwen3.5-4b

## Resumen

venngram-qwen3.5-4b es un repositorio de documentos de interpretabilidad asociados al checkpoint Qwen/Qwen3.5-4B, publicado por el usuario speediedan bajo la librería venngram. No contiene pesos del modelo: es un conjunto de "address books" (libros de direcciones) cuyas unidades nombran neuronas del checkpoint base, junto con tratamientos (intervenciones) definidas sobre esos conjuntos de unidades. El objetivo es servir de formato de referencia para almacenar y aplicar intervenciones sobre neuronas de un modelo concreto.

El repositorio incluye dos directorios con manifiestos propios: `examples/`, con un address book que contiene un conjunto inline, un conjunto de 1024 unidades en la capa 15 almacenado como sidecar safetensors y un tratamiento sobre ellas (primero `scale`, después `add` con dosis por unidad); y `neuronary/`, con un address book y un tratamiento escritos en el formato de neuronary y traducidos mediante la herramienta venngram-neuronary. El propio autor advierte de que todo el contenido es ilustrativo: las unidades se eligieron para ejercitar los formatos, no proceden de ningún análisis y no tienen efecto conocido sobre el modelo.

Su relevancia es metodológica más que de rendimiento: muestra cómo estructurar documentos de interpretabilidad vinculados a un checkpoint, con manifiestos YAML y sidecars safetensors, en un ecosistema experimental. El modelo base sobre el que se referencia es Qwen3.5-4B, de 4.000 millones de parámetros aproximados y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos; referencia al checkpoint base Qwen/Qwen3.5-4B) |
| Parametros totales | no disponible para este repositorio; el modelo base es Qwen3.5-4B (4B, segun el identificador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el sidecar safetensors almacena 1024 unidades de la capa 15, no pesos cuantizados del modelo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no contiene pesos; documentos YAML (`venngram.yaml`) y sidecar safetensors con las unidades |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica un modelo. Se trata de un conjunto de documentos de interpretabilidad para el checkpoint Qwen/Qwen3.5-4B, gestionados por la librería venngram (experimental, segun el autor). Cada directorio contiene un manifiesto `venngram.yaml` que describe un address book: un conjunto de unidades que nombran neuronas del checkpoint y, opcionalmente, tratamientos aplicables sobre esas unidades.

En `examples/` se incluye un address book con un conjunto inline, un conjunto de 1024 unidades de la capa 15 guardado como sidecar safetensors y un tratamiento compuesto por una operación `scale` seguida de una operación `add` con dosis por unidad. En `neuronary/` se recoge un address book y un tratamiento en el formato de neuronary, traducidos con venngram-neuronary (el script `examples/publish_examples.py` de ese repositorio contiene el código fuente y permite repetir la traducción). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO, porque no hay entrenamiento asociado a este repositorio.

## Capacidades

- Almacenamiento de libros de direcciones (address books) que nombran neuronas de un checkpoint concreto mediante referencias a directorios y manifiestos YAML.
- Definición de tratamientos sobre conjuntos de unidades, con operaciones como `scale` y `add` con dosis por unidad.
- Carga por referencia de documentos, por ejemplo `venngram.store.load("hub-model:speediedan/venngram-qwen3.5-4b/examples:books/illustrative-units.yaml")`.
- Interoperabilidad con el formato de neuronary mediante la herramienta venngram-neuronary.
- Almacenamiento de conjuntos grandes de unidades en sidecars safetensors (1024 unidades en la capa 15 en el ejemplo incluido).
- No es un modelo generativo: no ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües por sí mismo.

## Casos de uso

- Prototipado de formatos de interpretabilidad: usar los documentos de `examples/` como plantilla para definir address books y tratamientos sobre neuronas de un checkpoint antes de construir herramientas propias de análisis.
- Validación de pipelines de carga: comprobar que una implementación de venngram resuelve correctamente referencias a directorios, manifiestos YAML y sidecars safetensors con 1024 unidades de la capa 15.
- Traducción entre formatos: emplear `neuronary/` y venngram-neuronary para verificar la conversión de address books y tratamientos entre el formato de neuronary y el de venngram.
- Documentación de experimentos de intervención: registrar tratamientos (por ejemplo, `scale` seguido de `add` con dosis por unidad) junto al checkpoint al que se aplican, de modo que el experimento sea reproducible por referencia.
- Integración en herramientas de análisis de neuronas: servir como ejemplo de cómo empaquetar conjuntos de unidades en safetensors y describirlos en un manifiesto para que un analizador los consuma.
- Formación y demostración: ilustrar en documentación o talleres la estructura mínima de un repositorio de documentos de interpretabilidad vinculado a un modelo base de 4B con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para este repositorio: no aplica; no contiene pesos del modelo, solo documentos YAML y un sidecar safetensors con 1024 unidades de la capa 15 (tamaño del repo: 0,0 GB).
- GPU recomendadas: no disponible para este repositorio. Para ejecutar el modelo base Qwen/Qwen3.5-4B harían falta los requisitos de ese checkpoint, que no se detallan en la información proporcionada.
- Cabe en GPU de consumo: no disponible (depende del checkpoint base, no de este repositorio).
- Opciones de despliegue: carga mediante la librería venngram (`venngram.store.load`); no se documentan opciones de servicio como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada repositorios comparables de documentos de interpretabilidad para checkpoints de la familia Qwen3.5.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no puede ejecutarse como modelo generativo por sí mismo.
- Todo el contenido es ilustrativo, según el autor: las unidades se eligieron para ejercitar los formatos, no proceden de ningún análisis y no tienen efecto conocido sobre el modelo.
- La librería venngram es experimental, por lo que el formato y la API pueden cambiar sin garantías de estabilidad.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma para estos documentos; cualquier evaluación de ese tipo correspondería al checkpoint base Qwen/Qwen3.5-4B.
- La licencia Apache 2.0 permite uso comercial, pero el contenido no aporta ninguna funcionalidad de producción verificada.
- No hay descargas ni likes registrados y el tamaño del repositorio es de 0,0 GB, lo que sugiere un uso meramente demostrativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/speediedan/venngram-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Librería venngram: https://github.com/speediedan/venngram
- Traductor venngram-neuronary: https://github.com/speediedan/venngram-neuronary
