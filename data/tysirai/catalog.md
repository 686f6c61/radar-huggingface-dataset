# tysirai/catalog

## Resumen

`tysirai/catalog` no es un modelo de lenguaje, sino un repositorio de datos que actúa como catálogo central del proyecto TysirAI. Contiene las fichas (cards) de los datasets, benchmarks, protocolos de evaluación, especificaciones de leaderboards y configuraciones de los modelos publicados en su "zoo", todo ello separado del código y del paquete Python del proyecto.

El repositorio está organizado en carpetas (`datasets/`, `benchmarks/`, `protocols/`, `boards/`, `configs/`, `models/`, `stacks/`) con ficheros YAML versionados. El paquete TysirAI lo descarga automáticamente en el primer uso y lo cachea localmente, permitiendo fijar versiones concretas mediante referencias como `tysirai/catalog@v1`. Cada ejecución registra la versión del catálogo utilizada, lo que aporta trazabilidad a las evaluaciones.

Su relevancia radica en que centraliza la definición de los datos y protocolos de evaluación de TysirAI de forma reproducible y auditable: los cambios se revisan por pull request con validación en CI y cada fusión a `main` se publica como una nueva versión en Hugging Face. Está bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de catálogo de datasets, benchmarks y protocolos, no un modelo) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica: ficheros YAML de cards, splits, manifiestos y grafos de protocolos |

## Arquitectura y entrenamiento

No aplica: `tysirai/catalog` no es un modelo entrenado. Se trata de un repositorio estructurado con un fichero raíz `catalog.yaml` (esquema `schema: catalog/1`) y una jerarquía de carpetas que define:

- `datasets/`: cards de datasets (`<name>/card.yaml`) con sus ficheros de splits y manifiestos, sin datos.
- `benchmarks/<domain>/`: benchmarks versionados (`<name>-<version>.yaml`) que referencian splits con nombre y cita de un dataset.
- `protocols/<pack>/`: protocolos de evaluación (`<name>-<version>.yaml`) y sus grafos de prefijos.
- `boards/`: especificaciones de leaderboards.
- `configs/<pack>/`: configuraciones de grafo de los modelos publicados en el zoo.
- `models/` y `stacks/`: cards de modelos y stacks, vacías por el momento.

El flujo de trabajo es reproducible: los cambios se envían por pull request y se validan mediante CI (`python scripts/check.py`), que comprueba que cada card, protocolo y board cargan correctamente y que cada protocolo encuentra sus datasets, splits y etiquetas. Un cambio en un protocolo que altere un número genera una nueva versión del protocolo, nunca una edición. Cada fusión a `main` se publica como nueva versión (`v1`, `v2`, ...) en Hugging Face.

## Capacidades

- Distribución y caché automática del catálogo mediante el paquete TysirAI (`tysirai catalog status` y `tysirai catalog refresh`).
- Fijado de versiones del catálogo (`tysirai/catalog@v1`) o uso de un clon local (`file:///path/to/catalog`) mediante `~/.tysirai/config.yaml` o la variable de entorno `TYSIRAI_CATALOG`.
- Registro de la versión del catálogo utilizada en cada ejecución, para trazabilidad.
- Definición versionada de datasets, splits, benchmarks, protocolos de evaluación y leaderboards.
- Validación automática en CI de la integridad de cards, protocolos, datasets, splits y etiquetas.
- Publicación versionada en Hugging Face tras cada fusión a `main`.
- No incluye generación de texto, razonamiento, código, visión ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- Evaluación reproducible de modelos del zoo de TysirAI: el paquete descarga el catálogo y aplica los protocolos de evaluación versionados, registrando la versión usada para que los resultados sean comparables entre ejecuciones.
- Auditoría de benchmarks: los ficheros `benchmarks/<domain>/<name>-<version>.yaml` citan y referencian splits concretos de un dataset, lo que permite verificar exactamente qué datos se usaron en cada medición.
- Gestión de leaderboards: las especificaciones en `boards/` permiten publicar y mantener leaderboards con reglas explícitas y versionadas.
- Integración en pipelines de investigación: fijando una versión del catálogo (`@v1`) o un clon local, los equipos pueden congelar el conjunto de datos y protocolos para experimentos a largo plazo.
- Contribución comunitaria a datasets y protocolos: cualquier cambio entra por pull request y pasa por CI, lo que facilita revisar nuevas cards o protocolos sin romper referencias existentes.
- Reproducibilidad de publicaciones: al registrarse la versión del catálogo en cada ejecución, un artículo o informe puede citar la versión exacta empleada en sus resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene definiciones de benchmarks y protocolos, pero no resultados de evaluación de modelos.

## Requisitos de hardware

- No requiere GPU: es un repositorio de ficheros YAML y manifiestos que el paquete TysirAI descarga y cachea en disco.
- Espacio en disco mínimo: el tamaño depende del número de cards, splits y grafos de protocolos; no se incluyen datos de los datasets.
- No aplica VRAM, cuantización ni despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles (no es un modelo de inferencia).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada repositorios comparables de catálogos de datasets y protocolos de evaluación.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni realiza inferencia; no debe evaluarse como tal.
- Las carpetas `models/` y `stacks/` están vacías por el momento, según la model card.
- La licencia Apache-2.0 cubre las cards y el repositorio, pero las cards describen datasets y no conceden ningún derecho sobre ellos: los términos de cada dataset están en su propia card.
- El repositorio no contiene datos, solo definiciones y manifiestos; su utilidad depende de que los datasets referenciados estén disponibles y accesibles.
- El proyecto está en fase temprana (0 descargas, 1 like en Hugging Face en el momento de la consulta), por lo que la estabilidad de la API y del esquema puede cambiar entre versiones.
- Los cambios en protocolos que alteran números generan nuevas versiones; los consumidores deben fijar versiones si necesitan comparabilidad estricta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tysirai/catalog
- Proyecto TysirAI en GitHub: https://github.com/tysirai/tysirai
