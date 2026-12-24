# SZLHOLDINGS/szl-formulas

## Resumen

El repositorio `SZLHOLDINGS/szl-formulas` no es un modelo de aprendizaje automatico: es una pagina de redireccionamiento mantenida por SZL Holdings tras una auditoria interna publicada el 21 de diciembre de 2026. La propia model card indica que el repositorio contiene 12 archivos que suman 633 888 bytes (tarjeta de modelo, licencia, avisos, activos y recibos) y que no incluye ni pesos entrenados ni codigo fuente de kernel. Nada de lo almacenado puede cargarse como modelo ni ejecutarse como codigo.

El nombre hace referencia a un kernel publicado en el repositorio de kernels de Hugging Face (`kernels/SZLHOLDINGS/szl-formulas`), que es donde la libreria `kernels` (version 0.16 o posterior) busca actualmente este artefacto. La fuente de verdad del proyecto es el repositorio de GitHub `szl-holdings/szl-formulas`, cuyo flujo `hf-kernel-publish` compila el kernel, lo verifica mediante `get_kernel` y despues actualiza este puntero.

Para un desarrollador o investigador que evalue modelos, la relevancia practica de esta ficha es negativa: no hay pesos, no hay arquitectura, no hay metricas y no hay nada que desplegar. Es un caso claro de repositorio que conviene descartar en cualquier pipeline de seleccion de modelos, aunque su licencia sea Apache-2.0 y aparezca indexado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (la documentacion de la pagina; los activos Orbit v2 se distribuyen bajo CC BY 4.0) |
| Formato de pesos | no disponible (sin pesos: el repositorio solo contiene tarjeta, licencia, avisos, activos y recibos) |

Datos adicionales del repositorio: 12 archivos, 633 888 bytes en total, tamano de repo 0,0 GB, 0 descargas y 0 likes en el momento de la consulta. Etiquetas declaradas: `szl-holdings`, `doi:10.5281/zenodo.24239653`, `szl-kind:card-only`, `szl-audit:2026-12-21`, `license:apache-2.0` y `region:us`. Libreria declarada: `kernels`. Fecha de creacion: 26 de noviembre de 2026; ultima actualizacion: 21 de diciembre de 2026.

## Arquitectura y entrenamiento

No hay arquitectura que describir. La model card es explicita: «No model weights and no kernel source are here» y «Nothing in this repository can be loaded as a model or executed as code». No se documenta ningun proceso de entrenamiento, corpus de datos, numero de tokens, ni tecnicas de ajuste como RLHF o DPO, porque el repositorio nunca contuvo un modelo entrenado.

El unico artefacto tecnico relacionado vive fuera de este espacio: el kernel publicado en `https://huggingface.co/kernels/SZLHOLDINGS/szl-formulas`, que se invoca con `get_kernel("SZLHOLDINGS/szl-formulas", version=1, trust_remote_code=True)` en `kernels >= 0.17.2`. Los registros de procedencia, la auditoria, la lista de materiales (BOM) y los recibos que se conservan en este repositorio son historicos: describen subidas anteriores, incluido un experimento sustituto retirado cuyo `model.joblib` no esta presente. La propia tarjeta advierte de no cargar con `pickle` o `joblib.load` ningun archivo procedente de este repositorio.

## Capacidades

- Ninguna. El repositorio no contiene pesos ni codigo ejecutable que pueda cargarse.
- No hay generacion de texto, razonamiento, generacion de codigo, matematicas ni capacidades de vision.
- No hay soporte de tool calling ni de function calling.
- No hay soporte para agentes ni para razonamiento en varios pasos.
- No hay capacidades multilingues declaradas.
- No hay modo de razonamiento, vision ni audio.
- La unica funcionalidad asociada al nombre es la obtencion de un kernel desde el espacio `kernels` de Hugging Face, no desde este repositorio.

## Casos de uso

- Descartar candidatos en un proceso de seleccion de modelos: si un pipeline rastrea Hugging Face buscando repositorios con licencia Apache-2.0, este debe filtrarse por la etiqueta `szl-kind:card-only` o por la ausencia de archivos `*.safetensors`, `*.gguf` o `config.json` de modelo. El repositorio contiene 12 archivos y 0,0 GB; no supera ninguna comprobacion de carga.
- Auditoria de cadena de suministro: la model card remite a una auditoria organizativa de los 401 repositorios de SZLHOLDINGS publicada en `SZLHOLDINGS/wave-logs`, bajo `mesh/2026-12-21/org-model-audit/`. Ese listado sirve para excluir de una organizacion todos los repositorios marcados como `card-only`.
- Verificar la ruta de un kernel antes de invocarlo: si un proyecto usa `kernels.get_kernel`, la referencia correcta es `SZLHOLDINGS/szl-formulas` en el espacio de kernels y no este ID de modelo; el repositorio en GitHub determina la version real del kernel.
- Prevencion de deserializacion insegura: la advertencia explicita sobre `model.joblib` retirado permite documentar una regla de bloqueo de `pickle`/`joblib.load` en entornos que consuman artefactos de SZLHOLDINGS.
- Trazabilidad de publicacion: los recibos y el BOM conservados documentan subidas anteriores y sirven como evidencia de auditoria, no como material desplegable.
- Formacion interna: la pagina ilustra el patron de un repositorio puntero con auditoria datada (`szl-audit:2026-12-21`) y DOI en Zenodo (`10.5281/zenodo.24239653`), util como ejemplo de documentacion de procedencia.

No existen casos de uso de inferencia, generacion o despliegue, porque no hay modelo alguno en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio no incluye pesos entrenados, por lo que no puede medirse MMLU, HumanEval, GSM8K, ni latencia ni throughput de inferencia. La model card no menciona ninguna metrica bajo ninguna nomenclatura.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay parametros, no hay cuantizaciones y no hay modelo que cargar.
- GPU recomendadas: no aplica. No hay requisito de computo asociado a este repositorio.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: ninguna soportada por este repositorio. La unica via de uso documentada es `pip install "kernels>=0.17.2" torch` y `get_kernel("SZLHOLDINGS/szl-formulas", version=1, trust_remote_code=True)`, que resuelve el artefacto desde el espacio `kernels` de Hugging Face, no desde este repositorio.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento en disco: 633 888 bytes y 12 archivos. Tamano del repo en Hugging Face: 0,0 GB.

## Comparativa con modelos similares

No hay modelos comparables en la misma categoria, porque este repositorio no es un modelo. La tabla siguiente recoge las rutas relacionadas con el mismo nombre para evitar confusiones:

| Rutas mencionadas | Que contiene | Uso |
|---|---|---|
| Repositorio `SZLHOLDINGS/szl-formulas` en Hugging Face | Tarjeta, licencia, avisos, activos y recibos (12 archivos, 633 888 bytes) | Punetero y registro de auditoria; no cargable |
| `kernels/SZLHOLDINGS/szl-formulas` en Hugging Face | Build del kernel publicado | Cargable con `kernels >= 0.16` |
| `github.com/szl-holdings/szl-formulas` | Fuente de verdad del kernel | Compilacion y verificacion mediante `hf-kernel-publish` |
| `SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-21/org-model-audit/` | Auditoria de los 401 repositorios de la organizacion | Evidencia de clasificacion `card-only` |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo: cualquier intento de cargarlo como modelo fallara. No es un artefacto utilizable en produccion.
- Seguridad: la tarjeta advierte de que existio un experimento sustituto retirado con un `model.joblib` y prohibe explicitamente usar `pickle` o `joblib.load` sobre archivos de este repositorio. Cualquier script que automatice la descarga de repositorios de SZLHOLDINGS deberia bloquear la deserializacion.
- Trazabilidad: los commits de este repositorio de modelo no son revisiones del kernel. La version vigente del kernel solo se determina por el repositorio de kernels de Hugging Face y por GitHub.
- Licencia: la documentacion de la pagina y la etiqueta del repositorio indican Apache-2.0; los activos graficos Orbit v2 se distribuyen bajo CC BY 4.0. No se especifican restricciones adicionales, pero tampoco hay declaracion de licencia sobre pesos inexistentes.
- Estado comercial y de soporte: 0 descargas y 0 likes; el contenido es un puntero actualizado por automatizacion (`hf-kernel-publish`), sin modelo asociado.
- Sin datos de sesgo, alucinacion, contexto o idioma, porque no hay modelo entrenado que evaluar.
- Si un catalogo interno muestra este ID junto a otros modelos, debe marcarse como excluido por tipo de artefacto (`card-only`) antes de cualquier test de inferencia.

## Enlaces

- Pagina de Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-formulas
- Kernel en Hugging Face: https://huggingface.co/kernels/SZLHOLDINGS/szl-formulas
- Repositorio GitHub (fuente de verdad): https://github.com/szl-holdings/szl-formulas
- Organizacion en GitHub: https://github.com/szl-holdings
- Activos de marca y licencia CC BY 4.0: https://github.com/szl-holdings/szl-brand/blob/4309f6fce89179331b0b3ed8c99494e76c5be256/kit/LICENSE
- Registro de auditoria organizativa: https://huggingface.co/SZLHOLDINGS/wave-logs (ruta `mesh/2026-12-21/org-model-audit/`)
- DOI en Zenodo: https://doi.org/10.5281/zenodo.24239653
