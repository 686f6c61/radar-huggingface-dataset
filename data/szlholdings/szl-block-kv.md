# SZLHOLDINGS/szl-block-kv

## Resumen

SZLHOLDINGS/szl-block-kv es un repositorio de Hugging Face que, segun su propia model card auditada el 21 de diciembre de 2026, no contiene pesos de modelo ni codigo fuente de kernel, sino unicamente documentacion, licencia, avisos y ficheros auxiliares (12 ficheros, 633.662 bytes, 0,0 GB). El nombre hace referencia a un kernel relacionado con block KV (gestion de cache de clave-valor por bloques), pero el artefacto ejecutable no reside en este repositorio.

Segun el propio autor, el kernel se ha trasladado al repositorio de kernels de Hugging Face e instalado mediante la libreria `kernels` (version 0.16 o superior), que solo carga kernels desde el repositorio dedicado. La fuente de verdad es el repositorio GitHub `szl-holdings/szl-block-kv`, cuyo flujo `hf-kernel-publish` compila, verifica mediante `get_kernel` y actualiza este puntero.

Es relevante para desarrolladores e investigadores porque advierte de un falso positivo habitual: el repositorio aparece indexado como modelo (libreria `kernels`), pero no es cargable ni ejecutable. Cualquier intento de `from_pretrained` fallara por ausencia de ficheros de peso, y no se trata de un error de instalacion. No hay modelo, arquitectura ni datos de entrenamiento disponibles para evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio sin pesos ni modelo) |
| Parametros totales | no disponible (0,0 GB en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no hay pesos; solo documentacion, licencia, avisos y recibos) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura, datos de entrenamiento, proceso de RLHF/DPO ni innovaciones tecnicas del modelo. El repositorio no contiene pesos ni codigo ejecutable: su listado consta de 12 ficheros y 633.662 bytes dedicados a model card, licencia, avisos, activos graficos y recibos de auditoria.

La unica referencia tecnica es nominal: el nombre "block-kv" sugiere un kernel de gestion de cache KV por bloques, pero el propio autor indica que el kernel se publica en `kernels/SZLHOLDINGS/szl-block-kv` y que la fuente de verdad es el repositorio GitHub `szl-holdings/szl-block-kv`. Este repositorio actua como puntero, no como artefacto.

## Capacidades

- No disponible: el repositorio no contiene pesos cargables ni codigo ejecutable.
- No se puede invocar `get_kernel("SZLHOLDINGS/szl-block-kv", version=1, trust_remote_code=True)` desde este repositorio; la llamada debe resolverse contra el repositorio de kernels.
- Capacidad funcional del kernel (si existe en el repositorio dedicado): no disponible en la informacion proporcionada.
- No hay soporte documentado de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio en este repositorio.

## Casos de uso

- Auditoria de modelos: usar el aviso de la model card y el informe de auditoria (`SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-21/org-model-audit/`) para verificar que un repositorio etiquetado como modelo no contiene pesos servibles.
- Control de calidad en pipelines de Hugging Face: detectar repositorios con tag `szl-kind:card-only` y excluirlos de catalogos o despliegues automaticos antes de intentar cargarlos.
- Instalacion del kernel real: seguir el ejemplo oficial con `pip install "kernels>=0.17.2" torch` y `from kernels import get_kernel` apuntando al repositorio `kernels/SZLHOLDINGS/szl-block-kv`, no a este espacio de nombres.
- Trazabilidad de publicaciones: consultar el flujo `hf-kernel-publish` del repositorio GitHub para verificar que compila el kernel, lo valida mediante `get_kernel` y actualiza este puntero.
- Gestion de incidencias: abrir un issue en este repositorio o consultar repositorios hermanos de la organizacion SZLHOLDINGS para localizar artefactos reales.
- Uso de activos graficos: los logos SZL Orbit pueden reutilizarse bajo CC BY 4.0 y la marca segun el aviso de trademark del repositorio `szl-holdings/szl-brand`, nunca como sustituto de un modelo.
- Documentacion de cumplimiento: reutilizar la fecha de auditoria (2026-12-21) y el recuento de ficheros como parte de una ficha de inventario interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no existen pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con consumer GPU: no disponible.
- Opciones de despliegue: no aplica; el repositorio no es cargable con vLLM, llama.cpp, Ollama ni TGI. La unica via documentada es `get_kernel` de la libreria `kernels`, apuntando al repositorio `kernels/SZLHOLDINGS/szl-block-kv`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| SZLHOLDINGS/szl-block-kv | no disponible | no disponible | Apache 2.0 | Repositorio puntero sin pesos (12 ficheros, 633.662 bytes) |
| kernels/SZLHOLDINGS/szl-block-kv | no disponible | no disponible | no disponible en la informacion | Repositorio de kernels referenciado por el autor |
| Alternativas comparables | no disponible | no disponible | no disponible | No disponible |

## Limitaciones y advertencias

- El repositorio es un placeholder `card-only`: no contiene pesos ni codigo ejecutable. No debe citarse como modelo ejecutable.
- `from_pretrained` fallara por ausencia de ficheros de peso; el autor advierte de que no es un problema de instalacion.
- Los commits de este repositorio no corresponden a revisiones del kernel; el seguimiento debe hacerse en GitHub y en el repositorio de kernels.
- No hay informacion sobre sesgos, alucinacion, idiomas o capacidades, por lo que no puede evaluarse su idoneidad para produccion.
- La licencia Apache 2.0 cubre los ficheros presentes; los activos graficos se distribuyen bajo CC BY 4.0 y con aviso de marca.
- Riesgo de confusion en catalogos: cualquier indice que trate este repositorio como modelo cargable producira errores de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-block-kv
- Repositorio de kernels: https://huggingface.co/kernels/SZLHOLDINGS/szl-block-kv
- GitHub fuente: https://github.com/szl-holdings/szl-block-kv
- Auditoria de la organizacion: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/`
- Marca SZL Orbit: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/LICENSE
- Aviso de marca: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
- Articulos academicos, blogs y demos: no disponible.
