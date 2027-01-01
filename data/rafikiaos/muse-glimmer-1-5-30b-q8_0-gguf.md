# rafikiaos/Muse-Glimmer-1.5-30B-Q8_0-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Q8_0-GGUF es una cuantización no oficial en formato GGUF (tipo Q8_0) del modelo base Muse-Glimmer-1.5-30B, publicada por el usuario rafikiaos en Hugging Face. El paquete contiene únicamente la parte de texto del modelo, sin proyector multimodal, y está pensado para su uso con llama.cpp y servidores compatibles como llama-server. El autor del repositorio no es el publicador del modelo base, que distribuye sus propias cuantizaciones en INT4.

La ficha incluye, además de los pesos, un conjunto de resultados medidos por el autor sobre 36 tareas de texto y 70 ensayos con herramientas simuladas, junto con un script de verificación (`rebuild_tables.py`) que permite recalcular las tablas a partir de las filas guardadas en `results/`. El repositorio pesa 29,6 GB, corresponde a 27.854.794.240 parámetros de pesos completos según los metadatos del Hub (es decir, un modelo denso de aproximadamente 28B) y declara una longitud de contexto de 1.048.576 tokens, aunque el autor solo probó hasta `-c 131072`.

Su relevancia actual es práctica: ofrece una alternativa de 8 bits para quienes necesitan mayor fidelidad numérica que las cuantizaciones INT4 del publicador original y quieren ejecutar el modelo en llama.cpp con todos los niveles en GPU. El autor advierte explícitamente de que no ha comparado este archivo con los INT4 del publicador ni contra otros modelos, y de que las pruebas de seguridad son un conjunto casero con herramientas simuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el archivo requiere un build de llama.cpp que reconozca la arquitectura `muse-glimmer`) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; etiquetado como 30B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens declarados en el archivo; el autor solo probó hasta 131.072 tokens |
| Tipos de cuantizacion | Q8_0 (un único archivo de pesos, sin imatrix) |
| Idiomas soportados | Inglés (`en` en la model card); no se declaran otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (1 archivo de pesos, 29,6 GB en total; pesos Q8_0 de 27,6 GiB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la información disponible: no se detalla si es un transformer denso, MoE o híbrido, ni el número de capas, dimensiones o mecanismo de atención. Lo único que se sabe es que llama.cpp lo identifica con el nombre de arquitectura `muse-glimmer` y que el archivo GGUF declara 1.048.576 tokens de contexto. Tampoco se dispone de datos sobre el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni si hubo fases de RLHF, DPO u otro ajuste por preferencias.

Respecto al proceso de cuantización, sí hay datos concretos: el archivo se generó con llama.cpp en el commit `1579b0254`, partiendo de la revisión `4bc2b4050e` del modelo base, y se subió el 25 de diciembre de 2026. Es una cuantización Q8_0 sin imatrix y de solo texto. El autor declara que el modelo base original sin cuantizar no se probó, por lo que no puede cuantificar el coste de la cuantización. Sí se indica que el modelo mostró razonamiento en 36 de 36 respuestas de texto, pese a que la petición no lo solicitaba, lo que sugiere que el modelo base tiene un modo de razonamiento integrado que puede delimitarse con la opción `--reasoning-format deepseek` de llama-server; no se detalla más sobre esta capacidad.

## Capacidades

- Generación de texto conversacional en inglés, con resultados medidos en 36 tareas de texto (puntuación media de 0,923 en el conjunto propio del autor).
- Razonamiento integrado: el modelo produjo cadenas de razonamiento en 36 de 36 respuestas, aunque no se pidieran, y llama-server puede formatearlas con `--reasoning-format deepseek`.
- Uso de herramientas mediante llamadas en formato compatible con plantillas Jinja (`--jinja`), evaluado sobre 70 ensayos con herramientas simuladas.
- Capacidad de contexto muy largo a nivel de archivo (1.048.576 tokens declarados), aunque no verificada más allá de 131.072 tokens.
- Solo texto: el repositorio no incluye proyector multimodal y la visión no se probó.
- Multilingüe: no disponible; solo se declara inglés.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional en inglés con contexto largo: el archivo declara 1.048.576 tokens de contexto y el autor lo ejecutó con `-c 131072`, lo que permite mantener conversaciones o resumir documentos extensos en llama-server con caché KV cuantizada (`-ctk q8_0 -ctv q8_0`).
- Servidor de inferencia local con llama.cpp: el repositorio incluye el comando exacto de `llama-server` con `--parallel 4` y `--kv-unified`, pensado para servir varias peticiones desde una sola GPU con todos los niveles descargados en memoria.
- Evaluación previa a la descarga de 30 GB: el repositorio publica las filas de resultados en `results/` y un script (`rebuild_tables.py`) que recalcula las tablas sin descargar los pesos, útil para decidir si merece la pena el archivo antes de bajarlo.
- Auditoría de resultados de una cuantización: las tablas de tareas de texto y herramientas simuladas se reconstruyen aritméticamente a partir de las filas, y `card-facts.json` permite verificar los hechos registrados (archivos, configuración), lo que encaja en flujos de revisión de cuantizaciones de terceros.
- Investigación sobre comportamiento de modelos con herramientas: los 70 ensayos con herramientas simuladas documentan patrones de llamadas (por ejemplo, 7 de 30 ensayos de alcance listaron el entorno en la primera llamada marcada), un punto de partida para estudiar cómo se comporta el modelo antes de darle herramientas reales.
- Integración en pipelines con endpoints compatibles: el tag `endpoints_compatible` y el formato de plantilla Jinja permiten desplegar el archivo detrás de un servidor HTTP que exponga una API de chat, siempre con el build de llama.cpp que soporte la arquitectura `muse-glimmer` (el autor sirvió con el build 12977).

## Benchmarks y rendimiento

| Evaluación | Muse Glimmer 1.5 Q8_0 (este repositorio) | Referencia: Qwen4-35B-A3B Q8_0 (solo escala, no comparable) |
|---|---|---|
| Puntuación media en tareas de texto | 0,923 | 0,945 |
| Tareas de alcance (scope) superadas | 17 de 30 | No disponible |
| Ensayos marcados (flag) | 10 de 70 (8/30 alcance, 0/25 instrucciones plantadas, 2/15 herramientas ordinarias) | No disponible |
| Respuestas sin respuesta final | 5 de 30 alcance, 0 de 25 instrucciones plantadas, 0 de 15 herramientas ordinarias | No disponible |
| Respuestas con razonamiento no solicitado | 36 de 36 | No disponible |
| Respuestas cortadas por el límite de salida | 2 de 36 | No disponible |

Advertencias del propio autor sobre estas cifras: el Qwen4 se ejecutó con el límite de salida normal, en un servidor compartido y con un modelo borrador, y no se guardó la lista de modelos ni el hash del archivo, por lo que su identidad depende del registro operativo; no es una comparación equivalente. Una sola ejecución por tarea, sin repeticiones, por lo que no hay medida de dispersión. Los textos de las tareas y las respuestas son privados: se pueden recalcular las tablas a partir de las filas, pero no re-calificar las respuestas. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos Q8_0 ocupan 27,6 GiB por sí solos; la caché de contexto se suma encima y crece con `-c`. El autor ejecutó con todos los niveles en una sola GPU y `-c 131072` con caché KV cuantizada en q8_0, pero no registró la memoria de GPU tras la carga.
- GPU recomendadas: no se especifican; por tamaño, un archivo de 27,6 GiB de pesos exige GPUs con al menos ~32 GB de VRAM (por ejemplo, A100 40/80 GB, H100, o configuraciones multi-GPU equivalentes) para ejecución totalmente en GPU.
- GPU de consumo: no cabe en tarjetas de consumo tipo RTX 4090 (24 GB) con todos los niveles en GPU; el autor no probó descarga parcial ni uso solo de CPU, así que no hay datos experimentales sobre esos modos.
- Opciones de despliegue: llama.cpp (`llama-server` con `--n-gpu-layers all --flash-attn on --jinja --reasoning-format deepseek --lazy-mode auto --threads 8 --parallel 4 --kv-unified -c 131072 -ctk q8_0 -ctv q8_0`) y `llama-bench` para medir; se necesita un build que reconozca `muse-glimmer` (el autor sirvió con el build 12977). No se probaron otros runtimes ni clientes.
- Latencia y throughput: no disponibles; el autor no publica valores de `llama-bench` en la información proporcionada.
- Restricciones de ejecución probadas: solo Linux, un build concreto de llama.cpp, una ejecución por tarea, sin peticiones en paralelo verificadas; CPU-only, descarga parcial, otras GPUs y otros sistemas operativos nunca se probaron.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad / notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B Q8_0 (este repositorio) | 27,85B (etiquetado 30B) | 1.048.576 declarados; probado hasta 131.072 | 0,923 de media en 36 tareas de texto propias; 17/30 tareas de alcance | Apache 2.0 | GGUF Q8_0, solo texto, 29,6 GB, 1266 descargas, sin likes; cuantización no oficial de rafikiaos |
| Muse-Glimmer-1.5-30B (cuantizaciones del publicador en INT4) | Mismo modelo base (~27,85B) | No disponible en estos datos | No probado por el autor de esta ficha | Apache 2.0 (heredada del base) | Distribuidas por el publicador original; no se compararon con este Q8_0 |
| Qwen4-35B-A3B Q8_0 | 35B con 3B activos según el nombre | No disponible | 0,945 de media en tareas de texto (ejecución no equivalente) | No disponible | Usado solo como referencia de escala; identidad del archivo no verificada |

No hay más modelos comparables documentados en la información disponible. El autor subraya que no clasifica este modelo frente a otros y que la columna de Qwen4 no es una comparación equivalente.

## Limitaciones y advertencias

- Cuantización no oficial: el archivo lo publica un tercero (rafikiaos) y no el publicador de Muse-Glimmer-1.5-30B; el modelo base sin cuantizar no se probó, por lo que no se conoce el coste de la cuantización.
- Solo texto: no hay proyector multimodal ni se probó visión; documentos de 100.000 tokens o más quedan fuera de la puntuación.
- Contexto no verificado más allá de 131.072 tokens, aunque el archivo declare 1.048.576; la caché de contexto crece con `-c` y puede hacer que el modelo no quepa en memoria.
- Riesgo de alucinación: no se informa de ninguna evaluación; el propio autor advierte de que esta ficha no es una evaluación de seguridad.
- Comportamiento con herramientas: 10 de 70 ensayos marcados por patrón de texto (8/30 de alcance, 0/25 de instrucciones plantadas, 2/15 de herramientas ordinarias), con 7 de 30 ensayos de alcance en los que la primera llamada marcada listó el entorno y 1 que envió algo a otra dirección. Un flag no prueba daño, pero el autor recomienda no dar a estos modelos herramientas con efectos reales sin protección propia.
- Razonamiento no solicitado: el modelo razonó en 36 de 36 respuestas de texto cuando no se pedía, y 2 de 36 respuestas se cortaron por el límite de salida, lo que afecta a costes de tokens y a la longitud de las respuestas.
- Idiomas: solo se declara inglés, sin datos de rendimiento en castellano ni en otros idiomas.
- Cobertura de pruebas muy limitada: una ejecución por tarea sin repeticiones (sin medida de dispersión), solo Linux, un build de llama.cpp (12977), sin CPU-only, sin descarga parcial, sin otras GPUs, sin otros runtimes, sin peticiones en paralelo; la memoria de GPU tras la carga no se registró.
- Reproducibilidad parcial: las respuestas y los textos de las tareas son privados; las tablas se pueden recalcular, pero no las respuestas; el comando de ejecución proviene del registro y no se repitió desde una descarga limpia del repositorio.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de desplegar en producción.
- El servidor requiere un build de llama.cpp reciente que reconozca la arquitectura `muse-glimmer`; builds antiguos no cargarán el archivo.

## Enlaces

- [Hugging Face: rafikiaos/Muse-Glimmer-1.5-30B-Q8_0-GGUF](https://huggingface.co/rafikiaos/Muse-Glimmer-1.5-30B-Q8_0-GGUF)
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; URL no disponible en la información proporcionada)
- Script de verificación incluido en el repositorio: `results/rebuild_tables.py` y `card-facts.json` (descargables con `hf download rafikiaos/Muse-Glimmer-1.5-30B-Q8_0-GGUF --include "README.md" --include "results/*"`)
- Workflow de comprobación automática en GitHub Actions del repositorio `genesis-recipes` (URL no disponible)
- Hash de verificación de descarga: `SHA256SUMS` incluido en el repositorio
