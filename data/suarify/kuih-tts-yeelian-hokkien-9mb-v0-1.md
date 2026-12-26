# Suarify/kuih-tts-yeelian-hokkien-9mb-v0.1

## Resumen

Kuih TTS Yeelian Hokkien 9MB v0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX int8 de 9,27 MB, desarrollado por Suarify. Sintetiza voz femenina en hokkien (variante de Singapur y Malasia) a partir de texto en hanzi, con control de velocidad, tono y rango tonal.

El modelo se construyó destilando una voz clonada mediante MERaLiON-OmniVoice-Hokkien-TTS sobre 2.000 líneas de hokkien del corpus Paradee; tras filtrar con MERaLiON-3-3B-ASR se retuvieron 1.121 clips (CER ≤ 0,35, mediana 0,30) para ajustar la etapa de texto y la etapa de sonido de un modelo preexistente (Yeeling). El resultado es un TTS compacto (9 MB) ejecutable con ONNX Runtime en CPU, con salida a 24 kHz mono.

Su relevancia radica en cubrir una lengua con muy pocos recursos (hokkien) con un modelo de menos de 10 MB, licencia Apache-2.0 y dependencias mínimas (`onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented`), lo que facilita su integración en aplicaciones embebidas o de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo neural TTS en dos etapas: etapa de texto + etapa de sonido, formato ONNX) |
| Parametros totales | No disponible (repo de 0,0 GB; archivo int8 ONNX de 9,27 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (TTS: entrada es una secuencia de caracteres hanzi; longitud máxima no especificada) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Hokkien (variante Singapur/Malasia), entrada en hanzi; no habla inglés, malayo ni mandarín |
| Licencia | Apache-2.0 (con excepciones de licencias upstream: Taiwan MoE Dictionary via g0v/moedict-data-twblg, CC BY-SA 4.0) |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna con precisión en la información disponible, pero el modelo sigue un esquema de TTS en dos etapas (etapa de texto y etapa de sonido) que recibe `input_ids` (vocabulario Kokoro v1.1 generado por `frontend/hokkien_layer.py`) y parámetros escalares `speed`, `pitch` (en semitonos) y `range` (movimiento tonal). El front-end convierte hanzi en sílabas hokkien con tonos usando el diccionario Minnan del MoE de Taiwán (vía `hokkien_g2p.py` de Paradee) más vocabulario SG/MY (巴剎, 咖啡, etc.), con reglas fonológicas propias (parada glotal final -h, vocales nasales con tilde, desplazamientos vocálicos SG ing→eng, ir→u, er→e, palatalización de ts/s/j ante i). Los tonos 1/2/3/5 reutilizan marcas tonales del mandarín y los tonos 4, 7, 8 usan tres marcas nuevas (ids 26-28).

El proceso de entrenamiento consistió en: (1) un profesor, MERaLiON-OmniVoice-Hokkien-TTS, clonó la voz de Yeeling sobre 2.000 líneas de hokkien del corpus Paradee; (2) un verificador, MERaLiON-3-3B-ASR, transcribió cada clip y se conservaron 1.121 con error de carácter ≤ 0,35 (mediana 0,30); (3) un estudiante basado en las etapas de texto y sonido de Yeeling se ajustó fino sobre esos clips, con early stopping a los 8 minutos en la etapa de texto y 60 minutos en la etapa de sonido (`held_spec_loss` de 3,96 a 2,38). No se indica uso de RLHF/DPO.

## Capacidades

- Síntesis de voz femenina en hokkien (Singapur/Malasia) a partir de texto en hanzi.
- Control de velocidad (`speed`), tono (`pitch`, en semitonos) y rango tonal (`range`).
- Salida de audio a 24 kHz mono (WAV vía SoundFile).
- Front-end G2P hokkien con reglas fonológicas y léxico específico SG/MY.
- Inferencia con ONNX Runtime, sin GPU obligatoria.
- No soporta inglés, malayo ni mandarín (el autor remite a Yeeling para esos idiomas).
- No soporta tool calling, agentes, visión ni otras capacidades multimodales: es exclusivamente un modelo TTS.

## Casos de uso

- Aplicaciones de audio guiado en hokkien: el modelo convierte avisos escritos en hanzi en voz sintetizada de 24 kHz para sistemas de megafonía o paneles interactivos en comunidades hokkien-parlantes de Singapur y Malasia.
- Asistentes de voz embebidos de bajo coste: al ser un ONNX int8 de 9,27 MB, puede ejecutarse en dispositivos con recursos limitados con `onnxruntime` en CPU y entregar audio mono a 24 kHz.
- Lectura de textos culturales o educativos: el front-end G2P resuelve hanzi a sílabas con tonos usando el diccionario Minnan del MoE y vocabulario local, útil para materiales de aprendizaje de hokkien.
- Locución para contenido digital de nicho: con control de `pitch` y `range`, se puede ajustar la prosodia de locuciones breves para vídeos, podcasts o audiolibros en hokkien.
- Prototipado de interfaces conversacionales multilingües: se puede usar como módulo TTS específico de hokkien dentro de un pipeline mayor, seleccionando el modelo por idioma.
- Investigación en TTS de bajos recursos: el modelo y su front-end reproducible (`frontend/hokkien_layer.py`, `samples/bench_qc.json`) sirven como línea base para experimentos de destilación y evaluación con ASR en lenguas con pocos datos.

## Benchmarks y rendimiento

Evaluación de calidad con 125 líneas hokkien reservadas (no vistas en entrenamiento), puntuadas por MERaLiON-3-3B-ASR con error de carácter normalizado a chino simplificado:

| Metrica | Valor |
|---|---|
| Mediana CER (125 líneas) | 0,40 |
| Mediana CER de los clips del profesor | 0,30 |
| Líneas con CER ≤ 0,35 | 54 / 125 |
| Líneas de ≤ 5 caracteres | Median CER > 1; el ASR suele detectar inglés o malayo (18 / 125 líneas) |

Notas del autor: parte del error atribuido se debe a variantes ortográficas del hokkien que el ASR escribe de forma distinta (p. ej. 这/即, 啥物/啥乜), no a mala pronunciación. Resultados por línea en `samples/bench_qc.json`. El autor indica que el audio no ha sido revisado a oído por el propietario ("Not yet ear-checked by the owner").

## Requisitos de hardware

- VRAM estimada: no aplica. El modelo es ONNX int8 de 9,27 MB y se ejecuta con `onnxruntime` (CPU razonable; no se especifican requisitos de GPU).
- GPU recomendadas: no se especifican; el autor muestra un ejemplo en CPU con `onnxruntime`.
- Cabe en cualquier equipo consumer: sí, por tamaño (9,27 MB) y dependencias mínimas.
- Opciones de despliegue: `onnxruntime` (Python, según el ejemplo del autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS ONNX).
- Latencia y throughput: no disponibles en la información proporcionada.
- Salida: audio 24 kHz mono (WAV, mediante `soundfile`).

## Comparativa con modelos similares

| Modelo | Tamano | Tipo / formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yeelian Hokkien 9MB v0.1 | 9,27 MB (int8 ONNX) | TTS dos etapas | Hokkien (SG/MY) | Apache-2.0 (con noticas upstream CC BY-SA 4.0) | Hugging Face, público |
| MERaLiON-OmniVoice-Hokkien-TTS | No disponible | TTS (profesor usado en destilación) | Hokkien | No disponible | No disponible en la información |
| Yeeling (modelo base del que deriva el estudiante) | No disponible | TTS dos etapas | Probablemente inglés/malayo/mandarín | No disponible | No disponible en la información |
| MERaLiON-3-3B-ASR | 3B (aprox., según nombre) | ASR (verificador) | No disponible | No disponible | No disponible en la información |

No hay datos de rendimiento comparativo de otros modelos TTS de hokkien en la información disponible; la tabla anterior solo recoge modelos mencionados en la model card, no necesariamente alternativas directas de la misma categoría.

## Limitaciones y advertencias

- SOLO habla hokkien (variante Singapur/Malasia); no sintetiza inglés, malayo ni mandarín.
- Calidad limitada: CER mediano de 0,40 en 125 líneas de prueba; el propio autor declara que no ha revisado el audio a oído.
- Líneas cortas (≤ 5 caracteres) son débiles: mediana de CER por encima de 1 y el ASR suele confundir el audio con inglés o malayo.
- Parte del error de evaluación es ortográfico (variantes ASR del hokkien), no fonético; la métrica puede sobreestimar el fallo real.
- Sesgo de dominio: entrenado sobre 2.000 líneas del corpus Paradee (hokkien), por lo que la cobertura fuera de ese dominio es desconocida.
- Licencia Apache-2.0, pero con excepciones upstream: el léxico Minnan del MoE de Taiwán vía g0v/moedict-data-twblg está bajo CC BY-SA 4.0 (obligaciones de atribución y share-alike aplicables a ese componente); conviene revisar `LICENSE` y `NOTICE` del repositorio GitHub antes de uso comercial.
- Limitaciones de frontera de entrada: el texto debe pasar por `frontend/hokkien_layer.py` (vocabulario Kokoro v1.1); no hay interfaz genérica de texto libre sin ese front-end.
- No hay datos públicos de latencia ni throughput; conviene medir en el hardware objetivo antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un modelo muy nuevo y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-9mb-v0.1/resolve/main/samples/01_HK.wav (y hasta `10_HK.wav`)
- Front-end G2P hokkien (vía Paradee): `frontend/vendor/paradee_hokkien/hokkien_g2p.py` (Apache-2.0, sivasub987/paradee-hokkien-tts)
- Léxico Minnan del MoE de Taiwán: g0v/moedict-data-twblg (CC BY-SA 4.0; ver `frontend/vendor/paradee_hokkien/NOTICE`)
- Resultados de evaluación por línea: `samples/bench_qc.json` (en el repositorio del modelo)
