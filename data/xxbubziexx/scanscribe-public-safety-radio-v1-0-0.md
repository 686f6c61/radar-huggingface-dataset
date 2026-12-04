# xxbubziexx/scanscribe-public-safety-radio-v1.0.0

## Resumen

ScanScribe Public Safety Radio v1.0.0 es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por el usuario xxbubziexx, especializado en comunicaciones de radio de servicios de emergencia: policía, bomberos, EMS y centros de despacho. Se construye como un ajuste fino del checkpoint `sepiaapps/whisper-small.en-police-radio`, que a su vez deriva de la arquitectura Whisper small de OpenAI en su variante monolingüe inglesa. El modelo forma parte del ecosistema ScanScribe, una herramienta de inteligencia sobre audio de escáner policial, y está pensado para alimentar pipelines posteriores de extracción de entidades (NER) sobre transcripciones de despacho.

El problema que aborda es concreto: el habla de radio de emergencias presenta características acústicas y lingüísticas muy distintas al habla general (ruido de squelch, clics de repetidor, estática, clipping de micrófono, jerga de códigos 10, identificadores de unidades y frases telegráficas). Los modelos Whisper genéricos rinden mal en este dominio, con tasas de error de palabra muy elevadas. Este ajuste reduce el WER bruto del 43,44% del modelo base al 32,49%, y el WER normalizado del 38,59% al 22,43%.

Arquitectura transformer encoder-decoder de tipo Whisper, con 241,7 millones de parámetros en FP32, vocabulario de 51.864 tokens y ventana de contexto de audio de 30 segundos por segmento. La licencia es MIT, lo que facilita su integración en productos comerciales. Es relevante ahora porque demuestra que un modelo pequeño y especializado puede superar sustancialmente a un modelo mayor genérico en un dominio acústico difícil, con un coste de inferencia muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) `WhisperForConditionalGeneration` |
| Parametros totales | 241.734.144 (FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento; `max_length=448` tokens de salida; `use_cache=True` |
| Tipos de cuantizacion | no disponible (repo publicado en FP32 safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | inglés (`en`; `is_multilingual = False`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, FP32); tokenizers slow y fast (`tokenizer.json`, `vocab.json`, `merges.txt`, `added_tokens.json`, `normalizer.json`, `special_tokens_map.json`, `tokenizer_config.json`) |
| Vocabulario | 51.864 tokens |
| Tamano del repo | 1,0 GB |
| Compatibilidad | `transformers` 4.x (verificado en 4.55.4) y 5.x, loaders slow y fast |

## Arquitectura y entrenamiento

El modelo es un Whisper small en su variante inglesa monolingüe, es decir, un transformer encoder-decoder con atención completa estándar (no hay atención lineal ni arquitecturas híbridas SSM). El encoder procesa espectrogramas mel de 30 segundos y el decoder genera la transcripción de forma autorregresiva con caché de atención. El checkpoint parte de `sepiaapps/whisper-small.en-police-radio`, un ajuste previo del mismo dominio, y se reajusta sobre un corpus propietario de audio de despacho de seguridad pública, con muestras reales de escáner, P25 y radio analógica que incluyen colas de squelch, clics de repetidor, ráfagas de estática y clipping de micrófono.

El entrenamiento se realizó con evaluación cada 100 pasos de optimizador sobre un split de validación de 296 clips. Se aplicó early stopping con `patience=3` y `threshold=0.01`, que detuvo el proceso en el paso 800 y restauró el checkpoint del paso 500 (`eval_loss = 1,3193`). La innovación técnica destacable no es arquitectónica sino de formato de salida: se aplica una normalización inversa de texto (ITN) estricta que fuerza la salida de números, identificadores de unidad, horas y códigos de radio en dígitos en lugar de palabras deletreadas (por ejemplo, `10-42`, `119`, `1300`), además de preservar puntuación natural de despacho (`.`, `,`, `?`) para que los parsers CAD y los pipelines NER posteriores reciban utterances estructuradas. No se documenta el uso de RLHF ni DPO; el ajuste es supervisado sobre transcripciones de referencia.

## Capacidades

- Transcripción de voz a texto en inglés para audio de radio de emergencias (policía, bomberos, EMS, despacho).
- Normalización inversa de texto numérica estricta: códigos 10, identificadores de unidad, números de calle, horas y códigos de radio en formato de dígitos.
- Puntuación natural de despacho alineada entre transmisiones, pensada para alimentar parsers CAD y NER.
- Reconocimiento de jerga de seguridad pública: códigos 10, identificadores de aparatos de bomberos y EMS (`Engine`, `Medic`, `Rescue`), llamadas de condado o tropa (`Troop-C`), nombres de calle y fraseo telegráfico.
- Robustez ante acústica real de radio: colas de squelch, clics de repetidor, ráfagas de estática, clipping de micrófono y volúmenes de hablante variables.
- Integración directa con `transformers` (pipeline `automatic-speech-recognition`), con tokenizers slow y fast compatibles con versiones 4.x y 5.x.
- Capacidad de encadenarse con modelos downstream de extracción de entidades, como `xxbubziexx/incident_ner_v1`.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá de la transcripción, ni modo thinking; es un modelo ASR puro y monolingüe.

## Casos de uso

- Transcripción de despacho policial en tiempo real: el modelo convierte audio de escáner en texto estructurado con códigos 10 y direcciones en dígitos, adecuado para monitorización de canales de emergencia con latencia baja gracias a sus 241 M de parámetros.
- Alimentación de pipelines NER de incidentes: al preservar puntuación y formato numérico, las transcripciones se pueden pasar directamente a un modelo como `incident_ner_v1` para extraer ubicaciones, unidades y tipos de incidente sin postprocesado pesado.
- Análisis forense de grabaciones de radio: investigadores pueden transcribir horas de audio de escáner y buscar patrones de códigos o direcciones, aprovechando la robustez ante estática y clipping.
- Integración en sistemas CAD (computer-aided dispatch): la salida con puntuación natural y números en dígitos reduce la necesidad de reglas de normalización posteriores antes de insertar eventos en bases de datos de despacho.
- Monitorización de canales de bomberos y EMS: el modelo reconoce identificadores de aparatos (`Engine`, `Medic`, `Rescue`) y fraseo telegráfico, útil para seguimiento de recursos en operaciones.
- Prototipado y docencia en ASR de dominio específico: al ser un modelo pequeño con licencia MIT y FP32 safetensors, sirve como base para experimentos de ajuste fino en otros dominios de radio o para comparar estrategias de ITN.
- Despliegue en entornos con recursos limitados: con 241 M de parámetros cabe en GPUs de consumo y permite transcripción por lotes en estaciones de trabajo sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente) sobre el split de validación ScanScribe Public-Safety Radio (296 clips):

| Modelo | Raw WER (%) | Normalized WER (%) | Exact Sequence Match (%) |
|---|---|---|---|
| Base sin ajustar (`sepiaapps/whisper-small.en-police-radio`) | 43,44 | 38,59 | no disponible |
| Ajuste previo ScanScribe (`v2-FINAL`, checkpoint-500) | 40,48 | no disponible | 10,77 |
| **scanscribe-public-safety-radio-v1.0.0 (paso 500)** | **32,49** | **22,43** | **18,24** |

Progresión de validación durante el entrenamiento:

| Paso | Época | Eval loss | Raw WER (%) | Normalized WER (%) | Exact match (%) |
|---|---|---|---|---|---|
| 100 | 0,6006 | 1,717 | 36,72 | 27,61 | 12,84 |
| 200 | 1,198 | 1,388 | 33,68 | 23,31 | 17,23 |
| 300 | 1,799 | 1,345 | 33,10 | 22,75 | 17,57 |
| 400 | 2,396 | 1,330 | 32,52 | 22,73 | 18,58 |
| **500 (seleccionado)** | **2,997** | **1,319** | **32,49** | **22,43** | **18,24** |
| 600 | 3,595 | 1,335 | 32,70 | 22,60 | 18,24 |
| 700 | 4,192 | 1,342 | 32,90 | 22,78 | 18,92 |
| 800 | 4,793 | 1,344 | 33,35 | 23,11 | 17,91 |

Definiciones de métricas según el autor: Raw WER se calcula sobre predicciones sin normalizar frente a referencias con puntuación, mayúsculas, guiones y dígitos estrictos; Normalized WER aplica eliminación de puntuación y minúsculas (`re.sub(r"[^\w\s]", "", text.lower()).strip()`); Exact Sequence Match es el porcentaje de utterances con igualdad carácter a carácter del 100%.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB para los pesos (241,7 M de parámetros × 4 bytes) más overhead de activaciones y caché, en torno a 1,5-2 GB en total para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. El modelo es pequeño incluso para GPUs de consumo de gama baja.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más; también puede ejecutarse en CPU para transcripción por lotes con latencia mayor.
- Opciones de despliegue: `transformers` con pipeline `automatic-speech-recognition` (verificado en 4.55.4 y compatible con 5.x), servidores de inferencia compatibles con `transformers` como TGI o vLLM si soportan Whisper, y exportación a otros runtimes previa conversión (no se documentan variantes GGUF ni Ollama en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de decodificación muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER en dominio radio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scanscribe-public-safety-radio-v1.0.0 | 241,7 M | 30 s por segmento | 32,49% raw / 22,43% normalizado (split propio) | MIT | Hugging Face |
| sepiaapps/whisper-small.en-police-radio | ~241 M (Whisper small) | 30 s por segmento | 43,44% raw / 38,59% normalizado (mismo split) | no disponible en la información | Hugging Face |
| Whisper small.en original (OpenAI) | ~241 M | 30 s por segmento | no disponible en este split | MIT (según OpenAI) | Hugging Face / OpenAI |

La comparación directa con Whisper small.en original no está disponible en los datos proporcionados; el autor solo reporta el baseline `sepiaapps` y su ajuste previo. No se dispone de cifras de otros modelos ASR especializados en radio de emergencias en la información consultada.

## Limitaciones y advertencias

- Modelo monolingüe inglés: no transcribe otros idiomas ni code-switching; el vocabulario y el entrenamiento están orientados a inglés de EE. UU.
- WER bruto del 32,49% y exact match del 18,24%: más de dos tercios de las utterances no coinciden carácter a carácter con la referencia, por lo que no es adecuado para transcripción literal certificada sin revisión humana.
- Riesgo de alucinación típico de Whisper: en segmentos con ruido extremo o silencio puede generar texto plausible no presente en el audio.
- El formato ITN estricto (números en dígitos) puede aumentar el WER bruto frente a texto deletreado; el autor lo asume deliberadamente por legibilidad para downstream.
- Sesgos potenciales derivados del corpus propietario de despacho: sobrerrepresentación de ciertas jurisdicciones, códigos locales y acentos; no se documenta la composición demográfica del dataset.
- El corpus de entrenamiento es propietario y no se publica, lo que dificulta la reproducibilidad y la auditoría de sesgos.
- Licencia MIT permite uso comercial, pero el modelo base `sepiaapps/whisper-small.en-police-radio` debe verificarse por separado; su licencia no se detalla en la información disponible.
- Sin soporte de tool calling, agentes ni multimodalidad; es exclusivamente ASR.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- Uso previsto en seguridad pública: la transcripción de comunicaciones de emergencia puede estar sujeta a normativa legal sobre interceptación y privacidad; verificar el cumplimiento antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xxbubziexx/scanscribe-public-safety-radio-v1.0.0
- Modelo base: https://huggingface.co/sepiaapps/whisper-small.en-police-radio
- Repositorio ScanScribe: https://github.com/xxbubziexx/ScanScribe
- Modelo NER de incidentes: https://huggingface.co/xxbubziexx/incident_ner_v1
