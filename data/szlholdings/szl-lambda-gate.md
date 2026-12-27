# SZLHOLDINGS/szl-lambda-gate

## Resumen

SZLHOLDINGS/szl-lambda-gate es un repositorio de la organizacion SZLHOLDINGS etiquetado como `szl-kind:card-only`, es decir, una tarjeta de modelo sin pesos descargables. La propia model card, auditada el 21 de diciembre de 2026, indica que el repositorio contiene 12 ficheros y 643.217 bytes, exclusivamente documentacion, licencia, avisos, recursos graficos y recibos de auditoria. No hay pesos de modelo ni codigo fuente de kernel ejecutable.

El nombre hace referencia a un kernel (el prefijo `lambda` sugiere relacion con la funcion lambda de computo) que, segun la model card, se distribuye a traves del repositorio de kernels de Hugging Face (`kernels/SZLHOLDINGS/szl-lambda-gate`) y cuyo codigo fuente vive en GitHub (`szl-holdings/szl-lambda-gate`). Por tanto, no se trata de un modelo de lenguaje con arquitectura transformer, parametros o ventana de contexto, sino de un puntero de documentacion a un artefacto alojado en otro lugar.

Su relevancia para un desarrollador que evalua modelos es limitada y fundamentalmente negativa: sirve como ejemplo de repositorio que no debe integrarse en pipelines de inferencia ni citarse como modelo ejecutable. Toda la informacion tecnica de arquitectura, parametros, contexto, cuantizacion y entrenamiento no esta disponible en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos ni modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (sin ficheros de pesos; el repo contiene solo documentacion) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible ninguna descripcion de arquitectura neural, datos de entrenamiento, composicion del dataset ni proceso de ajuste (RLHF, DPO u otro). El repositorio se cataloga bajo la libreria `kernels`, un formato de distribucion de kernels compilados para PyTorch, no de modelos de lenguaje.

La model card indica que el repositorio original actua como puntero: el kernel se publica en `kernels/SZLHOLDINGS/szl-lambda-gate` mediante un flujo `hf-kernel-publish` que compila, verifica con `get_kernel` y actualiza este puntero. El consumo previsto se documenta con `get_kernel("SZLHOLDINGS/szl-lambda-gate", version=1, trust_remote_code=True)` usando `kernels>=0.17.2`, aunque esta llamada no puede resolverse satisfactoriamente contra el repositorio de modelo actual.

## Capacidades

- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision o audio: el repositorio no contiene un modelo.
- No hay soporte documentado de tool calling, function calling ni agentes.
- No se documentan capacidades multilingues ni modo de razonamiento extendido.
- Su unico contenido funcional es documental: apunta a un kernel alojado en otra parte y a su codigo fuente en GitHub.
- La carga mediante `from_pretrained` falla de forma explicita por ausencia de ficheros de pesos, segun la propia model card.
- El artefacto tangible es la documentacion de auditoria de la organizacion (401 repositorios auditados bajo `SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-21/org-model-audit/`).

## Casos de uso

- Auditoria de inventario de repositorios: sirve para identificar repositorios etiquetados `card-only` dentro de una organizacion y excluirlos de catalogos de modelos ejecutables.
- Verificacion de procedencia en pipelines CI: un script puede inspeccionar el tag `szl-kind:card-only` y abortar cualquier intento de descarga o despliegue.
- Formacion de desarrolladores: permite mostrar como distinguir un repositorio de solo tarjeta de un modelo real mediante el tamano en disco (0,0 GB) y la ausencia de ficheros `safetensors` o `GGUF`.
- Trazabilidad de artefactos: el campo `szl-audit:2026-12-21` enlaza este repositorio cronologicamente con el informe de auditoria de la organizacion.
- Redireccion y soporte: la model card recomienda abrir un issue si se necesita acceso al modelo o consultar los repositorios hermanos de la organizacion.
- Enlace a kernel externo: en contextos donde el kernel real este disponible en el repositorio `kernels/`, el patron de consumo `get_kernel` documentado aqui puede reutilizarse como referencia de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo cargable ni define tareas evaluables.

## Requisitos de hardware

- VRAM estimada: no aplica, porque no existen pesos de modelo que cargar.
- GPU recomendadas: no aplica para el repositorio de modelo; si el kernel enlazado esta disponible en `kernels/SZLHOLDINGS/szl-lambda-gate`, las requirements dependeran del propio kernel y no se especifican aqui.
- GPU de consumo: no disponible.
- Opciones de despliegue: no aplicables a `from_pretrained`; la model card menciona el consumo via `kernels>=0.17.2` con `trust_remote_code=True` contra el repositorio `kernels/`, no contra este.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se conocen modelos comparables en el contexto de este repositorio porque no es un modelo de lenguaje. Se compara a continuacion con el repositorio de kernel enlazado y con un placeholder tipico:

| Aspecto | SZLHOLDINGS/szl-lambda-gate (modelo) | kernels/SZLHOLDINGS/szl-lambda-gate | Modelo tipico card-only |
|---|---|---|---|
| Contenido | Documentacion, licencia, avisos y recibos (12 ficheros, 643.217 bytes) | Kernel compilado para la libreria `kernels` | README y metadatos sin pesos |
| Pesos descargables | No | No disponible en la informacion | No |
| Cargable | No | Via `kernels.get_kernel` | No |
| Licencia | Apache 2.0 | No disponible | Variable |
| Pipeline | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No contiene pesos ni codigo ejecutable; citarlo como modelo ejecutable induce a error. La propia model card solicita no hacerlo.
- `from_pretrained` falla de forma garantizada por ausencia de ficheros de pesos. No debe interpretarse como un fallo de instalacion.
- La licencia Apache 2.0 cubre el contenido del repositorio, pero las condiciones de uso del kernel real dependen del repositorio `kernels/`, cuyos terminos no estan disponibles aqui.
- Los commits del repositorio de modelo no corresponden a revisiones del kernel, segun la model card, por lo que no sirven como pinning de version.
- No hay informacion sobre sesgos, riesgo de alucinacion, contexto o idiomas porque no existe modelo entrenado que evaluar.
- Riesgo de confundir el nombre (`lambda-gate`) con un modelo de peso o arquitectura de compuerta de atencion: el propio nombre remite a un kernel del que no se detalla funcionamiento.
- El uso de `trust_remote_code=True` documentado en la llamada a `get_kernel` implica ejecucion de codigo de terceros; aplique las precauciones habituales de aislamiento.

## Enlaces

- Repositorio de modelo: https://huggingface.co/SZLHOLDINGS/szl-lambda-gate
- Repositorio de kernel: https://huggingface.co/kernels/SZLHOLDINGS/szl-lambda-gate
- Codigo fuente en GitHub: https://github.com/szl-holdings/szl-lambda-gate
- Auditoria de modelos de la organizacion: https://huggingface.co/SZLHOLDINGS/wave-logs (ruta `mesh/2026-12-21/org-model-audit/`)
- Licencia de la marca grafica: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/LICENSE
- Aviso de marca: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
