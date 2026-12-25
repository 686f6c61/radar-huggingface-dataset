# xxbubziexx/scanscribe-public-safety-radio-v1.1.0

## Resumen

ScanScribe Public Safety Radio v1.1.0 es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por el usuario xxbubziexx, especializado en comunicaciones de radio de servicios de emergencia: policía, bomberos, servicios médicos (EMS) y despacho de emergencias. Se trata de un fine-tuning de `sepiaapps/whisper-small.en-police-radio`, a su vez derivado de la arquitectura Whisper small en su variante monolingüe inglesa, con 241.734.144 parámetros y un vocabulario de 51.864 tokens.

El modelo se concibe como el componente principal de transcripción de un ecosistema llamado ScanScribe, diseñado para integrarse con modelos posteriores de extracción de entidades (NER) sobre incidentes, como `incident_NER_public-safety_v1.0.0` e `incident_ner_v1`. Su relevancia radica en la normalización específica del dominio: formato numérico estricto (códigos 10 como `10-4`, `10-8`, `10-42`), eliminación de comas para no introducir pausas artificiales, normalización del alfabeto fonético APCO/NATO (`A-Adam`, `X-Xray`) y limpieza de etiquetas contaminantes como `nospeech` o `[unintelligible]`.

Frente al modelo base sin ajustar, reduce el WER bruto del 43,44 % al 30,66 % y el WER normalizado del 38,59 % al 20,85 % sobre el split de validación propio de 327 clips. Está publicado con licencia MIT y formato `safetensors`, listo para su carga directa con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (`WhisperForConditionalGeneration`), variante `whisper-small.en` |
| Parametros totales | 241.734.144 (FP32 en `model.safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (`max_length=448` en decodificacion; ventana de audio de Whisper de 30 s) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; compatible con cuantizacion estandar de Whisper en llama.cpp/GGML, no verificada por el autor) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (FP32); incluye assets de tokenizer lento y rapido (`tokenizer.json`, `vocab.json`, `merges.txt`, `added_tokens.json`, `normalizer.json`, `special_tokens_map.json`, `tokenizer_config.json`) |
| Tamano del repositorio | 1,0 GB |
| Vocabulario | 51.864 tokens (`is_multilingual = False`) |
| Compatibilidad | `transformers` 4.x (verificado en 4.55.4) y 5.x, cargadores lento y rapido |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura encoder-decoder de Whisper en su variante pequeña monolingüe inglesa (`whisper-small.en`), con 241,7 millones de parámetros y un vocabulario de 51.864 tokens sin capacidades multilingües. El punto de partida es `sepiaapps/whisper-small.en-police-radio`, ya ajustado al dominio de radio policial, sobre el que se aplica un segundo proceso de fine-tuning para reforzar la normalizacion de transcripciones y ampliar el corpus con nuevo audio de despacho.

El entrenamiento se evaluó cada 100 pasos de optimizador sobre un split de validación de 327 clips. Las mejoras de v1.1.0 respecto a v1.0.0 se centran en higiene de datos y normalización de formato: inversión numérica estricta (números, identificadores de unidad, direcciones, horas y códigos 10 como dígitos), eliminación total de comas en las transcripciones objetivo manteniendo puntos y signos de interrogación, normalización de tokens fonéticos con prefijo de letra (`A-Adam`, `C-Charles`, `N-Nora`) y de indicativos de agencia (`WashCo`, `Troop-C`, `MoDOT`), corrección ortográfica mediante diccionario completo, reparación de homófonos y abreviaturas, deduplicación y eliminación de etiquetas tóxicas como `nospeech`, `*key up*`, `*fire tone-out*` y `[unintelligible]`. No se detalla en la información disponible el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO; no consta que se hayan utilizado.

## Capacidades

- Transcripción de voz a texto en inglés, optimizada para audio de radio de servicios de emergencia (policía, bomberos, EMS, despacho).
- Normalización numérica estricta en la salida: dígitos para números, unidades, direcciones, horas y códigos 10 (`10-4`, `10-8`, `10-42`, `119`, `1300`, `1302`), incluida la conversión de códigos 10 deletreados (`Ten-four` a `10-4`).
- Puntuación estructurada sin comas: conserva puntos y signos de interrogación para respetar límites de cláusula, pero elimina comas para evitar pausas artificiales.
- Normalización del alfabeto fonético APCO/NATO con prefijo de letra en formato `<LETRA>-<Palabra>` (`A-Adam`, `C-Charles`, `F-Frank`, `N-Nora`, `S-Sam`, `X-Xray`), dejando intactas las palabras fonéticas aisladas.
- Normalización de indicativos de agencia (`WashCo`, `Troop-C`, `Ste. Genevieve`, `MoDOT`).
- Salida orientada a ser consumida por modelos NER posteriores (`incident_NER_public-safety_v1.0.0`, `incident_ner_v1`) dentro de un pipeline de inteligencia de radio.
- Compatibilidad drop-in con `transformers` 4.x y 5.x, con `use_cache=True` y `max_length=448`.
- Capacidad de transcripción de audio de hasta 30 segundos por ventana, propia de Whisper (segmentación necesaria para audio más largo, responsabilidad del pipeline del usuario).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio más allá de ASR ni capacidad multilingüe (el vocabulario es monolingüe inglés).

## Casos de uso

- Transcripción de radio policial en tiempo real: el modelo convierte transmisiones de patrulla y despacho en texto con códigos 10 normalizados, lo que permite indexar y buscar eventos por código (`10-42`, `10-8`) de forma consistente.
- Extracción de entidades en incidentes: como primer eslabón del pipeline ScanScribe, alimenta a los modelos NER `incident_NER_public-safety_v1.0.0` e `incident_ner_v1` para detectar direcciones, unidades y agencias con una salida sin comas ni ruido de puntuación.
- Monitorización de despacho de bomberos y EMS: la normalización de llamadas fonéticas (`A-Adam`, `X-Xray`) y de indicativos de agencia (`MoDOT`, `Troop-C`) facilita el seguimiento de comunicaciones entre organismos en situación de emergencia.
- Analítica posterior de incidentes: la transcripción con puntuación estructurada pero sin comas reduce falsas pausas y facilita la segmentación por cláusulas cuando se procesan grabaciones de despacho de varios minutos por lotes.
- Sistemas de alerta y triaje asistido: al estar afinado para dominios de emergencia, puede usarse para señalar transmisiones que contengan códigos críticos (por ejemplo, `10-42`) y disparar procesos de notificación internos.
- Investigación en ASR de dominio acotado: por su licencia MIT y sus pesos FP32 en `safetensors`, sirve como base reproducible para estudiar el efecto de la normalización de texto (sin comas, ITN numérica) en métricas WER y exact match.
- Integración en aplicaciones locales con `transformers`: una aplicación de monitoreo ciudadano de escáneres policiales puede cargar el modelo directamente con `WhisperForConditionalGeneration` y usar los tokenizers lento o rápido incluidos sin adaptaciones.

## Benchmarks y rendimiento

Los datos siguientes provienen del `model-index` y de la model card del autor y no están verificados de forma independiente (`verified: false`). El split es la validación propia "ScanScribe Public-Safety Radio Validation Split" (327 clips).

| Modelo | Raw WER (%) | Normalized WER (%) | Exact Sequence Match (%) |
|---|---|---|---|
| Base sin ajustar (`sepiaapps/whisper-small.en-police-radio`) | 43,44 | 38,59 | No disponible |
| Fine-tune previo ScanScribe (`v2-FINAL`, checkpoint-500) | 40,48 | No disponible | 10,77 |
| `scanscribe-public-safety-radio-v1.0.0` (paso 500, con comas) | 32,49 | 22,43 | 18,24 |
| `scanscribe-public-safety-radio-v1.1.0` (paso 500, sin comas) | 30,66 | 20,85 | 16,21 |

Notas sobre métricas: el WER bruto se calcula sobre predicciones sin normalizar frente a transcripciones de referencia (incluyendo puntuación, mayúsculas, guiones y dígitos estrictos); el WER normalizado aplica eliminación de puntuación y conversión a minúsculas (`re.sub(r"[^\w\s]", "", text.lower()).strip()`). El autor señala un pico de WER normalizado de 20,64 % en el paso 600 y un exact match máximo de 17,13 % en los pasos 700-800. La model card menciona una tabla de progresión de validación por paso, pero el contenido aportado está truncado y no se dispone de la tabla completa.

## Requisitos de hardware

- VRAM estimada en inferencia con FP32: aproximadamente 1 GB para los pesos (241,7 M de parámetros) más memoria de activaciones y buffers de audio; en la práctica, entre 1,5 y 2 GB de VRAM para audio de 30 s, estimación orientativa no verificada por el autor.
- En cuantizaciones de menor precisión (FP16/BF16 o GGML Q4/Q5 en llama.cpp), la huella se reduciría previsiblemente por debajo de 1 GB, aunque el autor no publica variantes cuantizadas ni cifras medidas.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores; también es viable en tarjetas profesionales como A100, H100 o L4, donde el cuello de botella pasa a ser el encuadre del audio y la latencia del encoder más que la memoria.
- Cabe en GPUs de consumo (cualquier GPU con al menos 2 GB de VRAM libre), y también en CPU, aunque con mayor latencia.
- Opciones de despliegue: carga directa con `transformers` (`WhisperProcessor` + `WhisperForConditionalGeneration`) con `use_cache=True` y `max_length=448`; compatible con `transformers` 4.x y 5.x. El autor no documenta despliegue con vLLM, TGI, Ollama o llama.cpp para este checkpoint, aunque Whisper small es convertible a GGML con herramientas externas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER bruto (validacion ScanScribe) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xxbubziexx/scanscribe-public-safety-radio-v1.1.0` | 241,7 M | Ventanas de 30 s | 30,66 % | MIT | Hugging Face |
| `sepiaapps/whisper-small.en-police-radio` (base) | ~241 M (whisper-small.en) | Ventanas de 30 s | 43,44 % | No disponible en la informacion | Hugging Face |
| `xxbubziexx/scanscribe-public-safety-radio-v1.0.0` | 241,7 M | Ventanas de 30 s | 32,49 % | MIT | Hugging Face |
| `openai/whisper-small.en` (referencia generalista) | ~241 M | Ventanas de 30 s | No disponible en la informacion | MIT (según publicacion original de OpenAI) | Hugging Face |

La ventaja de v1.1.0 respecto a su base y a v1.0.0 es medible en las métricas declaradas, pero conviene señalar que todas las comparativas proceden del propio autor y del mismo dominio de validación. Respecto a un Whisper generalista en ingles el autor no aporta cifras comparativas.

## Limitaciones y advertencias

- Los benchmarks declarados están marcados como `verified: false` y proceden del autor; no hay evaluacion independiente disponible.
- El exact match cae de 18,24 % en v1.0.0 a 16,21 % en v1.1.0 pese a mejorar el WER: si el sistema posterior depende de coincidencia exacta, la regresión es relevante.
- El WER bruto del 30,66 % sigue siendo alto para aplicaciones de transcripcion literal; el modelo esta optimizado para consumo por NER y pipelines, no necesariamente para actas o transcripciones humanas.
- Modelo monolingüe ingles con vocabulario de 51.864 tokens (`is_multilingual = False`): no transcribera otros idiomas ni mezclas de idioma.
- Whisper procesa audio en ventanas de 30 s; audios mas largos exigen segmentacion en el pipeline, con riesgo de corte en fronteras de transmision.
- El dominio es muy especifico (radio de emergencia, jerga APCO/NATO, codigos 10); la transcripcion de audio fuera de ese dominio (conversacion conversacional, meetings) puede degradarse significativamente.
- El modelo no genera marcas de ininteligible ni etiquetas `nospeech`: el autor elimino esas etiquetas del entrenamiento, por lo que el modelo puede alucinar texto sobre tramos con ruido, silencio o portadora.
- Riesgo de alucinacion en Whisper en general ante audio ruidoso o cortes; no hay datos publicados sobre el comportamiento de este checkpoint con audio limpio o fuera de dominio.
- La licencia MIT permite uso comercial y modificacion, pero hereda las obligaciones y consideraciones de la cadena de modelos base (Whisper y `sepiaapps/whisper-small.en-police-radio`), cuya licencia no se detalla en la informacion disponible.
- El contenido transcrito puede contener datos personales sensibles de comunicaciones de emergencia; el cumplimiento normativo (proteccion de datos, escuchas) recae en el usuario.
- No hay cuantizaciones oficiales publicadas ni benchmarks de latencia o throughput, por lo que los requisitos de produccion deben medirse en el entorno destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xxbubziexx/scanscribe-public-safety-radio-v1.1.0
- Modelo base `sepiaapps/whisper-small.en-police-radio`: https://huggingface.co/sepiaapps/whisper-small.en-police-radio
- Repositorio ScanScribe (GitHub): https://github.com/xxbubziexx/ScanScribe
- Modelo NER de incidentes public-safety: https://huggingface.co/xxbubziexx/incident_NER_public-safety_v1.0.0
- Modelo NER de incidentes v1: https://huggingface.co/xxbubziexx/incident_ner_v1
