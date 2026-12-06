# pragmaticcs/PentaCoder-9B-GGUF

## Resumen

PentaCoder-9B-GGUF es la distribucion cuantizada en formato GGUF de PentaCoder-9B, un modelo de lenguaje causal de 8.953.803.264 parametros (8,8B) especializado en generacion de codigo, razonamiento agentico y tareas de ingenieria de software. Lo desarrolla el usuario independiente pragmaticcs y se construye como un merge de cinco checkpoints post-entrenados derivados de Qwen 3.5 9B, combinados mediante una metodologia propietaria denominada GeoDELLA (Geometric Drop-and-Rescale with Task-Covariance De-Biasing and Spectral Norm Anchoring).

El modelo aborda un problema concreto en el segmento sub-10B: los ajustes agresivos sobre instrucciones sinteticas de codigo mejoran las tasas de acierto en benchmarks, pero degradan la sintaxis y provocan bucles de repeticion catastroficos cuando fallan comandos de shell o comprobaciones del compilador. PentaCoder intenta sintetizar las distribuciones de cinco donantes especializados (planificacion multi-turno en SWE-bench, disciplina de ejecucion en terminal, recuperacion de errores, implementacion de bajo nivel y razonamiento estructural abstracto) para obtener un modelo mas robusto en entornos agenticos reales.

Tecnicamente es un transformer hibrido recurrente-atencion con 32 capas, ventana de contexto nativa de 262.144 tokens (256k) y backbone de texto puro. Esta version GGUF esta pensada para llama.cpp y despliegue en GPU de consumo. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido recurrente-atencion causal (`qwen3_5_text`), 8 bloques de 3 capas Gated DeltaNet lineal : 1 capa Gated Softmax |
| Parametros totales | 8.953.803.264 (8,8B, backbone de texto puro) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256k) |
| Tipos de cuantizacion | GGUF (los tipos concretos incluidos en el repo no estan detallados en la informacion disponible) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo original en safetensors con precision nativa bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen 3.5 9B y emplea una arquitectura hibrida: 32 capas decodificadoras organizadas en 8 bloques, cada uno con tres capas de atencion lineal Gated DeltaNet seguidas de una capa de atencion softmax completa (capas 3, 7, 11, 15, 19, 23, 27 y 31). La dimension oculta es 4096 y la intermedia del MLP SwiGLU es 12288. La atencion lineal usa 16 cabezas de clave y 32 de valor con d_k = d_v = 128; la atencion completa usa 16 cabezas de consulta y 4 de clave-valor (GQA) con d_h = 256. Incorpora RoPE parcial 1D (theta = 10^7, factor 0,25 sobre 64 dimensiones) y un vocabulario de 248.320 tokens ampliado para tokens de fill-in-the-middle y de herramientas.

El entrenamiento no es un preentrenamiento desde cero, sino un merge de pesos de cinco checkpoints donantes de Qwen 3.5 9B, cada uno asociado a una capacidad: Qwopus3.5-Coder (correccion algoritmica y descomposicion arquitectonica, destilacion de Claude 3.5 Opus), MiMo-V2.6-Distill (planificacion multi-turno en SWE-bench e integridad del protocolo de herramientas), Ornith-1.5 (disciplina de ejecucion en terminal y heuristicas de recuperacion de errores, con RL antiondas), OxCoder (implementacion de sistemas de bajo nivel y robustez en runtime) y Qwen3.8-Distill (razonamiento estructural abstracto y anclaje sintactico). La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset de cada donante. La innovacion tecnica declarada es el metodo GeoDELLA, que aplica politicas por capas y componentes para combinar las distribuciones de los donantes sin colapso sintactico.

## Capacidades

- Generacion de texto y codigo en lenguajes de programacion convencionales, con enfasis en implementacion de sistemas de bajo nivel, CLI y APIs.
- Razonamiento agentico multi-paso orientado a tareas de ingenieria de software (planificacion estilo SWE-bench).
- Uso de herramientas y function calling, con integridad del protocolo de herramientas como objetivo de uno de los donantes.
- Ejecucion en terminal y recuperacion ante errores: heuristicas antiondas cuando fallan comandos de shell o comprobaciones del compilador.
- Razonamiento abstracto y anclaje sintactico mediante representaciones de cadena de pensamiento destiladas.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de contexto largo de hasta 256k tokens para repositorios y trazas de agente extensas.
- Modelo de texto puro: no dispone de vision ni audio.

## Casos de uso

- Agente de codigo en terminal: el modelo puede ejecutar comandos, interpretar la salida y recuperarse de fallos sin entrar en bucles de repeticion, gracias a las heuristicas antiondas heredadas de Ornith-1.5.
- Resolucion de issues en repositorios: con 256k tokens de contexto puede ingerir varios ficheros, trazas de error y el historial de un issue para proponer un parche multi-fichero.
- Asistente de refactorizacion en pipelines de CI/CD: su soporte de tool calling permite integrarlo en flujos que invocan linters, compiladores y tests, usando la salida como senal de correccion.
- Generacion de scripts de automatizacion y utilidades CLI: el donante OxCoder aporta especializacion en APIs de bajo nivel y codigo operativo.
- Planificacion de tareas agenticas de varias etapas: util para orquestadores que necesitan descomponer un objetivo en pasos verificables con llamadas a herramientas.
- Despliegue local en estaciones de trabajo: al ser un 9B en GGUF, cabe en GPU de consumo y permite asistentes de codigo privados sin enviar codigo a servicios externos.
- Analisis de codebases extensas en una sola pasada: la ventana de 256k permite revisar modulos completos o comparar implementaciones sin trocear el contexto.

## Benchmarks y rendimiento

La model card no publica una tabla de benchmarks propia con MMLU, HumanEval o GSM8K. Solo referencia una evaluacion independiente del usuario nerun en su benchmark de codigo 3L2Mark, con fecha de 6 de diciembre de 2026, cuyos resultados numericos no se incluyen en la informacion disponible.

| Benchmark | Resultado | Fuente |
|---|---|---|
| 3L2Mark (benchmark de codigo independiente) | resultados no disponibles en el texto proporcionado | leaderboard de nerun |
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |
| SWE-bench | no disponible (solo se menciona como objetivo de entrenamiento) | no disponible |

## Requisitos de hardware

- VRAM estimada: un modelo de 8,8B en GGUF ocupa aproximadamente 5-6 GB en cuantizacion de 4 bits, 9-10 GB en 8 bits y unos 17-18 GB en bfloat16; los tipos exactos incluidos en el repo no estan detallados.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para cuantizaciones altas y contexto largo; A100 o H100 para bfloat16 y servicio concurrente.
- GPU de consumo: cabe en tarjetas de 8 GB con cuantizacion de 4 bits, aunque el contexto de 256k exige cache KV considerable y conviene reducir la ventana efectiva.
- Despliegue: llama.cpp y sus derivados (Ollama, LM Studio) son el destino natural del formato GGUF; la model card menciona compatibilidad con endpoints y con la libreria transformers para el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada. La atencion lineal Gated DeltaNet en 24 de las 32 capas deberia reducir el coste en contextos largos frente a un transformer de atencion completa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PentaCoder-9B-GGUF | 8,8B | 256k | Codigo y agentes, merge de cinco donantes | Apache 2.0 | GGUF en Hugging Face |
| Qwen 3.5 9B (base) | 9B aprox. | no disponible | Modelo generalista de proposito multiple | no disponible en la informacion | Hugging Face |
| Qwopus3.5-Coder | 9B aprox. | no disponible | Codigo, destilacion de Claude 3.5 Opus | no disponible en la informacion | Hugging Face |
| MiMo-V2.6-Distill-Qwen-9B | 9B aprox. | no disponible | Planificacion agentica y SWE-bench | no disponible en la informacion | Hugging Face |

Los datos de parametros y contexto de los modelos comparables no se detallan en la informacion proporcionada; solo se confirma que son checkpoints de 9B de la familia Qwen 3.5 usados como donantes del merge.

## Limitaciones y advertencias

- Modelo de texto puro: no procesa imagenes, audio ni otros modales.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Es un merge de pesos, no un entrenamiento completo: los sesgos y limitaciones de los cinco donantes pueden heredarse o amplificarse.
- Riesgo de alucinacion en APIs, firmas de funciones y comandos, especialmente fuera de los lenguajes y dominios cubiertos por los donantes.
- La robustez antiondas es un objetivo declarado, pero no hay cifras publicas que la cuantifiquen en produccion.
- La ventana de 256k requiere mucha memoria para la cache KV; en GPU de consumo conviene limitar el contexto efectivo.
- Aunque la licencia es Apache 2.0, conviene verificar las licencias de los modelos donantes antes de un uso comercial a gran escala.
- El repositorio promociona modelos de acceso anticipado via Patreon; la version GGUF aqui descrita es publica, pero el ecosistema del autor mezcla contenido gratuito y de pago.
- No se han publicado resultados de benchmarks propios verificables en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pragmaticcs/PentaCoder-9B-GGUF
- Modelo base: https://huggingface.co/pragmaticcs/PentaCoder-9B
- Qwen 3.5 9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Qwopus3.5-Coder: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder
- MiMo-V2.6-Distill-Qwen-9B: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Ornith-1.5-9B: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- OxCoder-9B: https://huggingface.co/OrionLLM/OxCoder-9B
- Qwen3.8-9B-Distill: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Benchmark 3L2Mark de nerun: https://nerun.github.io/3L2Mark/leaderboard.html
- Patreon del autor: https://patreon.com/pragmaticcs
- Referencia arXiv 2406.11617: https://arxiv.org/abs/2406.11617
- Referencia arXiv 2403.19522: https://arxiv.org/abs/2403.19522
