# xdannys9/Qwen3.8-27B-pi-codemode-adapted

## Resumen

`Qwen3.8-27B-pi-codemode-adapted` es un adaptador LoRA de rango 32 publicado por el usuario xdannys9 sobre el modelo base `Qwen/Qwen3.8-27B`. No es un modelo completo, sino un ajuste fino orientado a un harness concreto: el modo "codemode" de Pi, en el que el modelo no invoca herramientas una a una, sino que escribe JavaScript (QuickJS) que encadena llamadas a `read`, `write`, `edit`, `bash`, `grep`, `find` y `ls` dentro de un mismo turno. El adaptador parte de un checkpoint intermedio (`harness-hub/Qwen3.8-27B-pi-adapted`) y se entrena para operar bajo las restricciones estrictas de ese runtime.

El problema que aborda es la pérdida de rendimiento que sufre un modelo cuando se le fuerza a trabajar en un modo de ejecución programática para el que no fue entrenado. Los datos de la model card muestran que activar QuickJS en cero disparos sobre el adaptador previo degrada tareas de reparación de bugs y de resolución de issues reales; este adaptador recupera parte de ese rendimiento manteniendo el modo codemode activo y, en el mejor caso, reduce el consumo de tokens por tarea resuelta en torno a un 26 %.

Es relevante para quienes construyen agentes de código sobre Pi y quieren aprovechar la composición de herramientas en un solo turno sin renunciar a la tasa de resolución. El repositorio ocupa 4,5 GB y se distribuye con licencia Apache 2.0. La información disponible no detalla arquitectura interna, longitud de contexto ni composición del dataset de entrenamiento más allá de los nombres de los conjuntos usados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre un transformer Qwen3.8; detalles internos del base no disponibles) |
| Parametros totales | no disponible (el base se denomina 27B; el adaptador LoRA es de rango 32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 (`r=32`) sobre `Qwen/Qwen3.8-27B`, inicializado a partir de `harness-hub/Qwen3.8-27B-pi-adapted` ("warm-start"). El entrenamiento emplea `async-grpo` con la libreria `trl`, dentro del ecosistema `openenv`, y utiliza los conjuntos `harness-hub/traj2envs-rl` y `SWE-bench/SWE-smith-py`. Las etiquetas del repositorio mencionan técnicas de "trajectory-folding" y "traj2envs", que en la información disponible no se describen en detalle; por el nombre, apuntan a convertir trayectorias de agente en entornos de entrenamiento reutilizables.

La innovación central es el ajuste al contrato del runtime QuickJS Codemode de Pi: el modelo aprende a emitir una única pieza de JavaScript que compone varias llamadas a herramientas, en lugar de solicitar herramientas sueltas turno a turno. La model card documenta además un ablación con un límite de llamadas anidadas (`PI_MAX_NESTED_CALLS=1`), que restringe a una llamada por turno y mejora el comportamiento en tareas de shell interactivo. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO más allá del GRPO asíncrono citado.

## Capacidades

- Generación de texto y razonamiento orientados a tareas de ingeniería de software.
- Escritura de código JavaScript para el runtime QuickJS de Pi, encadenando llamadas a herramientas en un solo turno.
- Uso de herramientas de sistema de ficheros y shell: `read`, `write`, `edit`, `bash`, `grep`, `find`, `ls`.
- Reparación de bugs en repositorios multi-fichero (evaluado sobre SWE-smith).
- Creación de paquetes desde cero (evaluado sobre Traj2Envs).
- Resolución de issues reales de repositorios (evaluado sobre SWE-bench Verified).
- Interacción con shell y compilación (evaluado sobre Terminal-Bench 2.1).
- Soporte de tool calling bajo el esquema de Pi; no se documenta soporte de function calling genérico fuera de ese harness.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Reparación de bugs en repositorios multi-fichero: el adaptador permite encadenar búsqueda, lectura, edición y ejecución de `pytest` en un solo turno de JavaScript, lo que en los datos de la model card reduce el consumo a 96,7k tokens por resolución frente a 131,1k del adaptador previo en modo estándar.
- Resolución de issues reales en producción: con un 75,0 % de resolución en SWE-bench Verified (9/12) manteniéndose dentro de QuickJS estricto, es adecuado para pipelines de triaje y parcheo automático de incidencias.
- Automatización de tareas de shell y build: con el límite `PI_MAX_NESTED_CALLS=1` alcanza un 25,0 % en Terminal-Bench 2.1, útil para flujos donde la salida de comandos es impredecible y conviene una llamada por turno.
- Agentes de exploración de código: la composición de `grep`, `find` y `ls` en una sola turno permite localizar símbolos y ficheros relevantes antes de editar, con menos idas y vueltas.
- Integración en pipelines de CI/CD: al operar dentro de un harness con guardas de runtime, el adaptador puede ejecutarse en entornos controlados donde las llamadas directas a herramientas están bloqueadas por política.
- Evaluación comparativa de harnesses: sirve como referencia para medir cuánto pierde o gana un modelo al pasar de invocación de herramientas turno a turno a composición programática.
- Creación de paquetes pequeños: aunque en greenfield rinde peor que el modo estándar (40,0 % frente a 60,0 %), sigue siendo utilizable para scaffolding de proyectos donde prima la composición sobre la escritura de ficheros grandes.

## Benchmarks y rendimiento

Datos tomados de la model card del autor. "Codemode OFF" indica invocación estándar de herramientas en Pi; "ON" indica QuickJS Codemode estricto.

Reparación de bugs multi-fichero, SWE-smith (n = 30):

| Modelo | Codemode | Resueltos | Puntuación media | Turnos medios | Tokens por resolución |
|---|---|---:|---:|---:|---:|
| Qwen3.8-27B (base) | OFF | 23,3 % (7/30) | 0,500 | 6,8 | 139,3k |
| pi-adapted | OFF | 16,7 % (5/30) | 0,471 | 4,9 | 131,1k |
| pi-adapted | ON (cero disparos) | 20,0 % (6/30) | 0,535 | 5,1 | 117,7k |
| Este adaptador | ON | 26,7 % (8/30) | 0,564 | 5,2 | 96,7k |

Creación de paquetes greenfield, Traj2Envs (n = 10):

| Modelo | Codemode | Resueltos | Puntuación media | Turnos medios | Tokens por resolución |
|---|---|---:|---:|---:|---:|
| Qwen3.8-27B (base) | OFF | 20,0 % (2/10) | 0,619 | 6,8 | 265,1k |
| pi-adapted | OFF | 60,0 % (6/10) | 0,740 | 6,0 | 83,6k |
| pi-adapted | ON (cero disparos) | 40,0 % (4/10) | 0,558 | 4,6 | 87,6k |
| Este adaptador | ON | 40,0 % (4/10) | 0,450 | 5,3 | 95,2k |

Shell interactivo y build, Terminal-Bench 2.1 (n = 12):

| Modelo | Codemode | Resueltos | Puntuación media | Turnos medios | Tokens por resolución |
|---|---|---:|---:|---:|---:|
| Qwen3.8-27B (base) | OFF | 0,0 % (0/12) | 0,000 | 9,8 | no disponible |
| pi-adapted | OFF | 16,7 % (2/12) | 0,167 | 8,6 | 257,5k |
| pi-adapted | ON (cero disparos) | 0,0 % (0/12) | 0,000 | 6,4 | no disponible |
| Este adaptador | ON sin límite | 0,0 % (0/12) | 0,000 | 6,7 | no disponible |
| Este adaptador | ON con `PI_MAX_NESTED_CALLS=1` | 25,0 % (3/12) | 0,250 | 6,9 | 146,9k |

Issues reales, SWE-bench Verified (n = 12):

| Modelo | Codemode | Resueltos | Puntuación media | Turnos medios | Tokens por resolución |
|---|---|---:|---:|---:|---:|
| Qwen3.8-27B (base) | OFF | 58,3 % (7/12) | 0,583 | 9,3 | 66,4k |
| pi-adapted | OFF | 75,0 % (9/12) | 0,750 | 6,8 | 42,4k |
| pi-adapted | ON (cero disparos) | 66,7 % (8/12) | 0,667 | 8,2 | 68,9k |
| Este adaptador | ON | 75,0 % (9/12) | 0,750 | 8,7 | 61,3k |

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 4,5 GB en safetensors; para inferencia debe combinarse con el modelo base `Qwen3.8-27B`, cuyos requisitos de VRAM no se detallan en la información disponible.
- VRAM estimada para inferencia: no disponible para el modelo base ni para sus cuantizaciones.
- GPU recomendadas: no disponibles en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; depende del tamaño y cuantización del base de 27B, dato no publicado aquí.
- Opciones de despliegue: el adaptador se distribuye como PEFT/LoRA, por lo que requiere cargarlo junto al base con librerías compatibles con PEFT (por ejemplo, transformers + PEFT). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card solo reporta turnos medios y tokens por resolución en las tareas evaluadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | Modelo completo | 27B (denominación) | no disponible | no disponible | 58,3 % en SWE-bench Verified (n=12) con herramientas estándar |
| harness-hub/Qwen3.8-27B-pi-adapted | Adaptador LoRA | rango no disponible | no disponible | no disponible | 75,0 % en SWE-bench Verified con herramientas estándar; 16,7 % en SWE-smith |
| Este adaptador | Adaptador LoRA r=32 | sobre base 27B | no disponible | apache-2.0 | 75,0 % en SWE-bench Verified y 26,7 % en SWE-smith dentro de QuickJS estricto |

La comparación con alternativas fuera de esta familia (otros adaptadores de código, modelos de agente de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar `Qwen/Qwen3.8-27B` y el stack PEFT; no funciona de forma aislada.
- Dependencia fuerte del harness Pi y de su runtime QuickJS Codemode; fuera de ese entorno su comportamiento no está caracterizado.
- En tareas greenfield rinde peor que el modo estándar (40,0 % frente a 60,0 %), atribuido por el autor al coste de escape de cadenas JavaScript en escrituras grandes.
- En shell interactivo sin límite de llamadas anidadas obtiene 0/12; solo mejora con `PI_MAX_NESTED_CALLS=1`, lo que exige configuración específica en producción.
- Las evaluaciones tienen tamaños de muestra pequeños (n entre 10 y 30), por lo que la variabilidad estadística es alta y los porcentajes deben interpretarse con cautela.
- No se documentan sesgos conocidos, comportamiento multilingüe ni tasas de alucinación.
- No se detallan limitaciones de contexto ni restricciones de uso comercial más allá de la licencia Apache 2.0 declarada; conviene verificar la licencia del modelo base por separado.
- El repositorio tiene pocas descargas (98) y un único "like", lo que sugiere validación externa limitada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/xdannys9/Qwen3.8-27B-pi-codemode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador previo (warm-start): https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Documentación de Pi Codemode: https://docs.pi.dev/latest/codemode
- Dataset Traj2Envs RL: https://huggingface.co/datasets/harness-hub/traj2envs-rl
- Dataset SWE-smith: https://huggingface.co/datasets/SWE-bench/SWE-smith-py
