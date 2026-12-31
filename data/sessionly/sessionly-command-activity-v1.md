# sessionly/sessionly-command-activity-v1

## Resumen

Sessionly Command Activity v1 es un clasificador multi-etiqueta de comandos de shell desarrollado por Sessionly, pensado para inferencia local sin ejecutar el comando. El modelo toma únicamente el texto del comando y devuelve un conjunto de actividades (por ejemplo, `git status && cargo test` produce `test` y `git`), lo que permite describir el trabajo realizado en una sesión de programación sin evaluar el comando en el sistema.

Está construido como un fine-tuning de `jinaai/jina-embeddings-v2-base-code` con una cabeza de clasificación multi-etiqueta sobre 10 posibles actividades (explore, edit, test, build, install, git, hosting, run, filesystem y lint), y se distribuye como un grafo ONNX de 161.471.367 bytes con cuantización dinámica de pesos de 8 bits sin signo. El repositorio ocupa aproximadamente 0,2 GB y se publica bajo licencia Apache 2.0.

Su relevancia actual radica en que resuelve una tarea muy concreta dentro de herramientas de desarrollador (etiquetado de trazas de agentes de código) con una política de decisión determinista (`policy.json`), cobertura medida y un coste de ejecución bajo: puede correr offline en CPU en equipos de sobremesa (validado en un Intel i9-11900H con ONNX Runtime 1.32.0).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base: `jinaai/jina-embeddings-v2-base-code`) con cabeza de clasificación multi-etiqueta de 12 salidas; exportado a ONNX |
| Parámetros totales | No disponible de forma explícita (peso del grafo ONNX: 161.471.367 bytes en cuantización dinámica uint8) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 512 tokens con solapamiento de 64 tokens; hasta 4 ventanas por comando; abstención por encima de 65.536 bytes UTF-8 |
| Tipos de cuantización | Cuantización dinámica con pesos de 8 bits sin signo (uint8) en el grafo ONNX |
| Idiomas soportados | No disponibles (el modelo opera sobre texto de comandos de shell) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) junto a `tokenizer.json`, `policy.json` y `predict.py` |

## Arquitectura y entrenamiento

El modelo parte de Jina Embeddings v2 Base Code, un encoder transformer especializado en código, y le añade una cabeza multi-etiqueta con 12 salidas (las 10 actividades más `read`, `search` e `inspect`, que se agregan en `explore` tomando el logit máximo). La inferencia se realiza ventana a ventana: se tokeniza con tokens especiales y sin padding, se alimenta una entrada `int64` de rango 1 llamada `ids`, y se obtiene un array de logits de forma `[1, 12]`; para comandos largos se conserva el logit máximo por salida entre ventanas. El worker aplica una sigmoide independiente por actividad, selecciona probabilidades ≥ 0,35 y solo devuelve un conjunto no vacío cuando el producto de probabilidades seleccionadas y complementos supera el umbral definido en `policy.json`; en caso contrario, el modelo se abstiene (etiqueta nula).

El fine-tuning se realizó sobre 22.265 comandos, combinando ejemplos propios del proyecto y comandos extraídos de trazas públicas de agentes de programación (datasets `risenlab/agentlogs`, `nebius/SWE-rebench-openhands-trajectories`, `hanspeterlyngsoeraaschoujensen/swerebench-openhands-100m-max64k` y `ByteDance-Seed/Multi-SWE-bench_trajs`). Las anotaciones de entrenamiento incluyeron etiquetas de OpenAI/Codex y Claude, y en caso de desacuerdo las actividades disputadas podían recibir objetivos fraccionarios. El fichero `NOTICE` documenta las revisiones de origen y los cambios aplicados sobre los datos.

## Capacidades

- Clasificación multi-etiqueta de comandos de shell en 10 actividades: explore, edit, test, build, install, git, hosting, run, filesystem y lint.
- Manejo de comandos compuestos con operadores como `&&`: el ejemplo de la model card asigna `test` y `git` a `git status && cargo test`.
- Capacidad de abstención explícita (conjunto de etiquetas nulo) cuando la confianza agregada no alcanza el umbral de `policy.json`.
- Procesamiento de comandos de hasta 65.536 bytes UTF-8 mediante ventanas de 512 tokens con solapamiento de 64.
- Ejecución completamente local y offline tras instalar `numpy`, `onnxruntime` y `tokenizers` (Python 3.10 o superior).
- No requiere ejecutar el comando: trabaja exclusivamente sobre el texto.
- Salida acompañada de una puntuación de confianza que actúa como señal de ranking (no está garantizada su calibración probabilística).

## Casos de uso

- Etiquetado de trazas de agentes de código: procesar comandos registrados en trayectorias de agentes para generar descripciones de actividad por paso, sin re-ejecutar comandos ni enviar datos a la nube; el límite de 65.536 bytes y las cuatro ventanas permiten cubrir la mayoría de comandos reales de una sesión.
- Telemetría y auditoría de sesiones de desarrollo: agregar métricas de cuánto tiempo se dedica a test, build, git o edit, usando las etiquetas como descripción editable y no como verdad absoluta.
- Clasificación previa a la ejecución en entornos de desarrollo: etiquetar comandos antes de lanzarlos para enrutar avisos o documentación, aunque la model card advierte explícitamente de no usar la salida para decisiones de seguridad ni para ejecución automática.
- Análisis de datasets de trayectorias SWE-bench: normalizar y anotar comandos de datasets como `nebius/SWE-rebench-openhands-trajectories` o `Multi-SWE-bench_trajs` con un etiquetado reproducible (modelo y política congelados antes de cada test).
- Resúmenes de actividad en dashboards de equipos: traducir secuencias de comandos a un lenguaje común de actividades (explore, edit, test…) para visualizaciones internas, teniendo en cuenta que no se recomienda usar la salida para rankings de personas o agentes.
- Filtrado de registros antes de almacenar: descartar o anonimizar comandos según su actividad, manteniendo el procesamiento local para evitar registrar secretos presentes en las líneas de comando.
- Investigación sobre clasificación de comandos: punto de partida reproducible con ONNX en CPU y política explícita, útil para comparar contra anotadores humanos o modelos como Claude y Grok.

## Benchmarks y rendimiento

La model card publica una evaluación en la que se mide la coincidencia exacta con revisores de IA (Claude y Grok) sobre comandos que el modelo respondió. Cualquier actividad ausente o sobrante cuenta como error.

| Muestra retenida | Cobertura | Coincidencia exacta con Claude | Coincidencia exacta con Grok |
|---|---:|---:|---:|
| AgentLogs | 873/1.000 (87,3 %) | 800/873 (91,6 %) | 800/873 (91,6 %) |
| Terminal-Bench trajectories | 750/1.000 (75,0 %) | 686/750 (91,5 %) | 683/750 (91,1 %) |

Ambos revisores trabajaron por separado con una guía común y las filas con desacuerdo se mantuvieron en las dos comparaciones. AgentLogs empleó repositorios retenidos; la segunda muestra utilizó ensayos no vistos de 89 tareas. El grafo sin firmar reprodujo todas las probabilidades de salida del grafo firmado original en estas 2.000 entradas sobre un i9-11900H con VNNI; en una comprobación adicional de 16 comandos con AVX2 emulado se reprodujeron las 16 decisiones de etiqueta.

## Requisitos de hardware

- Inferencia en CPU: validada en un Intel i9-11900H con ONNX Runtime 1.32.0; el grafo ocupa unos 161 MB, por lo que cabe cómodamente en memoria de cualquier portátil moderno.
- VRAM estimada: no disponible de forma explícita; con cuantización dinámica uint8 y un modelo base de tamaño base-code, el requisito es del orden de unos pocos cientos de MB en GPU, y puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no disponible; el modelo se distribuye para ejecución con ONNX Runtime, no se mencionan GPUs concretas en la información proporcionada.
- Cabe en GPU de consumo: sí, siempre que haya un backend de ONNX Runtime compatible; la model card no lista modelos de GPU concretos.
- Opciones de despliegue: ONNX Runtime con `numpy`, `onnxruntime` y `tokenizers` en Python 3.10+; el worker nativo de Sessionly y las librerías de runtime específicas de plataforma se distribuyen por separado.
- Latencia y throughput estimados: no disponibles; solo se indica que las puntuaciones de confianza pueden variar según la CPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de referencia de alternativas.

## Limitaciones y advertencias

- El modelo lee solo el texto del comando: no puede saber si un comando tuvo éxito ni interpretar su resultado.
- Los comandos multi-paso, los programas en línea y los lanzamientos de servicios son más difíciles; en la muestra de Terminal-Bench solo 34 de los 62 comandos respondidos que ambos revisores consideraron multi-actividad coincidieron con su conjunto de referencia completo.
- La cobertura es menor en Terminal-Bench (75,0 %) que en AgentLogs (87,3 %), así que el modelo se abstiene con más frecuencia en ese tipo de carga.
- Las comparaciones con Claude y Grok no establecen precisión ni completitud humanas en otros flujos de trabajo.
- La puntuación de confianza es una señal de ranking, sin garantía de calibración probabilística, y puede variar según la CPU.
- El modelo devuelve como máximo un conjunto de etiquetas de las 10 actividades definidas; puede no reflejar actividades no representadas.
- Los comandos pueden contener secretos: se recomienda mantenerlos en local y evitar registrarlos.
- Evitar usar la salida para decisiones de seguridad, ejecución automática de comandos, conteos completos de actividad, atribución de costes o rankings de personas o agentes.
- Los idiomas soportados no están documentados; el dominio está limitado a texto de comandos de shell.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sessionly/sessionly-command-activity-v1
- Repositorio de Sessionly: https://github.com/KIvanow/sessionly
- Modelo base: https://huggingface.co/jinaai/jina-embeddings-v2-base-code
- Fichero NOTICE: https://huggingface.co/sessionly/sessionly-command-activity-v1/blob/main/NOTICE
- Dataset AgentLogs: https://huggingface.co/datasets/risenlab/agentlogs
- Dataset Terminal-Bench trajectories: https://huggingface.co/datasets/yoonholee/terminalbench-trajectories
- Dataset SWE-rebench OpenHands trajectories: https://huggingface.co/datasets/nebius/SWE-rebench-openhands-trajectories
- Dataset swerebench-openhands-100m-max64k: https://huggingface.co/datasets/hanspeterlyngsoeraaschoujensen/swerebench-openhands-100m-max64k
- Dataset Multi-SWE-bench trajs: https://huggingface.co/datasets/ByteDance-Seed/Multi-SWE-bench_trajs
