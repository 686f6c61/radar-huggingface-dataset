# phanerozoic/seti-tools

## Resumen

`phanerozoic/seti-tools` no es un modelo de lenguaje, sino un repositorio de software científico publicado en Hugging Face. Contiene el código, los artículos y la base de datos de cobertura de una colección de búsquedas de tecnomarcas (technosignatures) y biomarcas (biosignatures) sobre archivos astronómicos públicos. El paquete se distribuye como `setitools`, con una interfaz de línea de comandos (`seti.py`) y trece módulos de familia que implementan enfoques concretos de búsqueda.

El problema que aborda es la reproducibilidad y la trazabilidad en la búsqueda de señales de origen tecnológico o biológico en datos astronómicos abiertos: cada ejecución queda registrada en una base SQLite (`coverage.db`) con el archivo consultado, la versión, la selección de objetivos, los umbrales, el nulo estadístico, la sensibilidad y el resultado tras el vetado. El repositorio ocupa 1,3 GB e incluye un registro (`LEDGER.md`) y una tabla de resultados (`RESULTS.md`) generada a partir de la base de datos.

Es relevante porque propone un flujo de trabajo auditable para un campo donde los falsos positivos y la duplicación de análisis publicados son habituales: exige búsqueda bibliográfica previa, declarar la muestra antes de descargar datos y registrar cada detección descartada con un código de vetado. No se trata de un modelo entrenado con pesos, por lo que no aplican parámetros, contexto ni cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un paquete de software científico en Python) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la documentación está en inglés) |
| Licencia | MIT y CC-BY-4.0 (`mit-and-cc-by-4.0`, con fichero `LICENSE`) |
| Formato de pesos | no disponible (código Python, SQLite y artículos; no hay pesos) |

Datos adicionales del repositorio: identificador `phanerozoic/seti-tools`, autor `phanerozoic`, tamaño 1,3 GB, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-10-16 y actualizado el 2026-10-29. Etiquetas: `seti`, `technosignatures`, `biosignatures`, `astronomy`, `region:us`. Requiere Python 3.11 o superior y un `requirements.txt` en el que `torch` solo es necesario para las rutas de GPU.

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El repositorio se organiza en torno a un paquete `setitools` con tres módulos nucleares y trece módulos de familia:

- `core.py`: configuración, acceso a red, clientes de archivo, curvas de luz, el almacén de cobertura y sus códigos de vetado.
- `science.py`: marcos de reposo, búsquedas espectrales y de radio, tendencias y fotometría.
- `catalogues.py`: lectores de catálogos compartidos entre enfoques, épocas de posiciones y el nulo de posición desplazada.
- Trece módulos de familia, cada uno con un docstring por enfoque que describe sus datos, su regla de detección y sus modos.

La interfaz es `python -I seti.py <family> <approach> <mode>`, con modos que van desde `fetch` hasta `record`, más los comandos `store card`, `store table`, `store verify` y `selftest`. La configuración se toma de las variables de entorno `SETI_DATA`, `SETI_WORK`, `SETI_CACHE`, `SETI_RESULTS` y `SETI_COVERAGE`, o de un fichero JSON externo al repositorio (`SETITOOLS_CONFIG`, o `setitools/config.json` en `%APPDATA%` o `~/.config`), con claves como `max_procs` y `max_connections` para limitar procesos y conexiones concurrentes.

El diseño metodológico es la parte más destacable: un enfoque nuevo exige una búsqueda bibliográfica sobre su conjunto de datos y su firma; si repite trabajo ya publicado sobre los mismos datos, se descarta; en caso contrario se anota en `LEDGER.md` antes de descargar nada. Los objetivos deben ser una porción declarada (un límite de distancia, una clase estelar, una condición geométrica), nunca un archivo completo. Las descargas van a `core.DATA`, los fragmentos de Breakthrough Listen a `core.CACHE` y las curvas de luz de TESS y Kepler al espejo de AWS de STScI. El trabajo en GPU se ejecuta mediante `torch` con CUDA, y las búsquedas en streaming reparten la lista de objetivos con `--list` y fusionan las partes en el modo `report`.

## Capacidades

- Búsqueda de líneas espectrales estrechas mediante división del espectro por un modelo que no puede sostener una línea sin resolver (la descripción del método queda truncada en la documentación disponible).
- Búsqueda de señales en radio sobre datos de Breakthrough Listen, con gestión de fragmentos en caché.
- Análisis de series temporales y fotometría sobre curvas de luz de TESS y Kepler obtenidas del espejo de AWS de STScI.
- Acceso a catálogos astronómicos mediante HTTP y TAP, con lectores compartidos en `catalogues.py`, gestión de épocas de posiciones y un nulo de posición desplazada.
- Registro de cobertura por ejecución y por objetivo en SQLite, con identificadores prefijados (`gaia_dr3:`, `hip:`, `kic:`, `koi:`, `tic:`, `apogee:`, `mpc:`, ficheros y canales de Breakthrough Listen, y otros como `galah:` y `vlotss:`), facetas con `#` para objetivos analizados de varias formas y códigos de vetado obligatorios para toda detección descartada.
- Autocomprobación (`selftest`) que valida el paquete y ejecuta de extremo a extremo los detectores de fibra de cielo, destello de Kepler y corrientes de meteoros sobre datos sintéticos con señales inyectadas, negativos duros y ruido puro.
- Generación y verificación de tablas de resultados (`store table` regenera `RESULTS.md`; `store verify` contrasta el almacén con el registro y con los códigos de vetado).
- Exposición de umbrales como opciones de línea de comandos (`--name value`) a partir de las palabras clave de la función principal de cada enfoque, para repetir un test sobre otro corte de catálogo sin tocar el código.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, audio, tool calling ni agentes.

## Casos de uso

- Reproducción de búsquedas publicadas de tecnomarcas: el repositorio incluye en `papers/` los artículos, sus fuentes y los datos que respaldan sus cifras, de modo que un investigador puede reejecutar un enfoque concreto con `python -I seti.py <family> <approach> <mode>` y comparar el resultado con el publicado.
- Auditoría de cobertura antes de lanzar una búsqueda nueva: `core.covered(target, approach)` responde antes de descargar datos y `store card <target>` lista todas las ejecuciones que cubrieron un objetivo, lo que evita repetir análisis y duplicar consumo de archivo.
- Búsqueda de líneas espectrales estrechas en espectros de alta resolución: el método de división por un modelo incapaz de sostener una línea sin resolver permite aislar excesos compatibles con emisión artificial en objetivos seleccionados por distancia o clase estelar.
- Análisis de señales de radio en datos de Breakthrough Listen: los fragmentos se almacenan en caché y las búsquedas en streaming reparten la lista de objetivos entre procesos para ajustarse a los límites de `max_procs` y `max_connections`.
- Búsqueda de destellos y tránsitos anómalos en curvas de luz de TESS y Kepler: el acceso al espejo de AWS de STScI y los detectores validados en `selftest` (destello de Kepler, fibra de cielo, corrientes de meteoros) permiten ejecutar pruebas de inyección sobre datos sintéticos antes de aplicar el detector a datos reales.
- Gestión de falsos positivos en un flujo de producción científica: toda detección descartada debe llevar un código de vetado de `setitools/core.py` y una nota; el sistema rechaza explicaciones sin código y también identificadores que representan valores ausentes (`gaia_dr3:-1`, `star:--`), lo que mantiene la base de datos limpia.
- Verificación de integridad de resultados antes de publicar: `store verify` comprueba la coherencia entre `coverage.db`, `LEDGER.md` y los códigos de vetado, y `store table` regenera `RESULTS.md` a partir de ambos, de modo que las cifras del artículo y las del registro no pueden divergir sin detectarse.
- Reutilización de infraestructura astronómica en otros proyectos: los clientes de archivo, el acceso HTTP y TAP, los marcos de referencia, los tests espectrales, de radio y de series temporales, la fotometría y los lectores de catálogos están separados en el paquete `setitools` y son importables de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al no ser un modelo de lenguaje, no aplican métricas como MMLU, HumanEval o GSM8K. La única validación descrita es `python -I seti.py selftest`, que comprueba el paquete y ejecuta los detectores de fibra de cielo, destello de Kepler y corrientes de meteoros sobre datos sintéticos con señales inyectadas, negativos duros y ruido puro; no se proporcionan cifras de sensibilidad, precisión ni exhaustividad de esas pruebas.

## Requisitos de hardware

- VRAM: no aplica para la mayor parte del código; `torch` con CUDA solo se usa en las rutas de GPU, y no se especifica qué enfoques las requieren ni cuánta memoria consumen.
- GPU recomendadas: no disponibles. La documentación solo indica que el trabajo en GPU se ejecuta mediante `torch` con CUDA.
- GPU de consumo: no se documenta compatibilidad con tarjetas concretas como RTX 4090; la mayoría de las búsquedas son de CPU y de red.
- Almacenamiento: el repositorio ocupa 1,3 GB, pero los datos de trabajo se descargan aparte en `SETI_DATA` (descargas masivas), `SETI_WORK` (ficheros temporales), `SETI_CACHE` (índices y fragmentos de Breakthrough Listen) y `SETI_RESULTS` (salidas de cada búsqueda), por lo que el espacio necesario depende del conjunto de datos elegido y no se cuantifica.
- Red: el acceso a archivos astronómicos, al espejo de AWS de STScI y a servicios TAP es obligatorio; el número de conexiones simultáneas se limita con `max_connections` (valor de ejemplo en la configuración: 32) y el de procesos con `max_procs` (ejemplo: 8).
- Despliegue: no aplican vLLM, llama.cpp, Ollama ni TGI. La ejecución es mediante Python 3.11 o superior con `requirements.txt` y el punto de entrada `python -I seti.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información de la búsqueda, y el repositorio no es un modelo de lenguaje sino un paquete de herramientas de búsqueda astronómica, por lo que una comparativa con modelos de parámetros y contexto no sería pertinente.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no escribe código y no admite tool calling ni uso como agente. Cualquier expectativa en ese sentido es un error de categoría.
- La documentación disponible está truncada en la sección de métodos (la descripción de líneas estrechas queda cortada), por lo que no se puede verificar el detalle de todos los enfoques.
- No se especifican los idiomas soportados por la documentación ni por la interfaz; los textos están en inglés.
- La licencia es compuesta (`mit-and-cc-by-4.0`, con `license: other` en los metadatos). Antes de uso comercial hay que revisar el fichero `LICENSE` para determinar qué parte del repositorio queda bajo MIT y qué parte bajo CC-BY-4.0, ya que los artículos y los datos asociados suelen tener condiciones distintas al código.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en octubre de 2026, por lo que no hay evidencia de uso externo ni de revisión por terceros.
- El flujo de trabajo impone restricciones fuertes: toda detección descartada necesita un código de vetado y una nota, y se rechazan identificadores que representan valores ausentes. Esto es una garantía de calidad, pero también un coste de integración para quien quiera reutilizar el almacén.
- Los umbrales, la sensibilidad y el nulo estadístico se registran por ejecución, pero no se publican valores de referencia ni curvas de sensibilidad en la información disponible, de modo que la comparabilidad entre ejecuciones depende de que el usuario consulte `RESULTS.md` y `LEDGER.md`.
- El consumo de red y de disco es significativo: las descargas masivas y los fragmentos de Breakthrough Listen se almacenan en directorios configurables, y no se documentan tamaños típicos ni estrategias de limpieza.
- No hay información sobre sesgos, alucinación ni limitaciones de contexto, porque no aplican a un paquete de software; el riesgo equivalente es el de falsos positivos astronómicos, que el sistema mitiga con el vetado codificado pero no elimina.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/phanerozoic/seti-tools
- Fichero de licencia: https://huggingface.co/phanerozoic/seti-tools/blob/main/LICENSE
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información de la búsqueda.
