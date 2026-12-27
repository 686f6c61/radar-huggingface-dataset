# sivasub987/sanoTTS-piper-voices

## Resumen

sanoTTS-piper-voices es un conjunto de 193 voces Piper destiladas mediante la receta sanoTTS y publicadas en formato ONNX compatible con la firma estándar de Piper. Lo desarrolla el usuario sivasub987 (autor de la receta sanoTTS en GitHub, Ampixa/sanoTTS) y se presenta como reemplazo directo de rhasspy/piper-voices: misma estructura de directorios, mismo esquema de `voices.json` y mismos nombres de clave.

El problema que resuelve es el tamano de los modelos de sintesis. El paquete reducen los profesores originales de Piper (12,84 GB) a estudiantes ONNX que suman 1,92 GB, una reduccion de 6,7x, manteniendo ademas los checkpoints de estudiante (duracion, acoustico y decoder) para reentrenamiento o analisis. Cubre 67 codigos de idioma y 193 voces: 155 de hablante unico y 38 multihablante destiladas solo con el hablante 0.

Es relevante ahora porque permite desplegar TTS multilingue de Piper en entornos con menos almacenamiento o ancho de banda sin cambiar el pipeline de inferencia: el ONNX conserva la firma `input`, `input_lengths`, `scales` -> `output` y se carga con Piper exactamente igual que el profesor. El autor reporta verificacion de paridad en 193/193 voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (VITS/flow-matching destilado) en modo hibrido y completo; ONNX Runtime |
| Parametros totales | no disponible (tamanos de checkpoint: duracion ~0,55 MB, acoustico ~2,8 MB; decoder ~3-6,3 MB o corte de decoder del profesor ~6,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS por enunciado; longitud definida por la frase de entrada) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX sin cuantizar) |
| Idiomas soportados | 67 codigos: af, ar, bg, bn, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fr, gu, he, hi, hu, hy, id, is, it, ja, ka, kk, kn, ko, ku, lb, lt, lv, ml, mr, ne, nl, no, pl, pt, ro, ru, si, sk, sl, sq, sr, st, sv, sw, ta, te, th, tn, tr, tt, uk, ur, vi, xh, zh |
| Licencia | other (`per-voice-see-model-cards`); revisar la MODEL_CARD de cada voz antes de redistribucion comercial |
| Formato de pesos | ONNX (inferencia) y checkpoints PyTorch `.pt` (duracion, acoustico y decoder) |

Datos adicionales del paquete: 193 voces (179 en modo hibrido con decoder del profesor recortado, 14 en modo completo), tamano total del repositorio 3,8 GB, estudiantes ONNX 1,92 GB, checkpoints 1,92 GB.

## Arquitectura y entrenamiento

Cada voz es una destilacion de un profesor de rhasspy/piper-voices mediante la receta sanoTTS. El estudiante mantiene la interfaz de Piper (entrada de fonemas, longitudes y escalas de duracion/variabilidad) y se divide en tres componentes destilados: un modelo de duracion (~0,55 MB), un modelo acoustico/latente (~2,8 MB) y un decoder. En las 179 voces en modo hibrido se conserva el decoder del profesor recortado (`teacher-decoder-cut.onnx`, con la condicion de multihablante plegada al hablante 0); en las 14 voces en modo completo se entrena un decoder estudiante piperlite o piperlite4 (los de calidad high, de anchura 512, usan el decoder piperlite4 de 5 canales). En las voces hibridas el ONNX pesa entre 9,3 y 10,1 MB; en las completas, 9,6 MB en los piperlite4 high, 6,3 MB en `es_MX-claude-high` y 6,3 MB en `en_US-amy-low`.

No se detalla en la informacion disponible el numero de tokens, la composicion del corpus de destilacion ni si se aplico RLHF o DPO; se trata de un proceso de destilacion supervisada sobre los profesores de Piper. Cada directorio de voz incluye `manifest.json` (profesor, tamanos, filas de corpus, perfil y tiempo de ejecucion), `verification.json` (comprobaciones de paridad) y `checkpoints/`. La validacion reportada incluye 2316 casos con correlacion minima de audio de 0,9999999999 y diferencia absoluta maxima de 4,2e-05, ademas de una sintesis de humo con `piper_tts` estandar en 5 voces (en_US-lessac-high, af_ZA-google-medium, en_US-amy-low, uk_UA-mykyta-high y es_MX-claude-high).

## Capacidades

- Sintesis de voz texto-a-audio (TTS) en 67 codigos de idioma, con 193 voces de hablante unico.
- Compatibilidad directa con Piper: el ONNX expone la firma `input`, `input_lengths`, `scales` -> `output`.
- Control de la escala de duracion (velocidad) y de variabilidad mediante el tensor `scales`.
- Soporte de front-ends no basados en espeak cuando la configuracion original los selecciona: pinyin (zh_CN-chaowen-medium, zh_CN-xiao_ya-medium), japones (ja_JP-kokoro-medium, ja_JP-hi_fi_captain-medium), tailandes (th_TH-tsync2-medium), y front-ends `rules`, `lithuanian`, `hebrew` y `text`, que requieren las mismas dependencias G2P que los profesores.
- Voces multihablante: solo destiladas para el hablante 0 (config `num_speakers: 1`).
- No es un modelo de lenguaje: no tiene generacion de texto, razonamiento, codigo, tool calling, agentes ni vision.

## Casos de uso

- Asistentes de voz en local: cargar el ONNX y su `.onnx.json` en Piper para sintetizar respuestas en tiempo real en dispositivos con recursos limitados, aprovechando que el peso por voz baja de decenas de MB a entre 6,3 y 10,1 MB.
- Locuciones y audiolibros multilingues: generar audio para 67 idiomas con un mismo pipeline y un catalogo de 193 voces gestionado por `voices.json`.
- Sistemas de lectura de notificaciones y avisos embebidos: el paquete completo ocupa 1,92 GB en ONNX frente a 12,84 GB de profesores, adecuado para dispositivos con almacenamiento reducido.
- Integracion en aplicaciones Rust/Python con `piper-tts`: al mantener la firma de ONNX Runtime, basta sustituir el par `<key>.onnx` y `<key>.onnx.json` sin tocar codigo de integracion.
- Investigacion en destilacion de TTS: el paquete incluye los checkpoints de duracion, acoustico y decoder, lo que permite analizar o reentrenar los estudiantes con la receta sanoTTS.
- Accesibilidad y lectores de pantalla en varios idiomas: voces para idiomas con poca cobertura comercial (xh, tn, st, sw, ku, ne, si, ml, va, etc.), aunque limitadas por la calidad de los profesores originales.
- Evaluacion de paridad y benchmarking: los ficheros `verification.json` y `manifest.json` permiten reproducir las comprobaciones de correlacion de audio y comparar latencia frente a los profesores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos de evaluacion son las comprobaciones de paridad: 193/193 voces verificadas, 2316 casos, correlacion minima de audio de 0,9999999999 y diferencia absoluta maxima de 4,2e-05, junto con la sintesis de humo correcta en 5 voces con `piper_tts` estandar.

## Requisitos de hardware

- Inferencia en CPU: la arquitectura Piper (ONNX Runtime) esta pensada para sintesis en tiempo real en CPU; no se especifican requisitos minimos, pero el tamano por voz (6,3-10,1 MB) es compatible con CPUs de portatiles y Raspberry Pi.
- VRAM estimada: no disponible; en CPU la huella en memoria es del orden de decenas de MB por voz cargada.
- GPU: no disponible; el paquete no documenta aceleracion por GPU ni requisitos de A100, H100 o RTX 4090.
- GPUs de consumo: el modelo cabe en cualquier GPU de consumo, pero el paquete no incluye guia de despliegue en GPU.
- Opciones de despliegue: `piper_tts` (probado, version 1.9.2 citada en la model card) y Piper con ONNX Runtime; para front-ends no espeak se requieren extras como `piper-tts[zh]` (g2pw, sentence-stream), `pyopenjtalk` o `tltk` + `unicode-rbnf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Voces | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanoTTS-piper-voices (este paquete) | 193 | 1,92 GB en ONNX (6,7x menor que el profesor) | 67 codigos | other, por voz | Hugging Face: sivasub987/sanoTTS-piper-voices |
| rhasspy/piper-voices (profesor) | 193 | 12,84 GB en ONNX | 67 codigos | por voz (upstream) | Hugging Face: rhasspy/piper-voices |
| Otros modelos TTS open source (Coqui XTTS, Kokoro, etc.) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparacion directa solo es posible con el profesor de Piper: mismas 193 voces y misma interfaz, con una reduccion de 6,7x en el tamano de los ONNX y la limitacion de que las 38 voces multihablante quedan reducidas al hablante 0. Frente a otros modelos TTS, la informacion disponible no permite establecer comparacion.

## Limitaciones y advertencias

- Las 38 voces multihablante de los profesores se han destilado solo para el hablante 0; la configuracion empaquetada fija `num_speakers: 1` y un `speaker_id_map` vacio. El recuento original esta en `sanoTTS.original_num_speakers` y en la MODEL_CARD de cada voz.
- Los front-ends no espeak (pinyin, japones, tailandes, rules, lithuanian, hebrew y text) requieren las mismas dependencias G2P que los profesores; sin ellas la sintesis de esas voces falla o produce resultados incorrectos.
- Cada voz es una obra derivada de su profesor en `rhasspy/piper-voices`: la licencia es `other` con el identificador `per-voice-see-model-cards` y debe revisarse la MODEL_CARD de cada voz antes de redistribuir o usar comercialmente. El propio autor advierte de que no es asesoramiento legal.
- No se documentan sesgos por idioma o voz, riesgo de alucinacion en el sentido de generacion de texto (no aplica) ni evaluaciones subjetivas de calidad (MOS) de los estudiantes frente a los profesores; la unica garantia es la paridad numerica de audio.
- La paridad de audio se midio con 2316 casos y sintesis de humo en 5 voces; no hay evidencia publicada de comportamiento en frases muy largas, caracteres especiales o mezcla de idiomas dentro de un mismo enunciado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 27 de diciembre de 2026; es un paquete muy reciente sin validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sivasub987/sanoTTS-piper-voices
- Receta sanoTTS: https://github.com/Ampixa/sanoTTS
- Voces Piper originales: https://huggingface.co/rhasspy/piper-voices
- Seccion de procedencia y licencias del README: https://huggingface.co/sivasub987/sanoTTS-piper-voices/blob/main/README.md#provenance-and-licensing-not-legal-advice
