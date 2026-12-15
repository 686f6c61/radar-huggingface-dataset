# SZLHOLDINGS/retrieval-bench

## Resumen

`SZLHOLDINGS/retrieval-bench` no es un modelo de inteligencia artificial, sino un repositorio de código y documentación espejo (mirror) de un proyecto alojado en GitHub bajo la organización SZL Holdings. Su contenido se centra en el código fuente de un banco de pruebas (benchmark) para sistemas de recuperación de información, junto con la infraestructura de verificación de recibos (receipts) y evidencias asociadas. La model card indica explícitamente que el repositorio no contiene pesos de modelo.

El propósito del proyecto es evaluar distintas familias de recuperación —densa, dispersa (sparse/BM25), reranking, híbrida y multivector (interacción tardía estilo ColBERT)— bajo un contrato de evidencias que exige recibos vinculados a consultas, con hashes de corpus, qrels, revisión del modelo y configuración. La publicación de resultados es fail-closed: solo se exportan métricas de recibos verificados por cadena de hashes y marcados como `MEASURED`.

Su relevancia actual es metodológica: propone un marco reproducible y auditable para comparar sistemas de recuperación, evitando que las afirmaciones de rendimiento se mezclen entre poblaciones de consultas distintas. En el estado descrito, solo existe una fila medida (BM25 disperso sobre un fixture de 2 consultas y 3 documentos); el resto de carriles permanecen sin evidencia admitida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de código y documentación, sin pesos de modelo) |
| Parametros totales | No disponible (no contiene pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (el repositorio declara no contener pesos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento que describir: el artefacto es un repositorio de software. Su diseño técnico gira en torno a un arnés de evaluación de recuperación que soporta rutas densas (ANN), dispersas (BM25), de reranking, híbridas y multivector con puntuación MaxSim sobre embeddings por token. Cada ejecución genera recibos vinculados a la consulta que fijan corpus, conjunto de consultas, qrels, revisión del modelo, configuración y hashes de resultados.

El contrato de evidencias impone varias salvaguardas: los recibos y sus métricas deben ser objetos JSON, se rechazan claves duplicadas y números no finitos, y un registro malformado invalida toda la cadena dejando intacto el fichero de resultados previo. La cadena de recibos es tamper-evident pero no firmada, por lo que prueba continuidad e integridad, no identidad de firmante ni de hardware. Los carriles denso y de reranking llaman a servicios remotos configurados por el operador mediante la variable `RETRIEVAL_BENCH_ENDPOINTS` (URLs absolutas separadas por comas, coincidencia exacta); si la variable no está definida, esos carriles devuelven `BLOCKED` y nunca se emite una petición a una URL elegida por el llamante. Las redirecciones se rechazan antes de cualquier petición de seguimiento.

## Capacidades

- Evaluación de recuperación dispersa mediante BM25.
- Evaluación de recuperación densa con índices ANN y servicios de embeddings remotos.
- Evaluación de reranking con servicios remotos configurables.
- Evaluación híbrida combinando carriles denso y disperso.
- Evaluación multivector con embeddings de interacción tardía por token y puntuación MaxSim.
- Generación de recibos de ejecución vinculados a consulta con hashes de integridad.
- Verificación fail-closed de la cadena de recibos y exportación selectiva de filas `MEASURED`.
- Publicación consolidada de resultados mediante `tools/sync_results.py` hacia un payload público.
- Control de admisión de endpoints remotos por lista blanca del operador y rechazo de redirecciones.

## Casos de uso

- Auditoría de afirmaciones de rendimiento en recuperación: el repositorio permite comprobar que una métrica publicada procede de un recibo admitido con corpus, qrels y revisión de modelo fijados, evitando comparaciones entre poblaciones de consultas distintas.
- Integración en pipelines de evaluación continua: un equipo puede ejecutar el arnés sobre su corpus y generar recibos verificables en cada cambio de modelo o de índice, de modo que las regresiones queden registradas con trazabilidad.
- Validación de sistemas RAG en producción: los carriles denso, disperso e híbrido permiten medir de forma separada el recuperador y el reranker antes de desplegar un asistente sobre documentación interna.
- Comparación de familias de recuperación: el soporte de BM25, ANN, híbrido y multivector bajo el mismo arnés facilita decidir qué familia conviene para un corpus concreto sin cambiar de herramienta de medida.
- Verificación de integridad de resultados en entornos regulados: la cadena de hashes tamper-evident y el rechazo de registros malformados aportan un registro de auditoría útil cuando las métricas deben justificarse ante terceros.
- Control de acceso a servicios externos: la lista blanca `RETRIEVAL_BENCH_ENDPOINTS` y el bloqueo por defecto permiten operar carriles remotos sin exponer el arnés a peticiones hacia URLs arbitrarias.
- Publicación de resultados en un panel público: `tools/sync_results.py` exporta únicamente filas verificadas, lo que sirve para alimentar el espacio `SZLHOLDINGS/szl-bench-suite` sin filtrar estados no medidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio repositorio declara un único estado admitido: una fila `MEASURED` de BM25 disperso sobre el fixture `fixtures/sparse-bm25-seed-v1` (2 consultas y 3 documentos), además de un recibo génesis en estado `BLOCKED`. El artefacto `evidence/eclipse-native-repaired-20260905.json` se describe como control sintético local del verificador (`scope: LOCAL_FIXTURE_VERIFIER_CONTROLS`, hardware de fixture, fechado 2000-01-01) y no debe presentarse como evidencia de rendimiento medido en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos de modelo.
- GPU recomendadas: no disponibles; el proyecto no especifica requisitos de acelerador.
- Cabe en GPU de consumo: no aplica.
- Opciones de despliegue: ejecución del arnés y de las herramientas de verificación en Python; los carriles denso y de reranking requieren servicios remotos de embeddings o reranking configurados por el operador.
- Latencia y throughput: no disponibles. El único dato de escala publicado es el tamaño del fixture semilla (2 consultas, 3 documentos), insuficiente para caracterizar rendimiento.

## Comparativa con modelos similares

No disponible. El artefacto es un repositorio de benchmark y verificación de evidencias, no un modelo, por lo que no existe una comparativa de parámetros, contexto o licencia con modelos de la misma categoría. Como referencia de su función, el propio repositorio cita otros proyectos de la misma organización con los que se reparte responsabilidades: `szl-holdings/szl-retrieval-bench` (arnés de medición que produce los recibos), `szl-holdings/frontier-bench` (publicador consolidado) y `szl-holdings/szl-wave1-report` (informe de bakeoff de la ola 1).

## Limitaciones y advertencias

- No contiene pesos de modelo: cualquier uso como modelo de IA es inválido.
- Es un espejo de GitHub tomado el 2026-12-14 en el commit `db01ce740ee0`; la fuente de verdad es el repositorio de GitHub y este snapshot puede estar desactualizado.
- El estado de evidencia es mínimo: una única fila `MEASURED` (BM25 disperso, 2 consultas, 3 documentos) y un recibo génesis `BLOCKED`. Los carriles denso, híbrido, reranking y multivector no tienen rendimiento medido admitido.
- El soporte de implementación de un carril no constituye evidencia de paridad ni de superioridad medida.
- La cadena de recibos es tamper-evident pero no está firmada: prueba continuidad e integridad, no identidad de firmante ni de hardware.
- Las comprobaciones de admisión validan estructura e integridad, no la veracidad de las mediciones aportadas por el llamante.
- Sin `RETRIEVAL_BENCH_ENDPOINTS` definida, todos los carriles remotos devuelven `BLOCKED`; las redirecciones se rechazan.
- El límite de datos no clínicos o sin PHI a nivel de repositorio figura como UNKNOWN en la documentación; `evidence/eclipse-native-repaired-20260905.json` es un control sintético del verificador y no evidencia de benchmark.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/retrieval-bench
- Repositorio GitHub (fuente de verdad): https://github.com/szl-holdings/retrieval-bench
- Commit del snapshot: https://github.com/szl-holdings/retrieval-bench/commit/db01ce740ee0f618aebe0205d95e95cfe1e89105
- Organización en GitHub: https://github.com/szl-holdings
- Arnés de medición: https://github.com/szl-holdings/szl-retrieval-bench
- Publicador consolidado: https://github.com/szl-holdings/frontier-bench
- Informe de bakeoff ola 1: https://github.com/szl-holdings/szl-wave1-report
- Espacio de Hugging Face con el panel: https://huggingface.co/spaces/SZLHOLDINGS/szl-bench-suite
- Producto: https://a-11-oy.com
- Prueba: https://a11oy.net
