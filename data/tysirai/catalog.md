# tysirai/catalog

## Resumen

`tysirai/catalog` no es un modelo de lenguaje, sino el catalogo raiz del proyecto TysirAI: un repositorio versionado que reune las fichas de datasets, benchmarks, protocolos de evaluacion, especificaciones de leaderboards, configuraciones de grafos y definiciones de tareas y modalidades. Lo mantiene el equipo de TysirAI y se distribuye en Hugging Face como una dependencia que el paquete `tysirai` descarga y cachea en el primer uso.

El problema que resuelve es de trazabilidad y reproducibilidad: los metadatos de evaluacion (que split de que dataset, con que etiquetas y que protocolo) quedan fuera del codigo y del paquete, versionados de forma independiente. Cada ejecucion registra la version del catalogo utilizada, de modo que los numeros publicados pueden reproducirse exactamente fijando una version concreta (por ejemplo `tysirai/catalog@v1`).

Es relevante ahora para cualquiera que construya pipelines de evaluacion de modelos: el catalogo incluye `tasks.yaml` con nombres de tarea, modalidades de entrada y definiciones, y `modalities.yaml` con los ejes nombrados de cada muestra, lo que permite que las tablas comparativas de literatura usen una nomenclatura consistente. El repositorio ocupa 0.0 GB y las carpetas `models/` y `stacks/` declaradas en el README estan vacias por el momento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un repositorio de catalogo de datos y metadatos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (contenido en YAML: `card.yaml`, manifiestos de splits, grafos de prefijos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene pesos, no se entrena y no ejecuta inferencia. Su estructura es una jerarquia de directorios con ficheros declarativos. `datasets/` contiene las fichas `<name>/card.yaml` con sus ficheros de splits y manifiestos, sin datos; `benchmarks/<dominio>/` contiene ficheros `<name>-<version>.yaml` que nombran y citan splits concretos de un dataset (partes oficiales o listas de identificadores de muestra) junto con sus ficheros de split; `protocols/<pack>/` define protocolos de evaluacion `<name>-<version>.yaml` con sus grafos de prefijos; `boards/` recoge especificaciones de leaderboards y `configs/<pack>/` las configuraciones de grafo de los modelos publicados en el zoo.

En la raiz, `catalog.yaml` marca el repositorio con `schema: catalog/1`. Ademas de las carpetas de fichas, dos ficheros YAML transversales definen el vocabulario: `tasks.yaml` enumera una entrada por tarea con sus modalidades de entrada, una definicion y las tareas con las que se confunde facilmente (nomenclatura compartida con las tablas de `tysirai/literature`), y `modalities.yaml` lista las modalidades que una tarea puede nombrar como entrada junto con los ejes nombrados de una muestra. La innovacion de proceso es el control de cambios: las modificaciones entran por pull request validadas por CI (`python scripts/check.py`, que comprueba que toda ficha, protocolo y board carga y que cada protocolo encuentra sus datasets, splits y etiquetas), cualquier cambio en un protocolo que altere un numero obliga a crear una nueva version en lugar de editar la existente, y cada merge a `main` se publica como version nueva (`v1`, `v2`, ...) en Hugging Face.

## Capacidades

- Distribucion de metadatos de evaluacion: fichas de dataset, manifiestos de splits, protocolos de evaluacion, leaderboards y configuraciones de grafo, consumibles por el paquete `tysirai`.
- Versionado inmutable: cada merge a `main` genera una version nueva (`v1`, `v2`, ...) publicada en Hugging Face, y las ejecuciones registran la version usada.
- Fijado de versiones y uso local: `catalog: tysirai/catalog` (ultima), `catalog: tysirai/catalog@v1` (version fijada) o `catalog: file:///path/to/catalog` (clon local), configurable en `~/.tysirai/config.yaml` o mediante la variable de entorno `TYSIRAI_CATALOG`.
- Gestion desde CLI: `tysirai catalog status` muestra la configuracion, la version en uso y la ultima disponible; `tysirai catalog refresh` actualiza a la ultima version.
- Vocabulario estandarizado de tareas y modalidades (`tasks.yaml`, `modalities.yaml`) con definiciones y confusiones frecuentes entre tareas.
- Validacion automatica en CI de la coherencia entre protocolos, datasets, splits y etiquetas.
- Generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes y capacidades multilingues: no disponibles (el repositorio no contiene un modelo).

## Casos de uso

- Reproduccion de resultados publicados: fijando `catalog: tysirai/catalog@v<N>` en la configuracion del entorno, cualquier tercero obtiene exactamente los mismos splits, etiquetas y protocolo que uso el autor de un numero reportado, y la ejecucion queda registrada con esa version.
- Integracion en pipelines de evaluacion propios: el paquete `tysirai` descarga el catalogo en el primer uso y lo cachea, de forma que los scripts de evaluacion resuelven rutas de splits y nombres de tarea sin incrustar metadatos en el codigo.
- Construccion de leaderboards: `boards/` y `protocols/<pack>/` proporcionan la especificacion declarativa de que se mide y como, reutilizable por quien quiera publicar una tabla comparable con el resto del ecosistema.
- Normalizacion de taxonomia en revisiones de literatura: `tasks.yaml` y `modalities.yaml` dan nombres canonicos de tarea con su definicion y las tareas con las que se confunde, lo que permite mapear tablas de articulos a una nomenclatura unica.
- Auditoria de cambios metodologicos: al no poder editarse un protocolo sin crear una version nueva, el historial de versiones (`v1`, `v2`, ...) documenta que cambio en la metodologia y cuando, util para revisar la comparabilidad de resultados entre fechas.
- Trabajo en entornos aislados o sin red: un clon local del repositorio referenciado con `file:///path/to/catalog` permite evaluar en maquinas sin acceso a Hugging Face manteniendo el mismo esquema `catalog/1`.
- Contribucion comunitaria de benchmarks: el flujo de pull request con la comprobacion `python scripts/check.py` valida antes del merge que la ficha nueva carga y que sus splits y etiquetas existen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el catalogo no ejecuta inferencia.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en GPU consumer: no aplica (el repositorio ocupa 0.0 GB).
- Despliegue: no procede vLLM, llama.cpp, Ollama ni TGI. El consumo se realiza mediante el paquete `tysirai` (subcomandos `tysirai catalog status` y `tysirai catalog refresh`), por clon local del repositorio o descargandolo desde Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han identificado en la informacion proporcionada repositorios comparables de catalogo de evaluacion versionado.

| Criterio | tysirai/catalog | Alternativas comparables |
|---|---|---|
| Tipo | Catalogo de metadatos (YAML) | no disponible |
| Parametros | no aplica | no disponible |
| Contexto | no aplica | no disponible |
| Licencia | Apache-2.0 | no disponible |
| Disponibilidad | Publico en Hugging Face, versiones `v1`, `v2`, ... | no disponible |

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no genera texto y no puede usarse para inferencia ni para tareas de NLP.
- Se distribuye como repositorio de metadatos; las carpetas `models/` y `stacks/` estan declaradas pero vacias, por lo que no hay fichas de modelos ni stacks disponibles todavia.
- La licencia Apache-2.0 cubre el catalogo, pero las fichas describen datasets de terceros sin conceder ningun derecho sobre ellos: los terminos de cada dataset estan en su propia ficha y deben revisarse antes de un uso comercial.
- El contenido depende de la red en el primer uso (descarga y cache del catalogo); en entornos sin acceso a Hugging Face hay que recurrir a un clon local con `file:///path/to/catalog`.
- Los cambios de protocolo que alteran numeros solo existen como versiones nuevas: comparar resultados obtenidos con versiones distintas del catalogo puede no ser valido si mediaron cambios de protocolo.
- Repositorio joven: creado el 2026-12-06 y actualizado el 2026-12-24, con 0 descargas y 1 like en el momento de la consulta.
- Licencia, idiomas y pipeline en la ficha de Hugging Face figuran como "no disponible"; la licencia Apache-2.0 se toma de la seccion 3 del README.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tysirai/catalog
- Proyecto TysirAI (GitHub): https://github.com/tysirai/tysirai
- Tablas de literatura (`tysirai/literature`): https://github.com/tysirai/literature
- Recursos de organizacion (logo): https://github.com/tysirai/.github
