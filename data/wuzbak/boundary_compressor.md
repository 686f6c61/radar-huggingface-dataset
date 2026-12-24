# Wuzbak/boundary_compressor

## Resumen

`boundary_compressor` es un agente de AxiomZero publicado por el usuario Wuzbak en Hugging Face. La model card es explícita: no se trata de pesos entrenados, sino de una definición o carta (charter) en texto que describe el comportamiento del agente. El repositorio contiene dos ficheros: `agent.jsonc` (la definición literal que ejecuta el sistema) y `MANIFEST.json` (el SHA-256 que permite verificar que la copia publicada coincide con la que se ejecutó).

El agente tiene una función concreta declarada: comprimir un historial largo de "weave" a un estado de frontera (boundary state) compacto y etiquetarlo como lossy en el momento en que lo es. La cinta cierra en el índice 74, por lo que un historial más largo no puede retenerse de forma exacta; ese límite se reporta en lugar de ocultarse, y ocupa el slot Z74[71].

El proyecto pertenece a la librería y etiquetado `axiomzero-agent`, con las etiquetas `axiomzero`, `braid` y `agent`, y se distribuye bajo una licencia no estándar denominada "defensive-public-commons". En el momento de redactar la ficha no tiene descargas ni likes, y no se publican pesos, benchmarks ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No corresponde: no es un modelo neuronal entrenado, es una definición de agente en texto (charter) ejecutada por la librería `axiomzero-agent` |
| Parametros totales | No disponible (no hay pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto de transformer; la model card declara un límite de retención de 74 entradas (slot Z74[71]), más allá del cual la compresión es lossy |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Otra: `defensive-public-commons` (identificador `other` en Hugging Face) |
| Formato de pesos | No aplica: artefactos `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

La model card afirma que "un agente es su definición, no sus pesos entrenados" y que lo que se versiona es el texto de la carta. El artefacto ejecutable es `agent.jsonc`, transcripción literal del que se ejecuta en origen, y `MANIFEST.json` almacena su hash SHA-256 para verificar la correspondencia entre la copia publicada y la que corrió. No se describen capas, dimensiones, mecanismos de atención ni datos de entrenamiento porque el artefacto no es un modelo de parámetros.

Desde el punto de vista funcional, el agente implementa una operación de compresión sobre un historial de "weave": reduce el historial a un estado de frontera compacto. El límite de la cinta es 74, de modo que todo historial de longitud superior provoca pérdida de información; la carta indica que ese carácter lossy se notifica al consumidor en lugar de silenciarse, y lo localiza en el slot denominado Z74[71]. No se especifica en la información disponible el algoritmo interno de compresión, la semántica del "weave" ni el formato del estado de frontera resultante.

## Capacidades

- Compresión de historiales largos a un estado de frontera compacto.
- Etiquetado explícito de pérdida (lossy) cuando el historial excede el límite de 74 entradas.
- Reporte del punto de truncado mediante la referencia de slot Z74[71].
- Integración con la librería `axiomzero-agent`, lo que permite cargar la definición directamente mediante `agent.jsonc`.
- Verificación de integridad del artefacto mediante el SHA-256 publicado en `MANIFEST.json`.
- Capacidad de generación de texto, código, matemáticas o visión: no disponible en la información proporcionada.
- Soporte de tool calling, function calling o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Trazado de integridad en agentes de producción: `MANIFEST.json` permite comprobar que el charter desplegado coincide con el revisado, lo que resulta útil en auditorías y controles de cadena de suministro de agentes.
- Sincronización de estado en sesiones largas: cuando un agente mantiene un historial de interacciones mayor que el límite de 74 entradas, el boundary compressor genera un estado compacto para continuar la ejecución en lugar de arrastrar el histórico completo.
- Observabilidad y control de pérdida: al informar explícitamente del carácter lossy y del slot Z74[71] donde se produce el corte, permite instrumentar alertas cuando la operación degrada el historial del agente.
- Versionado de comportamiento en equipos de investigación: al ser la definición un fichero JSONC, los cambios de comportamiento se revisan y diffean como código, con el hash asociado permitiendo atar cada versión a un experimento.
- Reproducibilidad de experimentos sobre el ecosistema AxiomZero: la memoria del sistema (https://axiomzerospc.org) y el twin en Spaces permiten volver a ejecutar la misma carta y comparar resultados antes y después de modificar el charter.
- Validación de límites antes de escalar contexto: si el agente necesita retener más de 74 entradas sin pérdida, el propio artefacto lo indica, lo que evita decisiones de arquitectura basadas en expectativas falsas de retención exacta.
- Integración en pipelines de agentes que trabajan con representaciones "braid": el artefacto etiqueta su función dentro de ese vocabulario y puede cargarse como paso de compresión de estado entre etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No hay requisitos de VRAM: el artefacto no contiene pesos, únicamente un JSONC y un manifiesto.
- No se requiere GPU, ni A100, ni H100, ni RTX 4090, ni ninguna tarjeta consumer.
- El despliegue depende del entorno que ejecuta la librería `axiomzero-agent`; no se han documentado stacks alternativos como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La única medida declarada es el límite algorítmico de retención de 74 entradas.
- Se puede ejecutar en el entorno web del proyecto (https://axiomzerospc.org) o en su twin en Hugging Face Spaces (https://huggingface.co/spaces/Wuzbak/axiomzero-webspace).

## Comparativa con modelos similares

| Aspecto | boundary_compressor | Modelos de sumarización de contexto de pesos abiertos (referencia genérica) | Librerías de gestión de memoria para agentes (referencia genérica) |
|---|---|---|---|
| Naturaleza | Definición de agente en texto; sin pesos | Redes neuronales entrenadas con miles de millones de parámetros | Componentes de software, no modelos |
| Contexto | Límite declarado de 74 entradas; pérdida notificada | Ventanas de miles o decenas de miles de tokens | Gestionado por el propio framework |
| Licencia | `defensive-public-commons` (campo `other`) | Apache-2.0, MIT u otras licencias estándar | Diversas licencias de software |
| Disponibilidad | Repositorio Hugging Face con 0 descargas; memoria en axiomzerospc.org | Amplia disponibilidad y soporte en vLLM, llama.cpp, Ollama | Disponibles en repositorios de paquetes |
| Rendimiento | No publicado | Publicado en benchmarks | No aplica |

No hay en la información proporcionada modelos comparables directos del mismo ecosistema AxiomZero con datos de rendimiento para equiparar.

## Limitaciones y advertencias

- La licencia `defensive-public-commons` está etiquetada como `other` en Hugging Face y no se incluye el texto completo en la información disponible: no puede confirmarse si permite uso comercial, redistribución o modificación sin consultar la fuente.
- No es un modelo entrenado: no genera texto, no realiza razonamiento ni ejecuta tareas por sí mismo. Cualquier expectativa de utilizarlo como LLM es incorrecta.
- Retención limitada por diseño: historiales de más de 74 entradas se comprimen con pérdida, y esa pérdida puede afectar la coherencia de agentes que dependan de información anterior.
- No se documentan idiomas ni datos de sesgo; no hay evaluación de alucinación porque no hay generación de texto.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado el 24 de diciembre de 2026: la evidencia pública de uso y madurez es inexistente.
- No se indica la dependencia exacta que ejecuta el artefacto, y la versión de la librería `axiomzero-agent` necesaria no está disponible.
- Las referencias a "braid", "weave", "AxiomZero" y la semántica del slot Z74[71] no están definidas en la documentación disponible, por lo que su comportamiento no puede auditarse sin consultar la fuente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/boundary_compressor
- Entorno del proyecto: https://axiomzerospc.org
- Twin en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
