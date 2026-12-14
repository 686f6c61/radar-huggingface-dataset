# SZLHOLDINGS/szl-router

## Resumen

szl-router es un repositorio publicado en Hugging Face por la organizacion SZLHOLDINGS que, segun su propia model card, no contiene pesos de modelo. Se trata de un puntero espejo ("mirror pointer") al repositorio de GitHub `szl-holdings/szl-router`, descrito por el autor como una "SZL estate alignment pass C". La fuente de verdad declarada es el repositorio de GitHub, y el espacio en Hugging Face funciona unicamente como stub de descubrimiento y alineacion.

Por tanto, no estamos ante un modelo de lenguaje entrenado con pesos publicados, sino ante un artefacto de indexacion. La informacion disponible no incluye arquitectura, numero de parametros, longitud de contexto, datos de entrenamiento ni resultados de evaluacion, y el autor indica explicitamente que no se han subido pesos.

La relevancia de esta ficha es, por tanto, limitada: sirve para documentar que el repositorio existe, que no es desplegable y que cualquier evaluacion tecnica del modelo (si existe) debe hacerse contra el codigo del repositorio de GitHub referenciado, no contra este espacio de Hugging Face. Todos los campos tecnicos que siguen se marcan como no disponibles salvo que se indique lo contrario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el autor indica que no se han subido pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card ni en los metadatos del repositorio de Hugging Face. El unico dato tecnico disponible es que el repositorio se describe como un puntero espejo a un repositorio de GitHub, sin pesos adjuntos.

Tampoco hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. Cualquier detalle de este tipo deberia consultarse en el repositorio `szl-holdings/szl-router` de GitHub, que el autor declara como fuente de verdad, pero dicho contenido no forma parte de la informacion proporcionada.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo o matematicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan capacidades especiales (modo thinking, vision, audio u otras).
- El unico comportamiento verificable del repositorio es actuar como puntero de descubrimiento hacia el repositorio de GitHub referenciado.

## Casos de uso

- Localizacion del codigo fuente: dado que el espacio de Hugging Face actua como espejo, se puede usar para redirigir a desarrolladores hacia el repositorio `szl-holdings/szl-router` en GitHub, donde reside la implementacion.
- Trazabilidad de artefactos internos: en un entorno corporativo como el que sugiere la organizacion SZLHOLDINGS, el stub puede servir para registrar que existe una "alignment pass C" del estado del sistema SZL y enlazarla con su origen.
- Inventario de repositorios: util para herramientas de catalogacion que rastrean espacios de Hugging Face y necesitan distinguir stubs sin pesos de modelos desplegables.
- Documentacion de gobernanza: el aviso explicito de "no weights uploaded" permite a los equipos de cumplimiento descartar rapidamente este repositorio como fuente de modelos para produccion.
- Verificacion de disponibilidad: comprobar si en el futuro el autor sube pesos o actualiza el puntero, ya que la fecha de actualizacion registrada es la misma que la de creacion.
- Enlace en pipelines de descubrimiento: integrar el identificador `SZLHOLDINGS/szl-router` en buscadores internos que resuelvan alias de modelos hacia sus repositorios canonicos.

No se puede recomendar su uso para inferencia, generacion de codigo, atencion al cliente ni ninguna tarea de modelado, porque no hay pesos ni documentacion tecnica que lo respalden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos publicados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables, ya que no hay artefactos de modelo en este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque el repositorio no publica pesos ni especificaciones tecnicas que permitan situarlo en una categoria (tamano, tarea o arquitectura).

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar ni ejecutar ningun modelo desde este espacio de Hugging Face.
- La licencia no esta declarada, por lo que no se puede asumir ningun permiso de uso comercial ni de redistribucion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma, al no existir un modelo evaluable.
- El autor declara que la fuente de verdad es el repositorio de GitHub; cualquier discrepancia entre ambos debe resolverse a favor de GitHub.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las fechas de creacion y actualizacion coinciden (2026-12-14), lo que sugiere que no ha recibido mantenimiento posterior.
- No debe incluirse en pipelines de produccion como dependencia de modelo sin verificar antes el contenido real del repositorio de GitHub.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-router
- Repositorio de GitHub referenciado por el autor: https://github.com/szl-holdings/szl-router
