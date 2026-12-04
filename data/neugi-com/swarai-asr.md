# neugi-com/swarai-asr

## Resumen

SWARAI ASR es un ajuste fino completo (fine-tune de todos los parámetros) de openai/whisper-large-v3 para transcripción de voz en indonesio, desarrollado por Atharia AGI / NEUGI. El modelo parte de los 1.543.490.560 parámetros de Whisper large-v3 (arquitectura transformer encoder-decoder con spectrograma de entrada) y se entrena sobre un corpus muy reducido y de un único dominio: 14,63 horas de narración de una sola narradora leyendo una única novela (*Ronggeng Dukuh Paruk* de Ahmad Tohari).

Su relevancia es doble. Por un lado, demuestra un caso de ajuste fino barato y reproducible (3 épocas, 762 pasos, unos 26 minutos en una L40S y menos de un dólar de coste) con mejora medible en su dominio: 9,73 % de WER frente al 12,36 % del modelo base en el conjunto in-domain. Por otro, es un ejemplo explícito de olvido catastrófico: fuera de dominio (FLEURS `id_id`) empeora hasta el 9,62 % frente al 5,85 % del base, y el propio autor advierte que no debe usarse como ASR general de indonesio.

El modelo se presenta como el componente de reconocimiento de voz ("ear") del sistema SWARAI Duplex, con decodificación offline greedy en fp32. No hay datos publicados sobre decodificación especulativa, atención lineal ni otras innovaciones arquitectónicas: es un fine-tune estándar de Whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), entrada de spectrograma log-Mel |
| Parametros totales | 1.543.490.560 (1,55 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; el autor no publica un valor distinto) |
| Tipos de cuantizacion | no disponible (el autor solo documenta y verifica inferencia en fp32; el repo se distribuye en safetensors) |
| Idiomas soportados | Indonesio (`id`); el autor limita el uso a este idioma |
| Licencia | Apache 2.0 (solo pesos; no cubre los datos de entrenamiento) |
| Formato de pesos | safetensors (repo de 6,2 GB, pesos fp32) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3 sin modificaciones estructurales: encoder-decoder transformer con procesamiento de audio de 30 segundos y tokenizador multilingüe. El ajuste es completo (todos los parámetros), con 3 épocas, 762 pasos, learning rate 1e-5 con warmup de 50 pasos, batch efectivo de 16, autocast bf16 y AdamW en fp32, seed 42 y gradient checkpointing. Se ejecutó en una GPU Modal L40S de 48 GB en unos 26 minutos, con un coste aproximado de 0,86 dólares. La versión de Transformers utilizada es 4.57.3.

Los datos de entrenamiento son 14,63 horas y 4.051 filas de narración en indonesio de una única narradora (`dewi-anggreini`) sobre un único libro, con audio a 16 kHz mono y split determinista de 4.051 / 225 / 225 filas (train/val/test). El autor reconoce que la procedencia del dataset original ("X-lord") no está documentada y que no puede afirmar su licencia ni su estado de derechos de autor; además, el texto de referencia contiene erratas y restos de OCR, por lo que el WER medido es una cota superior. No se documenta RLHF, DPO ni ninguna técnica de alineación adicional. El checkpoint de la época 2 (checkpoint-500) se evaluó y se descartó (WER 10,00 % frente a 9,73 % del final).

## Capacidades

- Transcripción de voz a texto en indonesio (tarea `transcribe`), con decodificación offline greedy.
- Reconocimiento de habla de un único narrador y un único dominio (narración literaria), donde el ajuste aporta mejoras medibles.
- Generación de transcripciones con normalización de dígitos a palabras en indonesio en la evaluación reportada.
- Integración como componente ASR del sistema SWARAI Duplex (streaming con AlignAtt f=12 y puerta VAD, aunque el WER de streaming se midió sobre un modelo proxy base, no sobre este checkpoint).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de salida ni modo de pensamiento.
- Capacidad multilingüe: no disponible en la práctica; el autor restringe el uso al indonesio y advierte contra su uso general.

## Casos de uso

- Transcripción de audiolibros y narración literaria en indonesio: es el escenario para el que se entrenó (una narradora, un libro) y donde supera al base (9,73 % frente a 12,36 % de WER); adecuado para pipelines de subtitulado o indexación de audiolibros con características acústicas similares.
- Prototipado de bajo coste de ajustes ASR: sirve como referencia reproducible de un fine-tune completo de Whisper large-v3 en una sola GPU de 48 GB y menos de una hora, útil para equipos que quieran replicar la receta con sus propios datos.
- Investigación sobre olvido catastrófico: el par de resultados in-domain/out-of-domain (mejora de 2,63 puntos frente a empeoramiento de 3,77 puntos) lo convierte en un caso de estudio para medir la degradación por sobreajuste a un dominio estrecho.
- Evaluación de sistemas de voz duplex: al ser el componente "ear" de SWARAI Duplex, puede emplearse para probar la integración de ASR con detección de actividad de voz y decodificación en streaming (AlignAtt) en entornos controlados.
- Transcripción de material con una sola voz y dominio acústico homogéneo (por ejemplo, grabaciones de un mismo estudio o narrador) donde no se requiera robustez frente a otros hablantes o acentos.
- Docencia y demostraciones de ajuste fino de modelos de voz: el repositorio incluye un informe de verificación (`VERIFY-REPORT.md`) con resultados por línea, útil para enseñar metodología de evaluación y reproducibilidad.
- No es adecuado para atención al cliente, asistentes generales, transcripción de reuniones o cualquier uso multihablante o multilingüe: el propio autor lo desaconseja explícitamente.

## Benchmarks y rendimiento

Condiciones de medida: decodificación offline con `model.generate`, greedy (`num_beams=1`, `do_sample=False`), fp32, idioma `indonesian`, tarea `transcribe`, `forced_decoder_ids=None`, `suppress_tokens=[]`, GPU NVIDIA L4. WER normalizado (minúsculas, sin puntuación, dígitos convertidos a palabras en indonesio). Verificación independiente del 1 de diciembre de 2026.

| Conjunto de evaluación | n | SWARAI ASR | Whisper large-v3 base |
|---|---:|---:|---:|
| X-lord test, in-domain (novela, 1 narrador) | 225 | 9,73 % (595/6.117 palabras) | 12,36 % (756/6.117 palabras) |
| FLEURS `id_id` test, out-of-domain | 75 | 9,62 % (125/1.299 palabras) | 5,85 % (76/1.299 palabras) |

Detalle adicional reportado por el autor: in-domain mejora 110 filas, mantiene 80 y empeora 35 (40/225 filas perfectas frente a 20/225 del base); out-of-domain mejora 2 filas, mantiene 42 y empeora 31. WER sin conversión de dígitos: 9,70 % en X-lord y 9,81 % en FLEURS. La evaluación original (fase 0, GPU T4) reportó 9,68 % / 9,39 %, con una diferencia de +0,05 / +0,23 puntos (3 palabras) respecto a la verificación, dentro de la tolerancia de ±0,30 puntos. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: los pesos en fp32 ocupan aproximadamente 6,2 GB; hay que añadir memoria de trabajo para el encoder, el decoder y el spectrograma. Con una GPU de 16 GB (por ejemplo, T4 o L4) se ejecuta con holgura en fp32.
- GPU recomendadas: NVIDIA L4 (usada en la verificación), T4 (usada en la fase 0) y L40S (usada en el entrenamiento). Cualquier GPU con al menos 8-10 GB de VRAM debería bastar para inferencia en fp32.
- GPU de consumo: sí cabe en tarjetas de consumo con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090). No se documenta una versión cuantizada, así que la reducción de memoria vía cuantización no está verificada por el autor.
- Opciones de despliegue: el autor documenta explícitamente `transformers` (4.57.3) con `WhisperForConditionalGeneration` y `WhisperProcessor`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un modelo Whisper estándar en safetensors, es probable que sea compatible con servidores de inferencia que soporten Whisper, pero no está verificado en la información disponible.
- Latencia y throughput: no disponibles. El autor solo indica que la decodificación es greedy offline y que el ajuste completo tardó unos 26 minutos en una L40S.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER in-domain (X-lord) | WER FLEURS `id_id` | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| SWARAI ASR (este modelo) | 1,55 mil millones | 30 s de audio (Whisper) | 9,73 % | 9,62 % | Apache 2.0 (solo pesos) | Hugging Face, 26 descargas |
| openai/whisper-large-v3 (base) | 1,55 mil millones | 30 s de audio | 12,36 % | 5,85 % | Apache 2.0 | Hugging Face, ampliamente usado |
| openai/whisper-large-v3-turbo | no disponible en la información | 30 s de audio | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base porque el autor solo publica cifras frente a `openai/whisper-large-v3`. No hay datos de otros ajustes en indonesio ni de modelos ASR alternativos en la información proporcionada.

## Limitaciones y advertencias

- Olvido catastrófico: fuera de su dominio, el modelo es claramente peor que el base (9,62 % frente a 5,85 % en FLEURS `id_id`). El autor recomienda usar `openai/whisper-large-v3` como ASR general de indonesio.
- Dominio extremadamente estrecho: una sola narradora, un solo libro y 14,63 horas de audio. No hay garantía de generalización a otros hablantes, acentos, ruido ambiental o habla espontánea.
- Procedencia de los datos no documentada: el autor no puede afirmar la licencia ni el estado de derechos de autor del dataset de entrenamiento ("X-lord"). La licencia Apache 2.0 cubre los pesos, no los datos. Existe un contacto para solicitudes de retirada o corrección.
- Texto de referencia con erratas y restos de OCR, lo que convierte el WER reportado en una cota superior y complica comparaciones finas con otros sistemas.
- Riesgo de alucinación: no se documenta ni se cuantifica; en modelos Whisper es un riesgo conocido en segmentos de silencio o audio ruidoso, pero no hay datos específicos para este checkpoint.
- Sesgos: no se documentan análisis de sesgo de género, acento, edad ni dialecto; el entrenamiento con una única narradora hace probable un sesgo hacia su voz y estilo.
- Limitaciones de idioma: solo indonesio; no se ha evaluado su comportamiento en otros idiomas ni en code-switching.
- Uso comercial: los pesos son Apache 2.0, pero la incertidumbre sobre los datos de entrenamiento es un riesgo legal que el usuario debe valorar antes de desplegarlo en producción.
- El WER de streaming (AlignAtt + VAD) no se midió sobre este checkpoint, sino sobre un modelo proxy base; no hay cifras de streaming para este modelo.
- Repositorio con muy poca tracción (26 descargas, 0 likes) y sin resultados de benchmarks de texto; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neugi-com/swarai-asr
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Sitio del autor: https://neugi.com
- Contacto del autor: rangga@neugi.com
- Informe de verificación: `VERIFY-REPORT.md` en el repositorio del modelo
- Licencia: `LICENSE` en el repositorio del modelo
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
