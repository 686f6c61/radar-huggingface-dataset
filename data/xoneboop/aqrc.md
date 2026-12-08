# xoneboop/AQRC

## Resumen

AQRC V2.5-FastHot es una cuantización preempaquetada del modelo base Qwen/Qwen4-35B-A3B, un modelo de lenguaje disperso de tipo Mixture of Experts (MoE) con 35B parámetros totales y aproximadamente 3B activos, desarrollado originalmente por el equipo Qwen (Alibaba). Esta versión, publicada por el usuario xoneboop, no es un modelo nuevo sino un contenedor de pesos optimizado para inferencia local en smartphones Android ARMv9 sin root, concretamente en plataformas Snapdragon SM8845 (Qualcomm Oryon).

El problema que resuelve es concreto: ejecutar un modelo de 35B parámetros dentro de un presupuesto de memoria de entre 3,20 y 3,57 GiB de RSS pico (VmHWM) en un dispositivo móvil. Para ello combina cuantización por experto con conciencia de frecuencia (expertos calientes en IQ4_NL y fríos en IQ3_NL), atención con rotación Hadamard (FWHT) a 4 bits, un cabezal de salida con permutación de vocabulario progresiva (IQLP) y una tabla de embeddings N-gram/Engram de 20B almacenada en disco y leída mediante O_DIRECT por streaming.

La relevancia actual radica en que demuestra que un MoE de gran tamaño puede servirse en hardware de consumo móvil con velocidades de decodificación de 5,76 a 10,95 tokens por segundo, manteniendo resultados medibles en RULER, GSM-Symbolic, BFCL y MMLU-Pro. El repositorio de pesos ocupa 0,0 GB según Hugging Face, aunque la model card describe ficheros que suman más de 28 GB, lo que sugiere que los pesos no están efectivamente alojados en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con DeltaNet, atención dispersa, HyperConnections, Gated DeltaNet y MTP depth-2; base Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base); más 20B de tabla PLE/N-gram Engram |
| Parametros activos | Aproximadamente 3B (MoE, según denominación A3B del modelo base) |
| Longitud de contexto | No disponible de forma explícita; benchmarks RULER evaluados en 1K–3,5K |
| Tipos de cuantizacion | Q8_0_G32 (proyecciones sensibles), W4_G32_FWHT + imatrix (DeltaNet y atención), IQ4_NL (expertos calientes), IQ3_NL (expertos fríos), IQLP (lm_head progresivo), W4E8 (tabla Engram) |
| Idiomas soportados | No disponible (la model card incluye una prueba en Belebele-ID, indonesio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propietario AQRC-V2 (`.bin`), índice IQHS (`.iqhs`), tokenizer tiktoken; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35B parámetros totales y aproximadamente 3B activos por token, lo que permite un coste computacional por paso muy inferior al de un denso equivalente. La model card menciona componentes específicos: DeltaNet y atención dispersa, HyperConnections, Gated DeltaNet con parámetros de decaimiento, y un módulo MTP (Multi-Token Prediction) de profundidad 2. Adicionalmente incorpora una tabla PLE/N-gram Engram de 20B parámetros en formato W4E8, que actúa como memoria de n-gramas y se lee desde disco.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La contribución de esta ficha es exclusivamente de cuantización e ingeniería de despliegue: alineación de pesos a 4096 bytes para permitir `pread` sin bloqueos con O_DIRECT, bit-slicing por experto según frecuencia de activación, rotación Hadamard FWHT para reducir outliers de activación, e imatrix para ponderación por importancia. El `lm_head` usa una permutación de vocabulario calibrada sobre WikiText-2 aplicada offline. El índice IQHS precalienta entre 688 y 716 slots de expertos calientes.

## Capacidades

- Generación de texto y conversación multi-turno con modo de razonamiento (la model card cita `think_chat` con presupuestos de 288 y 384 tokens).
- Razonamiento matemático y simbólico (evaluado en GSM-Symbolic y MATH-500).
- Function calling y tool calling (evaluado en BFCL, 80,0% en el subconjunto de 20 casos).
- Razonamiento de múltiples pasos y uso como agente, con servidor OpenAI-compatible en el puerto 8080 para herramientas como `pi-coding-agent`.
- Comprensión de contexto largo moderado (RULER en 1K–3,5K, 100% en 15 casos).
- Capacidad multilingüe limitada y no documentada formalmente; la model card solo aporta Belebele-ID (indonesio).
- Ejecución on-device en Android ARMv9 sin root, con streaming de pesos desde almacenamiento UFS 4.1.

## Casos de uso

- Asistente conversacional offline en smartphone: el modelo corre dentro de la app AQRC con 3,2–3,6 GiB de RSS, permitiendo conversaciones privadas sin conexión ni envío de datos a la nube.
- Automatización de tareas con function calling en movilidad: con un 80% en BFCL (16/20), puede invocar herramientas locales (calendario, ficheros, APIs) desde el servidor OpenAI-compatible del APK.
- Resolución de problemas matemáticos paso a paso: el modo `think_chat` con presupuesto de 384 tokens y un 52% en MATH-500 lo hace viable para asistencia educativa con verificación humana.
- Razonamiento sobre documentos cortos y medianos: RULER al 100% en ventanas de 1K–3,5K tokens permite resumir correos, notas o contratos breves en el propio dispositivo.
- Prototipado de agentes de código en entornos restringidos: la integración con `pi-coding-agent` vía puerto 8080 permite experimentar con agentes de programación sin GPU dedicada.
- Evaluación e investigación de cuantización extrema: sirve como banco de pruebas reproducible para estudiar el impacto de IQ3_NL/IQ4_NL, FWHT e imatrix en calidad y latencia sobre hardware móvil.
- Demostraciones de privacidad por diseño: al no requerir root ni red, encaja en escenarios regulados donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

Resultados verificados en iQOO 15R (Snapdragon SM8845, sin root, tau = 0,08), según la model card:

| Benchmark | Resultado | Throughput (tok/s) | RSS pico (MiB) |
|---|---|---|---|
| RULER (1K–3,5K) | 100,0% (15/15) | 8,74 | 3417,6 |
| GSM-Symbolic | 92,0% (23/25) | 9,94 | 3574,2 |
| Belebele-ID | 86,67% (26/30) | 6,30 | 3545,8 |
| BFCL (function calling) | 80,0% (16/20) | 9,37 | 3574,2 |
| MMLU-Pro (think_chat 288) | 70,0% (21/30) | 9,76 | 3545,8 |
| IndoMMLU | 70,0% (21/30) | 7,37 | 3545,8 |
| MATH-500 (think_chat 384) | 52,0% (13/25) | 10,95 | 3574,2 |
| WikiText-2 (16x256) | PPL = 12,4320 | 5,76 | 3203,9 |

No se han publicado en la información disponible resultados comparativos contra el modelo base en BF16 ni contra baselines de escritorio; la model card remite a `docs/benchmarks.md` del repositorio para esa comparación.

## Requisitos de hardware

- VRAM/RAM estimada: 3,20–3,57 GiB de RSS pico en el dispositivo; los pesos completos suman aproximadamente 28,5 GB en almacenamiento (16,95 GB core + 11,52 GB Engram), por lo que se requiere almacenamiento interno amplio y lectura por streaming.
- GPU/dispositivo recomendado: smartphone ARMv9 con Snapdragon SM8845 (Qualcomm Oryon) y almacenamiento UFS 4.1; la model card cita un iQOO 15R como plataforma verificada.
- No está pensado para GPU de escritorio (A100, H100, RTX 4090); el runtime es específico para Android ARM64 sin root.
- Consumer GPU: no aplica; el formato AQRC-V2 no es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Opciones de despliegue: app AQRC para Android (parámetros `cache_mb = 1280–1600`, `tau = 0,08`, `thermal_cold_gate = false`) o servidor OpenAI-compatible del APK en el puerto 8080; también CLI.
- Rendimiento: 5,76–10,95 tok/s de decodificación; velocidad de lectura O_DIRECT de 4,22–4,48 GB/s en UFS 4.1, frente a un techo de fallos de página de 87,1 MB/s con `mmap`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AQRC V2.5-FastHot (esta ficha) | 35B totales / ~3B activos + 20B Engram | RULER 1K–3,5K evaluado | Binario AQRC-V2, Android ARM64 | Apache 2.0 | Repo HF (0,0 GB reportados) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Safetensors (esperado) | Apache 2.0 | Hugging Face |
| Alternativas móviles tipo Qwen3-4B / Gemma 3 4B cuantizadas a 4 bits | ~4B densos | 32K–128K típicos | GGUF, llama.cpp, Ollama | Apache 2.0 / Gemma | Amplia |

La comparación directa con alternativas móviles no está documentada en la información disponible; los datos de la tercera fila son orientativos de categoría y no provienen de la model card. No se dispone de benchmarks comparativos publicados por el autor frente a otros modelos.

## Limitaciones y advertencias

- El repositorio reporta 0,0 GB de tamaño y 0 descargas: los ficheros de pesos descritos en la model card (más de 28 GB) podrían no estar efectivamente alojados, lo que impediría su uso tal cual.
- Formato propietario AQRC-V2 no compatible con el ecosistema estándar (safetensors, GGUF); requiere el runtime específico del autor.
- Dependencia de hardware muy concreta (Snapdragon SM8845, ARMv9, UFS 4.1); el rendimiento en otros SoC no está verificado.
- Benchmarks con muestras pequeñas (15–30 casos) y sin intervalos de confianza; MATH-500 al 52% y MMLU-Pro al 70% indican degradación respecto a un modelo de 35B en precisión completa.
- Contexto efectivo limitado en la práctica: las pruebas RULER solo cubren hasta 3,5K tokens, muy por debajo de lo habitual en modelos de su clase.
- Idiomas soportados no documentados; solo hay evidencia puntual en indonesio, sin datos para castellano.
- Riesgo de alucinación inherente al modelo base y potencialmente agravado por la cuantización IQ3_NL en expertos fríos.
- Sesgos no evaluados ni documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos verificables y de soporte del autor supone un riesgo para producción.
- El uso de `thermal_cold_gate = false` y presupuestos de caché ajustados puede provocar degradación por throttling térmico en sesiones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xoneboop/AQRC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de runtime y código: https://github.com/xone-boop/aqrc
- Metodología de benchmarks: https://github.com/xone-boop/aqrc/blob/main/docs/benchmarks.md
