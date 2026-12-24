# SZLHOLDINGS/szl-provctl

## Resumen

`SZLHOLDINGS/szl-provctl` no es un modelo de lenguaje: es un repositorio de Hugging Face marcado con `szl-kind:card-only` que, segun su propia model card auditada el 21 de diciembre de 2026, no contiene pesos entrenados ni codigo fuente ejecutable. El repositorio ocupa 0.0 GB y consta de 12 ficheros (632199 bytes) limitados a model card, licencia, avisos, recursos graficos y recibos de auditoria. Su funcion es actuar como puntero hacia el repositorio de kernels `kernels/SZLHOLDINGS/szl-provctl`, que es donde se publica el artefacto cargable mediante la libreria `kernels` (version 0.17.2 o superior).

El origen del proyecto es la organizacion SZLHOLDINGS (artwork y copyright de Stephen Lutar, 2026) y el nombre hace referencia a una herramienta de control de provisionamiento de tipo kernel de software, no a una red neuronal. La fuente de verdad del codigo es el repositorio de GitHub `szl-holdings/szl-provctl`, cuyo flujo `hf-kernel-publish` construye el kernel, lo verifica con `get_kernel` y actualiza este puntero; los commits de este repositorio de modelo no son revisiones del kernel.

Es relevante ahora como caso practico de higiene en el ecosistema de Hugging Face: la auditoria organizativa de los 401 repositorios de SZLHOLDINGS, publicada en `SZLHOLDINGS/wave-logs` bajo `mesh/2026-12-21/org-model-audit/`, identifico este repositorio como no cargable. Para desarrolladores e investigadores, la ficha sirve para evitar intentar descargar o desplegar un modelo inexistente y para localizar el artefacto real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene modelo ni codigo; es un puntero a un kernel de software) |
| Parametros totales | No disponible (sin pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (sin pesos; 12 ficheros, 632199 bytes, solo model card, licencia, avisos, assets y recibos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal que describir: el repositorio no contiene pesos ni codigo fuente, y la model card indica explicitamente que nada en el puede cargarse como modelo ni ejecutarse como codigo. El artefacto real es un kernel de software de madurez limitada distribuido a traves de la libreria `kernels` (0.16 y posteriores), que solo carga kernels desde el repositorio `kernels/SZLHOLDINGS/szl-provctl`.

No se dispone de datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, porque no existe un modelo entrenado asociado. La unica innovacion operativa documentada es el flujo de publicacion `hf-kernel-publish`, que compila el kernel en GitHub, lo verifica mediante `get_kernel` y sincroniza este repositorio como puntero.

## Capacidades

- No ofrece generacion de texto, razonamiento, codigo, matematicas ni vision: no hay modelo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.
- Su unica funcionalidad es documental: redirigir al repositorio de kernels correcto e informar de la auditoria del 21 de diciembre de 2026.

## Casos de uso

- Localizar el artefacto real: un desarrollador que encuentre este repositorio debe consultar `kernels/SZLHOLDINGS/szl-provctl` y cargarlo con `get_kernel("SZLHOLDINGS/szl-provctl", version=1, trust_remote_code=True)` tras instalar `kernels>=0.17.2` y `torch`.
- Auditoria de repositorios de Hugging Face: el tag `szl-audit:2026-12-21` y el recibo en `SZLHOLDINGS/wave-logs` permiten clasificar automaticamente repositorios `card-only` frente a repositorios con pesos reales.
- Trazabilidad de cadena de suministro: el flujo `hf-kernel-publish` documenta que los commits de este repositorio no equivalen a revisiones del kernel, util para verificar procedencia en pipelines internos.
- Formacion de equipos: sirve como ejemplo de model card que declara explicitamente la ausencia de pesos, evitando descargas inutiles de 0.0 GB.
- Gestion de licencias: la licencia Apache 2.0 del repositorio y la licencia CC BY 4.0 del artwork en `szl-brand` deben revisarse por separado antes de reutilizar recursos graficos.
- Monitorizacion de espacios de nombres: un script que recorra la organizacion SZLHOLDINGS puede detectar punteros caducados si el repositorio de kernels deja de existir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existe modelo que evaluar.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay pesos que cargar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Despliegue: no es desplegable como modelo. El kernel asociado se obtiene con `from kernels import get_kernel` y `get_kernel("SZLHOLDINGS/szl-provctl", version=1, trust_remote_code=True)` usando `kernels>=0.17.2` y `torch`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no hay modelos comparables porque el repositorio no contiene un modelo. Como referencia de categoria, los repositorios `card-only` de la misma organizacion comparten la misma naturaleza de puntero o documentacion, pero no se dispone de datos comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- No contiene pesos ni codigo ejecutable: cualquier intento de cargarlo como modelo fallara.
- El tamano del repositorio es 0.0 GB y solo aloja 12 ficheros (632199 bytes) de documentacion y assets.
- Los commits de este repositorio no son revisiones del kernel; la fuente de verdad es el repositorio de GitHub `szl-holdings/szl-provctl`.
- La carga del kernel requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto y debe evaluarse en entornos de produccion.
- La licencia Apache 2.0 cubre el repositorio, pero el artwork de SZL Orbit esta bajo CC BY 4.0 con aviso de marca registrada en `szl-brand`; su reutilizacion tiene condiciones distintas.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque no existe modelo generativo.
- El proyecto se describe como kernel de software de madurez limitada; no se documentan garantias de estabilidad ni soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-provctl
- Repositorio de kernels: https://huggingface.co/kernels/SZLHOLDINGS/szl-provctl
- Fuente de verdad en GitHub: https://github.com/szl-holdings/szl-provctl
- Auditoria organizativa: https://huggingface.co/SZLHOLDINGS/wave-logs (ruta `mesh/2026-12-21/org-model-audit/`)
- Licencia del artwork: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/LICENSE
- Aviso de marca: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
- Icono referenciado en la model card: https://raw.githubusercontent.com/szl-holdings/szl-brand/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/logos/orbit-v2/suite/szl-icon-32.svg
