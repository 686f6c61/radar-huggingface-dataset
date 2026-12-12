# YushiWang2025/FAME

## Resumen

FAME es un modelo de reconocimiento automático de habla dirigido a un hablante objetivo (target-speaker ASR). Dado un audio mezcla con varias voces solapadas y una grabación de referencia (enrollment) del hablante que nos interesa, FAME transcribe únicamente el contenido de ese hablante, ignorando al resto. Lo desarrolla el usuario YushiWang2025 y se distribuye en Hugging Face con 132 descargas y un like en el momento de la consulta.

Arquitectura híbrida: un codificador acústico WavLM-Large (microsoft/wavlm-large) combinado con el decodificador de texto de Qwen3-ASR-1.7B. El modelo suma 2.353.488.576 parámetros (unos 2,35 mil millones) y el repositorio ocupa 9,8 GB. Está pensado para el escenario de "cocktail party", donde varias personas hablan a la vez y solo interesa una de ellas.

Su relevancia es acotada pero clara: resuelve la separación y transcripción conjunta de un hablante concreto en mezclas multihablante, una tarea que los ASR convencionales no abordan. La advertencia principal es que se entrenó exclusivamente con datos sintéticos construidos a partir de LibriSpeech y su generalización fuera de ese dominio no se ha evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador WavLM-Large + decodificador de texto Qwen3-ASR-1.7B (híbrida ASR) |
| Parametros totales | 2.353.488.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con código de modelo personalizado, custom_code) |

## Arquitectura y entrenamiento

FAME combina dos componentes preentrenados: WavLM-Large como extractor de representaciones acústicas y el decodificador de Qwen3-ASR-1.7B para generar el texto. La entrada son dos señales de audio: la mezcla y la grabación de referencia del hablante objetivo. El modelo aprende a condicionar la transcripción a la identidad del hablante de referencia, de modo que produce solo el texto correspondiente a esa voz dentro de la mezcla.

El entrenamiento se realizó únicamente con datos sintéticos generados a partir de LibriSpeech. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. El autor advierte explícitamente que no se ha evaluado la generalización del modelo más allá de este entorno sintético. El repositorio incluye los pesos completos, el tokenizador y tres archivos de implementación del modelo, de modo que la inferencia funciona sin descargar por separado Qwen ni WavLM.

## Capacidades

- Reconocimiento de habla dirigido a un hablante objetivo (target-speaker ASR) en mezclas multihablante.
- Transcripción de un hablante concreto a partir de una grabación de referencia de 4 segundos.
- Manejo de mezclas con al menos tres hablantes solapados (el ejemplo de la model card muestra tres hablantes con WER 0 % y SER 0 % en un caso de Libri3Mix test).
- Procesamiento por lotes mediante manifiestos JSONL (un query por línea, con audio, enrollment y referencia opcional).
- Puntuación automática integrada: calcula WER y SER con normalización de texto CHiME8 vía `meeteval`.
- Inferencia totalmente offline una vez descargados los pesos.
- Capacidades multilingües: no disponibles; solo se evalúa inglés.
- Tool calling, agentes, visión o audio adicional: no disponible.

## Casos de uso

- Transcripción de reuniones con solapamiento de voces: se proporciona la grabación de referencia de cada participante y FAME extrae la transcripción individual de cada uno a partir de la mezcla, útil cuando los ASR convencionales se confunden con habla simultánea.
- Subtitulado dirigido en producción audiovisual: en entrevistas o podcasts con varios interlocutores, se genera el texto atribuido a un hablante concreto sin necesidad de diarización previa.
- Análisis forense de audio: aislar y transcribir la voz de una persona de interés en una grabación con ruido de fondo y otras voces, usando una muestra de referencia del sujeto.
- Evaluación de sistemas de separación de hablantes: FAME sirve como referencia para medir WER/SER en pipelines de speech separation, ya que integra la puntuación automática.
- Investigación en ASR multihablante: punto de partida para experimentos sobre target-speaker ASR, con código y pesos disponibles para fine-tuning.
- Accesibilidad en entornos ruidosos: transcripción de la voz del usuario en un entorno con múltiples conversaciones, condicionada a una muestra de su voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks agregados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta un ejemplo cualitativo de Libri3Mix test / mix_both con WER 0 % y SER 0 % para los tres hablantes, sin tabla comparativa ni métricas globales del conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,35 mil millones de parámetros en precisión completa (fp16/bf16) se estiman en torno a 5 GB de pesos, más overhead de activaciones y del codificador WavLM-Large.
- GPU recomendadas: no disponible; se requiere una GPU CUDA con PyTorch 2.6.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8-12 GB o más, aunque no se confirma en la información disponible.
- Opciones de despliegue: script propio `infer.py` del repositorio, con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FAME | 2,35 mil millones | no disponible | Target-speaker ASR | no disponible | Hugging Face (132 descargas) |
| Qwen3-ASR-1.7B | 1,7 mil millones | no disponible | ASR general | no disponible | Hugging Face |
| WavLM-Large | no disponible | no disponible | Representaciones acústicas | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada. FAME se distingue por su enfoque condicionado al hablante, frente al ASR general de Qwen3-ASR.

## Limitaciones y advertencias

- Entrenado solo con datos sintéticos derivados de LibriSpeech; la generalización a audio real, acentos, ruido o dominios distintos no está evaluada.
- Solo se ha evaluado en inglés; no hay soporte multilingüe confirmado.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinación y de atribución errónea del hablante en mezclas con voces similares o solapamiento severo.
- Requiere una grabación de referencia del hablante objetivo; sin ella el modelo no puede operar.
- El repositorio usa código personalizado (`trust_remote_code=True`), lo que implica revisar el código antes de ejecutarlo en producción.
- No se documentan sesgos demográficos ni de género.
- Longitud de contexto y comportamiento con audios largos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YushiWang2025/FAME
- Repositorio GitHub: https://github.com/wangyushi2025/FAME
- README en chino: https://github.com/wangyushi2025/FAME/blob/main/README_zh.md
- Demo de audio: https://yushiwang2025-fame-demo.static.hf.space/
- Atribución de audio: https://github.com/wangyushi2025/FAME/blob/main/assets/demo/ATTRIBUTION.md
- Modelo base WavLM-Large: https://huggingface.co/microsoft/wavlm-large
- Modelo base Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
