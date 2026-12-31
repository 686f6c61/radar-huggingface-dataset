# pujiimr/aigrow-tts-jawa

## Resumen

aigrow-tts-jawa (v3) es un modelo de síntesis de voz (text-to-speech) en javanés e indonesio con acento javanés, desarrollado por el usuario pujiimr y publicado en Hugging Face. Está construido sobre la arquitectura VITS de Piper y se distribuye como un único fichero ONNX de 70,3 MB, lo que lo hace apto para inferencia en CPU. El modelo resuelve la síntesis de voz en tres registros del javanés (ngoko, krama halus y krama inggil) y en indonesio con logat javanés, con salida a 22,05 kHz.

El modelo es relevante por su eficiencia: reporta entre 29,7 y 34,4 veces tiempo real de velocidad de síntesis en CPU, y por incluir tres voces multi-hablante en un mismo fichero. La versión v3 incorpora un ajuste con discriminador multi-resolución (MRD + MPD) que reduce artefactos de vocoder y mejora la naturalidad en los registros formales del javanés. Se publica bajo licencia CC BY-SA 4.0, lo que permite uso comercial con atribución y compartir-al-igual.

El modelo se entrenó en tres etapas sobre una NVIDIA A100-SXM4-80GB usando OpenSLR 41 (4.748 clips, 5,60 horas, 36 hablantes) como base, con un warmstart desde un checkpoint de Piper en indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (red generaiva end-to-end de texto a voz con vocoder integrado), exportada a ONNX, librería Piper |
| Parametros totales | no disponible (fichero ONNX de 70,3 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no basado en contexto de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | javanés (jv) e indonesio (id) con acento javanés |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (librería piper) |
| Frecuencia de muestreo de salida | 22,05 kHz |
| Voces (speaker_id) | 3: `0` (`jvm_03727`, hombre), `1` (`jvf_03187`, mujer), `2` (`jvm_05522`, hombre, por defecto) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS propia del ecosistema Piper, con un vocoder integrado y soporte multi-hablante mediante embeddings de hablante. Se exporta como fichero ONNX único para inferencia en CPU. El entrenamiento se realizó en tres etapas:

1. **Etapa 1 — Base multi-hablante de javanés de estudio:** 4.748 clips (5,60 horas, 36 hablantes, filtro UTMOS ≥ 2,60 con limpieza de 932 transcripciones con etiquetas POS) de OpenSLR 41, con warmstart desde `rhasspy/piper-checkpoints` (`id/id_ID/news_tts/medium`), `batch_size=160`, `segment_size=24576`, precisión `bf16-mixed`. Resultado: `val_mos = 2,440`.
2. **Etapa 2 — Ajuste de alta resolución con 3 hablantes:** 499 clips de mayor calidad (UTMOS ≥ 3,05) de `jvm_03727`, `jvf_03187` y `jvm_05522`, remapeo de embeddings de hablante desde la etapa 1, 450 epochs. Resultado: `val_mel = 0,4652`, `val_mos = 2,570`.
3. **Etapa 3 — Ajuste de vocoder con MRD + MPD:** activación de `use_mrd`, `batch_size=64`, `segment_size=24576`, `lr=1.5e-4`, checkpoint campeón en epoch 250. Resultado: `val_mel = 0,4476`, `val_mos = 2,9479`.

La innovación técnica principal es la incorporación del discriminador multi-resolución (MRD) junto con el multi-periodic discriminator en la fase de pulido del vocoder, que según el autor elimina el zumbido metálico y mejora las métricas de mel y MOS de validación.

## Capacidades

- Síntesis de voz en javanés en los registros ngoko, krama halus y krama inggil.
- Síntesis en indonesio con logat (acento) javanés.
- Tres voces distintas seleccionables por `speaker_id` (dos masculinas y una femenina).
- Salida de audio a 22,05 kHz en formato WAV mediante la librería `piper-tts`.
- Inferencia en CPU con rendimiento entre 29,7 y 34,4 veces tiempo real según la voz.
- Sin soporte de tool calling, agentes, visión ni capacidades multimodales: es un modelo exclusivamente TTS.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- **Locución de contenidos educativos en javanés:** el modelo permite generar narraciones en ngoko, krama halus y krama inggil para materiales escolares o de aprendizaje de la lengua, usando el `speaker_id` adecuado para cada registro.
- **Atención telefónica o kioscos en zonas de habla javanesa:** al ejecutarse en CPU con 30 veces tiempo real, permite desplegar síntesis en dispositivos sin GPU para avisos, menús y respuestas vocales en indonesio con acento local.
- **Audiolibros y podcasts de bajo coste:** la licencia CC BY-SA 4.0 permite uso comercial con atribución, y las tres voces disponibles facilitan diálogos con turnos entre hablantes.
- **Sistemas de megafonía y señalética hablada en estaciones o aeropuertos:** el fichero ONNX de 70,3 MB puede integrarse en equipos embebidos y generar anuncios en indonesio y javanés en tiempo real.
- **Producción de doblaje y vídeo con múltiples personajes:** las tres voces y el registro krama inggil permiten grabar diálogos formales sin contratar locutores.
- **Accesibilidad para contenido escrito en javanés:** conversión de noticias, blogs o documentación a audio para usuarios con discapacidad visual, con la ventaja de operar sin GPU.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados por el autor son las puntuaciones UTMOS22 de 6 frases de prueba por voz y por registro, comparando v3 con v2:

| Modelo / Voz | Media UTMOS | Ngoko Jatim | Krama Halus | Krama Inggil | Ngoko Expresivo | Diálogo Saludo |
|---|---:|---:|---:|---:|---:|---:|
| Baseline v2 (`jvm_05522`, 198 clips) | 2,451 | 2,53 | 2,35 | 1,93 | 2,49 | 2,63 |
| v3 MRD (`speaker_id=2`, hombre) | 2,658 | 2,64 | 2,52 | 2,50 | 2,80 | 2,81 |
| v3 MRD (`speaker_id=1`, mujer) | 2,493 | 2,44 | 2,56 | 2,23 | 2,69 | 2,42 |

Velocidad de síntesis en CPU reportada: 33,5× tiempo real para `speaker_id=2`, 34,4× para `speaker_id=1` y 29,7× para `speaker_id=0`.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; es un modelo ONNX de 70,3 MB pensado para inferencia en CPU.
- GPU recomendadas: no son necesarias. El entrenamiento se realizó en NVIDIA A100-SXM4-80GB (3 etapas), pero la inferencia funciona íntegramente en CPU.
- Cabe en cualquier CPU de consumo, incluidos portátiles y dispositivos embebidos con algo más de 70 MB libres y unos cientos de MB de RAM para el modelo cargado.
- Opciones de despliegue: `piper-tts` (Python), con exportación ONNX compatible con el runtime de Piper; no se mencionan integraciones específicas con vLLM, TGI ni llama.cpp (no aplican a un modelo TTS).
- Latencia y rendimiento: entre 29,7 y 34,4 veces tiempo real en CPU según la voz, según el autor.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño | Idiomas | Voces | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| aigrow-tts-jawa v3 | VITS / Piper ONNX | 70,3 MB | javanés, indonesio | 3 | CC BY-SA 4.0 | Hugging Face |
| Piper `id_ID-news_tts-medium` (Rhasspy) | VITS / Piper | no disponible | indonesio | 1 (mono-hablante) | MIT | Hugging Face / Rhasspy |
| Piper `jv_ID` oficial (si existe) | VITS / Piper | no disponible | javanés | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados con otros modelos TTS javaneses en la información proporcionada; la única comparación disponible es frente a la propia versión v2 del modelo.

## Limitaciones y advertencias

- El modelo solo cubre javanés e indonesio con acento javanés; no es multilingüe general.
- Las métricas de calidad se basan en UTMOS22 sobre 6 frases de prueba, una muestra pequeña que no garantiza comportamiento uniforme en dominios o longitudes arbitrarias.
- Existe riesgo de artefactos en vocabulario poco representado en el corpus de entrenamiento, especialmente fuera de los registros ngoko, krama halus y krama inggil.
- La licencia CC BY-SA 4.0 obliga a atribución y a compartir igual cualquier obra derivada; no permite uso comercial sin cumplir esas condiciones.
- Los datos de entrenamiento derivan de OpenSLR 41 (Google y Universitas Gadjah Mada) y el warmstart de un checkpoint de Piper bajo MIT, por lo que las condiciones de atribución deben respetarse.
- No se especifica el tratamiento de sesgos lingüísticos ni de género en las voces; el número de hablantes del corpus de base (36) es limitado.
- El rendimiento en GPU no se documenta; no se garantiza que la velocidad reportada se mantenga con otros runtimes distintos a `piper-tts`.
- No se documenta la longitud máxima de texto por solicitud ni el comportamiento en textos muy largos o con puntuación atípica.

## Enlaces

- Hugging Face: https://huggingface.co/pujiimr/aigrow-tts-jawa
- OpenSLR 41 (dataset de base): https://openslr.org/41/
- Rhasspy Piper Voices / checkpoints: https://github.com/rhasspy/piper
- Documentación de `piper-tts`: https://github.com/rhasspy/piper/blob/master/TRAINING.md
