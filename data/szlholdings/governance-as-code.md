# SZLHOLDINGS/governance-as-code

## Resumen

`SZLHOLDINGS/governance-as-code` es un repositorio alojado en Hugging Face por la organizacion SZLHOLDINGS que, segun su propia model card, no contiene pesos de modelo. Se trata de un "mirror pointer" o stub de descubribilidad que apunta al repositorio de GitHub `szl-holdings/governance-as-code`, el cual se declara como fuente de verdad. Por tanto, no es un modelo de IA entrenado, sino un artefacto de gobernanza y alineacion dentro de lo que el autor denomina "SZL estate alignment pass C".

La relevancia de esta ficha es fundamentalmente negativa: sirve para documentar que el identificador existe en Hugging Face, que su licencia declarada es Apache 2.0 y que no hay ningun tipo de pesos, tokenizador, configuracion o dataset publicado en el repositorio. Cualquier evaluacion tecnica del modelo como tal es imposible con la informacion disponible.

Dado que no se han subido pesos ni se describe arquitectura, tamano o contexto, todos los apartados tecnicos de esta ficha se marcan como "no disponible". El unico dato verificable es la licencia (Apache 2.0), la fecha de creacion (14 de diciembre de 2026) y la fecha de actualizacion (14 de diciembre de 2026), asi como la existencia de un indice de estate enlazado en el dataset `SZLHOLDINGS/commander-bridge`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (la model card indica explicitamente "No weights uploaded") |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras). La model card describe el repositorio como un "mirror pointer" a un repositorio de GitHub y como un "discoverability/alignment stub", sin ningun artefacto de modelo asociado.

El unico elemento estructural mencionado es un "estate governance scorecard" que, segun el autor, puntua el activo. No se proporcionan detalles sobre como se calcula esa puntuacion ni sobre que activos incluye el estate.

## Capacidades

- No se puede confirmar ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision, ya que no hay pesos ni model card funcional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Verificacion de disponibilidad de un identificador de Hugging Face: util para comprobar que el repositorio existe y que no contiene pesos antes de intentar descargarlo en un pipeline automatizado.
- Auditoria de licencias: permite confirmar que el stub declara Apache 2.0, aunque sin pesos no hay obligaciones de atribucion sobre artefactos de modelo.
- Trazabilidad de gobernanza interna: un equipo que siga el "SZL estate" puede usar este repositorio como punto de entrada documentado hacia el repositorio de GitHub de referencia.
- Deteccion de repositorios senuelo o stubs en catalogos de modelos: util para filtrar automaticamente repositorios sin artefactos antes de indexarlos en un registro interno.
- Enlace en documentacion de arquitectura: sirve como referencia cruzada entre Hugging Face y GitHub en diagramas de gobernanza de una organizacion.
- Prueba de conectividad y permisos: permite validar el acceso a la organizacion SZLHOLDINGS en Hugging Face sin descargar gigabytes de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no existir pesos ni model card funcional, no es posible ejecutar ninguna evaluacion (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables, no hay artefactos de modelo que servir.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No existe una categoria funcional de "modelo" a la que comparar este repositorio, ya que se trata de un stub de gobernanza sin pesos. Cualquier comparacion con modelos de lenguaje, de vision u otros seria enganosa.

## Limitaciones y advertencias

- El repositorio no contiene pesos, tokenizador, configuracion ni dataset: no es un modelo utilizable para inferencia.
- La model card indica explicitamente que la fuente de verdad es el repositorio de GitHub `szl-holdings/governance-as-code`; el contenido de Hugging Face puede quedar desactualizado respecto a este.
- La licencia Apache 2.0 se declara sobre el stub, pero no hay artefactos de modelo sobre los que ejercer derechos de uso, modificacion o redistribucion.
- No hay informacion sobre sesgos, alucinacion, limitaciones de contexto o idioma, porque no hay modelo.
- El campo de idiomas no esta disponible y el pipeline no esta definido; cualquier integracion automatica que espere un modelo fallara.
- La fecha de creacion (diciembre de 2026) es posterior a la fecha actual en la mayoria de entornos de referencia; conviene verificar la coherencia temporal del identificador antes de usarlo en produccion.
- No se debe citar este repositorio como evidencia de la existencia de un modelo `governance-as-code` entrenado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/governance-as-code
- Repositorio fuente en GitHub: https://github.com/szl-holdings/governance-as-code
- Organizacion en GitHub: https://github.com/szl-holdings
- Indice de estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
