# SZLHOLDINGS/szl-lineage-ledger

## Resumen

`SZLHOLDINGS/szl-lineage-ledger` no es un modelo de inteligencia artificial, sino una herramienta de software publicada como espejo de un repositorio de GitHub en Hugging Face. Implementa el concepto de Verifiable Lineage Ledger (VLL), una capacidad propuesta por Nemotron y llevada a implementación operativa por SZL Holdings. Su función es generar un registro criptográfico de linaje para cualquier modelo alojado en Hugging Face: calcula el sha256 de cada archivo (incluidos los pesos, sin descargarlos) y los agrega en un único hash raíz anclable a un libro de recibos.

La relevancia de la herramienta radica en que convierte la afirmación "el modelo X es el mismo conjunto de pesos que evaluamos en la fecha D" en una comprobación verificable en lugar de una aserción. El repositorio contiene únicamente código y documentación; no incluye pesos de modelo. Se distribuye bajo licencia MIT y está etiquetado como espejo de GitHub (`github-mirror`), con el repositorio original como fuente de verdad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta de software, no modelo de IA) |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No aplica: se trata de una utilidad de línea de comandos escrita en Python, instalable mediante `pip install .`, que expone los subcomandos `lineage`, `root` y `verify`. El mecanismo de funcionamiento consiste en obtener los hashes sha256 de los objetos LFS directamente desde el Hub (OIDs calculados por Hugging Face para los objetos almacenados) y descargar y hashear directamente los archivos de texto pequeños. El hash raíz se calcula como el sha256 de la lista canónica de archivos (ruta, sha256 y tamaño por línea, ordenada por ruta), de modo que modificar un solo byte de un archivo de pesos en cualquier punto de la cadena altera el hash raíz.

El diseño declara explícitamente sus límites: no descarga pesos para hashearlos, no realiza hashing local directo de todos los archivos, no verifica sin un hash raíz registrado (`--root <sha256>`) y no afirma verificación más allá de lo medido. El anclaje al libro de recibos y la publicación en wave-logs se describen como posibilidades, no como comportamiento automático. No existe información sobre entrenamiento, datasets ni ajuste fino porque no es un modelo entrenado.

## Capacidades

- Generación de registros de linaje criptográfico en formato JSON para modelos de Hugging Face.
- Cálculo de un hash raíz único a partir de la lista canónica de archivos del repositorio del modelo.
- Verificación de un modelo frente a un hash raíz previamente registrado mediante el subcomando `verify`.
- Obtención de hashes sha256 de archivos LFS sin descargar los pesos (OIDs calculados por el Hub).
- Descarga y hashing directo de archivos de texto pequeños.
- Etiquetado explícito de las fuentes de hash para distinguir lo medido de lo no medido.
- Integración declarada con el enrutador interno `szl_router` (ruta de asistente `szl-nemotron`, revisión de gobernanza por Kimi Pro).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Auditoría de cadena de suministro de modelos: antes de desplegar un modelo en producción, ejecutar `szl-vll lineage <repo>` y archivar el hash raíz para demostrar posteriormente qué pesos exactos se evaluaron y desplegaron.
- Verificación de integridad en pipelines de CI/CD: integrar `szl-vll verify <repo> --root <sha256>` como paso de comprobación que falle si los pesos del modelo han cambiado respecto al hash raíz registrado.
- Reproducibilidad de evaluaciones: asociar un hash raíz a cada informe de benchmarks para que la afirmación "evaluamos estos pesos en la fecha D" sea comprobable por terceros.
- Gobernanza de un catálogo interno de modelos: el repositorio menciona 209 modelos del estate que llevan el nombre de la casa; la herramienta permite asignar a cada uno una huella a prueba de manipulación.
- Publicación de wave-logs: anclar los hashes raíz a un registro público o interno para que cualquier consumidor pueda verificar la correspondencia entre modelo y evaluación.
- Control de deriva en modelos espejo: detectar si un repositorio espejo en Hugging Face se ha desviado del repositorio fuente de GitHub comparando hashes raíz entre snapshots.
- Cumplimiento normativo y trazabilidad: documentar el linaje criptográfico de los modelos usados en un sistema regulado sin necesidad de descargar ni almacenar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo de IA, no aplican métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: no aplica; es una herramienta de línea de comandos en Python que no ejecuta inferencia.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo con Python y conectividad al Hub de Hugging Face.
- Opciones de despliegue: instalación local mediante `pip install .`; ejecución como CLI (`szl-vll lineage`, `szl-vll root`, `szl-vll verify`); integración en pipelines de CI/CD.
- Latencia y throughput: no disponibles. El coste depende del número de archivos del repositorio objetivo y de la descarga de los archivos de texto pequeños; los hashes LFS se obtienen sin descargar los pesos.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada herramientas comparables de linaje criptográfico para modelos de Hugging Face.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no debe evaluarse como tal.
- El repositorio de Hugging Face es un espejo de GitHub tomado el 2026-12-14 y puede estar desactualizado respecto al repositorio fuente.
- No contiene pesos de modelo; cualquier uso que espere pesos fallará.
- Los hashes de archivos LFS son OIDs sha256 calculados por el Hub, no hashes locales directos de los pesos; la verificación depende de la integridad de esos OIDs.
- La verificación requiere un hash raíz registrado previamente (`--root <sha256>`); sin él no hay comprobación posible.
- No se afirma verificación más allá de lo medido: el propio repositorio advierte que nada se declara verificado si no se ha medido.
- El anclaje al libro de recibos y la publicación en wave-logs se describen como posibilidades, no como funcionalidad automática.
- El ámbito clínico y la aceptación de datos de paciente (PHI) se declaran como UNKNOWN; no hay frontera clínica ni de aceptación de datos especificada.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción externa.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-lineage-ledger
- Repositorio GitHub (fuente de verdad): https://github.com/szl-holdings/szl-lineage-ledger
- Commit del espejo: https://github.com/szl-holdings/szl-lineage-ledger/commit/7f6beb57613681e2bde0850ee65119085edefbc0
