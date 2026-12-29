# SZLHOLDINGS/szl-maskmod

## Resumen

SZLHOLDINGS/szl-maskmod es un repositorio de Hugging Face publicado por la organizacion SZLHOLDINGS que, segun su propia model card y una auditoria interna fechada el 21 de diciembre de 2026, no contiene pesos de modelo ni codigo fuente de kernel. El repositorio ocupa 0,0 GB y aloja 12 archivos (632.509 bytes en total): unicamente model card, licencia, avisos, recursos graficos y recibos de auditoria. No es un modelo entrenado ni evaluable, sino un puntero documental.

La model card indica que el artefacto funcional se ha trasladado al repositorio de kernels `kernels/SZLHOLDINGS/szl-maskmod`, cargable mediante la libreria `kernels` (version 0.17.2 o superior) con una llamada a `get_kernel("SZLHOLDINGS/szl-maskmod", version=1, trust_remote_code=True)`. La fuente de verdad declarada es el repositorio de GitHub `szl-holdings/szl-maskmod`, cuyo flujo `hf-kernel-publish` construye, verifica y actualiza este puntero.

Su relevancia es, por tanto, negativa para evaluacion de modelos: no existe arquitectura, tamano, contexto ni rendimiento que comparar. Resulta util unicamente como registro de trazabilidad: los tags `szl-kind:card-only` y `szl-audit:2026-12-21` documentan que el repositorio fue auditado dentro de una revision de los 401 repositorios de la organizacion, publicada en `SZLHOLDINGS/wave-logs`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos ni codigo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no hay archivos de pesos; el repo contiene solo documentacion y configuracion) |

## Arquitectura y entrenamiento

No disponible. La model card no describe arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras). Tampoco hay evidencia de pesos: la propia card afirma que `from_pretrained` fallara porque faltan los archivos de pesos, y que el fallo no debe interpretarse como un problema de instalacion.

La unica informacion tecnica operativa es el mecanismo de carga del kernel: la libreria `kernels` 0.16 y posteriores carga kernels solo desde el repositorio `kernels/SZLHOLDINGS/szl-maskmod`, y los commits de este repositorio de modelo no corresponden a revisiones del kernel. Los tags del repositorio (`szl-holdings`, `szl-kind:card-only`, `szl-audit:2026-12-21`, `license:apache-2.0`, `region:us`) confirman su naturaleza de marcador documental.

## Capacidades

- No hay capacidades de modelo verificables: el repositorio no contiene artefactos ejecutables.
- No se puede confirmar generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se puede confirmar soporte de tool calling ni function calling.
- No se puede confirmar soporte de agentes ni razonamiento multi-paso.
- No se pueden confirmar capacidades multilingues (el campo de idiomas figura como no disponible).
- El unico uso tecnico documentado es la referencia al kernel homonimo publicado en el repositorio `kernels`, invocable mediante `get_kernel`.

## Casos de uso

- Trazabilidad de auditoria: consultar la model card para verificar que el repositorio fue auditado el 21 de diciembre de 2026 y que su clasificacion es `szl-kind:card-only`, sin necesidad de descargar artefactos.
- Localizacion del artefacto real: usar el enlace a `kernels/SZLHOLDINGS/szl-maskmod` contenido en la card para recuperar el kernel funcional con `pip install "kernels>=0.17.2"` y `get_kernel(...)`, evitando descargar este repositorio de modelo.
- Integracion en CI: verificar mediante el snippet documentado si el kernel homonimo responde a `get_kernel` antes de incorporarlo a un entorno, tal como hace el flujo `hf-kernel-publish` descrito en la card.
- Registro de dependencias: fijar la licencia Apache 2.0 y el identificador del repositorio en inventarios de software de terceros sin aportar peso de modelo al paquete resultante.
- Coordinacion de incidencias: abrir una issue en el repositorio (segun la propia card) para consultar disponibilidad, ya que no existe ruta de carga directa.
- Monitorizacion de cambios: seguir las actualizaciones del repositorio (ultima actualizacion registrada: 26 de diciembre de 2026) para detectar si el puntero al kernel cambia de version.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existen pesos ni codigo que puedan evaluarse, y la model card no incluye ninguna metrica (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: no aplica; no hay pesos que cargar. El campo `Tamano del repo` es 0,0 GB (12 archivos, 632.509 bytes), consistente con documentacion y recursos graficos.
- GPU recomendadas: no disponible.
- Comportamiento en GPU de consumo: no aplica. `from_pretrained` falla por ausencia de archivos de pesos, segun la model card.
- Opciones de despliegue: el unico camino documentado es la carga del kernel homonimo mediante la libreria `kernels` (>=0.17.2) desde `kernels/SZLHOLDINGS/szl-maskmod` con `get_kernel`, junto con el repositorio de GitHub como fuente de verdad. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. Al tratarse de un repositorio de solo documentacion sin pesos, no es comparable con modelos de su hipotetica categoria.

| Repositorio | Tipo de artefacto | Pesos | Licencia | Servible como modelo |
|---|---|---|---|---|
| SZLHOLDINGS/szl-maskmod | Card-only (documentacion y recibos) | No | Apache 2.0 | No |
| kernels/SZLHOLDINGS/szl-maskmod | Kernel para la libreria `kernels` | No disponible | No disponible | No es un modelo; kernel cargable con `get_kernel` |
| szl-holdings/szl-maskmod (GitHub) | Fuente de verdad del kernel | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo ni codigo de kernel: la card lo declara explicitamente y lo respalda la auditoria del 21 de diciembre de 2026 sobre los 401 repositorios de SZLHOLDINGS.
- `from_pretrained` fallara; la card advierte de que no debe interpretarse como un error de instalacion.
- No debe citarse como un modelo ejecutable. La card lo etiqueta como placeholder `card-only` con aviso de politica de estate (LAP282).
- Los commits de este repositorio no equivalen a revisiones del kernel; cualquier versionado debe hacerse contra el repositorio `kernels`.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni limites de contexto, al no existir modelo.
- La licencia Apache 2.0 cubre el contenido del repositorio, pero el avatar y los recursos de marca se publican aparte bajo CC BY 4.0 con aviso de marca registrada en `szl-brand`; revise las condiciones antes de reutilizar las imagenes.
- El repositorio registra 0 descargas y 0 likes, y no indica la version exacta del kernel que se debe fijar mas alla de `version=1` en el ejemplo.

## Enlaces

- Repositorio de modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-maskmod
- Kernel homonimo en Hugging Face: https://huggingface.co/kernels/SZLHOLDINGS/szl-maskmod
- Repositorio de GitHub (fuente de verdad): https://github.com/szl-holdings/szl-maskmod
- Auditoria de la organizacion: https://huggingface.co/SZLHOLDINGS/wave-logs (ruta `mesh/2026-12-21/org-model-audit/`)
- Recursos de marca y licencia CC BY 4.0: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/LICENSE
- Aviso de marca registrada: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
