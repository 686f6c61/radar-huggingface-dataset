# Yaswanth-ampolu/qwen4-pruning-checkpoints

## Resumen

`qwen4-pruning-checkpoints` es un repositorio experimental de Yaswanth-ampolu que agrupa checkpoints de investigación resumibles (un tag por hito) obtenidos podando el modelo base `Qwen/Qwen4-35B-A3B-FP8` de Qwen. El trabajo aplica métodos de selección de expertos en arquitecturas MoE (REAP, HOPE y PRISM-2) y una posterior "reparación" de las proyecciones down de los expertos supervivientes y compartidos mediante refit en forma cerrada, sin entrenamiento por gradiente.

El repositorio no contiene un modelo único listo para producción, sino una cadena de exportaciones con distintos presupuestos de expertos por capa: desde 192/256 expertos enrutados (etapas m1-m3) hasta 64/256 (etapa m9), pasando por variantes de 19B, 15B y 11B de parámetros totales. La etapa más reciente (`m9-prism2-11b-refit-exp1`) reduce el modelo de 35,04B a 10,86B de parámetros.

Su relevancia es metodológica: documenta con detalle el compromiso entre tamaño, fidelidad al modelo padre (divergencia KL en el siguiente token) y capacidad funcional en tareas de código, incluyendo resultados negativos explícitos (como el segundo refit descartado por superar el límite de desviación del 3%). Los propios autores lo marcan como experimental y no apto para producción, y recomiendan usar la variante reparada de 15B para código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B-FP8); pesos en FP8 |
| Parámetros totales | 35,04B en el padre; 18,92B (m7, 128 expertos), 14,89B (m8, 96 expertos), 10,86B (m9, 64 expertos) |
| Parámetros activos | No disponible por exportación; el sufijo A3B del padre sugiere aproximadamente 3B activos en el modelo original, no confirmado tras la poda |
| Longitud de contexto | 128K (configuración de evaluación indicada en la model card) |
| Tipos de cuantización | FP8 en pesos del padre; tabla n-gram en FP8 o NVFP4 (etapa m8); no se documentan GGUF ni otras |
| Idiomas soportados | No disponible (la selección PRISM-2 usa diez tipos de texto con pesos iguales, pero no se enumeran idiomas) |
| Licencia | Apache 2.0 (heredada del padre) |
| Formato de pesos | safetensors (repositorio de 227,1 GB en total por acumulación de tags) |

## Arquitectura y entrenamiento

El punto de partida es `Qwen/Qwen4-35B-A3B-FP8` (commit `96ea0a8503cae69ab63ba4710bce595e50d2998e`), un modelo MoE con 256 expertos enrutados por capa del que no se detallan más rasgos arquitectónicos en la información disponible. La poda selecciona un subconjunto de expertos por capa mediante tres estrategias sucesivas: REAP (etapa m1), HOPE (etapas m3-m5) y PRISM-2, que asigna pesos iguales a diez tipos de texto para elegir expertos (etapas m6-m9).

La técnica distintiva es la reparación posterior: las proyecciones down de los expertos supervivientes y de los expertos compartidos se reajustan en forma cerrada, capa por capa, hacia el modelo completo usando texto únicamente de entrenamiento, sin entrenamiento por gradiente. El router, la atención y el resto de tensores permanecen idénticos a los del modelo sin reparar. En la etapa m8 se añade además la cuantización de la tabla n-gram de FP8 a NVFP4, reduciendo el tamaño de 39,5 GB a 30,5 GB (la tabla pasa de 20,5 GB a 11,5 GB). No se documentan datos de RLHF, DPO ni composición detallada del dataset de entrenamiento del padre.

## Capacidades

- Generación de texto y razonamiento general: el modelo padre es un modelo de lenguaje de propósito general, aunque las evaluaciones del repositorio se centran en código.
- Generación de código en tareas cortas y largas, con modo de esfuerzo xhigh documentado en las evaluaciones (la reparación lleva de 5/68 a 30/68 tareas resueltas en el checkpoint de 10,86B; la variante de 15B alcanza 66/68).
- Modo de razonamiento extendido controlado por parámetro de esfuerzo ("effort", con valor xhigh en las pruebas).
- Cabeza de borrador MTP (multi-token prediction) presente en el padre, aunque la model card indica que no está cubierta por los resultados publicados.
- Tabla n-gram para predicción de siguiente token (en FP8 o NVFP4 según la etapa), con una variante experimental que también aplica suavizado de tipo n-gram.
- Soporte de tool calling, agentes e instrucciones: la evaluación compara KL en "agent sessions" e "instructions", pero no se publican resultados funcionales de estas capacidades.
- Entrada de imagen: no cubierta ni evaluada en los checkpoints; no disponible si el padre la soporta y en qué medida se preserva.

## Casos de uso

- Investigación sobre destilación y poda de MoE: el repositorio sirve como material reproducible para estudiar cómo la selección de expertos por criterios de texto (REAP, HOPE, PRISM-2) y el refit en forma cerrada afectan la fidelidad al modelo padre medida en KL offline; los checkpoints están etiquetados por hito y referencian sus commits exactos.
- Estudio de cuantización de tablas n-gram: la comparación entre `m6` (tabla en FP8) y `m8` (tabla en NVFP4) permite analizar el coste en precisión de cuantizar componentes específicos, con una diferencia de -1,5 puntos en tareas de código y frente al ahorro de 9 GB de tamaño.
- Experimentación en entornos con VRAM limitada: las exportaciones de 11B y 15B pueden probarse en GPUs consumer de gama alta como banco de pruebas de decodificación especulativa o de razonamiento extendido, siempre con fines de investigación.
- Reproducción de resultados negativos: el archivo `second-repair/new.safetensors` documenta un refit que mejora un 15,4% cerca del padre en tokens tardíos de ejecuciones largas pero empeora un 3,08% en otros tipos de texto, lo que lo convierte en un ejemplo de control experimental.
- Desarrollo de infraestructura de inferencia: la etapa m8 exige una build de vLLM que reconozca la configuración `ple_embedding_dtype` (los autores usaron `0.1.dev26393+gf247de72b`), lo que la hace útil para probar soporte de NVFP4 en motores de servicio.
- Análisis de fidelidad y divergencia KL: la evaluación offline de KL por tipo de texto (código, sesiones de agente, instrucciones) proporciona un protocolo replicable para medir el impacto de la poda en modelos MoE antes de lanzar evaluaciones funcionales costosas.

## Benchmarks y rendimiento

| 34 tareas de código × 2 semillas, esfuerzo xhigh | Sin reparar 10,86B | m9 (11B reparado) | m6 (15B reparado) |
|---|---:|---:|---:|
| Resueltas de 68 | 5 | **30** | 66 |
| Tareas cortas, de 36 | 5 | 27 | 36 |
| Tareas largas, de 32 | 0 | 3 | 30 |
| Fallos por bucle infinito | 52 | 34 | 1 |

La reparación recupera 36,8 puntos (intervalo de confianza al 95%: 18,4 a 63,8). Los autores advierten de que las ejecuciones largas siguen terminando en bucles.

| 34 tareas de código × 2 semillas, esfuerzo xhigh | Tabla en FP8 (m6) | Tabla en NVFP4 (m8) |
|---|---:|---:|
| Resueltas de 68 | 66 | **65** |

La diferencia es de -1,5 puntos (IC 95%: -6,0 a 3,3). La model card advierte de que la tarea es pequeña y que una pérdida pequeña podría quedar oculta; además, en esas ejecuciones la tabla se redondeaba dentro del motor y el archivo se escribió a posteriori, con una diferencia media de 0,0012 nats en las puntuaciones de siguiente palabra sobre 200 textos.

| KL media al siguiente token del padre en texto reservado | 19B sin reparar | m7 (19B reparado) |
|---|---:|---:|
| Nueve tipos de texto | 0,558 | **0,484** |
| Código | 0,184 | 0,128 |
| Sesiones de agente | 0,557 | 0,419 |
| Instrucciones | 0,857 | 0,856 |

La model card indica explícitamente que el modelo de 19B (m7) no se ha probado en tareas completas, solo con esta medida offline. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Las pruebas no cubren herramientas fuera de código, matemáticas, hechos, entrada de imagen, la cabeza MTP ni velocidad, y las condiciones recomendadas son 128K de contexto, 32K tokens por turno, temperatura 1,0, top_p 0,95 y top_k 20.

## Requisitos de hardware

- VRAM estimada: no publicada. Como referencia de los pesos almacenados, la variante m6 ocupa 39,5 GB y la m8 (tabla n-gram en NVFP4) ocupa 30,5 GB; las variantes de 11B ocupan menos pero exigen partes del modelo padre no incluidas en el repositorio.
- GPU recomendadas: no especificadas por los autores. Por tamaño de pesos, una m8 de 30,5 GB requiere una GPU con memoria superior a esos GB más margen para KV cache y activaciones; modelos de 80 GB (A100/H100) son el encuadre natural, pero no es un dato publicado.
- GPU consumer: no documentado. Las variantes de 11B y 15B son las candidatas razonables para GPUs consumer de gama alta, sin datos de los autores.
- Opciones de despliegue: vLLM es el único motor documentado; para la etapa m8 se exige una build que soporte `ple_embedding_dtype` (los autores usaron `0.1.dev26393+gf247de72b`). Los autores indican explícitamente que no probaron transformers estándar con ese checkpoint.
- Latencia y throughput: no se midieron la velocidad ni el rendimiento en producción.
- Nota sobre integridad del repo: varias exportaciones (m7 y m9) no almacenan 10 archivos de pesos sin cambios; hay que descargarlos del repositorio de Qwen según `cale_manifest.json`, y la m9 no almacena el modelo sin reparar, que debe reconstruirse a partir de `cale_kept_experts.npz`.

## Comparativa con modelos similares

| Modelo | Parámetros | Expertos enrutados | Contexto | Rendimiento en tareas de código (34×2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (padre) | 35,04B | 256/256 | 128K | No evaluado en este repositorio | Apache 2.0 | Hugging Face |
| m6 (15B reparado, tabla FP8) | 14,89B | 96/256 | 128K | 66/68 | Apache 2.0 | En este repo |
| m7 (19B reparado) | 18,92B | 128/256 | 128K | No probado en tareas completas (KL 0,484) | Apache 2.0 | En este repo |
| m8 (15B reparado, tabla NVFP4) | 14,89B | 96/256 | 128K | 65/68 | Apache 2.0 | En este repo |
| m9 (11B reparado) | 10,86B | 64/256 | 128K | 30/68 | Apache 2.0 | En este repo |

No hay en la información disponible comparaciones con modelos externos de la misma categoría (por ejemplo, otras variantes de Qwen4 podadas o modelos de tamaño similar de otros desarrolladores).

## Limitaciones y advertencias

- Carácter experimental: la model card declara explícitamente "Experimental, not for production" para la serie completa de checkpoints.
- Advertencia específica sobre m9: los autores indican "Not for use: for coding take the repaired 15B, `m6-prism2-15b-refit-exp1`"; las tareas largas de código siguen terminando en bucles (34 de 68 fallos por bucle en m9, 3 en m6).
- Evaluación muy limitada: las únicas tareas funcionales publicadas son 34 tareas de código propias × 2 semillas; no se han evaluado herramientas fuera de código, instrucciones, matemáticas, hechos, entrada de imagen, cabeza MTP, repositorios reales ni velocidad.
- Resultados de m7 solo offline: la tabla de KL no equivale a rendimiento en tareas; el propio autor advierte que tales tareas no pudieron mostrar la mejora.
- Riesgo de pérdida oculta en m8: con 65/68 frente a 66/68 en tareas casi saturadas, una degradación real podría no ser visible; no se repitieron las ejecuciones de código con el archivo cuantizado final.
- Reconstrucción necesaria: las exportaciones m7 y m9 no incluyen 10 archivos de pesos sin cambios; requieren descargarlos del repositorio de Qwen siguiendo `cale_manifest.json` para poder ejecutarse, y m9 no incluye el modelo sin reparar.
- Dependencia de motor: la m8 necesita una build concreta de vLLM con soporte de `ple_embedding_dtype`; no está probada con transformers estándar.
- Licencia: Apache 2.0 heredada del padre, con copia en el repositorio de m8; el uso comercial no restringe la licencia en sí, pero el estado experimental y la ausencia de evaluaciones de seguridad desaconsejan producción.
- Idiomas soportados y sesgos: no documentados; al no haber evaluaciones de seguridad ni de sesgo, no pueden descartarse comportamientos heredados del padre o introducidos por la poda.
- Repositorio de 227,1 GB: acumula todos los tags; descargarlo completo es costoso y conviene seleccionar la exportación concreta.
- El archivo `second-repair/new.safetensors` no es un modelo: contiene únicamente proyecciones down alternativas y no debe usarse como checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yaswanth-ampolu/qwen4-pruning-checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del padre: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/96ea0a8503cae69ab63ba4710bce595e50d2998e/LICENSE
- Variante sin reparar de 19B: https://huggingface.co/Yaswanth-ampolu/qwen4-19b-prism2
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
