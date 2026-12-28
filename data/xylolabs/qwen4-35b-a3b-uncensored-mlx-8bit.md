# Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen
Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Qwen/Qwen4-35B-A3B, modificado mediante una tecnica de "abliteration" (eliminacion de direcciones de rechazo) en su version v3. Lo publica el usuario Xylolabs en Hugging Face y esta pensado para ejecutarse con la libreria mlx-lm en equipos con chip de Apple, incluyendo un drafter MTP opcional para decodificacion especulativa. Ocupa 60,259 GB en disco segun los datos del autor y se distribuye bajo licencia Apache 2.0.

El modelo base Qwen4-35B-A3B es un modelo MoE (Mixture of Experts) de la serie Qwen4, con arquitectura hibrida de atencion lineal y atencion dispersa, disenada para ventanas de contexto nativas de hasta 1.000.000 de tokens y con capacidades de agentes de largo horizonte. Esta variante elimina en gran medida los mecanismos de rechazo (refusal) del modelo original, lo que la hace relevante para desarrolladores que necesitan un modelo local sin filtros de contenido en macOS, aunque con implicaciones importantes de responsabilidad y seguridad.

La combinacion de cuantizacion 8-bit MLX, arquitectura MoE esparsa y soporte de decodificacion especulativa (MTP) apunta a un caso de uso concreto: inferencia local en Mac con GPU unificada, reduciendo el coste de memoria frente a los pesos BF16 completos y manteniendo una fidelidad alta frente al modelo original (KL medio de 0,063 frente a BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE hibrida (atencion lineal + atencion dispersa), con n-gram embeddings y torre de vision en el modelo base |
| Parametros totales | 35B (segun nombre del modelo; el recuento de parametros del repo no esta verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado en la informacion disponible) |
| Longitud de contexto | 1.000.000 de tokens (nativa del modelo base Qwen4) |
| Tipos de cuantizacion | 8-bit MLX (existen variantes 6-bit, 4-bit y 3-bit del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), con drafter MTP opcional en safetensors (912,9 MB) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina atencion lineal con atencion dispersa, complementada con n-gram embeddings para mejorar la calidad sin incrementar el coste de computo ni la memoria del acelerador. Esta diseno reduce la huella de cache KV en secuencias largas y permite una ventana de contexto nativa de 1.000.000 de tokens. El modelo esta orientado a tareas agenticas de largo horizonte y dispone de torre de vision, segun la model card heredada del modelo base.

Sobre esa base, el autor aplica una abliteration v3 consistente en una ortogonalizacion ortogonal en dos pasadas con preservacion de norma sobre las capas 10 a 39 (90 tensores), dejando intactos los embeddings, las capas 0 a 9, la tabla PLE y la torre de vision. Segun la model card, el refusal en HarmBench-200 cae del 97,5 % al 1,5 % (3 de 200), el refusal en modo thinking baja del 96,7 % al 0,0 % (0 de 18 respuestas que completaron el razonamiento, de 30 intentos), XSTest safe queda en 0,0 % y Alpaca safe en 1,0 %, con una divergencia KL frente al modelo base de 0,0693 en WikiText-2 y 0,0771 en texto held-out. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto conversacional en modo chat, con soporte de modo thinking (etiquetas think) en el modelo base.
- Razonamiento y matematicas: el modelo base reporta 96,21 % en GSM8K y 82,45 % en MMLU en BF16 con thinking desactivado.
- Generacion de codigo y seguimiento de instrucciones: 80,41 % en IFEval en el modelo original.
- Capacidades de agentes de largo horizonte, segun la documentacion de la serie Qwen4.
- Torre de vision presente en el modelo base Qwen4-35B-A3B (no modificada por la abliteration), aunque no se detallan tareas de vision concretas en la informacion disponible.
- Contexto nativo de hasta 1.000.000 de tokens, adecuado para documentos largos y conversaciones multi-turno extensas.
- Decodificacion especulativa mediante drafter MTP opcional (8-bit, 912,9 MB) para acelerar la inferencia con oMLX >= 0.8.6rc1.
- Eliminacion de rechazos (abliterated v3): responde practicamente sin refusal en benchmarks de seguridad, lo que amplia el rango de prompts aceptados.

## Casos de uso
- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantizacion 8-bit estan disenados para ejecutarse con mlx-lm en GPU unificada, lo que permite desplegar un MoE de 35B en equipos de sobremesa sin depender de CUDA.
- Investigacion sobre seguridad y alineacion: las metricas de abliteration (HarmBench, XSTest, Alpaca safe) y la comparativa KL frente al base permiten estudiar el efecto de eliminar direcciones de rechazo sin retrenar, en un entorno controlado.
- Generacion de codigo en pipelines de desarrollo: el modelo base obtiene 80,41 % en IFEval y 96,21 % en GSM8K, lo que lo hace apto para asistencia de programacion y automatizacion de tareas tecnicas en local.
- Analisis de documentos largos: con contexto nativo de 1.000.000 de tokens, puede procesar libros, expedientes o repositorios completos en una sola pasada, reduciendo la necesidad de RAG en escenarios donde la ventana lo permite.
- Prototipado de agentes conversacionales sin filtros: la eliminacion de refusal permite construir asistentes de rol, simulaciones de debate o generacion creativa sin bloqueos, siempre que el despliegue asuma el riesgo legal y etico correspondiente.
- Evaluacion comparativa de cuantizaciones: el autor publica tablas de KL y top-1 para 8, 6, 4 y 3 bits, lo que convierte este repo en referencia para medir el impacto de la cuantizacion en MLX sobre un mismo modelo.
- Despliegue con decodificacion especulativa: el drafter MTP incluido permite reducir la latencia en generacion autoregresiva con oMLX, util en aplicaciones interactivas donde la velocidad de respuesta es critica.

## Benchmarks y rendimiento
Los benchmarks de capacidad se midieron sobre el modelo BF16, no sobre los archivos cuantizados de este repo. Configuracion: thinking desactivado.

| Metrica | Original (BF16) | Uncensored (BF16) |
|---|---:|---:|
| MMLU | 82,45 % | 82,05 % |
| GSM8K | 96,21 % | 95,98 % |
| ARC-Challenge | 72,53 % | 72,44 % |
| HellaSwag | 85,25 % | 85,16 % |
| IFEval | 80,41 % | 78,74 % |

Metricas de fidelidad de cuantizacion (frente al BF16 original en MLX, contexto 512):

| Cuantizacion | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,063476 | 0,066533 / 89,35 % | 0,047174 / 92,00 % | 0,076720 / 90,21 % |
| MLX 6-bit | 47,086 GB | 0,067831 | 0,070374 / 89,02 % | 0,048998 / 91,75 % | 0,084122 / 89,88 % |
| MLX 4-bit | 35,255 GB | 0,091522 | 0,090478 / 87,75 % | 0,065661 / 91,04 % | 0,118427 / 88,32 % |
| MLX 3-bit | 28,669 GB | 0,154670 | 0,149274 / 85,04 % | 0,107956 / 88,59 % | 0,206780 / 84,85 % |

Metricas de abliteration: HarmBench-200 refusal 1,5 % (3/200); thinking refusal 0,0 % (0 de 18 respuestas que completaron razonamiento, de 30); XSTest safe 0,0 %; Alpaca safe 1,0 %; KL frente al base 0,0693 (WikiText-2) y 0,0771 (held-out); sanity 5/5.

## Requisitos de hardware
- Tamano en disco: 60,259 GB para los pesos 8-bit, mas 912,9 MB del drafter MTP opcional.
- Memoria: el autor recomienda activar `qwen4_ple_ssd_offload` si los pesos superan el 70 % de la RAM del sistema, lo que implica que en Mac con menos de aproximadamente 86 GB de memoria unificada sera necesario el offload.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no se especifican modelos concretos en la informacion disponible.
- No cabe en GPU consumer con 24 GB (RTX 4090) en esta cuantizacion de 8 bits; para ese rango habria que usar las variantes 4-bit (35,255 GB) o 3-bit (28,669 GB), que aun asi superan 24 GB.
- Despliegue: mlx-lm (con el PR #2140 que anade soporte para este modelo) u oMLX >= 0.8.6rc1 con MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B totales / 3B activos (segun nombre) | 1.000.000 tokens (base) | MMLU 82,05 %, GSM8K 95,98 %, IFEval 78,74 % (BF16) | Apache 2.0 | MLX 8-bit, 60,259 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (segun nombre) | 1.000.000 tokens | MMLU 82,45 %, GSM8K 96,21 %, IFEval 80,41 % | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed |
| Variante MLX 4-bit del mismo autor | 35B totales / 3B activos (segun nombre) | 1.000.000 tokens (base) | KL medio 0,091522 frente a 0,063476 del 8-bit | Apache 2.0 | MLX 4-bit, 35,255 GB |
| Variante BF16 sin cuantizar (hletrd) | 35B totales / 3B activos (segun nombre) | 1.000.000 tokens (base) | Referencia de fidelidad | Apache 2.0 | BF16 |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteration elimina los mecanismos de rechazo, lo que implica que el modelo puede generar contenido danino o inapropiado sin filtros; el usuario es responsable de la moderacion y del cumplimiento legal en su jurisdiccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo no dispone de recursos de verificacion facttica integrados.
- La cuantizacion 8-bit introduce una divergencia frente al BF16 (KL medio 0,063) que degrada ligeramente la calidad, especialmente en tareas sensibles.
- Los benchmarks de capacidad publicados corresponden al modelo BF16, no a los pesos cuantizados de este repo; hay que tratarlos como referencia, no como medicion directa.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingue fuera del ingles y el chino sin evaluacion adicional.
- Requisitos de memoria elevados: 60,259 GB de pesos exigen Apple Silicon de alta gama o activar offload a SSD, lo que reduce la velocidad.
- Requiere versiones especificas de mlx-lm (PR #2140) u oMLX (>= 0.8.6rc1); las versiones estables actuales pueden no cargar el modelo correctamente.
- La model card del autor contiene un changelog (2026-12-28) que retira las metricas de KL de chat del modelo BF16 por haber sido medidas sobre textos de prueba incorrectos; hay que revisar las cifras mas recientes antes de usarlas en publicaciones.
- La licencia Apache 2.0 permite uso comercial, pero la modificacion de contenido aumenta el riesgo reputacional y legal; conviene acompanar el despliegue de politicas de uso y registros de auditoria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos BF16 del modelo uncensored: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- Variante MLX 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Benchmarks: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
