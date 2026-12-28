# SZLHOLDINGS/szl-governed-norm

## Resumen

SZLHOLDINGS/szl-governed-norm es un repositorio de Hugging Face publicado por la organizacion SZLHOLDINGS que, segun la propia model card auditada el 21 de diciembre de 2026, no contiene pesos de modelo ni codigo fuente de kernel ejecutable. El repositorio aloja unicamente documentacion, licencia, avisos, recursos graficos y recibos de auditoria: 12 archivos y 645.591 bytes en total. El campo de pipeline aparece como text-generation y la libreria asociada es `kernels`, pero el artefacto no es cargable con `from_pretrained`.

El nombre hace referencia a trabajo que reside en otro lugar: la model card indica que el kernel se publica en el repositorio `kernels/SZLHOLDINGS/szl-governed-norm` y que la fuente de verdad es el repositorio GitHub `szl-holdings/szl-lambda-gate`. Se trata, por tanto, de un puntero o placeholder de tipo "card-only", no de un modelo desplegable.

Su relevancia practica para desarrolladores e investigadores es negativa pero informativa: documenta un caso de repositorio de Hugging Face con metadatos de modelo (tags, licencia, pipeline) que no corresponde a ningun artefacto ejecutable. Es util como ejemplo de verificacion previa antes de integrar cualquier dependencia en un pipeline, y como advertencia sobre la diferencia entre el espacio de nombres de modelos y el de `kernels`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos de modelo; segun la model card, hace referencia a un kernel alojado en `kernels/SZLHOLDINGS/szl-governed-norm`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ninguno (el repositorio no contiene archivos de pesos; solo documentacion y configuracion) |

Datos adicionales del repositorio: ID `SZLHOLDINGS/szl-governed-norm`, autor `SZLHOLDINGS`, libreria declarada `kernels`, tamano del repo 0.0 GB, 0 descargas, 0 likes, creado el 2026-11-26 y actualizado el 2026-12-25. Etiquetas: `szl-holdings`, `szl-kind:card-only`, `szl-audit:2026-12-21`, `license:apache-2.0`, `region:us`.

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras). La model card no describe ningun modelo entrenado: describe un repositorio de documentacion y configuracion.

Lo unico que la model card define tecnicamente es el mecanismo de consumo del artefacto referenciado: la libreria `kernels` (version 0.16 y posteriores) carga kernels exclusivamente desde el repositorio de kernels, mediante `get_kernel("SZLHOLDINGS/szl-governed-norm", version=1, trust_remote_code=True)`, con la dependencia recomendada `kernels>=0.17.2` junto a `torch`. El flujo de publicacion citado es el workflow `hf-kernel-publish` del repositorio `szl-holdings/szl-lambda-gate`, que construye el kernel, lo verifica a traves de `get_kernel` y despues actualiza este puntero. La model card advierte explicitamente de que los commits de este repositorio de modelo no son revisiones del kernel.

La auditoria organizativa citada (auditoria de los 401 repositorios de SZLHOLDINGS, publicada en `SZLHOLDINGS/wave-logs` bajo `mesh/2026-12-21/org-model-audit/`) concluye que en este repositorio no hay nada cargable como modelo ni ejecutable como codigo. La propia model card anade una nota de estado que indica que llamar a `from_pretrained` fallara por ausencia de los archivos de pesos, y pide no interpretarlo como un problema de instalacion.

## Capacidades

- No se documenta ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision: el repositorio no contiene pesos.
- No hay soporte declarado de tool calling ni function calling.
- No hay soporte declarado de agentes ni de razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues; el campo de idiomas figura como no disponible.
- No se declara ningun modo especial (thinking, vision, audio) ni etiquetas think en la model card.
- Lo unico funcionalmente descrito es la referencia a un kernel distribuido por la libreria `kernels` y consumible con `get_kernel`, cuyo contenido y proposito no se detallan en la informacion disponible.

## Casos de uso

- Verificacion previa a la integracion de dependencias: un equipo que detecte este repositorio por sus etiquetas (`text-generation`, Apache 2.0) puede comprobar en la model card que es un placeholder card-only y evitar incluirlo en un pipeline de inferencia.
- Auditoria de catalogos internos: el repositorio sirve como caso documentado de metadatos de modelo que no corresponden a artefactos servibles, util para disenar comprobaciones automaticas que validen la presencia real de pesos antes de aprobar un modelo en un registro corporativo.
- Trazabilidad de cadena de suministro: la referencia explicita al workflow `hf-kernel-publish` y a la auditoria organizativa del 2026-12-21 permite reconstruir como se publican y auditan los artefactos de la organizacion.
- Gestion de incidencias: la model card indica que la via para consultar disponibilidad del modelo es abrir un issue en el repositorio, un caso de uso operativo concreto para equipos que necesiten el artefacto referenciado.
- Formacion sobre el espacio de nombres de `kernels`: el repositorio ilustra que la libreria `kernels` carga desde `kernels/<org>/<nombre>` y no desde el repositorio de modelos, un error frecuente de configuracion en entornos con `trust_remote_code=True`.
- Documentacion de cumplimiento: el repositorio contiene licencia Apache 2.0, avisos y recibos de auditoria, material aprovechable como evidencia de revision en procesos de compliance interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos de modelo, por lo que no existe estimacion de memoria posible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica al no haber artefacto cargable.
- Despliegue: no es desplegable con vLLM, llama.cpp, Ollama ni TGI. La unica via descrita es la carga de un kernel mediante `kernels>=0.17.2` y `torch` con `get_kernel("SZLHOLDINGS/szl-governed-norm", version=1, trust_remote_code=True)`, apuntando al repositorio `kernels/SZLHOLDINGS/szl-governed-norm`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no hay modelos comparables identificados en la informacion proporcionada, ya que el repositorio no contiene un modelo con parametros, contexto o rendimiento medibles. Como referencia estructural, se compara con el propio espacio de kernels al que apunta:

| Aspecto | SZLHOLDINGS/szl-governed-norm (este repo) | kernels/SZLHOLDINGS/szl-governed-norm |
|---|---|---|
| Tipo de artefacto | Placeholder documental (card-only) | Repositorio de kernel referenciado |
| Contiene pesos | No | No indicado en la informacion disponible |
| Licencia | Apache 2.0 | no disponible |
| Formato | Documentacion y configuracion (12 archivos, 645591 bytes) | no disponible |
| Carga via `from_pretrained` | Falla (sin archivos de pesos) | no aplica |
| Carga via `get_kernel` | No | Version 1, con `trust_remote_code=True` |

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo ni codigo ejecutable; `from_pretrained` falla por ausencia de archivos. No debe citarse como modelo ejecutable.
- La model card advierte de que los commits de este repositorio no constituyen revisiones del kernel; la fuente de verdad es `szl-holdings/szl-lambda-gate`.
- Riesgo de confusion en catalogos: las etiquetas `text-generation`, `apache-2.0` y la libreria `kernels` pueden hacer que herramientas de descubrimiento automatico lo seleccionen como modelo.
- Licencia: Apache 2.0 declarada en el repositorio, pero aplicable a los archivos de documentacion existentes; los recursos graficos tienen licencia propia CC BY 4.0 con aviso de marcas registradas. La licencia del kernel referenciado no consta.
- Uso comercial: no puede evaluarse para el modelo mencionado, al no existir artefacto servible en este repositorio.
- La carga via `get_kernel` requiere `trust_remote_code=True`, lo que implica ejecucion de codigo remoto; conviene revisar el repositorio de origen antes de usarlo en entornos de produccion.
- No hay datos de sesgos, alucinacion, idiomas ni contexto, al no haber modelo.
- Fecha de auditoria y estado: auditoria del 2026-12-21, nota card-only anadida el 2026-12-24 segun la model card; el repositorio se actualizo el 2026-12-25, por lo que el estado deberia reverificarse antes de cualquier decision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-governed-norm
- Repositorio de kernel referenciado: https://huggingface.co/kernels/SZLHOLDINGS/szl-governed-norm
- Fuente de verdad (GitHub): https://github.com/szl-holdings/szl-lambda-gate
- Auditoria organizativa (referenciada): SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/`
- Recursos de marca: https://github.com/szl-holdings/szl-brand
- Licencia de los recursos graficos: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/LICENSE
- Aviso de marcas registradas: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
