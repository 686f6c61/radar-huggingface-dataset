# oreriano/agent-rsi-harnesses

## Resumen

`oreriano/agent-rsi-harnesses` es un repositorio de *harnesses* (arneses de agente) publicado por el usuario oreriano en Hugging Face, asociado a una familia de experimentos de mejora recursiva de agentes ("recursive self-improvement", RSI) sobre checkpoints Qwen3.5-9B. No contiene pesos de un modelo en sentido estricto: es un paquete de código y documentación (extensiones `.mjs` para el entorno Pi Agent) que acompaña a distintos checkpoints entrenados y evaluados en tres benchmarks de agentes: SWE-bench Verified, AppWorld y ALFWorld.

El repositorio organiza los artefactos por benchmark y ronda de iteración (de 0 a 3). La ronda 0 actúa como línea base y las rondas 1, 2 y 3 corresponden a versiones sucesivas del agente (etiquetadas A, B, C en SWE-bench Verified y M1, M2, M3 en AppWorld y ALFWorld), cada una con su checkpoint de modelo y su harness correspondiente (H0, H1, H2, H3, H3b o variantes con sufijos `b`/`r`). El objetivo es documentar y reproducir el ciclo de mejora del agente: cada ronda modifica tanto el modelo como el arnés que lo orquesta.

Su relevancia es metodológica más que de rendimiento: proporciona un conjunto reproducible de checkpoints y harnesses versionados para estudiar cómo evoluciona un agente de 9B parámetros a lo largo de rondas de auto-mejora en tareas de ingeniería de software y entornos interactivos. El tamaño del repositorio es de 0,1 GB, coherente con un paquete de código y documentación más que con pesos completos en precisión alta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene harnesses; los checkpoints asociados se basan en Qwen3.5-9B) |
| Parametros totales | 9B en los checkpoints referenciados (Qwen3.5-9B); no disponible para el repositorio de harnesses |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica al repositorio de harnesses; extensiones JavaScript (`.mjs`); los checkpoints se alojan en repositorios separados |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de modelo propia: actúa como capa de orquestación sobre checkpoints de la familia Qwen3.5-9B, que se distribuyen en repositorios independientes por benchmark y ronda (`qwen3.5-9b-agent-rsi-round0` a `round3`, `qwen3.5-9b-appworld-rsi-public` y `qwen3.5-9b-alfworld-rsi-public`, con revisiones `model-round0` a `model-round3`). Cada entrada de la tabla del README vincula un benchmark, una ronda, una etiqueta de agente, un checkpoint de modelo y un harness.

El harness es una extensión para el entorno Pi Agent (versión 1.4.0 en el caso de SWE-bench Verified) escrita en módulos `.mjs`. En las rondas 0 de SWE-bench Verified y ALFWorld el agente utiliza el "Native Pi" sin extensión; a partir de la ronda 1 se introduce una extensión específica (`H1.mjs`, `H2.mjs`, `H3.mjs` o `extension.mjs`) que modifica el comportamiento del agente. No se especifican en la información disponible los detalles del entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas concretas más allá del propio esquema iterativo de rondas.

## Capacidades

- Ejecución de tareas de ingeniería de software en el benchmark SWE-bench Verified mediante checkpoints y harnesses versionados por ronda.
- Interacción con entornos de aplicaciones y APIs en el benchmark AppWorld.
- Resolución de tareas de manipulación y navegación en entornos textuales en el benchmark ALFWorld.
- Orquestación de agentes mediante extensiones Pi Agent escritas en JavaScript (`.mjs`).
- Versionado reproducible por ronda, con variantes seleccionadas identificadas por sufijos `b` y `r`.
- Descarga selectiva de artefactos mediante `huggingface_hub.snapshot_download` con `revision` y `allow_patterns`.

## Casos de uso

- Reproducción de experimentos de auto-mejora de agentes: descargar checkpoint y harness de una ronda concreta (por ejemplo, SWE-bench Verified ronda 3, C + H3) para replicar los resultados del ciclo de mejora.
- Investigación en arneses de agente: comparar el comportamiento del "Native Pi" (ronda 0) frente a las extensiones `H1`, `H2` y `H3` para aislar el efecto del harness sobre el rendimiento del agente.
- Evaluación de checkpoints Qwen3.5-9B ajustados para tareas de agentes: usar los repositorios `qwen3.5-9b-agent-rsi-*` como punto de partida para evaluaciones propias en SWE-bench Verified, AppWorld o ALFWorld.
- Desarrollo de extensiones Pi: tomar `H1.mjs`, `H2.mjs` o `extension.mjs` como plantilla para construir nuevos harnesses sobre un entorno Pi ya existente.
- Estudios de trayectoria de mejora: analizar la evolución por rondas (0 a 3) de un agente de 9B parámetros en tareas de código y entornos interactivos.
- Integración en pipelines de evaluación: automatizar la descarga de pares modelo-harness con `snapshot_download` y `allow_patterns` para alimentar baterías de pruebas reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El README identifica los benchmarks evaluados (SWE-bench Verified, AppWorld y ALFWorld) y las rondas asociadas, pero no incluye métricas numéricas de rendimiento.

## Requisitos de hardware

- VRAM estimada: no disponible para el repositorio de harnesses (0,1 GB de código y documentación). Para los checkpoints Qwen3.5-9B referenciados, la VRAM dependerá de la cuantización elegida, dato no disponible en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el repositorio se distribuye como paquete de harnesses para Pi Agent 1.4.0 y checkpoints en repositorios separados).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (harnesses de agente para mejora recursiva) ni métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es un paquete de harnesses y documentación; los checkpoints deben descargarse de repositorios separados con la revisión exacta indicada en cada guía.
- La extensión por sí sola requiere un entorno Pi ya existente; para el agente original es necesario descargar el directorio completo del harness.
- Las etiquetas de modelo son locales a cada benchmark: no deben compararse directamente entre SWE-bench Verified, AppWorld y ALFWorld.
- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial.
- No se especifican idiomas soportados, sesgos conocidos ni riesgos de alucinación.
- Los repositorios asociados presentan 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El sufijo `b` o `r` identifica variantes seleccionadas dentro de una ronda; usar una revisión distinta a la indicada en la guía puede producir resultados no reproducibles.

## Enlaces

- Repositorio principal: https://huggingface.co/oreriano/agent-rsi-harnesses
- Checkpoints SWE-bench Verified: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round0, https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round1, https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round2, https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round3
- Checkpoints AppWorld: https://huggingface.co/oreriano/qwen3.5-9b-appworld-rsi-public
- Checkpoints ALFWorld: https://huggingface.co/oreriano/qwen3.5-9b-alfworld-rsi-public
- Guías por ronda: https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/swe-bench-verified/round-3/README.md, https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/appworld/round-3/README.md, https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/alfworld/round-3/README.md
