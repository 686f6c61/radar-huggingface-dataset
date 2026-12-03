# sawansri/inkling2-loom-candidates

## Resumen

inkling2-loom-candidates es un repositorio experimental publicado por el usuario sawansri en Hugging Face. No se trata de un modelo de lenguaje entrenado, sino de un conjunto de builds candidatas (candidates) del paquete `loom-fun/unsloth-Inkling-2-Mini-loom`, generadas para pruebas de integracion continua (CI). El propio autor indica explicitamente en la model card que el material "no es para uso" y remite al paquete real.

El repositorio se organiza en ramas con prefijo `exp-<name>`, y cada una contiene unicamente programas, un fichero `model.json` con su lock, un `llm_config.json`, el tokenizer y ficheros pequenos de metadatos. Los pesos no se alojan en este repositorio: se resuelven desde los origenes upstream publicados. Por tanto, no existe aqui un conjunto de pesos propio que pueda descargarse y ejecutarse de forma autonoma.

Su relevancia es, por tanto, de caracter infraestructural y de validacion, no de modelado. Resulta util para entender como se empaqueta y distribuye un modelo basado en la libreria `hrx-loom`, pero no constituye una opcion valida para inferencia en produccion ni para evaluacion de capacidades. Cualquier interesado en el modelo subyacente deberia acudir al repositorio upstream citado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de artefactos de empaquetado, no de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (los pesos se resuelven desde origenes upstream; el repo contiene `model.json`, `llm_config.json` y tokenizer) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura de red ni sobre proceso de entrenamiento en la informacion proporcionada. El repositorio no contiene pesos propios: cada rama `exp-<name>` incluye programas, `model.json` con su fichero de lock, `llm_config.json`, tokenizer y metadatos menores, mientras que los pesos se resuelven dinamicamente desde los origenes upstream publicados del paquete `loom-fun/unsloth-Inkling-2-Mini-loom`.

La unica innovacion tecnica observable es el propio mecanismo de empaquetado: un formato basado en la libreria `hrx-loom` que separa la definicion del modelo y su configuracion de los pesos, permitiendo builds ligeras y reproducibles mediante ficheros de lock. Este patron es habitual en pipelines de CI que necesitan validar la resolucion de dependencias y la coherencia de configuracion sin duplicar gigabytes de pesos.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas o vision en la informacion disponible.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan capacidades especiales (modo thinking, vision, audio).
- La unica funcionalidad descrita es servir como artefacto de prueba para CI del paquete upstream.

## Casos de uso

- Validacion de pipelines de CI: el repositorio permite comprobar que la resolucion de dependencias, los ficheros de lock y la configuracion del paquete `loom-fun/unsloth-Inkling-2-Mini-loom` son coherentes antes de publicar una version, sin necesidad de descargar los pesos.
- Pruebas de empaquetado con `hrx-loom`: sirve para verificar que la libreria interpreta correctamente `model.json`, `llm_config.json` y el tokenizer en cada rama `exp-<name>`.
- Reproducibilidad de builds: los ficheros de lock permiten fijar exactamente que origenes upstream se resuelven en cada candidata, lo que facilita auditorias de que version de pesos se estaba probando.
- Referencia de estructura para publicadores: otros equipos que quieran distribuir modelos con resolucion remota de pesos pueden usar este repositorio como ejemplo de organizacion por ramas y metadatos minimos.
- Formacion interna: util como material didactico para explicar la separacion entre definicion de modelo, configuracion y pesos en un pipeline de publicacion.
- Depuracion de incidencias de descarga: al aislar los metadatos de los pesos, ayuda a distinguir si un fallo proviene de la configuracion o del origen upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que el repositorio no contiene pesos ejecutables.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la libreria asociada es `hrx-loom`, sin documentacion de servidores de inferencia en la informacion proporcionada.
- Latencia y throughput: no disponible.
- Espacio en disco: el repositorio ocupa 4.1 GB, correspondiente a metadatos, tokenizer y artefactos de las ramas, no a pesos del modelo.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de lenguaje sino un contenedor de builds experimentales, por lo que no existe una categoria de modelos comparables en terminos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El autor declara explicitamente que el contenido "no es para uso" y remite al paquete real; no debe desplegarse en produccion.
- No contiene pesos propios: depende de la resolucion de origenes upstream, de modo que su funcionamiento esta supeditado a la disponibilidad de esos origenes.
- Ausencia total de documentacion sobre arquitectura, entrenamiento, idiomas y capacidades, lo que impide cualquier evaluacion de calidad.
- Sin datos de benchmarks ni de evaluacion de sesgos; no es posible valorar riesgo de alucinacion porque no se ha definido un comportamiento de inferencia.
- La licencia MIT se aplica al repositorio, pero las condiciones de los pesos upstream pueden diferir y deben verificarse en `loom-fun/unsloth-Inkling-2-Mini-loom`.
- El repositorio tiene 0 likes y 246 descargas, lo que sugiere un uso muy limitado y poca validacion por parte de la comunidad.
- El campo pipeline no esta disponible, por lo que no se puede confirmar la tarea para la que fue pensado el paquete subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sawansri/inkling2-loom-candidates
- Paquete upstream citado: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
