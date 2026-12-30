# tysirai/catalog

## Resumen

`tysirai/catalog` no es un modelo de lenguaje, sino el repositorio de catálogo del proyecto TysirAI: un conjunto de ficheros YAML y manifiestos que describen datasets, benchmarks, protocolos de evaluación, tableros y configuraciones de los modelos publicados por el proyecto. Su función es separar los metadatos de evaluación del código y del paquete Python de TysirAI, de modo que cualquier ejecución pueda registrar exactamente qué versión del catálogo se ha utilizado.

El repositorio está organizado en directorios (`datasets/`, `benchmarks/`, `protocols/`, `boards/`, `configs/`, `models/`, `stacks/`) y ficheros de índice (`names.yaml`, `tasks.yaml`, `modalities.yaml`, `catalog.yaml`). El paquete TysirAI lo descarga en el primer uso, lo cachea y permite fijar versiones (`tysirai/catalog@v1`) o apuntar a un clon local mediante el esquema `file://`.

Es relevante ahora porque establece un mecanismo de versionado y trazabilidad para protocolos de evaluación: cada cambio en un protocolo que altere una cifra obliga a publicar una nueva versión, y cada fusión en `main` se publica como una versión nueva en Hugging Face. El repositorio ocupa 0,0 GB y no contiene pesos ni datos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de red neuronal; es un catálogo de metadatos en YAML) |
| Parametros totales | no disponible (0,0 GB de tamaño de repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los ficheros están redactados en inglés) |
| Licencia | Apache-2.0 (según la model card) |
| Formato de pesos | no disponible; el contenido son ficheros YAML, YAML de manifiestos, TSV y un `catalog.yaml` con `schema: catalog/1` |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Su "arquitectura" es una estructura de directorios y esquemas declarativos. `catalog.yaml` marca la raíz con `schema: catalog/1`. El directorio `datasets/` contiene tarjetas de dataset (`<name>/card.yaml`) con sus ficheros de splits y manifiestos, y opcionalmente `evidence.yaml` (dirección, fecha y SHA-256 del texto de licencia leído) y `clusters.tsv` (diapositiva o imagen de cada muestra cuando el identificador de muestra no la nombra). No se almacenan datos.

`benchmarks/<domain>/` agrupa benchmarks con formato `<name>-<version>.yaml`, definidos como splits con nombre y cita de un dataset (partes oficiales o ficheros de identificadores de muestra). `protocols/<pack>/` contiene protocolos de evaluación `<name>-<version>.yaml` y sus grafos de prefijos. `boards/` recoge especificaciones de leaderboards, `configs/<pack>/` las configuraciones de grafo de los modelos publicados del zoo, y `models/<name>/evidence.yaml` la evidencia de los términos de licencia de cada modelo publicado (su tarjeta vive en el repositorio del modelo). `stacks/` está vacío por ahora.

El control de cambios se hace por pull request con verificación de CI (`python scripts/check.py`): comprueba que cada tarjeta, protocolo y tablero carga, y que cada protocolo encuentra sus datasets, splits y etiquetas. Un cambio de protocolo que modifique una cifra genera una versión nueva del protocolo, nunca una edición; un renombrado de dataset se corrige en protocolos y benchmarks y el nombre antiguo se traslada a `names.yaml`. Cada fusión en `main` se publica como versión nueva (`v1`, `v2`, ...) en Hugging Face. No hay información sobre entrenamiento, RLHF ni DPO porque no hay modelo.

## Capacidades

- Descripción declarativa de datasets mediante tarjetas YAML con splits, manifiestos y evidencia de licencia (dirección, fecha y SHA-256 del texto de licencia).
- Definición de benchmarks versionados como splits con nombre y cita de un dataset.
- Definición de protocolos de evaluación versionados y de sus grafos de prefijos.
- Especificaciones de leaderboards en `boards/`.
- Configuraciones de grafo de los modelos publicados del zoo en `configs/<pack>/`.
- Registro de evidencia de licencias de modelos publicados en `models/<name>/evidence.yaml`.
- Resolución de nombres antiguos de tarjetas renombradas, de versiones de una tarjeta con las mismas muestras y de datasets derivados de otro mediante `names.yaml` (compatible desde TysirAI 0.1.8).
- Taxonomía de tareas en `tasks.yaml` (un nombre por tarea, con modalidades de entrada, definición y tareas fácilmente confundibles), usada por las tablas de literatura de `tysirai/literature`.
- Taxonomía de modalidades en `modalities.yaml`, con los ejes nombrados de una muestra.
- Distribución y cacheado vía el paquete TysirAI: `tysirai catalog status` y `tysirai catalog refresh`; configuración mediante `~/.tysirai/config.yaml` o la variable de entorno `TYSIRAI_CATALOG`, con soporte de versión fija (`tysirai/catalog@v1`) y de clon local (`file:///path/to/catalog`).
- Trazabilidad: cada ejecución registra la versión del catálogo utilizada.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: no es un modelo.

## Casos de uso

- Reproducibilidad de evaluaciones: fijar `catalog: tysirai/catalog@v1` en `~/.tysirai/config.yaml` garantiza que todos los protocolos y splits usados en una comparativa son los mismos entre ejecuciones, y la ejecución registra la versión empleada.
- Auditoría de licencias de datasets: consultar `datasets/<name>/evidence.yaml` para ver la URL, la fecha y el SHA-256 del texto de licencia leído antes de usar un dataset en un producto.
- Trazabilidad de cifras publicadas: versionar protocolos (`<name>-<version>.yaml`) permite justificar por qué un número cambió entre dos publicaciones, ya que un cambio que altera una cifra exige nueva versión de protocolo.
- Construcción de benchmarks reproducibles: definir un benchmark como `<name>-<version>.yaml` con splits citados (partes oficiales o ficheros de identificadores de muestra) para que terceros puedan reconstruir exactamente el subconjunto evaluado.
- Integración en CI de un proyecto de evaluación: ejecutar `python scripts/check.py` en un pull request para validar que todas las tarjetas, protocolos y tableros cargan y que cada protocolo encuentra sus datasets, splits y etiquetas.
- Despliegue en entornos sin acceso a Hugging Face: clonar el repositorio y apuntar `TYSIRAI_CATALOG=file:///path/to/catalog`, manteniendo el mismo esquema y las mismas comprobaciones.
- Normalización de taxonomía entre proyectos: usar `tasks.yaml` y `modalities.yaml` para mapear tareas y modalidades de entrada a nombres canónicos y evitar confusiones entre tareas similares.
- Migración tras renombrados: resolver identificadores antiguos de tarjetas mediante `names.yaml` sin romper protocolos ni benchmarks existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio contiene definiciones de benchmarks y protocolos, no resultados de evaluación de un modelo.

## Requisitos de hardware

- VRAM: no aplica; el repositorio no contiene pesos ni requiere GPU.
- GPU recomendadas: no aplica.
- Ejecución en GPU de consumo: no aplica.
- Almacenamiento: el repositorio ocupa 0,0 GB según Hugging Face; el coste real es el de los ficheros YAML, TSV y manifiestos del catálogo.
- Despliegue: no se usa vLLM, llama.cpp, Ollama ni TGI. Se consume con el paquete TysirAI (`tysirai catalog status`, `tysirai catalog refresh`) o mediante un clon local referenciado con `file://`.
- Latencia y throughput: no disponibles; el coste se limita a la descarga y lectura de los ficheros del catálogo en el primer uso, más el cacheado posterior.

## Comparativa con modelos similares

No disponible: no hay modelos comparables en la información proporcionada, ya que `tysirai/catalog` es un catálogo de metadatos de evaluación y no un modelo. Como referencia del ecosistema, cumple una función análoga a la de otros repositorios de tarjetas y especificaciones de evaluación, pero no se dispone de datos de esos repositorios en la información proporcionada.

| Aspecto | tysirai/catalog | Modelo de lenguaje típico | No disponible |
|---|---|---|---|
| Naturaleza | Catálogo de metadatos (YAML) | Pesos y arquitectura | no disponible |
| Parámetros | no aplica | variable | no disponible |
| Contexto | no aplica | variable | no disponible |
| Licencia | Apache-2.0 | variable | no disponible |
| Formato | YAML, TSV, manifiestos | safetensors, GGUF | no disponible |

## Limitaciones y advertencias

- No es un modelo: no genera texto, no razona, no ejecuta código y no admite tool calling ni agentes.
- La licencia Apache-2.0 cubre el catálogo, pero las tarjetas describen datasets y no conceden ningún derecho sobre ellos; los términos de cada dataset están en su propia tarjeta. Verificar siempre `evidence.yaml` antes de un uso comercial.
- El repositorio no contiene datos: los splits y manifiestos referencian datasets externos, de modo que la disponibilidad y la integridad de estos dependen de terceros.
- Las comprobaciones de CI (`scripts/check.py`) validan que las tarjetas, protocolos y tableros cargan y que los protocolos encuentran sus datasets, splits y etiquetas, pero no validan la exactitud científica de las definiciones.
- Los cambios que alteran cifras exigen nueva versión de protocolo; fijar la versión del catálogo es imprescindible para comparar resultados entre ejecuciones.
- `stacks/` está vacío en la versión descrita; no hay contenido en ese directorio.
- El repositorio registra 0 descargas y 1 like en Hugging Face en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.
- No se dispone de información sobre sesgos, alucinación, cobertura idiomática ni latencia, porque no hay modelo implicado.
- Los identificadores de muestra pueden no nombrar la imagen o diapositiva de origen; en esos casos se depende de `clusters.tsv`, cuya ausencia puede dificultar la localización de la muestra.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/catalog
- Repositorio del proyecto: https://github.com/tysirai/tysirai
- Tablas de literatura: https://github.com/tysirai/literature
- Logo del proyecto: https://raw.githubusercontent.com/tysirai/.github/main/profile/logo.svg
- Ficheros de índice citados en la model card: `names.yaml`, `tasks.yaml`, `modalities.yaml`, `catalog.yaml`
