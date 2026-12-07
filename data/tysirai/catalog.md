# tysirai/catalog

## Resumen

TysirAI catalog no es un modelo de lenguaje, sino un repositorio de metadatos que actúa como catálogo central del ecosistema TysirAI. Contiene las fichas de datasets, los protocolos de evaluación, las especificaciones de leaderboards y las configuraciones de grafos de los modelos publicados en el zoo de TysirAI. El objetivo es mantener estos datos fuera del código y del paquete Python, de forma que puedan versionarse, validarse y actualizarse de manera independiente.

El repositorio se organiza en carpetas: `datasets/` aloja las tarjetas de dataset en formato YAML junto con sus ficheros de splits y manifiestos (sin datos reales); `protocols/<pack>/` contiene los protocolos de evaluación con versionado semántico y sus grafos de prefijos; `boards/` recoge las especificaciones de leaderboards; `configs/<pack>/` incluye las configuraciones de grafo de los modelos publicados; y `models/` y `stacks/` están vacías por ahora. Un fichero raíz `catalog.yaml` marca la raíz con el esquema `catalog/1`.

Su relevancia es operativa: el paquete TysirAI descarga el catálogo desde sus hosts en el primer uso y lo mantiene en caché, de modo que cada ejecución registra la versión de catálogo utilizada. Esto permite reproducibilidad de evaluaciones y comparaciones entre modelos y datasets, además de desacoplar los cambios de metadatos de las releases del software. No obstante, al no contener pesos ni código de inferencia, no ofrece ninguna capacidad de generación, razonamiento ni procesamiento de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un repositorio de metadatos YAML) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (los ficheros YAML están en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (no contiene pesos; ficheros YAML y manifiestos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Su "arquitectura" es una estructura de directorios con ficheros YAML validados por un script de CI (`python scripts/check.py`) que comprueba que cada tarjeta, protocolo y board carga correctamente y que cada protocolo encuentra sus datasets, splits y etiquetas. El esquema raíz se identifica con `schema: catalog/1`.

El flujo de cambios es por pull request con validación automática. Cualquier modificación de un protocolo que altere un número da lugar a una nueva versión del protocolo, nunca a una edición in situ. Cada merge a `main` se publica como una nueva versión etiquetada (`v1`, `v2`, etc.) en Hugging Face. El paquete cliente puede fijar una versión concreta (`tysirai/catalog@v1`), usar la última (`tysirai/catalog`) o apuntar a un clon local (`file:///path/to/catalog`), y cada ejecución registra la versión empleada.

## Capacidades

- Distribución versionada de tarjetas de dataset (`<name>/card.yaml`) con splits y manifiestos asociados, sin incluir los datos.
- Definición de protocolos de evaluación con versionado (`<name>-<version>.yaml`) y grafos de prefijos.
- Especificación de leaderboards mediante ficheros en `boards/`.
- Configuraciones de grafo de los modelos publicados en el zoo, bajo `configs/<pack>/`.
- Validación automática de integridad en CI: carga de tarjetas, protocolos y boards, y resolución de datasets, splits y etiquetas.
- Cliente de catálogo con caché local, comandos `tysirai catalog status` y `tysirai catalog refresh`, y configuración mediante `~/.tysirai/config.yaml` o la variable de entorno `TYSIRAI_CATALOG`.
- Registro de la versión de catálogo usada en cada ejecución, para trazabilidad y reproducibilidad.
- No ofrece generación de texto, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reproducibilidad de evaluaciones: fijar una versión del catálogo (`tysirai/catalog@v1`) en un experimento garantiza que los protocolos, splits y etiquetas empleados no cambien entre ejecuciones, lo que permite comparar resultados de forma consistente.
- Gestión del ciclo de vida de protocolos de evaluación: cuando un protocolo cambia y altera cifras, se crea una nueva versión en lugar de editar la existente, de modo que los resultados históricos siguen siendo interpretables contra la versión que los produjo.
- Publicación de leaderboards: las especificaciones en `boards/` permiten que distintas herramientas del ecosistema rendericen la misma clasificación a partir de una fuente única de verdad.
- Integración en pipelines de CI/CD: el script `scripts/check.py` valida en cada pull request que todas las tarjetas, protocolos y boards cargan y que las referencias a datasets y splits resuelven, evitando metadatos rotos en producción.
- Distribución de configuraciones de modelos del zoo: `configs/<pack>/` centraliza los grafos de los modelos publicados, de forma que el paquete cliente los obtiene y cachea sin necesidad de incluirlos en el código.
- Despliegue en entornos aislados: la opción `file:///path/to/catalog` permite usar un clon local del repositorio cuando no hay acceso a red, manteniendo el mismo formato y validación.
- Auditoría de procedencia: al registrar cada ejecución la versión de catálogo utilizada, es posible reconstruir qué definiciones exactas se aplicaron en un resultado concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni código de inferencia, por lo que no procede evaluar rendimiento de modelo.

## Requisitos de hardware

- No requiere GPU: es un repositorio de ficheros YAML y manifiestos de texto.
- Almacenamiento mínimo: el tamaño depende del número de tarjetas, protocolos y boards; los ficheros son texto plano y de pequeño tamaño individual.
- CPU y memoria: suficientes para ejecutar el script de validación `python scripts/check.py` y el cliente `tysirai` (requiere Python).
- Despliegue: clon local del repositorio o acceso a Hugging Face para la descarga y caché del catálogo; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste relevante es el de red en la primera descarga y el de validación en CI.

## Comparativa con modelos similares

| Repositorio | Contenido | Versionado | Licencia | Formato |
|---|---|---|---|---|
| tysirai/catalog | Tarjetas de dataset, protocolos, boards y configuraciones | Sí, etiquetas `v1`, `v2`, etc. | Apache-2.0 | YAML y manifiestos |
| Repositorios de modelos en Hugging Face (p. ej. pesos de LLM) | Pesos y código de inferencia | No estandarizado | Variable por modelo | safetensors, GGUF, etc. |
| Repositorios de datasets en Hugging Face | Datos y tarjetas de dataset | No estandarizado | Variable por dataset | Parquet, CSV, etc. |

No se dispone de información sobre otros catálogos de evaluación directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni ofrece ninguna capacidad de inferencia; cualquier expectativa de uso como LLM es incorrecta.
- Las carpetas `models/` y `stacks/` están vacías por ahora, por lo que el catálogo no cubre todavía tarjetas de modelo ni stacks.
- La licencia Apache-2.0 cubre el repositorio y sus ficheros, pero las tarjetas describen datasets sobre los que no conceden ningún derecho; los términos de cada dataset están en su propia tarjeta y deben revisarse por separado antes de su uso comercial.
- El contenido está redactado en inglés; no se declaran idiomas soportados más allá de eso.
- El catálogo se obtiene por red en el primer uso; en entornos sin acceso a Hugging Face es necesario un clon local vía `file://`.
- La validez de los metadatos depende de que los datasets referenciados existan y mantengan sus splits y etiquetas; el CI detecta rupturas en el momento del cambio, pero no garantiza la disponibilidad futura de recursos externos.
- No se han publicado métricas de uso, descargas ni adopción (0 descargas y 0 likes en el momento de la consulta), por lo que no hay evidencia de validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tysirai/catalog
- Proyecto TysirAI en GitHub: https://github.com/tysirai/tysirai
