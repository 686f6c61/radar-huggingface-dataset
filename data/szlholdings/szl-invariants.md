# SZLHOLDINGS/szl-invariants

## Resumen
SZLHOLDINGS/szl-invariants es un repositorio alojado en Hugging Face por la organizacion SZLHOLDINGS que, segun su propia model card auditada el 21 de diciembre de 2026, no contiene pesos de modelo ni codigo fuente ejecutable. El repositorio se presenta exclusivamente como documentacion, configuracion, avisos y recibos (12 archivos, 635.655 bytes), y su contenido no puede cargarse como modelo ni ejecutarse como kernel. La propia model card indica que el trabajo al que hace referencia el nombre reside en otro lugar: un repositorio de kernels en Hugging Face (`kernels/SZLHOLDINGS/szl-invariants`) y un repositorio fuente en GitHub (`szl-holdings/szl-invariants`).

El problema que aborda no es, por tanto, el de un modelo de lenguaje sino el de un artefacto de tipo puntero o marcador de redireccion dentro de un ecosistema de publicacion de kernels. La etiqueta `szl-kind:card-only` y el tag de auditoria `szl-audit:2026-12-21` confirman que el repositorio fue catalogado como "solo tarjeta", y se enmarca en una auditoria organizativa de 401 repositorios publicada en `SZLHOLDINGS/wave-logs` (ruta `mesh/2026-12-21/org-model-audit/`).

Es relevante ahora por dos motivos: primero, porque la libreria `kernels` (version 0.16 o posterior) solo carga kernels desde el repositorio de kernels y no desde este repositorio de modelo; segundo, porque permite ilustrar un caso de repositorio con etiqueta `text-generation` que no contiene ningun modelo cargable, algo que los desarrolladores deben comprobar antes de integrar cualquier artefacto. No hay datos disponibles sobre arquitectura, tamano ni contexto, porque no existe ningun modelo subyacente en este espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene modelo; es documentacion y configuracion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el campo de idiomas de la ficha de Hugging Face figura como no disponible) |
| Licencia | Apache 2.0 (`license: apache-2.0`) |
| Formato de pesos | no disponible (no hay pesos; el repo ocupa 0.0 GB y el listado indica 12 archivos, 635.655 bytes) |

Datos adicionales del artefacto:

| Campo | Valor |
|---|---|
| ID de Hugging Face | SZLHOLDINGS/szl-invariants |
| Autor | SZLHOLDINGS |
| Pipeline declarado | text-generation |
| Libreria declarada | kernels |
| Registro | SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/` |
| Fecha de creacion | 2026-11-26 |
| Fecha de actualizacion | 2026-12-24 |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento
No existe arquitectura de modelo ni proceso de entrenamiento asociado a este repositorio. La model card indica de forma explicita que no hay pesos ni codigo de kernel: "No model weights and no kernel source are here. The file list is 12 files, 635655 bytes: model card, licence, notices, assets and receipts only. Nothing in this repository can be loaded as a model or executed as code." Tampoco se documenta numero de tokens de entrenamiento, composicion del dataset, ni tecnicas de alineacion como RLHF o DPO, porque no hay modelo entrenado del que hablar.

La unica "mecanica" tecnica descrita es la de publicacion de kernels: el flujo `hf-kernel-publish` del repositorio GitHub `szl-holdings/szl-invariants` construye el kernel, lo verifica mediante `get_kernel` y despues actualiza este puntero. Los commits de este repositorio de modelo no son revisiones de kernel. La carga se realiza con la libreria `kernels` (instalacion `kernels>=0.17.2` junto con `torch`) y la llamada `get_kernel("SZLHOLDINGS/szl-invariants", version=1, trust_remote_code=True)` contra el repositorio de kernels, no contra el repositorio de modelo.

## Capacidades
- No contiene capacidad generativa alguna: no hay pesos, por lo que no se puede instanciar un modelo de lenguaje ni ejecutar inferencia.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision, porque no hay modelo cargable.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues documentadas (idiomas: no disponible).
- No incluye modo de pensamiento ni etiquetas think de ningun tipo.
- La etiqueta `text-generation` del pipeline es metadato de la ficha de Hugging Face y no se corresponde con artefactos ejecutables en el repositorio.
- Su unica funcion operativa es actuar como puntero documental hacia el repositorio de kernels y hacia el repositorio GitHub de origen.

## Casos de uso
- Verificacion de integridad de artefactos en cadenas de suministro de ML: un equipo puede usar la auditoria publicada en `SZLHOLDINGS/wave-logs` para comprobar que repositorios etiquetados como modelos no contienen pesos, y descartar su uso antes de incorporarlos a un registro interno.
- Validacion de pipelines de `kernels`: si un proyecto consume la libreria `kernels`, este repositorio sirve como referencia para confirmar la redireccion correcta hacia `kernels/SZLHOLDINGS/szl-invariants` y aplicar la version fijada `version=1` en las pruebas de integracion.
- Auditori­a interna de cumplimiento: al catalogar repositorios de una organizacion con cientos de entradas, un caso `szl-kind:card-only` permite establecer la regla de bloqueo por defecto cuando falta `model.safetensors`, `pytorch_model.bin` o cualquier otro peso.
- Documentacion de patrones de archivo README: los equipos de plataforma pueden tomar el patron de aviso auditado (fecha de auditoria, recuento de archivos, bytes y ausencia de codigo ejecutable) como plantilla para marcar artefactos descatalogados.
- Entrenamiento de clasificadores de riesgo en repositorios: como ejemplo etiquetado de "repositorio que declara `text-generation` pero no contiene modelo", se puede usar en conjuntos de datos para detectar automaticamente esta clase de discrepancias.
- Gestion de la licencia y de la marca: las referencias a avisos (`NOTICE`) y a la licencia CC BY 4.0 del material grafico del ecosistema SZL resultan utiles para equipos juridicos que revisan el uso de activos de marca en documentacion tecnica.
- Punto de partida para abrir incidencias sobre disponibilidad: la model card invita a abrir un issue en el repositorio o a revisar repositorios hermanos de la misma organizacion si se necesita el modelo o kernel real.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Al no existir modelo ni pesos, no hay MMLU, HumanEval, GSM8K ni ninguna otra metrica aplicable.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica; no hay pesos que cargar.
- GPU recomendadas: no aplica; no existe computo de inferencia.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI no son aplicables sobre este repositorio; la unica via de uso del artefacto real es `kernels` (version 0.16 o posterior), con `pip install "kernels>=0.17.2" torch`, apuntando al repositorio `kernels/SZLHOLDINGS/szl-invariants`.
- Latencia y throughput: no aplica.
- Espacio en disco del repositorio: 0.0 GB declarados, con 12 archivos y 635.655 bytes.
- Comportamiento esperado al cargar: `from_pretrained` sobre este repositorio falla por ausencia de los archivos de pesos; la model card advierte de que no debe interpretarse como un problema de instalacion.

## Comparativa con modelos similares
No disponible. No hay modelos comparables en la informacion proporcionada, dado que el repositorio no contiene un modelo con parametros, contexto o rendimiento medibles. Se puede comparar unicamente a nivel de artefacto con otros repositorios de la misma organizacion marcados como `szl-kind:card-only` dentro de la auditoria de 401 repositorios, pero no se dispone de datos especificos de esos repositorios en la informacion facilitada.

## Limitaciones y advertencias
- Ausencia total de pesos y de codigo ejecutable: cualquier intento de inferencia falla; no es un error de configuracion del entorno, sino la naturaleza del repositorio.
- La etiqueta de pipeline `text-generation` puede inducir a error; el propio autor la presente junto a la advertencia de que no hay modelo.
- El campo de idiomas figura como no disponible, por lo que no se puede asumir soporte multilingue.
- Los commits de este repositorio de modelo no corresponden a revisiones del kernel; la fuente de verdad es el repositorio GitHub `szl-holdings/szl-invariants`.
- La carga mediante `get_kernel` exige `trust_remote_code=True`, lo que implica ejecutar codigo remoto y requiere las garantias de revision habituales en entornos de produccion.
- Riesgo de confusion en registros internos: si el repositorio se cataloga por su nombre o por su etiqueta `text-generation`, puede acabar tratado como un modelo valido en inventarios automaticos.
- La auditoria y los avisos tienen fecha (auditado el 2026-12-21, actualizado el 2026-12-24); conviene reverificar el estado si se consume tiempo despues.
- Licencia Apache 2.0 para el repositorio, pero el material grafico y de marca se rige por CC BY 4.0 y por el aviso de marcas de SZL Holdings, con condiciones propias de atribucion.

## Enlaces
- Repositorio de modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-invariants
- Repositorio de kernels (destino real del kernel): https://huggingface.co/kernels/SZLHOLDINGS/szl-invariants
- Repositorio fuente en GitHub: https://github.com/szl-holdings/szl-invariants
- Auditoria organizativa publicada: https://huggingface.co/SZLHOLDINGS/wave-logs (ruta `mesh/2026-12-21/org-model-audit/`)
- Activos de marca y logotipo: https://raw.githubusercontent.com/szl-holdings/szl-brand/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/logos/orbit-v2/suite/szl-icon-32.svg
- Licencia de los activos graficos (CC BY 4.0): https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/LICENSE
- Aviso de marcas: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
