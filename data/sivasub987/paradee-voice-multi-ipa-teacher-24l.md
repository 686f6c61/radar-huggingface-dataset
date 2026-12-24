# sivasub987/paradee-voice-multi-ipa-teacher-24l

## Resumen

Paradee Voice multilingual IPA teacher (24 capas, 336M) es un modelo de síntesis de voz (text-to-speech) de tipo teacher, desarrollado por el usuario sivasub987 como extensión de `gabrione/pocket-tts-phonemes-multilang`. Su objetivo experimental era ampliar el soporte fonético a tamil, malayo, chino mandarín y cantonés mediante datos IPA con tono, reutilizando además el replay de los 14 idiomas del modelo base.

La arquitectura es una FlowLM de 24 capas (d_model 1024, 16 cabezas, profundidad de flujo 6/dim 512) acoplada a Mimi, con 336.067.970 parámetros en `model.safetensors` en fp32 (1,34 GB). El front-end `g2p_multilingual.py` convierte texto a IPA con letras de tono (no dígitos) para tamil, malayo, mandarín, cantonés e inglés.

La relevancia práctica es limitada: el autor concluyó el experimento el 17 de diciembre de 2026 tras evaluar las salidas, determinando que tamil y el resto de idiomas están rotos tanto en este teacher de 24 capas como en el estudiante podado de 7M. Los artefactos se mantienen publicados únicamente como registro negativo y la model card indica explícitamente que no debe usarse para clonación de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlowLM de 24 capas (d_model 1024, 16 cabezas, profundidad de flujo 6/dim 512) + Mimi |
| Parametros totales | 336.067.970 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tamil (ta), malayo (ms), chino mandarín (zh), cantonés (yue), inglés (en); replay de 14 idiomas del modelo base (13 con datos, el replay de francés falló) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (fp32, 1,34 GB) |

Otros datos técnicos: tokenizer IPA de 4000 entradas con byte fallback heredado de gabrione; tamaño del repositorio 1,3 GB; pipeline `text-to-speech`; librería `pocket-tts`.

## Arquitectura y entrenamiento

El modelo es un teacher de 24 capas de la familia Pocket TTS, con la misma arquitectura que `eu14-s9-15000` de gabrione. La generación de audio corre sobre una FlowLM (d_model 1024, 16 cabezas de atención, flow depth 6 y dimensión de flujo 512) combinada con el códec neuronal Mimi. El texto se procesa mediante el front-end `g2p_multilingual.py`, que aplica G2P específico por idioma: contrastes basados en reglas para tamil (ழ ɻ, ழா ɻaː, ள ɭ, ல l, ன n, ந n̪, ண ɳ, ற r, ர ɾ), IPA para malayo (`ms_g2p`), pinyin a IPA con letras de tono Chao para mandarín, jyutping a IPA con letras de tono para cantonés y espeak IPA para el replay en inglés. El autor advierte que las letras de tono deben usarse en lugar de dígitos, porque estos se leían como números.

El entrenamiento se realizó sobre 8.909 filas de entrenamiento y 380 de validación (aproximadamente 19 horas de audio nuevo más replay), durante 2.000 pasos con lr 1e-4, batch 8×8 y GPU L4, con pérdida LSD de flujo. Los primeros 500 pasos usaron dígitos de tono y, tras reanudar, los pasos 500 a 1000 se rehízo con letras de tono hasta completar los 2.000 pasos. La pérdida de validación descendió de .315 (paso 500) a .217 (paso 2000). Dos fuentes de datos: FLEURS (CC-BY-4.0) y LCV (CC0), sin datos restringidos ni baseline de 18m.

## Capacidades

- Generación de habla a partir de texto mediante fonemas IPA con tono para tamil, malayo, mandarín, cantonés e inglés (conjunto experimental).
- Clonación de voz condicionada por hablante (no recomendada por el autor: los resultados están rotos).
- Soporte multilingüe parcial en la etapa de entrenamiento, con `g2p_multilingual.py` como front-end de conversión grafema-fonema.
- Preservación de contrastes fonéticos tamil (ழ, ள, ன/ந/ண, ற/ர) en la evaluación de retención fonética.
- No soporta tool calling ni uso como agente: es un modelo TTS.
- No tiene modo de razonamiento ni visión.

## Casos de uso

- Investigación y registro negativo: reproducción del experimento y análisis de por qué 2.000 pasos con 3,9 h de mandarín y 3,5 h de cantonés son insuficientes para aprender esos idiomas.
- Reentrenamiento como teacher: punto de partida para líneas de investigación que quieran escalar datos y pasos siguiendo el método descrito (comparación con el enfoque de `FireH2O/MrJMThaiTTS_CT-7M`, 250k pasos y 293 h de datos).
- Estudio de front-end G2P multilingüe: evaluación de `g2p_multilingual.py` y del uso de letras de tono frente a dígitos.
- Docencia sobre fallos de destilación: análisis de por qué el estudiante podado de 7M (CER 1.0, ECAPA .01–.03) no hay heredado las habilidades del teacher.
- Auditoría de reproducibilidad: comparación de la pérdida de validación por pasos (.315 → .217) frente a las métricas de ASR.
- Benchmark de referencia en pipelines TTS: medición con Whisper large-v3 sobre altavoces retenidos de FLEURS para calibrar futuros modelos.

Aviso del autor: no usar para clonación ni producción.

## Benchmarks y rendimiento

Evaluación rápida con 3 altavoces retenidos de test de FLEURS por idioma y Whisper large-v3 como sistema automático:

| Idioma | Resultado | Nota |
|---|---|---|
| Tamil | CER .456 (ASR en kannada/telugu transliterado a tamil) | fonética cercana; se preservan los sonidos especiales (ழ ɻ, ள ɭ, ன/ந/ண, ற/ர) |
| Malayo | WER .746 (2/3 reconocidos como malayo) | parcial; una salida fallada |
| Mandarín | CER 1.00 | no aprendido con 2.000 pasos / 3,9 h |
| Cantonés | CER .913 | no aprendido con 2.000 pasos / 3,5 h |
| Inglés | WER .984 | el base gabrione también falla estos ítems largos de FLEURS; no es una medida limpia de olvidado |

Estudiante podado de 7M, evaluación completa de 100 clips: CER 1.0 (cmn/yue/ta), WER 1.00–1.01 (ms/en), ECAPA .01–.03.

Pérdida de validación del teacher: 0.315 (paso 500), 0.274 (1000), 0.243 (1500), 0.217 (2000).

## Requisitos de hardware

- 336M parámetros en fp32 ocupan 1,34 GB en disco; en inferencia, la VRAM depende del decodificador Mimi y del front-end G2P (no cuantificado en la model card).
- El entrenamiento se realizó con GPU L4; los ajustes de batch (8×8) indican memoria modesta.
- Cabe en cualquier GPU de consumo moderna (p. ej. RTX 3090/4090 con 24 GB, y también en tarjetas de 8–12 GB en fp32), aunque no se han reportado mediciones concretas de VRAM ni de latencia.
- Despliegue mediante la librería `pocket-tts` (`TTSModel.load_model(config="model_config.yaml")`), que requiere una versión de Pocket TTS capaz de leer tokenizadores JSON (estilo tokenizers <= 0.21). No se mencionan vLLM, llama.cpp ni Ollama.
- No se han publicado métricas de throughput ni latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Evaluación | Licencia | Estado |
|---|---|---|---|---|---|
| sivasub987/paradee-voice-multi-ipa-teacher-24l | 336M | ta, ms, zh, yue, en (+ replay 14 idiomas base) | CER .456 (ta), WER .746 (ms), CER 1.00 (zh), CER .913 (yue), WER .984 (en) | CC-BY-4.0 | Artefacto de investigación roto; no usar para clonación |
| sivasub987/paradee-voice-multi-ipa-7m | 7M (podado) | ta, ms, zh, yue, en | CER 1.0 (cmn/yue/ta), WER 1.00–1.01 (ms/en), ECAPA .01–.03 | no disponible en la información | Estudiante podado; fallido |
| gabrione/pocket-tts-phonemes-multilang | no disponible | 14 idiomas (13 con datos usados en el replay) | no disponible en la información (base citado) | CC-BY-4.0 | Modelo base teacher (`eu14-s9-15000`) |
| FireH2O/MrJMThaiTTS_CT-7M | 7M | tailandés | no disponible en la información | no disponible en la información | Referencia externa citada (250k pasos, 293 h) |

## Limitaciones y advertencias

- El autor marca el modelo como artefacto roto tras escuchar la salida en tamil y los demás idiomas; ni el teacher ni el estudiante son utilizables como clonadores multilingües.
- No debe usarse para clonación de voz ni para suplantación o usos engañosos; la clonación requiere consentimiento del hablante.
- La evaluación en mandarín (CER 1.00) y cantonés (CER .913) indica que esos idiomas no se aprendieron con 2.000 pasos y menos de 4 horas de datos; el entrenamiento está infrajecutado frente a referencias (250k pasos, 293 h).
- El WER de inglés (.984) no es una medida limpia de olvido porque el modelo base ya falla esos ítems largos de FLEURS.
- Sesgos no documentados en la información proporcionada; el modelo deriva de datos FLEURS y LCV de hablantes limitados.
- Requiere código `pocket-tts` (MIT) compatible con tokenizadores JSON y respetar los términos de la licencia upstream CC-BY-4.0 (sin aval de gabrione/Kyutai).
- La model card advierte de no usar dígitos de tono en la entrada G2P (se leerían como números); usar letras de tono.
- Los Volumes de Modal fueron borrados y las apps detenidas el 17 de diciembre de 2026; solo persisten los artefactos en Hugging Face y GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/sivasub987/paradee-voice-multi-ipa-teacher-24l
- Modelo base: https://huggingface.co/gabrione/pocket-tts-phonemes-multilang
- Estudiante podado 7M: https://huggingface.co/sivasub987/paradee-voice-multi-ipa-7m
- Demo de escucha: https://sivasub987-paradee-voice-demo.static.hf.space/samples/multi_ipa_final/index.html
- Informe técnico: https://github.com/siva-sub/paradee-voice/blob/main/docs/MULTILINGUAL_TEACHER_PRUNE.md
- Repositorio: https://github.com/siva-sub/paradee-voice
