# SZLHOLDINGS/governed-norm-holo

## Resumen

`governed-norm-holo` es un repositorio de Hugging Face publicado por la organizacion SZLHOLDINGS que, segun su propia model card, no contiene pesos de ningun modelo. Se trata de un "mirror pointer" o stub de descubrimiento que apunta a un repositorio de GitHub (`szl-holdings/governed-norm-holo`), descrito como un "estate alignment pass C" dentro de lo que el autor denomina "SZL estate". La fuente de verdad declarada es el repositorio de GitHub, no el espacio de Hugging Face.

El repositorio no proporciona informacion sobre arquitectura, tamano de parametros, longitud de contexto, datos de entrenamiento ni capacidades. La model card se limita a una declaracion de licencia Apache 2.0, una nota de gobierno ("governance stamp") que enlaza a un dataset indice (`SZLHOLDINGS/commander-bridge`) y la afirmacion explicita de que no se han subido pesos ("No weights uploaded").

Por tanto, no es posible evaluar este artefacto como modelo de IA: no hay artefactos de inferencia, no hay pipeline declarado, no hay idiomas declarados y no hay benchmarks. Cualquier uso en produccion requeriria acudir al repositorio de GitHub referenciado, cuyo contenido no forma parte de la informacion proporcionada.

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
| Formato de pesos | no disponible (la model card indica "No weights uploaded") |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura. La model card no menciona transformer, MoE, SSM ni ninguna otra familia de modelos, y tampoco describe datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. El unico contenido tecnico es la declaracion de que el repositorio de Hugging Face actua como puntero espejo de un repositorio de GitHub y que la fuente de verdad es dicho repositorio.

El termino "governed-norm-holo" y las referencias a un "estate governance scorecard" sugieren un artefacto de gobierno o documentacion interna de la organizacion, no un modelo entrenado. No se debe interpretar como un checkpoint utilizable.

## Capacidades

- No se documenta ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues (el campo de idiomas no esta disponible).
- No se documentan capacidades especiales como modo de razonamiento, vision o audio.
- El repositorio no incluye pesos, por lo que no es ejecutable mediante ninguna libreria de inferencia.

## Casos de uso

- No aplica: al no contener pesos ni pipeline de inferencia, el repositorio no puede emplearse para generar texto, clasificar, resumir ni ninguna otra tarea de ML.
- Trazabilidad documental: podria usarse como registro de que existe un proyecto llamado `governed-norm-holo` en GitHub, consultando el enlace de la model card.
- Descubrimiento interno: dentro de la organizacion SZLHOLDINGS, el stub podria servir para localizar el repositorio fuente a traves del indice `commander-bridge`.
- Auditoria de licencia: permite verificar que el artefacto declara licencia Apache 2.0, aunque sin pesos no hay nada que licenciar en este espacio.
- Ningun caso de uso de inferencia, despliegue o integracion en produccion es viable con este repositorio.
- Cualquier evaluacion real requeriria inspeccionar el repositorio de GitHub referenciado, fuera del alcance de esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables, no hay artefactos de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se puede establecer una comparativa con modelos de la misma categoria porque no se conoce la categoria del artefacto ni existe un modelo subyacente con parametros, contexto o rendimiento declarados.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la model card afirma explicitamente "No weights uploaded". No es un modelo ejecutable.
- La fuente de verdad declarada es un repositorio de GitHub externo; la ficha de Hugging Face es solo un puntero de descubrimiento.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o de idioma porque no hay modelo que evaluar.
- La licencia Apache 2.0 se declara a nivel de repositorio, pero al no haber artefactos no queda claro que se licencia exactamente; conviene verificar en el repositorio fuente.
- El campo de idiomas no esta disponible y el pipeline no esta declarado, lo que impide cualquier validacion automatica de capacidades.
- No debe citarse como modelo en evaluaciones comparativas ni incluirse en pipelines de produccion sin verificar primero el contenido del repositorio de GitHub referenciado.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/governed-norm-holo
- Repositorio fuente en GitHub: https://github.com/szl-holdings/governed-norm-holo
- Organizacion en GitHub: https://github.com/szl-holdings
- Dataset indice (estate index): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
