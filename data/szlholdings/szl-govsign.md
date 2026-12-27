# SZLHOLDINGS/szl-govsign

## Resumen

`SZLHOLDINGS/szl-govsign` es un repositorio de Hugging Face publicado por la organizacion SZLHOLDINGS (licencia Apache-2.0) que, segun su propia model card auditada el 21 de diciembre de 2026, no contiene pesos de modelo ni codigo ejecutable: el listado completo son 12 ficheros y 634 368 bytes de model card, licencia, avisos, assets y "receipts". La propia organizacion lo clasifica mediante la etiqueta `szl-kind:card-only` y advierte de que llamar a `from_pretrained` fallara porque faltan los ficheros de pesos.

El nombre apunta a trabajo adicional que, segun la model card, vive en otro lugar: existe un puntero al repositorio de kernels `kernels/SZLHOLDINGS/szl-govsign` (cargable con la libreria `kernels` >= 0.16 mediante `get_kernel`) y un repositorio de codigo en GitHub, `szl-holdings/szl-govsign`, que actua como fuente de verdad. El propio aviso indica que los commits de este repositorio de modelo no son revisiones del kernel.

Su relevancia actual no es tecnica sino de evaluacion: es un ejemplo claro de un artefacto que aparece indexado como `text-generation` con identificador de modelo pero que no es ejecutable, por lo que cualquier evaluacion de modelos debe comprobar el contenido del repositorio antes de citarlo como modelo desplegable. No se dispone de datos de arquitectura, parametros, contexto ni entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de solo documentacion; sin pesos ni codigo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (la documentacion de la pagina; el artefacto de marca Orbit v2 se declara CC BY 4.0) |
| Formato de pesos | no disponible (no hay pesos publicados; el repo contiene 12 ficheros y 634 368 bytes de documentacion, assets y receipts) |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO. La model card indica explicitamente que el repositorio no contiene pesos de modelo ni fuente de kernel y que no puede cargarse como modelo ni ejecutarse como codigo.

El unico dato tecnico relevante es la ruta de consumo prevista por el autor: la libreria `kernels` (version 0.16 o superior; el ejemplo de la model card usa `kernels>=0.17.2`) carga el artefacto desde `kernels/SZLHOLDINGS/szl-govsign` con `get_kernel("SZLHOLDINGS/szl-govsign", version=1, trust_remote_code=True)`. Es decir, el objeto distribuido seria un kernel y no un modelo de generacion de texto, aunque el pipeline declarado en el repositorio sea `text-generation`.

## Capacidades

- No hay capacidades de generacion de texto verificables: el repositorio no contiene pesos cargables.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues (el campo de idiomas figura como no disponible).
- No se documenta ninguna capacidad especial (modo de razonamiento, vision, audio).
- Lo unico verificable es la funcion de puntero: redirigir la carga hacia el repositorio de kernels y hacia el repositorio de GitHub del proyecto.

## Casos de uso

- Auditoria de catalogo de modelos: usar este repositorio como caso de prueba para validar que un pipeline de evaluacion de modelos detecta repositorios con etiqueta `card-only` antes de intentar cargarlos, evitando fallos de `from_pretrained` en pipelines de CI/CD.
- Verificacion de procedencia en informes tecnicos: cuando un informe de evaluacion citase `SZLHOLDINGS/szl-govsign` como modelo ejecutable, este repositorio sirve como evidencia documental de que el artefacto real no esta aqui y debe rastrearse en `kernels/SZLHOLDINGS/szl-govsign` o en GitHub.
- Formacion de equipos de MLOps: ejemplo real de repositorio con licencia permisiva y metadatos completos (tags, licencia, fechas de auditoria) pero sin artefacto desplegable, util para explicar la diferencia entre model card y modelo.
- Comprobacion de dependencias de kernel: el fragmento de codigo de la model card permite reproducir el flujo `pip install "kernels>=0.17.2" torch cryptography` y `get_kernel(..., trust_remote_code=True)` para entender como se distribuyen kernels fuera del repo de modelo.
- Trazabilidad de auditorias internas: el repositorio referencia la auditoria de organizacion de 401 repos publicada en `SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-21/org-model-audit/`, util como punto de entrada para revisar otros repositorios de la misma organizacion.
- Gestion de incidencias con el autor: sirve como canal documentado para abrir una issue y consultar la disponibilidad del modelo, tal como indica la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no existir pesos ni codigo ejecutable en el repositorio, no es posible medir rendimiento, latencia ni calidad de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable; no hay pesos publicados que cargar.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no aplicable.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI no pueden desplegar este repositorio porque no contiene ficheros de pesos. La unica via documentada es la libreria `kernels` (>= 0.16, ejemplo con >= 0.17.2) apuntando a `kernels/SZLHOLDINGS/szl-govsign`, con `trust_remote_code=True` y dependencias `torch` y `cryptography`.
- Latencia y throughput estimados: no disponibles.
- Requisito de almacenamiento del repositorio: 0,0 GB en el indice de Hugging Face; 12 ficheros y 634 368 bytes segun la model card.

## Comparativa con modelos similares

No hay modelos comparables disponibles en la informacion proporcionada: al no existir arquitectura, parametros ni resultados declarados, no es posible establecer comparacion con alternativas de la misma categoria. Dentro de la misma organizacion existen repositorios hermanos que podrian contener artefactos reales, pero no se dispone de sus datos.

| Criterio | SZLHOLDINGS/szl-govsign | Alternativas |
|---|---|---|
| Tipo de artefacto | Repositorio de solo documentacion (card-only) | no disponible |
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | Apache-2.0 | no disponible |
| Despliegue directo | No (sin pesos) | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: `from_pretrained` fallara, y la model card pide explicitamente no tratarlo como un problema de instalacion.
- Cita expresa de la model card: "This repository is a card-only placeholder. It does NOT contain servable model weights. Do not cite it as a runnable model".
- La carga de un kernel desde el repositorio de kernels exige `trust_remote_code=True`, lo que implica ejecutar codigo de terceros; conviene revisar el codigo fuente en GitHub antes de usarlo.
- El pipeline declarado (`text-generation`), la libreria (`transformers`) y la etiqueta de licencia no garantizan que exista un modelo utilizable detras.
- No hay datos sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni limitaciones de contexto porque no hay modelo evaluado.
- Aunque la licencia declarada es Apache-2.0, el uso comercial de los elementos de marca (artwork Orbit v2) se declara bajo CC BY 4.0, por lo que conviene revisar por separado los terminos de assets y marca.
- Los commits de este repositorio de modelo no equivalen a revisiones del kernel; la trazabilidad real esta en el repositorio de GitHub del proyecto.
- El proyecto se encuentra en estado de documentacion y configuracion unicamente; la disponibilidad futura de artefactos no esta garantizada por la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-govsign
- Repositorio de kernels (destino de la carga): https://huggingface.co/kernels/SZLHOLDINGS/szl-govsign
- Codigo fuente y fuente de verdad: https://github.com/szl-holdings/szl-govsign
- Organizacion en GitHub: https://github.com/szl-holdings
- Repositorio de marca y licencia de assets: https://github.com/szl-holdings/szl-brand/blob/4309f6fce89179331b0b3ed8c99494e76c5be256/kit/LICENSE
- Auditoria de organizacion citada: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/`
