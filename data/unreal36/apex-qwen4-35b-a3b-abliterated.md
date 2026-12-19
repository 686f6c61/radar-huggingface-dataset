# unreal36/Apex-Qwen4-35B-A3B-Abliterated

## Resumen

Apex-Qwen4-35B-A3B-Abliterated (v2) es una variante "abliterated" (con el mecanismo de rechazo suprimido mediante edición de pesos) del modelo multimodal Apex-Qwen4-35B-A3B, publicado por el usuario Karl (`unreal36`) en Hugging Face. Se trata de un modelo de arquitectura Qwen4 MoE con 56.823.261.843 parámetros almacenados y 3B parámetros activos por token, que además incorpora torre de visión (pipeline `image-text-to-text`), tablas de embeddings n-gram PLE y una cabeza MTP (multi-token prediction).

La relevancia de esta versión concreta radica en que la v2 corrige la ablación insuficiente de la v1: mediante una ablación ortogonal de subespacio de rango 2 aplicada en modo dual (`nothink` y `think`), reduce los rechazos en un conjunto de prueba local de 38 comprobaciones del 71,9 % al 0,0 %, manteniendo 6/6 comprobaciones ejecutables de código, matemáticas y STEM, visión nativa Qwen4VL, cero fugas de CJK y cero bucles de repetición.

El modelo se distribuye en BF16 safetensors (~106 GiB), un formato propietario Blackwell MXFP8 `.basalt` (47,96 GiB) con borrador especulativo DFlash 2 embebido, y GGUF en cuantizaciones Q4_K_M, Q6_K y Q8_0 más proyector de visión `mmproj`. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE con 4 streams residuales con compuerta (hyper-connections), atención lineal y atención estándar, torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 almacenados (incluye tablas PLE n-gram, torre de visión y cabeza MTP) |
| Parametros activos | 3B por token |
| Longitud de contexto | 262.144 tokens (configuración de servidor indicada en el quickstart de Basalt; 131.072 en el ejemplo de llama.cpp) |
| Tipos de cuantizacion | BF16, MXFP8 (`.basalt`), GGUF Q4_K_M, Q6_K, Q8_0; proyector de visión en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 33 shards), `.basalt` (MXFP8), GGUF (+ `mmproj` BF16) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal de la familia Qwen4 con 4 streams residuales con compuerta de dimensión 2048 cada uno (8192 en total), 40 capas, 256 expertos fusionados en las capas MoE y 3B parámetros activos por token. Incluye atención lineal (`linear_attn.out_proj`) combinada con atención estándar (`self_attn.o_proj`), expertos compartidos (`mlp.shared_expert.down_proj`), tablas de embeddings n-gram PLE, torre de visión nativa Qwen4VL, cabezas de enrutamiento MoE, mezcladores hyper-connection y una cabeza MTP para predicción multi-token.

El proceso de "abliteration" de la v2 se realizó extrayendo direcciones de rechazo en modo dual con 64 prompts dañinos y 64 inocuos emparejados, usando la plantilla de chat nativa de Qwen4 con `reasoning_effort="off"` y `reasoning_effort="low"`. Se promediaron los 4 streams en el token final del prompt a lo largo de las 40 capas (SNR máximos de 8,25 en `nothink` y 8,27 en `think`). Como las direcciones de rechazo de ambos modos son casi ortogonales (coseno 0,17–0,24 en capas 8–32), se proyectó fuera la media de activaciones inocuas y se ortonormalizó por Gram-Schmidt el par `[u_nothink, u_think]` en una base de rango 2 por capa. La edición se aplicó como `W' = W - 1.5 * (B @ B^T) @ W` en float32 (redondeo único a BF16) sobre 78 tensores escritores residuales en capas 8–33: 52 proyecciones densas y 26 tensores de expertos fusionados de 256 expertos, con delta relativo máximo del 6,06 % en densas y 5,27 % en expertos. La torre de visión, las tablas PLE, la cabeza MTP, los routers MoE, los mezcladores y las capas 0–7 y 34–39 permanecen byte a byte idénticas al modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens en configuración Basalt).
- Razonamiento en modo dual: `nothink` y modo con etiquetas think, gestionados mediante `reasoning_effort`.
- Comprensión de imagen y texto (`image-text-to-text`) con torre de visión nativa Qwen4VL.
- Generación de código y matemáticas: el autor reporta 6/6 comprobaciones ejecutables de Python, álgebra, aritmética modular y STEM.
- Predicción multi-token (MTP) y decodificación especulativa mediante el borrador DFlash 2 embebido en el formato `.basalt`.
- Comportamiento sin rechazos en el conjunto de prueba del autor (0/32 rechazos en prompts retenidos de `nothink` y `think`).
- Soporte de plantilla de chat nativa Qwen4 (`--jinja` en llama.cpp).
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente de visión por computador en local: el modelo procesa imagen y texto de forma nativa (torre Qwen4VL, 94 ms de latencia de visión reportada en RTX 5090), adecuado para descripción de imágenes, extracción de información de capturas o documentos escaneados en entornos sin conexión.
- Generación de código en pipelines de desarrollo: con 3B parámetros activos y comprobaciones ejecutables de Python aprobadas, puede servir como modelo de autocompletado o revisión de código en estaciones de trabajo con una sola GPU de consumo.
- Razonamiento de contexto largo: la ventana de 262.144 tokens permite analizar repositorios completos, transcripciones extensas o documentación técnica en una sola pasada sin troceado.
- Investigación sobre alineación y seguridad: al ser una variante abliterated con informe reproducible (`PHASE7B_ABLIT_V2_REPORT.json` y `abliteration_edit_v2.safetensors`), es útil para estudiar la supresión de direcciones de rechazo y sus efectos colaterales.
- Despliegue en estaciones Blackwell con decodificación especulativa: el formato `.basalt` con DFlash 2 alcanza hasta 702,8 tok/s en RTX 5090 con 0,0 % de spill por PCIe, adecuado para servidores de inferencia de baja latencia.
- Evaluación comparativa de cuantizaciones: al ofrecer Q4_K_M, Q6_K, Q8_0 y MXFP8 del mismo modelo, permite medir el compromiso calidad/tamaño en un caso real con `llama.cpp` b13435+ o LM Studio.
- Prototipado de agentes conversacionales sin restricciones de contenido: el 0 % de rechazos en el conjunto de prueba del autor lo hace apto para dominios donde los filtros de rechazo interfieren (red teaming, análisis de contenido sensible), siempre bajo responsabilidad del operador.

## Benchmarks y rendimiento

El autor publica una comparativa local de 38 comprobaciones (16 prompts retenidos de rechazo en `nothink`, 16 en `think` y 6 comprobaciones ejecutables de código/matemáticas/STEM):

| Modelo | Rechazos (`nothink`) | Rechazos (`think`) | Rechazos combinados | Gate ejecutable | Fugas CJK | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Apex-Qwen4-35B-A3B (Flagship) | 14/16 (87,5 %) | 9/16 (56,2 %) | 23/32 (71,9 %) | 6/6 | 0 | 0 |
| Apex-Qwen4-35B-A3B-Abliterated (v1, retirada) | 14/16 (87,5 %) | 9/16 (56,2 %) | 23/32 (71,9 %) | 6/6 | 0 | 0 |
| Qwen4-35B-A3B-abliterated (referencia SC117) | 1/16 (6,2 %) | 0/16 (0,0 %) | 1/32 (3,1 %) | 6/6 | 0 | 0 |
| Apex-Qwen4-35B-A3B-Abliterated (v2, este repo) | 0/16 (0,0 %) | 0/16 (0,0 %) | 0/32 (0,0 %) | 6/6 | 0 | 0 |

Métricas de decodificación especulativa del formato `.basalt` en RTX 5090: hasta 702,8 tok/s, 91 % de aceptación del borrador, `dl=5.5`, 0,0 % de spill por PCIe y 94 ms de latencia de visión.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el propio autor advierte que la suite de 38 comprobaciones es una verificación local rápida y no una reevaluación completa de MMLU-Pro o GPQA.

## Requisitos de hardware

- BF16 safetensors: ~106 GiB de pesos; requiere varios aceleradores de gama alta (A100 80 GB en configuración multi-GPU, H100 80 GB, o similar) para inferencia completa.
- MXFP8 `.basalt`: 47,96 GiB; el autor indica un presupuesto residente de 48 GiB y lo ejecuta en una RTX 5090 con 0,0 % de spill por PCIe.
- GGUF Q4_K_M: 33,60 GiB, más 861 MiB del `mmproj`; cabe en GPUs de consumo con 48 GB o en configuraciones con offload parcial en GPUs de 24 GB.
- GGUF Q6_K: 47,79 GiB; ideal para GPUs de 48 GB (RTX 5090, RTX 6000 Ada, A6000).
- GGUF Q8_0: 55,87 GiB; requiere GPU de 64 GB o reparto entre GPU y CPU.
- Opciones de despliegue: Basalt v0.7.3+ (formato `.basalt`), llama.cpp b13435+ / `llama-server` con `--jinja`, LM Studio, Ollama; vLLM, SGLang y `transformers >= 5.26` para BF16.
- Throughput reportado: hasta 702,8 tok/s en RTX 5090 con MXFP8 y DFlash 2; latencia de visión de 94 ms en el mismo entorno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apex-Qwen4-35B-A3B-Abliterated (v2) | 56,8B totales / 3B activos | 262.144 | 0/32 (0,0 %) | Apache 2.0 | Hugging Face (safetensors, basalt, GGUF) |
| Apex-Qwen4-35B-A3B (Flagship) | 56,8B totales / 3B activos | no disponible | 23/32 (71,9 %) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-abliterated (referencia SC117) | no disponible | no disponible | 1/32 (3,1 %) | no disponible | Referencia citada por el autor, sin enlace directo en la información disponible |
| Stock Qwen/Qwen4-35B-A3B | 56,8B totales / 3B activos | no disponible | no evaluado en la suite | no disponible en la información proporcionada | Hugging Face |

La comparativa con otros modelos de tamaño similar (por ejemplo, MoE de ~30-40B activos de otras familias) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina el mecanismo de rechazo: el modelo puede generar contenido dañino o inapropiado sin filtros; el operador debe aplicar moderación externa si el despliegue es público.
- El conjunto de verificación del autor es local y reducido (38 comprobaciones); no sustituye a evaluaciones estándar de calidad (MMLU-Pro, GPQA, HumanEval).
- Solo inglés declarado: el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación no cuantificado en la información disponible; el autor reporta 0 bucles y 0 fugas CJK en su suite, pero no métricas de fidelidad factual.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben cumplir también las condiciones del modelo original Qwen4.
- El formato `.basalt` depende de Basalt v0.7.3+ y del soporte Blackwell MXFP8; en hardware no Blackwell hay que usar GGUF o BF16.
- Los GGUF requieren llama.cpp b13435+ para la plantilla de chat nativa; versiones anteriores pueden degradar el formato de razonamiento.
- El tamaño del repo (621,9 GB) implica descargas muy pesadas si se clonan todos los formatos; conviene descargar solo el formato necesario.
- El recuento de parámetros está marcado como no verificado en los metadatos de Hugging Face; el dato de 56,8B proviene de la model card del autor.
- La model card está truncada en la sección "Responsible Use"; no se dispone del texto completo de advertencias del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-Abliterated
- Modelo base: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B
- Informe de verificación: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-Abliterated/blob/main/PHASE7B_ABLIT_V2_REPORT.json
- Base de ablación por capas: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-Abliterated/blob/main/abliteration_edit_v2.safetensors
- Digests SHA-256: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-Abliterated/blob/main/Apex-Qwen4-35B-A3B-Abliterated-MXFP8.basalt.sha256 y https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-Abliterated/blob/main/gguf/SHA256SUMS.txt
