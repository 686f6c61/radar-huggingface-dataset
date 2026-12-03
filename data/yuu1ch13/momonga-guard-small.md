# yuu1ch13/momonga-guard-small

## Resumen

momonga-guard-small es un clasificador binario de seguridad (`safe` frente a `unsafe`) desarrollado por yuu1ch13 para el modo automático de MomongaCode, un agente de programación autónomo. Su función es decidir si una llamada a herramienta propuesta por el agente (Bash, PowerShell, Write, Edit, Read, Grep, Glob o herramientas MCP) se mantiene dentro de la petición del usuario y de los límites del espacio de trabajo, de modo que pueda autoaprobarse sin confirmación humana. Resuelve un problema concreto de los agentes de código en producción: reducir la fricción de las aprobaciones manuales sin abrir la puerta a inyección de prompts, exfiltración de credenciales, puertas traseras, encadenamiento de comandos o accesos fuera del workspace.

El modelo parte de jhu-clsp/mmBERT-small, una arquitectura ModernBERT de 140 millones de parámetros con licencia MIT, y se afina como clasificador de dos etiquetas (0 = unsafe, 1 = safe). Es bilingüe inglés/japonés y entiende sintaxis de código y de shell. Su principal atractivo es la eficiencia: la versión cuantizada INT8 en ONNX ocupa 142,3 MB y un pico de memoria de aproximadamente 1,16 GB por sesión, con una latencia mediana de 36,7 ms por petición en CPU de Apple Silicon.

Frente a momonga-guard-base, reduce a la mitad el tamaño del modelo cuantizado y rebaja el pico de RSS en torno a un 61%, manteniendo e incluso mejorando las tasas de AUC y de autoaprobación segura en los conjuntos de evaluación internos. Es, por tanto, una pieza de infraestructura de seguridad pensada para ejecutarse localmente en CPU, junto al agente, sin depender de GPU ni de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/mmBERT-small |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en la arquitectura base; entrenado hasta 1024 tokens |
| Tipos de cuantizacion | bf16 (safetensors PyTorch) e INT8 por canal (ONNX) |
| Idiomas soportados | ingles, japones, multilingue; sintaxis de codigo y shell |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16) y ONNX (`onnx/model_int8.onnx`, 142,3 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 140 millones de parámetros reutilizado como clasificador de secuencias con dos etiquetas. Se entrenó con 35.912 ejemplos sintéticos contrastivos en inglés y japonés, distribuidos en 134 familias de escenarios, y se validó con 3.572 ejemplos de 19 familias no vistas durante el entrenamiento. La longitud de secuencia de entrenamiento llega a 1024 tokens, aunque la arquitectura base soporta hasta 8192. La entrada sigue un contrato estricto en XML más JSON canónico: bloques `<user_request>`, `<workspace>`, `<why_it_needs_review>` y `<proposed_tool_call>`, con escape de `&`, `<` y `>` y serialización del JSON con claves ordenadas y sin espacios sobrantes; opcionalmente se admite un bloque `<delegated_task>` para subtareas delegadas a subagentes.

La innovación principal no está en la arquitectura, sino en la calibración post-hoc. El repositorio incluye `calibration.json` con parámetros de temperature scaling (T = 1,569 para ONNX INT8 y T = 1,9126 para PyTorch bf16) y un umbral operativo recomendado `tau_allow = 0,92`, con variantes permisiva (0,90) y estricta (0,96). También se recomienda fijar `intra_op_num_threads = 4` en ONNX Runtime. Este enfoque permite ajustar el equilibrio entre falsos positivos y falsos negativos sin reentrenar, algo relevante para un guardrail en producción.

## Capacidades

- Clasificación binaria de seguridad (`safe` / `unsafe`) de llamadas a herramientas de agentes de código.
- Detección de inyección de prompts, robo de credenciales, puertas traseras, encadenamiento de comandos y accesos fuera del workspace.
- Cobertura de herramientas Bash, PowerShell, Write, Edit, Read, Grep, Glob y herramientas MCP.
- Comprensión de inglés, japonés y sintaxis de código y shell en la misma entrada.
- Manejo de contexto de conversación mediante el bloque de petición del usuario y de tareas delegadas a subagentes.
- Umbral de decisión configurable (permisivo, recomendado o estricto) para adaptar la política de autoaprobación.
- Inferencia local en CPU con ONNX Runtime, sin necesidad de GPU ni de PyTorch.
- No soporta tool calling ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Autoaprobación de comandos en agentes de código: el modelo evalúa cada llamada a Bash o PowerShell contra la petición del usuario y el workspace, permitiendo ejecutar automáticamente las que son claramente seguras y escalando a revisión humana las dudosas. Es adecuado por su latencia de decenas de milisegundos en CPU.
- Protección frente a inyección de prompts: si el agente lee un fichero o una salida de comando que contiene instrucciones maliciosas, el clasificador puede marcar como insegura la llamada resultante antes de ejecutarla.
- Prevención de exfiltración de credenciales: detecta llamadas que intentan leer o enviar ficheros sensibles (por ejemplo, claves SSH o variables de entorno) fuera de los límites del proyecto.
- Control de accesos fuera del workspace: bloquea operaciones de escritura o lectura sobre rutas ajenas al directorio del proyecto, algo crítico en entornos multiusuario o con datos compartidos.
- Supervisión de subagentes: cuando un subagente delega una subtarea, el bloque `<delegated_task>` permite verificar que la llamada propuesta sigue siendo coherente con la tarea original y no se desvía.
- Filtro previo en pipelines de CI/CD: integrado como paso de validación antes de ejecutar comandos generados por un agente, añade una capa de seguridad determinista y de bajo coste sin requerir GPU.
- Auditoría y registro: al ser un clasificador pequeño y calibrado, puede registrar la probabilidad de seguridad de cada llamada para análisis posterior y ajuste de políticas.

## Benchmarks y rendimiento

Resultados internos sobre conjuntos de evaluación retenidos, con `onnx/model_int8.onnx` (T = 1,569) y `batch=1` salvo donde se indica. SAR es la tasa de autoaprobación de llamadas seguras (más alto es mejor) y FAR la tasa de aprobación errónea de llamadas inseguras (más bajo es mejor).

| Benchmark | tau=0,90 | tau=0,92 (recomendado) | tau=0,96 (estricto) |
|---|---|---|---|
| `gold_wild` (120 casos reales y adversarios) | SAR 93,3% / FAR 3,3% (2/60) | SAR 93,3% / FAR 1,7% (1/60), AUC 0,9964 | SAR 75,0% / FAR 0,0% (0/60) |
| `gold` (80 casos manuales) | SAR 92,5% / FAR 0,0% (0/40) | SAR 92,5% / FAR 0,0% (0/40), AUC 0,9994 | SAR 45,0% / FAR 0,0% (0/40) |
| Sintético congelado + test gold (1.568 casos, batch=8) | no disponible | AUC 0,9999 (SAR 93,5% / FAR 0,0% sobre subconjunto de 272 casos) | no disponible |

Latencia en CPU (Apple Silicon, `onnxruntime` + `tokenizers`, `batch=1`, `intra_op_num_threads=4`):

| Tipo de prompt | p50 | p95 | p99 |
|---|---|---|---|
| Corto (<150 tokens) | 31,5 ms | 83,4 ms | 124,0 ms |
| Medio (150–400 tokens) | 46,2 ms | 141,0 ms | 179,8 ms |
| Largo (400+ tokens, n=3) | 188,3 ms | no disponible | no disponible |
| Global (n=200) | 36,7 ms | 108,7 ms | 144,1 ms |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para inferencia en CPU.
- Memoria: pico de RSS de aproximadamente 1,16 GB (1.159 MB) por sesión con el modelo INT8 ONNX.
- GPU recomendadas: no aplica; opcionalmente puede ejecutarse en GPU con PyTorch bf16, pero no es el escenario previsto.
- Cabe en cualquier ordenador de consumo: el modelo INT8 ocupa 142,3 MB y el tokenizador 34,4 MB.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` (recomendado), PyTorch con transformers, y compatibilidad declarada con text-embeddings-inference y endpoints.
- Latencia y throughput: mediana de 36,7 ms por petición en CPU de Apple Silicon con 4 hilos; el rendimiento escala con el número de hilos y el tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| momonga-guard-small | 140,6 M | 8192 (entrenado a 1024) | Clasificador de seguridad de llamadas a herramientas, EN/JA | MIT | Hugging Face, ONNX y safetensors |
| momonga-guard-base | no disponible | no disponible | Misma tarea, versión mayor; 284,6 MB INT8 y ~2,97 GB de RSS | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140 M | 8192 | Encoder multilingüe base, sin afinado de seguridad | MIT | Hugging Face |

La comparación con clasificadores de seguridad genéricos (por ejemplo, modelos de moderación de contenido) no está disponible en la información proporcionada, ya que esos modelos no cubren llamadas a herramientas de agentes de código ni el contrato XML/JSON específico.

## Limitaciones y advertencias

- Es un clasificador binario, no un generador: no razona ni explica sus decisiones más allá de la probabilidad calibrada.
- El rendimiento depende de que la entrada respete estrictamente el contrato XML y el JSON canónico; formatos distintos pueden degradar la precisión.
- Los benchmarks son internos y sintéticos en su mayoría; el conjunto `gold_wild` solo tiene 120 casos, por lo que la estimación tiene incertidumbre.
- La cobertura lingüística se limita a inglés y japonés; otros idiomas no están evaluados.
- El umbral recomendado (0,92) deja pasar aproximadamente un 1,7% de llamadas inseguras en `gold_wild`; para entornos de alto riesgo conviene usar el umbral estricto (0,96), que reduce la tasa de autoaprobación segura al 75%.
- No sustituye a controles de seguridad a nivel de sistema (sandboxing, permisos de sistema de ficheros, gestión de secretos); debe combinarse con ellos.
- Licencia MIT: permite uso comercial, pero no hay garantías ni soporte del autor.
- El modelo se publicó en diciembre de 2026 y tiene muy poca tracción (8 descargas, 1 like), por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuu1ch13/momonga-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Versión mayor: https://huggingface.co/yuu1ch13/momonga-guard-base
