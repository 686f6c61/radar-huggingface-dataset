# SZLHOLDINGS/szl-receipt-attn

## Resumen

`SZLHOLDINGS/szl-receipt-attn` no es un modelo de lenguaje, sino un repositorio de Hugging Face de tipo "card-only" que actua como puntero a un kernel. Segun la propia model card, auditada el 21 de diciembre de 2026, el repositorio contiene 12 ficheros y 640.130 bytes en total, exclusivamente tarjeta de modelo, licencia, avisos, activos graficos y recibos de auditoria. No hay pesos, no hay codigo fuente ejecutable y nada del contenido puede cargarse como modelo.

El nombre del repositorio alude a un kernel de atencion ("receipt-attn") cuya implementacion real reside en otro lugar: la libreria `kernels` de Hugging Face (version 0.16 y posteriores) solo carga kernels desde el repositorio de kernels `kernels/SZLHOLDINGS/szl-receipt-attn`, y la fuente de verdad del codigo esta en el repositorio de GitHub `szl-holdings/szl-receipt-attn`. Su relevancia practica es, por tanto, la de un marcador de redireccion y un ejemplo de auditoria de organizacion: la organizacion SZLHOLDINGS publico un audit org-wide de sus 401 repositorios en `SZLHOLDINGS/wave-logs`, bajo `mesh/2026-12-21/org-model-audit/`, que identifica este repositorio como no cargable.

No se dispone de arquitectura, tamano de parametros, contexto ni datos de entrenamiento porque el artefacto no es un modelo. Cualquier evaluacion tecnica del kernel debe hacerse consultando el repositorio de kernels o el repositorio de GitHub enlazados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio card-only, sin pesos ni codigo; el nombre sugiere un kernel de atencion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no contiene pesos; 12 ficheros, 640.130 bytes, solo tarjeta, licencia, avisos, activos y recibos) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir: el repositorio no almacena pesos ni codigo fuente del kernel. La model card indica explicitamente que la carga debe hacerse a traves de la libreria `kernels` (0.17.2 o superior, con `torch`), mediante `get_kernel("SZLHOLDINGS/szl-receipt-attn", version=1, trust_remote_code=True)`, y que el flujo `hf-kernel-publish` del repositorio de GitHub construye el kernel, lo verifica con `get_kernel` y actualiza este puntero.

La card advierte ademas de que los commits de este repositorio de modelo no constituyen revisiones del kernel. No se han publicado datos de entrenamiento, composicion del dataset, ni tecnicas de ajuste (RLHF, DPO u otras), porque no existe un proceso de entrenamiento asociado a este artefacto.

## Capacidades

- El repositorio no ofrece capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio ni multilingues.
- No soporta tool calling ni function calling: no es un modelo.
- No soporta agentes ni razonamiento multi-paso.
- La unica funcionalidad operativa documentada es la carga de un kernel mediante `kernels.get_kernel` con `version=1` y `trust_remote_code=True`, siempre que se apunte al repositorio `kernels/SZLHOLDINGS/szl-receipt-attn`.
- Los activos graficos (logotipo SZL Orbit) se distribuyen bajo CC BY 4.0 con aviso de marca registrada separado.

## Casos de uso

- Auditoria de repositorios de Hugging Face: usar este repositorio como caso de estudio de un artefacto "card-only" detectado por el audit org-wide de SZLHOLDINGS, comprobando que el tamano del repo (0.0 GB) y la ausencia de safetensors o GGUF confirman que no es cargable.
- Localizacion de kernels de atencion: si un equipo necesita el kernel real, la carga correcta se hace con `get_kernel` apuntando a `kernels/SZLHOLDINGS/szl-receipt-attn`, no descargando este repositorio.
- Trazabilidad de publicaciones: el flujo `hf-kernel-publish` del repo de GitHub actualiza este puntero, por lo que puede usarse para verificar que revision de kernel corresponde a una version publicada.
- Gobernanza de licencias: el repositorio separa la licencia del codigo (apache-2.0) de la de los activos de marca (CC BY 4.0 con notice de marca), util como referencia para politicas de cumplimiento.
- Formacion interna: sirve para ensenar a distinguir un repositorio de modelo de un repositorio de kernel en el ecosistema de Hugging Face y por que `trust_remote_code` exige revision previa.
- Monitorizacion de repositorios huerfanos: la fecha de auditoria (2026-12-21) y el tag `szl-audit:2026-12-21` permiten automatizar alertas sobre repositorios sin contenido cargable en una organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni codigo, por lo que no hay mediciones de precision, latencia ni throughput asociadas a este artefacto.

## Requisitos de hardware

- VRAM para inferencia: no disponible; no hay pesos que cargar.
- GPU recomendadas: no disponible; la card no especifica requisitos de GPU para el kernel real.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la unica via documentada es la libreria `kernels` (>= 0.17.2) junto con `torch`, mediante `get_kernel("SZLHOLDINGS/szl-receipt-attn", version=1, trust_remote_code=True)`. No aplica vLLM, llama.cpp, Ollama ni TGI, al no existir un modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque este repositorio no es un modelo; su equivalente funcional seria el repositorio de kernels `kernels/SZLHOLDINGS/szl-receipt-attn`, que no es un modelo de lenguaje y no admite comparacion en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo ejecutable: intentar cargarlo como modelo fallara.
- La card indica que los commits de este repositorio no son revisiones del kernel; no deben usarse para fijar versiones.
- `get_kernel` con `trust_remote_code=True` implica ejecucion de codigo remoto: debe revisarse el codigo del kernel antes de usarlo en produccion.
- La licencia apache-2.0 cubre el repositorio, pero los activos graficos tienen licencia CC BY 4.0 y un aviso de marca registrada (SZL Holdings / Stephen Lutar) que restringe su uso.
- No hay informacion sobre sesgos, alucinacion, idiomas ni rendimiento porque no existe un modelo subyacente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y su tamano es de 0.0 GB, coherente con un artefacto de solo documentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receipt-attn
- Repositorio de kernels (carga real): https://huggingface.co/kernels/SZLHOLDINGS/szl-receipt-attn
- Codigo fuente en GitHub: https://github.com/szl-holdings/szl-receipt-attn
- Audit org-wide publicado: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/`
- Activos de marca y licencia CC BY 4.0: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/LICENSE
- Aviso de marca registrada: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
