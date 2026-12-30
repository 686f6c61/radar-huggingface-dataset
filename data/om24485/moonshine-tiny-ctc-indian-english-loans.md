# om24485/moonshine-tiny-ctc-indian-english-loans

## Resumen

`om24485/moonshine-tiny-ctc-indian-english-loans` es un modelo de reconocimiento automático del habla (ASR) en inglés para entrevistas de préstamos en la India, publicado por el usuario om24485. Parte del encoder de Moonshine Tiny de Moonshine AI y lo reentrena con pérdida CTC, sustituyendo el decoder original por una cabeza de salida de letras muy pequeña. El peso del modelo es de 8,0 MB en precisión de 8 bits (5,9 MB con Brotli), lo que permite ejecutarlo en el navegador con ONNX Runtime Web sobre el backend `wasm` y mantener el audio en el dispositivo del cliente.

El modelo está especializado en respuestas cortas y habladas: nombres completos, importes en lakh y crore, fechas, números de móvil, códigos PIN y nombres deletreados letra a letra. No es un modelo de dictado general: genera únicamente letras minúsculas, espacios y apóstrofes, y convierte los números en palabras. Su relevancia actual reside en que demuestra que un ASR de dominio restringido y de tamaño inferior a 10 MB puede ejecutarse íntegramente en cliente para aplicaciones financieras sensibles, sin enviar audio a un servidor.

La ficha refleja exclusivamente los datos publicados en la model card; los detalles de arquitectura interna y de benchmarks comparativos no están disponibles más allá de lo que se indica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Moonshine Tiny con cabeza CTC (sin decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada en ventanas; salida de ~40 pasos por segundo) |
| Tipos de cuantizacion | Pesos de 8 bits en `hearing.onnx` (8,0 MB; 5,9 MB con Brotli) |
| Idiomas soportados | Inglés (con acento indio) |
| Licencia | MIT |
| Formato de pesos | ONNX (`hearing.onnx`), compatible con ONNX Runtime y ONNX Runtime Web (`wasm`) |

Datos adicionales relevantes:

| Parametro | Valor |
|---|---|
| Modelo base | moonshine-ai/moonshine-tiny |
| Entrada | `samples`: float32, forma `[1, n]`, mono a 16 kHz; normalizar el pico a 0,6 y recortar silencios largos |
| Salida | `letters`: log-probabilidades, forma `[1, t, 29]`; columna 0 = blank CTC, columnas 1-28 = espacio, `a`-`z` y apóstrofe |
| Archivos del repo | `hearing.onnx`, `words.json` (opcional para búsqueda en haz), `transcribe.py` |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de Moonshine Tiny y se entrena adicionalmente con pérdida CTC en lugar de la decodificación autoregresiva original. La salida es una secuencia de log-probabilidades sobre 29 símbolos (blank CTC, espacio, las 26 letras y el apóstrofe), con aproximadamente 40 pasos de decodificación por segundo de audio. Al haberse eliminado el decoder, el modelo no funciona con el `pipeline` de Transformers y debe invocarse directamente mediante ONNX Runtime o ONNX Runtime Web.

Los datos de entrenamiento indicados en la model card son:

- Unas 87 horas de inglés con acento indio procedentes de Mozilla Common Voice (CC0).
- Dígitos hablados por hablantes indios (CC0), también concatenados para formar números largos.
- Respuestas de entrevista y nombres deletreados generados sintéticamente con Kokoro-82M y Paradee-8M (ambos Apache 2.0).

Durante el entrenamiento se variaron velocidad, tono, reverberación, timbre de micrófono y ruido de fondo. La model card indica que no se usó ninguna voz de macOS para entrenar; las pruebas se hicieron posteriormente con seis voces de macOS.

## Capacidades

- Transcripción de inglés hablado con acento indio en clips cortos de una sola intervención.
- Salida en minúsculas, con espacios y apóstrofes; los números se escriben como palabras ("five lakh rupees", "nine eight seven six five four three two one zero").
- Nombres deletreados letra a letra, transcritos con el nombre de la letra (`ay`, `bee`, `aitch`, `zed`/`zee`).
- Ejecución en el navegador con ONNX Runtime Web sobre WASM, sin necesidad de servidor.
- Uso opcional de `words.json` para una búsqueda en haz sobre palabras probables del dominio (incluye marcadores `GGG` y `FFF` para nombre y apellido).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio como salida.
- No es multilingüe: solo inglés; no está entrenado para hindi ni para código mezclado hindi-inglés.

## Casos de uso

- Entrevista de préstamo en navegador o aplicación móvil: el cliente dicta nombre, importe, plazo y fecha de nacimiento, y el modelo transcribe cada respuesta dilatadamente corta en el propio dispositivo; encaja porque el audio no sale del terminal y la salida se limita a letras y palabras del dominio.
- Captura de importes expresados en lakh y crore: la conversión de números a palabras permite aplicar reglas deterministas posteriores para extraer valores, como hace la aplicación original con un 98 de 102 de acierto en importes.
- Registro de números de móvil y códigos PIN: el modelo escribe los dígitos como palabras (`nine`, `eight`, etc.) y la aplicación los reconstruye; se documenta un acierto de 35 sobre 36 en móviles y 24 sobre 24 en PIN.
- Deletreo de nombres propios: permite pedir al cliente "R, O, H, A, N" y recibir `are o aitch ay en`, lo que reduce errores en nombres poco frecuentes respecto a la transcripción libre.
- Consentimiento hablado con detección de rechazo: la aplicación combina tres lecturas del mismo clip y reglas fijas para distinguir una frase de consentimiento de las frases de rechazo; en las pruebas se registraron 0 de 144 rechazos tomados como consentimiento.
- Prototipos de formularios de voz para banca minorista en la India: al ser un ONNX de 8 MB, se integra en una web sin GPUs ni infraestructura de inferencia en servidor.
- Módulo de combinación con búsqueda en haz lingüística: si el equipo dispone de su propio léxico de nombres, `words.json` permite reescribir el modelo con un haz que priorice nombres indios plausibles.

## Benchmarks y rendimiento

La model card publica resultados medidos dentro de la aplicación completa (modelo + búsqueda en haz con `words.json` + lista de unos 760 nombres indios + tres lecturas por clip + reglas de normalización), sobre 85 frases y 12 rechazos leídos por seis voces sintéticas de macOS. La propia card advierte de que el modelo aislado, tal como en `transcribe.py`, obtiene peores resultados.

| Metrica | Valor |
|---|---|
| Respuestas con todos los detalles correctos | 434 de 510 (85%) |
| Nombre completo | 85 de 138 |
| Importe del préstamo | 98 de 102 |
| Ingreso mensual | 40 de 42 |
| Plazo de devolución | 33 de 36 |
| Fecha de nacimiento | 32 de 36 |
| Número de móvil | 35 de 36 |
| Código PIN | 24 de 24 |
| Rechazos interpretados como consentimiento | 0 de 144 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks comparativos con otros modelos ASR en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo pesa 8,0 MB en 8 bits (5,9 MB con Brotli) y está pensado para ejecutarse en un procesador corriente en el navegador mediante ONNX Runtime Web con backend `wasm`.
- VRAM estimada: no disponible; el modelo está diseñado para CPU y no se documenta requisito de VRAM.
- GPU recomendadas: no disponibles; la model card no menciona uso en GPU.
- Cabe en cualquier ordenador de consumo, incluso sin GPU, ya que el artefacto principal es un único `hearing.onnx` de 8 MB.
- Opciones de despliegue: ONNX Runtime (Python, con `onnxruntime`, `numpy`, `soundfile` y `soxr` según el ejemplo `transcribe.py`) y ONNX Runtime Web con backend `wasm`. No es compatible con el `pipeline` de Transformers vLLM, llama.cpp, Ollama ni TGI, dado que el decoder ha sido reemplazado.
- Latencia y throughput: no disponibles de forma explícita; la salida produce unos 40 pasos por segundo de audio, lo que implica una granularidad de decodificación CTC de 25 ms por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| om24485/moonshine-tiny-ctc-indian-english-loans | ASR CTC en inglés indio, dominio préstamos | 8 MB en 8 bits | Clips cortos a 16 kHz | MIT | Hugging Face (`onnx`, 0 descargas en el momento de la consulta) |
| moonshine-ai/moonshine-tiny (base) | ASR general en inglés con decoder | no disponible en la información proporcionada | Audio en 16 kHz | MIT (según la card hija) | Hugging Face |
| Whisper tiny / small | ASR multilingüe con decoder | no disponible en la información proporcionada | Ventanas de audio de 30 s | MIT | Hugging Face / OpenAI |

No se dispone de cifras comparativas de rendimiento entre estas alternativas en la información proporcionada. La diferencia operativa principal es que este modelo es un fine-tuning de Moonshine Tiny con decoder sustituido por una cabeza CTC, orientado a ejecución en navegador y a un dominio concreto, no a dictado general.

## Limitaciones y advertencias

- No probado con clientes reales: las voces de evaluación son sintéticas (seis voces de macOS); acentos reales, ruido ambiental y micrófonos de móvil serán más difíciles y las cifras publicadas no se trasladan directamente.
- Los nombres son el punto débil: un nombre común se transcribe a menudo como otro parecido (85 de 138 en el peor bloque de la evaluación); la card recomienda mostrar o releer el nombre al usuario.
- Diseñado para un único tipo de conversación (entrevista de préstamo); no sirve como modelo de dictado general.
- Solo inglés: no entrenado para hindi ni para código mezclado hindi-inglés.
- La salida es texto bruto en minúsculas y letras CTC; no debe tratarse como consentimiento ni como hecho verificado. La aplicación original acepta consentimiento solo cuando una frase fija supera a la lista de rechazos en las tres lecturas y ofrece siempre un botón alternativo.
- No funciona con el `pipeline` de Transformers por la sustitución del decoder.
- Restricciones de licencia: MIT, pero es obligatorio conservar el aviso de `LICENSE` con "Copyright (c) 2025 Useful Sensors, Inc. (dba Moonshine AI)". El modelo es un entrenamiento adicional independiente y no está respaldado por Moonshine AI.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin revisión de la comunidad, conviene validarlo con audio propio antes de usarlo en producción.
- `words.json` no incluye las listas de nombres referidas por los marcadores `GGG` y `FFF`; el desarrollador debe aportar su propio léxico.

## Enlaces

- Hugging Face: https://huggingface.co/om24485/moonshine-tiny-ctc-indian-english-loans
- Modelo base Moonshine Tiny: https://huggingface.co/moonshine-ai/moonshine-tiny
- Archivo del modelo: `hearing.onnx` (8,0 MB; 5,9 MB con Brotli) en el repositorio de Hugging Face
- Léxico opcional para búsqueda en haz: `words.json` en el repositorio de Hugging Face
- Ejemplo mínimo de inferencia: `transcribe.py` en el repositorio de Hugging Face
- Licencia MIT completa: archivo `LICENSE` en el repositorio (Copyright (c) 2025 Useful Sensors, Inc., dba Moonshine AI)
- Datos de entrenamiento citados en la card: Mozilla Common Voice (CC0), Kokoro-82M (Apache 2.0) y Paradee-8M (Apache 2.0); no se proporcionan URLs directas en la información disponible
