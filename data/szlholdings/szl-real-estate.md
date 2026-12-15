# SZLHOLDINGS/szl-real-estate

## Resumen

`SZLHOLDINGS/szl-real-estate` es un repositorio de Hugging Face que, segun su propia model card, funciona unicamente como puntero o "stub" de descubrimiento hacia el repositorio de GitHub `szl-holdings/szl-real-estate`. La model card indica explicitamente que no se han subido pesos ("No weights uploaded") y que la fuente de verdad permanece en GitHub, por lo que no se trata de un modelo de lenguaje desplegable en el sentido habitual.

El repositorio pertenece a la organizacion SZLHOLDINGS y se enmarca en lo que el autor denomina "SZL estate alignment pass C", con una referencia a un indice de gobernanza alojado en el dataset `SZLHOLDINGS/commander-bridge`. No se proporciona informacion sobre arquitectura, tamano, datos de entrenamiento ni capacidades del supuesto modelo.

Dado que no existen pesos, configuracion ni documentacion tecnica asociada, esta ficha documenta la ausencia de datos tecnicos verificables y advierte de que el artefacto no es utilizable para inferencia. Cualquier evaluacion de capacidades o rendimiento queda fuera del alcance de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (la model card indica que no se han subido pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card ni en los metadatos del repositorio. El unico contenido tecnico relevante es la declaracion de que el repositorio actua como espejo de un proyecto alojado en GitHub y que no contiene pesos.

Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La referencia a "estate alignment pass C" y a un "governance scorecard" corresponde a un sistema de gobernanza interno del autor, no a un proceso de alineacion de modelos de lenguaje, y no aporta informacion tecnica sobre entrenamiento.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se menciona soporte de tool calling ni de function calling.
- No se menciona soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan capacidades especiales como modo de razonamiento extendido, vision o audio.
- El repositorio no contiene pesos ni artefactos ejecutables, por lo que no es posible ejecutar inferencia con el.

## Casos de uso

- Localizacion del codigo fuente: el unico uso practico documentado es redirigir a los desarrolladores al repositorio de GitHub `szl-holdings/szl-real-estate`, que la model card identifica como fuente de verdad.
- Trazabilidad de gobernanza: el repositorio puede servir para consultar el indice de gobernanza del autor en el dataset `SZLHOLDINGS/commander-bridge`, aunque no se detalla su contenido.
- Descubrimiento dentro del ecosistema Hugging Face: permite localizar el proyecto desde el buscador de Hugging Face enlazando con el repositorio de GitHub.
- No es adecuado para generacion de texto, atencion al cliente, generacion de codigo, analisis de datos ni ninguna tarea de inferencia, al no existir pesos ni configuracion.
- No es adecuado para integracion en pipelines de CI/CD como componente de modelo, ya que no hay artefacto ejecutable.
- No es adecuado para evaluacion comparativa de rendimiento, al no existir datos de benchmarks ni pesos que evaluar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos ni arquitectura documentada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables, ya que el repositorio no contiene pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. Al no tratarse de un modelo con pesos ni arquitectura documentada, no existe una categoria tecnica comparable con otros modelos de lenguaje. La unica comparacion posible es con otros repositorios "stub" de descubrimiento, para los cuales no se dispone de datos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni configuracion, por lo que no puede ejecutarse ni evaluarse como modelo.
- La model card indica explicitamente "No weights uploaded" y describe el repositorio como un "discoverability/alignment stub".
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma, al no existir un modelo subyacente documentado.
- La licencia declarada es apache-2.0, pero su aplicabilidad a un artefacto sin pesos ni codigo en el repositorio es ambigua; el codigo real reside en GitHub y su licencia no se detalla en la informacion disponible.
- La referencia a "estate governance scorecard" y a "measured truth" no constituye una validacion tecnica del modelo y no debe interpretarse como evidencia de calidad.
- Para produccion, este repositorio no debe utilizarse como dependencia de modelo; cualquier uso requeriria consultar el repositorio de GitHub y verificar si contiene artefactos ejecutables.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-real-estate
- Repositorio de GitHub (fuente de verdad segun la model card): https://github.com/szl-holdings/szl-real-estate
- Organizacion en GitHub: https://github.com/szl-holdings
- Dataset de indice de gobernanza: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
