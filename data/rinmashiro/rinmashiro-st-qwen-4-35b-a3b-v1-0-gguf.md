# RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF

## Resumen
RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF es el repositorio de cuantizaciones GGUF para llama.cpp del modelo RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0, un ajuste fino personal del autor RINMASHIRO sobre ScarletKc/ScarletKc-3.0-Flash, basado a su vez en una arquitectura Qwen4-35B-A3B de tipo MoE disperso. El objetivo declarado es la escritura creativa y el rol literario en chino dentro de SillyTavern, con énfasis en prosa libre de muletillas de IA y planificación de escenas controlable en cuatro niveles.

El repositorio ofrece pesos en varios niveles de cuantización (Q4_K_S, Q4_K_M, Q5_K_M, Q6_K y Q8_0 en dos fragmentos), calibrados con Importance Matrix sobre un corpus bilingüe de prosa literaria, notas de dirección en etiquetas think, diálogo, código Python y contenido STEM. Incluye además un proyector visual F16 opcional (pipeline image-text-to-text) y una cabeza de predicción multi-token (MTP) para decodificación especulativa.

Es relevante porque documenta un caso real de cuantización de un MoE de ~35B con embeddings por capa (PLE) de 20,5B parámetros congelados, y porque propone estrategias concretas de descarga a CPU para ejecutar el modelo en GPUs de consumo con 16-24 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso Qwen4 (identificador GGUF `qwen4exp`), con Per-Layer Embedding (PLE) de 3-gram congelado |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del modelo: 35B-A3B |
| Parametros activos | ~3B (según la denominación A3B del modelo) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de arranque usa `-c 32768`) |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q5_K_M, Q6_K (todos con imatrix), Q8_0 (2 fragmentos); mmproj F16; MTP Q8_0 |
| Idiomas soportados | zh, en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo base en BF16 y adaptador PEFT LoRA aparte |

## Arquitectura y entrenamiento
El modelo base es un MoE disperso de la familia Qwen4 con denominación 35B-A3B (35B totales, ~3B activos por token). El GGUF incorpora un peso congelado de Per-Layer Embedding (PLE) de 20,5B parámetros de tipo tabla de búsqueda 3-gram (`per_layer_token_embd.weight`), que el autor recomienda descargar a CPU porque su impacto en velocidad es bajo al ser una operación de consulta. El identificador de arquitectura en llama.cpp es `qwen4exp`, lo que exige una versión reciente del runtime.

El ajuste fino se realizó sobre ScarletKc/ScarletKc-3.0-Flash (commit `285da6f2bc911611fe8e7c8340108943a0381420`) combinando destilación de un modelo profesor con conversaciones seleccionadas de SillyTavern y corpus estructurados de acción, trama y diálogo de contenido para adultos. Las cuantizaciones por debajo de 8 bits se generaron desde pesos BF16 fusionados sin pérdida y se calibraron con Importance Matrix usando un corpus bilingüe de prosa literaria y de rol, notas de dirección en etiquetas think, diálogo, Python y STEM. Se ofrece además una cabeza MTP Q8_0 (2,01 GB) para decodificación especulativa multi-token.

## Capacidades
- Generación de texto creativo en chino, inglés y japonés, orientada a prosa literaria y rol.
- Planificación de escenas con cuatro niveles de pensamiento (`off`, `low`, `high`, `xhigh`) mediante etiquetas think.
- Capacidad multimodal imagen-texto mediante el proyector visual F16 opcional (`--mmproj`).
- Decodificación especulativa con la cabeza MTP Q8_0 incluida en el repositorio.
- Integración con SillyTavern y servidor llama.cpp con plantillas Jinja (`--jinja`).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- Especialización declarada en "anti AI slop": reducción de muletillas y patrones repetitivos típicos de modelos generales.

## Casos de uso
- Rol literario en SillyTavern: el modelo está entrenado específicamente para conversaciones multi-turno con personajes y control de estilo; se sirve con `llama-server --jinja` y se conecta a SillyTavern por HTTP local.
- Escritura creativa asistida en chino: la calibración imatrix sobre prosa literaria preserva ritmo y registro en Q5_K_M y Q6_K, adecuados para generar capítulos o relatos largos.
- Planificación narrativa con presupuesto de cómputo variable: los cuatro niveles de pensamiento permiten usar `off` para respuestas rápidas y `xhigh` para tramas complejas, ajustando latencia según la tarea.
- Despliegue en equipos con GPU de consumo: con Q4_K_M (36,08 GB) y descarga del PLE a CPU, el modelo puede ejecutarse en configuraciones de 16-24 GB de VRAM más 32-64 GB de RAM.
- Generación multimodal básica: con el proyector mmproj F16 se pueden incorporar imágenes como entrada en flujos de descripción o narración visual.
- Aceleración de inferencia en local: la cabeza MTP Q8_0 permite decodificación especulativa para reducir la latencia por token en configuraciones con memoria suficiente.
- Evaluación de técnicas de cuantización: el repositorio sirve como referencia práctica de calibración imatrix y de estrategias de offload selectivo (`-ot`) para MoE con PLE.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card remite al repositorio principal para los resultados de evaluación, pero no incluye cifras.

## Requisitos de hardware
- VRAM/RAM según cuantización: Q4_K_S 34,69 GB; Q4_K_M 36,08 GB; Q5_K_M 41,02 GB; Q6_K 51,31 GB; Q8_0 59,99 GB (dos fragmentos). Añadir 0,90 GB si se usa el proyector visual y 2,01 GB si se usa la cabeza MTP.
- Configuración mínima recomendada: 16-24 GB de VRAM más 32-64 GB de RAM con Q4_K_S o Q4_K_M, usando obligatoriamente `-ot "(per_layer_token_embd\.weight)=CPU"` y, si hace falta, `-ot ".ffn_.*_exps.=CPU"` para descargar expertos MoE.
- Configuración intermedia: 32-48 GB de VRAM más 32-64 GB de RAM con Q4_K_M o Q5_K_M, manteniendo el PLE en CPU.
- Configuración alta: 64 GB o más de memoria unificada (Apple Silicon o equipos con mucha RAM) o doble GPU para Q6_K y Q8_0.
- GPU recomendadas: no se especifican modelos concretos; por presupuesto de memoria encajan GPUs de 24 GB (RTX 3090/4090) con offload parcial, y GPUs de 48-80 GB (A6000, A100, H100) para cargar más capas en VRAM.
- Despliegue: llama.cpp (`llama-server`) con soporte de la arquitectura `qwen4exp` y `--jinja`; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF | 56,4B totales (35B-A3B) | No disponible | Rol literario en chino, multimodal, MTP | apache-2.0 | GGUF en Hugging Face |
| ScarletKc/ScarletKc-3.0-Flash (base) | 35B-A3B (MoE) | No disponible | Modelo base del ajuste | No disponible | Hugging Face |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0 (BF16) | 56,4B totales | No disponible | Versión sin cuantizar del mismo ajuste | apache-2.0 | Hugging Face |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA | Adaptador PEFT | No disponible | Ajuste LoRA sobre el base | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias
- Contenido para adultos (18+): el modelo está entrenado con corpus NSFW y solo debe usarse en contextos de ficción consentida entre adultos.
- Sesgos: al estar ajustado sobre un corpus pequeño y personal de rol en chino, el estilo y los sesgos del autor y del profesor de destilación pueden dominar las respuestas.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad; el enfoque creativo no garantiza precisión en tareas de conocimiento.
- Idiomas: solo se declaran zh, en y ja; el rendimiento en castellano no está garantizado.
- Licencia: apache-2.0 en este repositorio, pero la licencia del modelo base ScarletKc no se detalla en la información disponible y conviene verificarla antes de uso comercial.
- Requisitos de runtime: la arquitectura `qwen4exp` exige una versión reciente de llama.cpp; versiones antiguas no cargarán los pesos.
- Memoria: incluso en Q4_K_S el modelo ocupa 34,69 GB, por lo que no cabe íntegro en GPUs de consumo sin offload a CPU.
- Tool calling y agentes: no se documenta soporte; no es adecuado para pipelines de herramientas sin validación previa.

## Enlaces
- Repositorio GGUF: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF
- Modelo base BF16: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0
- Adaptador LoRA: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA
- Modelo de partida: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
