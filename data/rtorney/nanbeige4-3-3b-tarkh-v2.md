# RTorney/Nanbeige4.3-3B-Tarkh-v2

## Resumen
Nanbeige4.3-3B-Tarkh-v2 es una cuantizacion del modelo Nanbeige4.3-3B (desarrollado por Nanbeige) publicada por el usuario RTorney. Se trata de un transformer denso con arquitectura "looped" de 4,17 mil millones de parametros y 44 capas logicas (2 x 22), empaquetado en un formato propietario `.tarkh` de 1,65 GiB (3,40 bits por peso) mediante la tecnica TVQ (vector trellis quantization) y PV-Tuning. El objetivo declarado es ofrecer inferencia de texto de 3B en dispositivos moviles y edge (Android, iOS, Raspberry Pi 5) sin GPU dedicada.

El modelo se distribuye con un drafter especulativo de 3 capas (`DF2P v2`, 264 MiB) que acelera la decodificacion sobre CPU ARM64. La propuesta es relevante en el nicho de IA local en edge: consigue un tamano un 36,5% inferior a un GGUF Q4_K_M (2,60 GiB) manteniendo, segun el autor, 16/16 tareas de tool-calling multilingue y un delta de perplejidad de +0,79% frente a BF16.

La ficha describe la cuantizacion y sus resultados; las capacidades base heredan del modelo original Nanbeige4.3-3B, del que no se dispone de informacion detallada en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso "looped" (2 x 22 = 44 capas logicas) |
| Parametros totales | 4,17B (modelo base Nanbeige4.3-3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K (mencionado en la model card; no se detalla el mecanismo) |
| Tipos de cuantizacion | TVQ2, TVQ3, TVQ4, INT8, BF16/FP32 (RMSNorms) |
| Idiomas soportados | No disponible (la model card menciona tool-calling multilingue, sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (formato propietario TARKH001) + `.pack` (drafter especulativo) |
| Tamano del bundle | 1,65 GiB (pesos) + 264 MiB (drafter) |
| Bits por peso | 3,40 bpw |
| Libreria de inferencia | `tarkh` (motor C++20 `quanta_core`) |

## Arquitectura y entrenamiento
El modelo base es un transformer denso con arquitectura "looped": 22 capas fisicas que se recorren dos veces, resultando en 44 capas logicas. Esta cuantizacion no reentrena el modelo; aplica una asignacion por rol de tensor con precisiones distintas: MLP de capas centrales en TVQ2 (38% de los parametros), atencion y MLP protegidos en TVQ3 (37,5%), `lm_head` en TVQ4 (12,2%), embeddings en INT8 (12,2%) y RMSNorms en BF16/FP32 exactos. La calibracion (PV-Tuning) se realizo de extremo a extremo para minimizar la deriva a 2 bits.

El bundle incluye un drafter especulativo de 3 capas (`DF2P v2`, 264 MiB) con una shortlist multilingue de 16K tokens integrada y verificacion sin perdida, pensado para acelerar la decodificacion en CPU ARM64. No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades
- Generacion de texto autoregresiva en contexto de hasta 128K tokens (segun la model card).
- Tool-calling y function calling multilingue: el autor reporta 16/16 tareas superadas con JSON valido y argumentos exactos.
- Razonamiento basico y matematicas: rendimiento degradado frente a BF16 en GSM8K (35,00% vs 67,00%).
- Generacion de codigo: HumanEval 15,24% (96,2% del BF16 de referencia).
- Decodificacion especulativa integrada mediante el drafter `DF2P v2`.
- Ejecucion sin GPU en ARM64 (Android, iOS, Raspberry Pi 5).
- No se documentan capacidades de vision, audio ni modo "thinking".

## Casos de uso
- Asistentes locales en movil sin conexion: el modelo cabe en telefonos de 4-6 GB y ejecuta tool-calling fiable (16/16 en evaluacion del autor), adecuado para asistentes de dispositivo que consultan APIs locales sin enviar datos a la nube.
- Automatizacion de tareas en Raspberry Pi 5: con 8-16 GB de RAM y CPU ARM64, puede gestionar agentes ligeros que invocan herramientas del sistema (calendario, ficheros, domotica) en entornos de bajo consumo.
- Clasificacion y extraccion de informacion estructurada: la alta tasa de JSON valido (100% en evaluacion) lo hace util para pipelines que convierten texto libre en registros estructurados en dispositivos edge.
- Prototipado rapido de agentes en iOS/Android: el formato `.tarkh` autocontenido (pesos + tokenizer + config) simplifica el despliegue en apps nativas sin servidor.
- Generacion de codigo asistida en entornos sin GPU: HumanEval al 96,2% del BF16 permite autocompletado y snippets en IDEs locales de dispositivos modestos.
- Evaluacion de tecnicas de cuantizacion extrema: util como referencia reproducible para investigar TVQ, PV-Tuning y decodificacion especulativa en modelos densos de 3B.
- Chat multilingue con contexto largo: la ventana de 128K permite conversaciones multi-turno extensas en dispositivos con memoria limitada, aunque la calidad en idiomas distintos del ingles no esta documentada.

## Benchmarks y rendimiento

| Variante | Tamano | MMLU | ARC-C | HellaSwag | WinoGrande | Media 4-bench | GSM8K | HumanEval | PPL WT2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 oficial | 7,77 GiB | 59,74% | 47,70% | 61,60% | 58,25% | 56,82% | 67,00% | 15,85% | 34,987 |
| Q4_K_M oficial | 2,60 GiB | 58,16% | 47,95% | 60,80% | 58,64% | 56,39% | 62,50% | 14,02% | 30,806 |
| Q3_K_M comunidad | 2,02 GiB | 52,02% | 40,53% | 58,60% | 58,25% | 52,35% | 51,00% | 15,85% | 33,649 |
| Tarkh v2.0 | 1,65 GiB | 42,72% | 41,38% | 53,60% | 57,85% | 48,89% | 35,00% | 15,24% | 37,931 |

Tool-calling multilingue (16 tareas, greedy, plantilla nativa HF):

| Variante | Tamano | Tasa de exito | JSON valido | Nombre de herramienta | Argumentos exactos |
|---|---:|---:|---:|---:|---:|
| Tarkh v2.0 | 1,65 GiB | 16/16 (100%) | 100% | 100% | 100% |
| BF16 oficial | 7,77 GiB | 15/16 (93,8%) | 100% | 100% | 92,3% |
| Q4_K_M oficial | 2,60 GiB | 15/16 (93,8%) | 100% | 100% | 92,3% |
| Q3_K_M comunidad | 2,02 GiB | 14/16 (87,5%) | 92,3% | 92,3% | 84,6% |

Fidelidad frente a BF16: delta de perplejidad +0,79%, divergencia KL 0,4373, acuerdo top-1 76,07% y top-5 94,61%. Los resultados de MMLU y GSM8K muestran degradacion significativa en compresion sub-3,5 bits para un modelo denso de 3B, tal como reconoce el propio autor.

## Requisitos de hardware
- VRAM/RAM estimada: 1,65 GiB de pesos + 264 MiB de drafter; en la practica se recomienda al menos 4 GB de RAM para el modelo y el contexto.
- GPU recomendadas: no requiere GPU; el motor `quanta_core` es CPU-only y esta orientado a ARM64.
- Dispositivos objetivo: telefonos de 4-6 GB de RAM (Android/iOS) y Raspberry Pi 5 con 8-16 GB.
- Opciones de despliegue: motor Tarkh v2.0 (`RubenTorney/tarkh`, C++20) con el formato `.tarkh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles con este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con `DF2P v2` esta disenada para acelerar la generacion en CPU ARM64.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Licencia | Notas |
|---|---|---:|---|---|---|
| Nanbeige4.3-3B-Tarkh-v2 | 4,17B | 1,65 GiB | 128K | Apache 2.0 | Cuantizacion TVQ, CPU ARM64 |
| Nanbeige4.3-3B Q4_K_M | 4,17B | 2,60 GiB | no disponible | Apache 2.0 | Referencia GGUF, 15/16 tool-calling |
| Nanbeige4.3-3B Q3_K_M | 4,17B | 2,02 GiB | no disponible | Apache 2.0 | Referencia comunitaria, 14/16 tool-calling |
| Nanbeige4.3-3B BF16 | 4,17B | 7,77 GiB | no disponible | Apache 2.0 | Referencia de maxima calidad, 15/16 tool-calling |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias
- Degradacion notable en MMLU (42,72% frente a 59,74% en BF16) y GSM8K (35,00% frente a 67,00%), lo que limita su uso en tareas que requieren razonamiento complejo o aritmetica multi-paso.
- La perplejidad aumenta un 8,4% frente a PyTorch BF16 y la tasa de acuerdo top-1 con BF16 es del 76,07%.
- No se documentan sesgos conocidos, idiomas soportados ni datos de entrenamiento del modelo base.
- Riesgo de alucinacion no cuantificado en la model card; la evaluacion se centra en tool-calling y benchmarks academicos.
- El formato `.tarkh` es propietario y requiere el motor `tarkh` (C++20); no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base.
- El repositorio tiene muy pocas descargas (4) y ningun like, lo que reduce la evidencia de uso en produccion.
- El autor recomienda modelos mayores (MiniCPM5-15B, Qwen4-35B) en telefonos con 8-12 GB de RAM si se necesita mas calidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RTorney/Nanbeige4.3-3B-Tarkh-v2
- Repositorio Tarkh v2.0: https://github.com/RubenTorney/tarkh
- Documento de calidad: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Protocolo de evaluacion: https://github.com/RubenTorney/tarkh/blob/main/benchmarks/QUALITY-PROTOCOL.md
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
