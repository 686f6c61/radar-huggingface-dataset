# SZLHOLDINGS/szl-ouroboros

## Resumen

SZLHOLDINGS/szl-ouroboros es un repositorio de la organizacion SZLHOLDINGS alojado en Hugging Face bajo la tarea declarada de text-generation, pero que **no contiene pesos ni codigo ejecutable**. La propia model card, auditada el 2026-12-21, indica que el repositorio consta de 12 ficheros y 633.765 bytes correspondientes unicamente a documentacion, licencia, avisos, recursos graficos y recibos de procedencia. El tamano del repositorio es de 0,0 GB y no existe ningun artefacto cargable con `transformers`.

El nombre hace referencia a un componente denominado Muyu dentro del grafo compartido Ayllu Ñawpa Yachay, y la model card redirige a un kernel publicado en el repositorio `kernels/SZLHOLDINGS/szl-ouroboros`, cargable mediante la libreria `kernels` (version 0.16 o superior) con `get_kernel`. El codigo fuente del backend Python se encuentra en el repositorio de GitHub `szl-holdings/szl-ouroboros`, y el producto de bucle agentico en `szl-holdings/platform` (paquete `@workspace/ouroboros-loop`).

Su relevancia practica es limitada como modelo: se trata de un puntero documental y de procedencia, no de un modelo de lenguaje evaluable. Cualquier intento de invocar `from_pretrained` sobre este repositorio fallara por ausencia de ficheros de pesos. La ficha se redacta a partir de la informacion disponible y marca como "no disponible" todos los parametros tecnicos no publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene pesos ni codigo de modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio contiene 0,0 GB y 12 ficheros de documentacion, licencia, avisos, recursos y recibos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La model card declara explicitamente que el repositorio es card-only: no hay pesos, no hay codigo fuente del kernel y no hay nada que pueda cargarse como modelo o ejecutarse como codigo.

El unico artefacto tecnico referenciado es un kernel publicado en `kernels/SZLHOLDINGS/szl-ouroboros`, que la libreria `kernels` (0.16 y posteriores) carga unicamente desde el repositorio de kernels. La fuente de verdad del proyecto es el repositorio de GitHub `szl-holdings/szl-ouroboros`, cuyo flujo `hf-kernel-publish` compila el kernel, lo verifica mediante `get_kernel` y actualiza el puntero en este repositorio de modelo. Los commits de este repositorio no corresponden a revisiones del kernel. La documentacion asociada cita una tesis Ouroboros con DOI 10.5281/zenodo.19944926 y un archivo de software con DOI 10.5281/zenodo.24240166, pero no se detalla en la informacion disponible ninguna innovacion arquitectonica concreta.

## Capacidades

- No se han documentado capacidades de generacion de texto, razonamiento, codigo, matematicas o vision en la informacion disponible.
- No se ha documentado soporte de tool calling ni de function calling.
- No se ha documentado soporte de agentes ni de razonamiento multi-paso a nivel de modelo; la model card menciona un producto de bucle agentico en un repositorio externo (`@workspace/ouroboros-loop`), sin detallar sus capacidades.
- No se ha documentado soporte multilingue.
- La unica funcionalidad verificable es la carga de un kernel mediante `kernels.get_kernel("SZLHOLDINGS/szl-ouroboros", version=1, trust_remote_code=True)`, que apunta al repositorio de kernels y no a este repositorio de modelo.

## Casos de uso

- Trazabilidad de procedencia en auditorias internas: el repositorio conserva recibos de procedencia, registros de auditoria y ficheros BOM de publicaciones anteriores, utilizables como evidencia documental en revisiones de cumplimiento.
- Inventario de artefactos de una organizacion: el campo `szl-kind:card-only` y el tag `szl-audit:2026-12-21` permiten clasificar este repositorio como marcador documental dentro de la auditoria de los 401 repositorios de SZLHOLDINGS publicada en `SZLHOLDINGS/wave-logs` (ruta `mesh/2026-12-21/org-model-audit/`).
- Punto de entrada a un kernel personalizado: desarrolladores que necesiten el kernel Muyu pueden usar la llamada a `get_kernel` documentada en la model card para resolver el artefacto desde el repositorio de kernels, siempre que este exista y sea compatible con la version de la libreria.
- Referencia de citacion academica: los DOI 10.5281/zenodo.24240166 (archivo de software) y 10.5281/zenodo.19944926 (tesis Ouroboros) permiten citar el trabajo asociado en publicaciones tecnicas.
- Gestion de incidencias sobre disponibilidad: el repositorio sirve como canal para abrir issues sobre la disponibilidad de pesos o del kernel, tal como indica la propia model card.
- Control de activos graficos y licencias de marca: los recursos de la carpeta de marca (SZL Orbit, CC BY 4.0 y aviso de marcas registradas) pueden reutilizarse conforme a su licencia en materiales internos o publicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos cargables, por lo que no existe evaluacion posible sobre MMLU, HumanEval, GSM8K ni ninguna otra tarea estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay pesos ni arquitectura publicada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica, al no existir artefacto inferible.
- Opciones de despliegue: no aplica para este repositorio. La unica ruta documentada es la carga del kernel en el repositorio de kernels mediante `pip install "kernels>=0.17.2" torch` y `get_kernel("SZLHOLDINGS/szl-ouroboros", version=1, trust_remote_code=True)`, que no constituye un despliegue de modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria, ya que el repositorio no contiene un modelo de lenguaje evaluable sino documentacion y un puntero a un kernel externo.

## Limitaciones y advertencias

- El repositorio no contiene pesos: `from_pretrained` fallara por ausencia de ficheros de peso. La model card advierte de que esto no debe tratarse como un problema de instalacion.
- El repositorio tampoco contiene codigo fuente del kernel; la lista de ficheros son 12 archivos que suman 633.765 bytes de documentacion, licencia, avisos, recursos y recibos.
- No debe citarse como modelo ejecutable: la propia advertencia de politica interna (LAP282) lo califica como marcador card-only.
- Los commits de este repositorio de modelo no equivalen a revisiones del kernel; la fuente de verdad es el repositorio de GitHub `szl-holdings/szl-ouroboros`.
- El repositorio archivado `szl-holdings/ouroboros` no es la fuente del proyecto, segun la model card.
- No existe Hugging Face Space asociado a este kernel.
- Riesgo de confusion de nombre: el identificador `szl-ouroboros` apunta a trabajo que puede residir en otro lugar, pero el artefacto ejecutable no esta aqui.
- Licencia Apache 2.0 para el repositorio; los recursos graficos de marca se publican bajo CC BY 4.0 con aviso de marcas registradas independiente, por lo que su reutilizacion comercial requiere revisar dicho aviso.
- No hay informacion sobre sesgos, alucinacion, idiomas o rendimiento porque no hay modelo evaluable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-ouroboros
- Repositorio de kernels: https://huggingface.co/kernels/SZLHOLDINGS/szl-ouroboros
- Codigo fuente backend Python: https://github.com/szl-holdings/szl-ouroboros
- Producto frontend y bucle agentico: https://github.com/szl-holdings/platform
- Archivo de software (DOI): https://doi.org/10.5281/zenodo.24240166
- Tesis Ouroboros (DOI): https://doi.org/10.5281/zenodo.19944926
- Recursos de marca SZL: https://github.com/szl-holdings/szl-brand
- Licencia de marca (CC BY 4.0): https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/LICENSE
- Aviso de marcas registradas: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
