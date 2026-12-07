# webmp3/Sakura-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Sakura-Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF, realizada por el usuario webmp3, del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una variante con comportamiento de rechazo reducido del Qwen/Qwen4-35B-A3B original del equipo Qwen. No se trata de un lanzamiento oficial ni del equipo Qwen ni de OpenUncensored, sino de una conversión y cuantización comunitaria independiente publicada bajo licencia Apache 2.0.

El modelo emplea una arquitectura MoE (`qwen4_moe`, identificada como `qwen4exp` en GGUF) con 35B parámetros totales y 3B activos por token, a los que se suman una tabla de embeddings n-gram por capa de 20B (tensor `per_layer_token_embd`) y 2B adicionales de MTP (multi-token prediction). El repositorio reporta 56.376.690.560 parámetros en safetensors, cifra que incluye esos componentes auxiliares. Admite entrada de visión mediante un proyector multimodal independiente (`mmproj`).

La relevancia de esta ficha radica en que la cuantización introduce una peculiaridad técnica notable: la tabla n-gram, con filas de 128 valores, no puede almacenarse en formatos K-quant, por lo que llama.cpp la guarda en un formato legacy y la lee bajo demanda desde disco en lugar de cargarla en VRAM o RAM. Esto permite ejecutar un modelo de gran tamaño en GPUs de consumo con requisitos de memoria mucho menores de lo que sugeriría el tamaño del fichero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen4_moe (GGUF `qwen4exp`), transformer MoE con tabla n-gram por capa y MTP |
| Parámetros totales | 56.376.690.560 (incluye 35B del modelo base, ~20B de tabla n-gram y ~2B de MTP) |
| Parámetros activos | 3B por token (MoE) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `-c 8192`, no es un límite declarado) |
| Tipos de cuantización | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M; proyector de visión en F16 |
| Idiomas soportados | inglés y chino (según etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como origen de la conversión) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, identificado en GGUF como `qwen4exp`. Incorpora dos componentes singulares: una tabla de embeddings n-gram por capa (`per_layer_token_embd`) de aproximadamente 20B parámetros, con filas de 128 valores, y un módulo de multi-token prediction (MTP) de unos 2B. Dispone además de una torre de visión que se distribuye por separado como proyector multimodal F16.

La conversión se realizó desde los safetensors del commit `98e9ab722ecaca12eb6cabe892d15e91187b7fe3` con el conversor sin modificar de llama.cpp b12973, y la cuantización la ejecutó webmp3. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ni para el modelo original ni para la variante sin censura. La model card indica que el comportamiento de rechazo reducido y su evaluación provienen del release de OpenUncensored, sin detallar la metodología de esa modificación.

La innovación técnica más destacable de esta cuantización es el tratamiento de la tabla n-gram: al no poder almacenarse en K-quant, llama.cpp la conserva en formato legacy (por ejemplo Q4_0 en Q3_K_M) y, con `--lazy-mode auto` (predeterminado para tensores de más de 4 GiB), lee las filas necesarias directamente del fichero en disco mediante memory-mapping, sin cargarla en GPU ni en RAM. El token embedding también permanece en CPU.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general, heredado del Qwen4-35B-A3B base.
- Entrada de imágenes mediante el proyector `mmproj` en F16, aunque la model card advierte que la entrada de imagen no se probó en este release.
- Soporte de inglés y chino según las etiquetas declaradas.
- Capacidad de responder a solicitudes que el modelo original rechazaría, por su naturaleza de derivado con rechazo reducido.
- Compatibilidad con la API OpenAI de llama-server (`/v1`), lo que habilita integración en pipelines existentes.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de 24 GB: cargando Q4_K_M con `-ngl 99`, la parte de pesos ocupa unos 20,2 GiB y deja margen para contexto y buffers, lo que permite ejecutar un MoE de 35B en una RTX 4090 o similar.
- Servicio de chat autoalojado: `llama-server` expone una interfaz web y una API compatible con OpenAI en el puerto 8080, adecuada para prototipos internos o entornos de investigación que requieran control total de los datos.
- Investigación sobre alineación y rechazo: al ser un derivado sin censura, sirve para estudiar diferencias de comportamiento frente al Qwen4 original en tareas de evaluación de seguridad, siempre dentro de marcos éticos y legales.
- Procesamiento de documentos en inglés y chino: la ventana de contexto configurable y el soporte bilingüe lo hacen apto para resumen y extracción en corpus de esos idiomas.
- Experimentación multimodal controlada: con el proyector F16 puede probarse descripción de imágenes, aunque la model card no valida este uso y requiere verificación propia.
- Despliegue en hardware con poca VRAM: con Q2_K en una GPU de 16 GB, o con `--n-cpu-moe N` para mantener expertos en RAM del sistema, se puede ejecutar el modelo en equipos modestos a costa de velocidad.
- Integración en LM Studio u Ollama: la model card documenta ambos flujos de descarga y ejecución, útiles para evaluación rápida sin montar infraestructura propia.

## Benchmarks y rendimiento

La model card incluye una imagen con los resultados publicados por el equipo Qwen para el modelo original Qwen/Qwen4-35B-A3B, pero no proporciona los valores numéricos en texto y advierte explícitamente que no se midieron sobre esta variante sin censura ni sobre estos ficheros cuantizados. No se han publicado resultados de benchmarks en la información disponible para esta cuantización.

| Benchmark | Este modelo | Qwen4-35B-A3B original | Notas |
|---|---|---|---|
| MMLU | no disponible | solo imagen, sin cifras | resultados del original no medidos aquí |
| HumanEval | no disponible | solo imagen, sin cifras | resultados del original no medidos aquí |
| GSM8K | no disponible | solo imagen, sin cifras | resultados del original no medidos aquí |

## Requisitos de hardware

- VRAM para inferencia según cuantización (parte de pesos en GPU): Q2_K ~12,4 GiB, Q3_K_M ~16,0 GiB, Q4_K_M ~20,2 GiB, Q5_K_M ~23,6 GiB.
- La tabla n-gram (11,5–15,4 GB según cuantización) permanece en SSD y el token embedding (0,2–0,3 GB) en RAM; no consumen VRAM con la configuración predeterminada de llama.cpp.
- GPU mínimas recomendadas por la model card: 16 GB para Q2_K, 24 GB para Q3_K_M y Q4_K_M, 32 GB para Q5_K_M, dejando al menos 2 GiB para contexto y buffers.
- Cabe en GPUs de consumo: RTX 4090 (24 GB) para Q3_K_M y Q4_K_M; tarjetas de 16 GB para Q2_K. Para Q5_K_M se requiere una GPU de 32 GB o superior.
- Alternativa en GPUs pequeñas: `--n-cpu-moe N` mantiene los expertos de N capas en RAM del sistema, con penalización de velocidad no medida.
- Opciones de despliegue: llama.cpp (b12973 o superior, imprescindible por la arquitectura `qwen4_moe`), llama-server con API OpenAI, llama-mtmd-cli para imágenes, LM Studio y Ollama (ambos no probados por el autor).
- Latencia y throughput: no medidos. La model card señala que la velocidad de lectura de la tabla n-gram desde SSD no se ha medido y que un NVMe rápido mejora la experiencia; la RAM libre actúa como caché del sistema operativo.
- Verificación real: solo se confirma una carga de Q4_K_M en llama.cpp b12973 con generación de texto coherente una vez; el resto de combinaciones no se probaron en GPU real.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Sakura-Qwen4-35B-A3B-Uncensored-GGUF | 56,4B (incl. tabla n-gram y MTP) | 3B | no disponible | Apache 2.0 | GGUF | Cuantización comunitaria sin censura |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | Apache 2.0 (según base) | safetensors | Modelo original del equipo Qwen |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B | 3B | no disponible | no disponible | safetensors | Derivado con rechazo reducido, origen de esta cuantización |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo sin censura: puede responder a solicitudes que el original rechaza; su uso debe ajustarse a la ley y a políticas de contenido, con especial cautela en producción orientada al público.
- No es un lanzamiento oficial: la cuantización la realiza un tercero (webmp3) y no cuenta con validación del equipo Qwen ni de OpenUncensored.
- Verificación mínima: solo se probó una generación coherente con Q4_K_M; el resto de cuantizaciones y la entrada de imagen no se validaron.
- La tabla n-gram se lee desde SSD en cada inferencia, lo que puede introducir latencia dependiente del almacenamiento; no se han publicado mediciones.
- Requiere versiones recientes de llama.cpp (b12973 o superior); versiones antiguas, LM Studio u Ollama con llama.cpp desactualizado no cargarán la arquitectura.
- Idiomas limitados a inglés y chino según las etiquetas; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de benchmarks sobre esta variante concreta.
- Sesgos: no se documenta ninguna evaluación de sesgos para esta cuantización ni para el derivado sin censura.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la licencia y atribución de los autores originales; conviene verificar la cadena completa de licencias antes de un despliegue comercial.
- Los ficheros de más de 45 GB se dividen en partes numeradas que deben mantenerse juntas y cargarse desde la primera.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo de origen sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de safetensors usado para la conversión: `98e9ab722ecaca12eb6cabe892d15e91187b7fe3` (en el repositorio de OpenUncensored)
- llama.cpp (build b12973 o superior): no se proporciona URL en la información disponible
