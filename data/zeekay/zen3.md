# zeekay/zen3

## Resumen

Zen 3 (8B) en su edición MLX 8-bit de `zeekay` es un modelo de fundamento *dense* de 8B parámetros, tercera generación de la familia Zen desarrollada por Hanzo AI, Inc. y la Zoo Labs Foundation. El autor del repositorio es Zach Kelling (zeekay), que publica una bifurcación de investigación personal derivada del checkpoint canónico `zenlm/zen3` (16-bit BF16) reconvertido a 8 bits afines para Apple Silicon con MLX.

El modelo cubre generación de texto conversacional con modo *thinking* conmutable, una longitud de contexto nativa de 40.960 posiciones RoPE y soporte declarado para inglés, chino y multilingüe. Su relevancia práctica inmediata no está en la arquitectura (un transformer denso de 36 capas y dimensión oculta 4.096, sin mezcla de expertos), sino en la disponibilidad de pesos cuantizados a 9,87 GB en 5 *shards* `.safetensors`, listos para ejecutarse en `mlx-lm` o `hanzo-engine` sobre hardware Apple Silicon, con licencia Apache 2.0.

El repositorio presenta cifras de descargas y *likes* a cero en el momento de la consulta y etiquetas que mezclan `qwen3` con la familia Zen: conviene tratarlo como una publicación de investigación sin validación independiente y no como un *release* de producción respaldado por evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 3 Dense Reasoning Transformer (transformer denso, 36 capas, 4.096 de dimension oculta) |
| Parametros totales | 8B (denso) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 posiciones RoPE nativas |
| Tipos de cuantizacion | MLX afin 8-bit con `group_size=64` (publicado); checkpoint base en BF16 de 16 bits |
| Idiomas soportados | Ingles (`en`), chino (`zh`), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (5 shards, 9,87 GB), con `SHA256SUMS`; libreria `mlx` |

## Arquitectura y entrenamiento

Zen 3 es un transformer denso y autorregresivo con 36 capas y dimensión oculta de 4.096, entrenado con embeddings rotatorios (RoPE) que permiten una ventana nativa de 40.960 tokens. La *model card* lo describe como "dense reasoning transformer" con "switchable thinking mode", es decir, un modo de razonamiento explícito activable y desactivable mediante las etiquetas think habituales en este tipo de publicaciones. No se detallan más componentes: no hay mención a atención lineal, decodificación especulativa, SSM ni estructura híbrida.

Respecto al entrenamiento, la información disponible no indica el número de tokens, la composición del corpus, la longitud de preentrenamiento, la fase de ajuste supervisado ni si se aplicaron RLHF o DPO. Tampoco se documenta qué parte del entrenamiento proviene del modelo base `zenlm/zen3`. El único dato técnico de proceso explícito es el de la cuantización posterior: se parte del checkpoint canónico en BF16 y se convierte a 8 bits afines con `group_size=64`, lo que genera los 9,87 GB repartidos en 5 *shards*. La *model card* atribuye el fork a Zach Kelling y sitúa la organización matriz en Hanzo AI y la Zoo Labs Foundation.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y otros idiomas.
- Razonamiento en modo *thinking* conmutable: el modelo puede operar con trazas de razonamiento explícitas (delimitadas por etiquetas think) o en modo directo.
- Ejecución de tareas de codificación simples, según el ejemplo de la propia *model card* ("Design a thread-safe LRU cache in Rust").
- Contexto largo de 40.960 tokens para documentos extensos y conversaciones prolongadas.
- Soporte multilingüe declarado como etiqueta (`multilingual`), sin lista cerrada de idiomas.
- Capacidad de generación de texto como única tarea declarada (`pipeline_tag: text-generation`).
- No se documenta soporte de *tool calling*, *function calling*, razonamiento agéntico multi-paso, visión ni audio.

## Casos de uso

- Asistente conversacional local en macOS: con pesos MLX de 8 bits y 9,87 GB, el modelo se ejecuta en un Mac con Apple Silicon sin salida a la nube, útil para asistentes internos de equipos con requisitos de privacidad.
- Análisis de documentos largos en inglés o chino: la ventana nativa de 40.960 tokens permite resumir informes, contratos o documentación técnica sin fragmentación agresiva.
- Generación de código en entornos de desarrollo locales: la *model card* propone explícitamente tareas como escribir una caché LRU segura para hilos en Rust, lo que encaja en complementos de IDE o scripts de autocompletado en máquina local.
- Prototipado de razonamiento con y sin trazas: la conmutación del modo *thinking* permite comparar calidad de respuesta y coste de tokens en pipelines de evaluación internos.
- Traducción y generación bilingüe inglés-chino: el soporte declarado de ambos idiomas cubre tareas de localización y resumen cruzado en documentación técnica.
- Experimentación académica con cuantización afín: al publicarse el fork en MLX 8-bit con `SHA256SUMS`, sirve para reproducir estudios de degradación de calidad entre BF16 y 8 bits en Apple Silicon.
- Despliegue en servidores propios vía `hanzo-engine serve`: el comando documentado permite levantar un servicio HTTP local para integrarlo en aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La *model card* no incluye cifras de MMLU, HumanEval, GSM8K, MT-Bench ni de ninguna otra evaluación, ni comparaciones frente a modelos de su categoría. Tampoco se aportan mediciones de latencia o throughput.

## Requisitos de hardware

- Pesos publicados: 9,87 GB en 5 `safetensors` MLX 8-bit (`group_size=64`). Como referencia de memoria, la inferencia añade la caché KV: con 40.960 tokens de contexto, la huella puede crecer varios GB adicionales según el batch.
- Hardware objetivo: Apple Silicon (chips M-series) con memoria unificada; la librería declarada es `mlx`, por lo que no hay ruta oficial para GPU NVIDIA documentada.
- Cabe en equipos de consumo como un MacBook Pro o Mac Studio con 16 GB o más de memoria unificada; se recomienda 24-32 GB para contexto largo y batching.
- Opciones de despliegue documentadas: `mlx-lm` (`mlx_lm.generate`) y `hanzo-engine` (`hanzo-engine serve --model zeekay/zen3`). No se documentan recetas para vLLM, TGI, llama.cpp ni Ollama; al no haber GGUF publicado, las opciones fuera de MLX no están soportadas de forma directa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Libreria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen3 (8B) | 8B densos | 40.960 | MLX 8-bit, safetensors | Apache 2.0 | Publicado en HF, 0 descargas |
| zenlm/zen3 (base) | 8B densos | 40.960 | BF16 (canonico) | Apache 2.0 | Publicado en HF (enlace en la model card) |
| Qwen 3 (8B) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Referenciado solo como etiqueta (`qwen3`) en el repositorio |

La comparación con alternativas de la misma categoría no puede completarse con datos verificables: la única referencia a otro modelo es la etiqueta `qwen3` en los metadatos, que no especifica versión, tamaño, contexto ni licencia. Tampoco se dispone de benchmarks que permitan situar a Zen 3 frente a otros modelos densos de 8B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; no hay evaluación de sesgos ni de toxicidad.
- Riesgo de alucinación: es un modelo generativo sin datos de evaluación publicados, por lo que no puede descartarse un riesgo estándar de invención de hechos; no hay medición de tasa de alucinación.
- Cobertura lingüística: los idiomas declarados son inglés, chino y multilingüe sin listado completo; no se garantiza calidad en castellano ni en otros idiomas europeos.
- Cifras de adopción nulas (0 descargas, 0 likes) en el momento de la consulta y repositorio creado el 2027-01-01: es una publicación de investigación reciente, sin validación comunitaria.
- La *model card* mezcla etiquetas de familias (`qwen3`, `zen`, `zen3`) y el autor la presenta como "personal research fork" de un modelo base; no queda claro qué componentes provienen del base `zenlm/zen3`.
- El checkpoint está cuantizado a 8 bits, por lo que se espera degradación de calidad frente al BF16 canónico; no se publica cuantificación de esa pérdida.
- Requisitos de plataforma: al publicarse solo en MLX, no hay pesos ejecutables directamente en GPUs NVIDIA ni conversión GGUF oficial.
- Sin documentación de datos de entrenamiento: no hay información sobre origen de los datos ni sobre cumplimiento de licencias de terceros. La propia *model card* remite a un `NOTICE` para atribuciones, pero no se reproduce su contenido.
- Aviso importante para producción: el modelo no está acompañado de evaluaciones, ni de guía de seguridad, ni de registro de versiones; no se recomienda su uso en entornos regulados sin una evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zeekay/zen3
- Modelo base canónico: https://huggingface.co/zenlm/zen3
- Licencia Apache 2.0 (canónica): https://huggingface.co/zenlm/zen3/raw/main/LICENSE
- Notices y atribuciones: https://huggingface.co/zenlm/zen3/raw/main/NOTICE
- Sitio del ecosistema Zen: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Perfil del autor: https://zeekay.io y https://blog.zeekay.io
- LinkedIn del autor: https://www.linkedin.com/in/zeekay/
- LinkedIn de la CEO: https://www.linkedin.com/in/antje-worring/
