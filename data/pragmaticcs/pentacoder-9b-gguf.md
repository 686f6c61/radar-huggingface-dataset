# pragmaticcs/PentaCoder-9B-GGUF

## Resumen

PentaCoder-9B-GGUF es la distribucion cuantizada en formato GGUF de PentaCoder-9B, un modelo de lenguaje causal de 8,8B parametros desarrollado por pragmaticcs y orientado a generacion de codigo, razonamiento y flujos agenticos. Se construye mediante un merge de cinco checkpoints especializados derivados de Qwen 3.5 9B (Qwopus3.5-Coder, MiMo-V2.6-Distill, Ornith-1.5, OxCoder y Qwen3.8-Distill) usando una metodologia propietaria denominada GeoDELLA.

El modelo emplea una arquitectura hibrida recurrente-atencion (`qwen3_5_text`) con 32 capas organizadas en 8 bloques de 3 capas Gated DeltaNet (atencion lineal) por cada capa de atencion softmax completa, y una ventana de contexto nativa de 262.144 tokens. Su relevancia radica en ofrecer un backbone de texto puro sub-10B con contexto de 256k ejecutable en GPU de consumo, disenado especificamente para entornos agenticos donde los modelos pequenos suelen degradarse por bucles de repeticion y errores sintacticos tras fallos de herramientas.

Esta ficha cubre la variante GGUF, pensada para despliegue con llama.cpp y runtimes compatibles, con licencia Apache 2.0 y soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Recurrent-Attention Causal LM (`qwen3_5_text`), 8 bloques x (3 Gated DeltaNet : 1 Gated Softmax) |
| Parametros totales | 8,8B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (256k) |
| Tipos de cuantizacion | GGUF (multiples niveles de cuantizacion; repo de 21,6 GB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Dimension oculta (d_model) | 4096 |
| Dimension intermedia (d_mlp) | 12288 (SwiGLU) |
| Capas decodificadoras | 32 |
| Capas de atencion completa | 3, 7, 11, 15, 19, 23, 27, 31 |
| Atencion lineal (Gated DeltaNet) | 16 Key Heads / 32 Value Heads (d_k = d_v = 128) |
| Atencion completa | 16 Query Heads / 4 KV Heads (GQA, d_h = 256) |
| RoPE | 1D Partial RoPE (theta = 1e7, factor 0,25 -> 64 dimensiones) |
| Precision nativa | bfloat16 |
| Vocabulario | 248.320 tokens (con tokens FIM y de herramientas) |
| Modelo base | pragmaticcs/PentaCoder-9B (sobre Qwen/Qwen3.5-9B) |

## Arquitectura y entrenamiento

PentaCoder-9B parte de los pesos de Qwen/Qwen3.5-9B como base topologica compartida (W0) y sintetiza cinco vectores de tarea no solapados mediante GeoDELLA (Geometric Drop-and-Rescale with Task-Covariance De-Biasing and Spectral Norm Anchoring). Los donantes aportan especializaciones diferenciadas: Qwopus3.5-Coder (correccion algoritmica y descomposicion arquitectonica a partir de trayectorias de destilacion de Claude 3.5 Opus), MiMo-V2.6-Distill (planificacion multi-turno para SWE-bench e integridad de protocolo de herramientas), Ornith-1.5 (disciplina de ejecucion en terminal y heuristicas de recuperacion de errores mediante RL anti-bucle), OxCoder (implementacion de sistemas de bajo nivel y robustez de runtime) y Qwen3.8-Distill (razonamiento estructural abstracto y anclaje sintactico a partir de cadenas de pensamiento destiladas).

La arquitectura es un transformer hibrido con atencion lineal Gated DeltaNet intercalada en proporcion 3:1 con atencion softmax completa. Las capas de atencion completa usan GQA con 16 cabezas de consulta y 4 de clave-valor (d_h = 256), mientras que las capas DeltaNet operan con 16 cabezas de clave y 32 de valor (d_k = d_v = 128). El RoPE es parcial en 1D, con theta = 1e7 y factor 0,25 aplicado sobre 64 dimensiones. El modelo es de texto puro, con precision nativa bfloat16 y un vocabulario de 248.320 tokens ampliado para fill-in-the-middle y tokens de herramientas. La model card no detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset de cada donante.

## Capacidades

- Generacion de codigo en multiples lenguajes, con enfasis en correccion algoritmica y descomposicion arquitectonica.
- Razonamiento multi-paso y planificacion orientada a tareas de ingenieria de software (SWE-bench).
- Ejecucion agentica con protocolo de herramientas: soporte de tool calling y function calling, con tokens dedicados en el vocabulario.
- Disciplina de terminal: manejo de comandos de shell, comprobaciones de compilador y heuristicas de recuperacion tras errores, con entrenamiento RL anti-bucle.
- Razonamiento estructural abstracto y anclaje sintactico (cadenas de pensamiento destiladas).
- Capacidades multilingues limitadas a ingles y chino.
- Relleno de codigo en mitad de secuencia (fill-in-the-middle) gracias a los tokens FIM del vocabulario.
- Modo de razonamiento explicito mediante etiquetas think, segun la plantilla de chat agentica del modelo.
- Contexto largo de 262.144 tokens para conversaciones y repositorios extensos.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede autocompletar y generar funciones completas con FIM y un contexto de 256k tokens, lo que permite incluir varios ficheros del repositorio en el prompt sin truncar.
- Agente autonomo de resolucion de incidencias: con soporte de tool calling y entrenamiento especifico en trayectorias agenticas, puede planificar y ejecutar pasos multi-turno sobre un repositorio, invocando herramientas de edicion y ejecucion.
- Automatizacion de tareas de terminal: su especializacion en disciplina de ejecucion y recuperacion de errores lo hace adecuado para agentes que lanzan comandos de shell, interpretan fallos de compilador y reintentan sin caer en bucles.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como paso de revision o generacion de parches, con llamadas a herramientas para consultar el estado del build.
- Migracion y refactorizacion de codigo de bajo nivel: la especializacion de OxCoder en APIs, CLI y sistemas operativos permite abordar tareas de reescritura de codigo de sistema.
- Copiloto de depuracion: con contexto de 256k y razonamiento multi-paso, puede analizar trazas largas y logs extensos para localizar la causa raiz de un fallo.
- Generacion de pruebas unitarias: a partir de una funcion y su contexto de repositorio, el modelo puede proponer casos de prueba y ejecutarlos mediante herramientas.
- Chat tecnico bilingue ingles-chino para documentacion y soporte de desarrollo.

## Benchmarks y rendimiento

La model card menciona una evaluacion comunitaria independiente en el benchmark 3L2Mark de @nerun (estado a 6 de diciembre de 2026), pero no se incluyen cifras numericas en la informacion disponible. No se han publicado resultados de benchmarks cuantitativos (MMLU, HumanEval, GSM8K, SWE-bench) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en cuantizacion Q4_K_M, 7-8 GB en Q5/Q6 y 16-18 GB en FP16/BF16 (estimacion a partir de los 8,8B parametros; la model card no publica cifras exactas).
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 para cuantizaciones Q4-Q6; A100/H100 para BF16 y contextos muy largos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion Q4; con 12-16 GB se pueden usar cuantizaciones mayores y contextos mas amplios.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio y cualquier runtime compatible con GGUF; la model card indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada. La arquitectura hibrida con atencion lineal reduce el coste de atencion en contextos largos frente a un transformer denso equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PentaCoder-9B-GGUF | 8,8B | 256k | Apache 2.0 | GGUF | Merge de 5 checkpoints sobre Qwen 3.5 9B, orientado a agentes y codigo |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | safetensors | Modelo base preentrenado del que deriva PentaCoder |
| Qwopus3.5-Coder | ~9B | no disponible | no disponible | no disponible | Donante especializado en correccion algoritmica |
| MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | no disponible | no disponible | Donante especializado en planificacion SWE-bench |

Los datos de los modelos comparables no estan detallados en la informacion proporcionada; la comparativa se limita a su papel como base o donantes del merge.

## Limitaciones y advertencias

- Modelo de texto puro: no soporta vision, audio ni modalidades distintas de texto.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Riesgo de alucinacion en generacion de codigo y APIs inexistentes, comun en modelos de este tamano; conviene validar con ejecucion real.
- Al ser un merge de cinco checkpoints, pueden aparecer interferencias entre especializaciones no documentadas en la model card.
- La model card no publica datos de sesgos, toxicidad ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar avisos de licencia y atribucion.
- El contexto de 256k es nativo segun la model card, pero el rendimiento efectivo en contextos muy largos no esta cuantificado.
- Las cuantizaciones GGUF pueden degradar ligeramente la calidad respecto al modelo base en BF16, especialmente en tareas de razonamiento y generacion de codigo.
- La evaluacion de benchmarks es comunitaria y no incluye cifras publicadas en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pragmaticcs/PentaCoder-9B-GGUF
- Modelo base: https://huggingface.co/pragmaticcs/PentaCoder-9B
- Qwen 3.5 9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Qwopus3.5-Coder: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder
- MiMo-V2.6-Distill: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Ornith-1.5: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- OxCoder: https://huggingface.co/OrionLLM/OxCoder-9B
- Qwen3.8-Distill: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Benchmark comunitario 3L2Mark: https://nerun.github.io/3L2Mark/leaderboard.html
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Referencia arXiv 2406.11617: https://arxiv.org/abs/2406.11617
- Referencia arXiv 2403.19522: https://arxiv.org/abs/2403.19522
