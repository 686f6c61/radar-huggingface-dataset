# SENTYMENTINEL/AIONS-MiMi-35B-A3B-256k-GGUF

## Resumen

AIONS-MiMi-35B-A3B-256k-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen3.6-35B-A3B, un transformer de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario SENTYMENTINEL bajo licencia Apache 2.0, y está orientado a generación de código, especialmente Rust, en modo no-thinking (sin cadenas de razonamiento extendidas).

El modelo está pensado para ejecutarse en una única GPU de 24 GB (el autor lo valida en una NVIDIA Tesla P40) usando llama.cpp con `llama-server`, con una configuración objetivo de contexto de 256.000 tokens mediante decodificación especulativa con un borrador MTP. Su relevancia actual radica en demostrar que un MoE de 35B-A3B cuantizado a Q4_K_M (unos 17 GB) puede ofrecer contexto largo y un rendimiento alto en tareas de programación en hardware de gama profesional antigua, sin necesidad de GPUs de generación reciente.

El autor reporta un resultado de 90/90 (100 %) en Aider Polyglot Rust en modo no-thinking, ejecutando el modelo junto a un conjunto de herramientas propias denominadas AIONS Terminator (aions-revolver, aions-spitfire, aions-firestarter, aions-smack) que proporcionan compilación y tests deterministas en sandbox.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 256k tokens (configuración objetivo, no garantizada en todos los dispositivos) |
| Tipos de cuantizacion | GGUF; el autor usa Q4_K_M para el modelo principal y Q4_K_M para el borrador MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con cuantización imatrix) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de Qwen/Qwen3.6-35B-A3B, un transformer con arquitectura Mixture of Experts en el que se activan aproximadamente 3.000 millones de parámetros por token de un total de ~35.000 millones. La cuantización se realizó con imatrix (importancia matricial) y se distribuye en formato GGUF para su uso con llama.cpp.

No se dispone de información detallada sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. El autor destaca una innovación práctica: el uso combinado de decodificación especulativa con un borrador MTP (`--spec-type draft-mtp --spec-draft-n-max 2`) y la desactivación del modo thinking (`enable_thinking: false`) para evitar bucles de prosa en las etiquetas think, lo que según su benchmark eliminó los bloqueos por límite de tokens.

## Capacidades

- Generación de texto conversacional en modo no-thinking.
- Generación y edición de código, con énfasis declarado en Rust.
- Integración con tooling externo de compilación y test determinista (aions-spitfire con `rustc` + `cargo test` en sandbox `bwrap`).
- Soporte de contexto largo: configuración objetivo de 256.000 tokens.
- Decodificación especulativa mediante borrador MTP para acelerar la inferencia.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp `llama-server`.
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).

## Casos de uso

- Generación de código Rust en producción: el modelo puede resolver tareas de programación iterando contra un compilador y una batería de tests en sandbox (como demuestra el benchmark Aider Polyglot Rust), lo que lo hace adecuado para pipelines de CI/CD con verificación automática.
- Asistente de programación en IDE con contexto largo: con hasta 256k tokens de ventana, puede mantener el contexto de repositorios grandes y múltiples ficheros en una misma sesión.
- Atención al cliente automatizada: el modo no-thinking y la ventana de contexto amplia permiten conversaciones multi-turno con historial extenso sin cadenas de razonamiento que ralenticen la respuesta.
- Procesamiento de documentos extensos: resumen, extracción y preguntas sobre contratos, informes o bases de código que superen la ventana típica de 8k-32k tokens.
- Despliegue en hardware de gama profesional antigua: al caber en una única GPU de 24 GB (validado en Tesla P40), es viable para entornos con GPUs de generación anterior donde no se pueden ejecutar modelos de 70B.
- Agentes de código con verificación: combinado con herramientas de sandbox deterministas, puede actuar como agente que propone cambios, compila y ejecuta tests de forma autónoma.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantización Q4_K_M con imatrix en tareas de código frente al modelo base.

## Benchmarks y rendimiento

El autor publica un único resultado de benchmark en la model card:

| Benchmark | Modo | Resultado | Hardware |
|---|---|---|---|
| Aider Polyglot Rust (pig_latin) | Non-thinking fast, draft-mtp n-max 2 | 22/22 PASS (610 ms) | Tesla P40 24 GB |
| Aider Polyglot Rust (bowling) | Non-thinking fast, draft-mtp n-max 2 | 31/31 PASS (738 ms) | Tesla P40 24 GB |
| Aider Polyglot Rust (poker) | Non-thinking fast, draft-mtp n-max 2 | 37/37 PASS (865 ms) | Tesla P40 24 GB |
| Aider Polyglot Rust (total) | Non-thinking fast, draft-mtp n-max 2 | 90/90 (100 %) | Tesla P40 24 GB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~17 GB para el modelo principal en Q4_K_M más ~1,6 GB para el borrador MTP en Q4_K_M; en total, alrededor de 19 GB.
- GPU recomendadas: el autor valida en NVIDIA Tesla P40 de 24 GB con todas las capas en GPU (`-ngl 99`). Por tamaño, cabría también en RTX 3090/4090 (24 GB), A10G (24 GB), L4 (24 GB) y GPUs superiores (A100 40/80 GB, H100).
- Cabe en GPU consumer de 24 GB (RTX 3090, RTX 4090) siempre que se reserve VRAM para el borrador MTP y el contexto; con contexto de 256k la memoria KV puede exceder los 24 GB, por lo que la configuración de 256k es un objetivo y no una garantía.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de decodificación especulativa MTP; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput: no se proporcionan cifras de throughput; el benchmark reporta tiempos de ejecución de tests (610-865 ms) que incluyen la compilación y ejecución de los tests, no la latencia de generación por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIONS-MiMi-35B-A3B-256k-GGUF | ~35B totales / ~3B activos | Hasta 256k (objetivo) | 90/90 Aider Polyglot Rust (reportado por el autor) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.6-35B-A3B (modelo base) | ~35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Otras cuantizaciones GGUF de Qwen3.6-35B-A3B | ~35B totales / ~3B activos | Depende de la cuantización | No disponible | Apache 2.0 | GGUF en Hugging Face |

La comparativa con alternativas de la misma categoría (otros MoE de ~35B con ~3B activos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3.6-35B-A3B, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no se cuantifica; el modo no-thinking reduce el razonamiento explícito, lo que puede aumentar errores en tareas que requieren verificación paso a paso.
- Limitaciones de contexto: los 256k tokens son una configuración objetivo y no una garantía en todos los dispositivos; con contexto muy largo la memoria KV puede superar los 24 GB de VRAM.
- Idiomas: no se especifican los idiomas soportados; el enfoque declarado es código (Rust) y conversación en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el modelo base Qwen3.6-35B-A3B también es Apache 2.0 según los metadatos.
- Caveats para producción: el benchmark de 90/90 se realizó con un conjunto de herramientas propietarias del autor (AIONS Terminator) y un sandbox específico; los resultados pueden no reproducirse sin ese entorno. El modelo está etiquetado como `non-thinking`, por lo que no es adecuado para tareas que requieran cadenas de razonamiento extensas sin herramientas externas. El autor indica que la configuración de 256k es un objetivo, no una garantía.

## Enlaces

- Hugging Face: https://huggingface.co/SENTYMENTINEL/AIONS-MiMi-35B-A3B-256k-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de motores y código fuente: https://github.com/Marcin-Szul/aions-terminator-office
- Repositorio de benchmarks: https://github.com/Marcin-Szul/aions-cortex-benchmarks
- Vídeo de demostración (3 minutos): https://youtu.be/OVHGnFwuwBE
