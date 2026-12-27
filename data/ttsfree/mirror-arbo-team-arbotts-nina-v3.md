# ttsfree/mirror-arbo-team-arbotts-nina-v3

## Resumen

ArboTTS Nina v3.0 es un modelo de síntesis de voz (TTS) bilingüe indonesio-inglés desarrollado por ARBO-TEAM, basado en la arquitectura VITS de un solo hablante y distribuido en formato ONNX FP32 para inferencia en CPU. Con 23,66 millones de parámetros y un peso de 60,57 MB, está optimizado para entornos sin GPU, con latencias de 112-155 ms por frase en CPUs de portátil convencionales.

La versión v3.0 elimina toda dependencia de licencias no comerciales presentes en v2.6 y v2.7, ofreciendo un modelo completamente utilizable en producción comercial bajo Apache-2.0. Su característica diferencial es el soporte nativo de *code-switching* indonesio-inglés, es decir, la capacidad de pronunciar correctamene frases que mezclan ambos idiomas dentro de un mismo enunciado.

Este Hugging Face corresponde a un espejo no modificado (`ttsfree/mirror-arbo-team-arbotts-nina-v3`) mantenido por TTSFree4U para garantizar la continuidad de servicio si el repositorio original se mueve. Los pesos son idénticos verificados por SHA-256 y la licencia Apache-2.0 se mantiene respecto al autor original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (variante Piper), un solo hablante, 22.050 Hz mono PCM |
| Parámetros totales | 23,66 M |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica (modelo de síntesis de voz, no secuencia de texto) |
| Tipos de cuantización | FP32 (ONNX); no se distribuyen variantes cuantizadas en este espejo |
| Idiomas soportados | Indonesio (id) e inglés (en), incluyendo code-switching |
| Licencia | Apache-2.0 (pesos); el fonemizador eSpeak-NG es GPL-3.0-or-later |
| Formato de pesos | ONNX (standalone FP32) + JSON de configuración |
| Tamaño del archivo de pesos | 63.516.051 bytes (60,57 MB) |
| Frecuencia de muestreo | 22.050 Hz |
| Pipeline en HF | no disponible (la card original indica text-to-speech, library_name: onnx) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura VITS de un solo hablante derivada de `rhasspy/piper-checkpoints` (concretamente `en/en_US/ljspeech/medium/lj-med_1000.ckpt`, dominio público/CC0). Sobre ese checkpoint base se realizó un ajuste fino con 3.426 clips bilingües (3,863 horas) sintetizados mediante `Ekam/Libra-TTS`, un modelo de síntesis destilado de Qwen3-TTS y publicado con licencia Apache-2.0. La composición del corpus es de 2.376 clips en indonesio y 1.050 clips de code-switching indonesio-inglés.

El corpus de entrenamiento fue filtrado doblemente: por un lado con SpeechMOS con umbral UTMOS >= 3,20 (media 4,0042, mediana 4,0391) y por otro mediante verificación ASR con `faster-whisper small`. El mejor checkpoint fue `epoch=1077-val_mos=3.8400.ckpt`, con `val_mos` de 3,8400 y `val_mel` de 0,4117. Los parámetros de inferencia por defecto recomendados son `speed=1.0`, `noise_scale=0.45` y `noise_w=0.65`. No hay datos disponibles sobre uso de RLHF o DPO; el ajuste parece ser supervisado sobre el corpus sintético.

## Capacidades

- Síntesis de voz de un solo hablante a 22.050 Hz en formato PCM mono.
- Pronunciación bilingüe nativa indonesio (id) + inglés (en).
- *Code-switching* intrafrase: pronunciación correcta de frases donde se mezclan términos en ambos idiomas, como "Hari ini kita meeting dulu, nanti sore baru deploy ke production".
- Inferencia en CPU sin necesidad de GPU, con latencias de 112-155 ms por frase.
- Ejecución mediante el paquete Python `arboTTS` (MIT) y el runtime de Piper.
- Ajuste de parámetros de inferencia: `speed`, `noise_scale`, `noise_w`.
- No dispone de detección automática de idioma, clonación de voz ni soporte de emoción explícito.

## Casos de uso

- Locución para contenido educativo bilingüe indonesio-inglés: el modelo pronuncia correctamente frases mixtas de tipo "The deadline is tight, jadi kita harus finish the report", útil en cursos, tutoriales y vídeos formativos donde se mezclan términos técnicos en inglés dentro de una frase en indonesio.
- Atención al cliente automatizada en mercados indonesios: integrable en IVR o chatbots de voz que responden en indonesio con terminología técnica inglesa (nombres de producto, estados de pedido) sin cambiar de idioma.
- Narración de noticias y avisos corporativos: gracias a la latencia de 112-155 ms en CPU, se puede desplegar en servidores modestos para generar avisos de voz a demanda sin coste de GPU.
- Accesibilidad en aplicaciones móviles y web: al ser un modelo ONNX de 60 MB, cabe en entornos embebidos o en el lado cliente para lectura de pantalla en dispositivos sin capacidad de GPU.
- Generación de audiolibros y podcasts automatizados bilingües: permite producir horas de audio con una sola voz consistente a bajo coste, usando el pipeline MIT de arboTTS para integrarlo en un flujo de texto a MP3.
- Sistemas de información pública o transporte: anuncios en aeropuertos, estaciones o aplicaciones de movilidad con terminología anglosajona integrada, ejecutando el modelo en CPU en el propio sistema.
- Pruebas de integración de voz en CI/CD: al ser determinista con los parámetros por defecto y ligero en dependencias (Python + ONNX + espeak-ng), se puede ejecutar en pipelines para validar la pronunciación de textos de producto.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card original:

| Benchmark | ArboTTS Nina v3.0 | ArboTTS v2.7.2 (referencia del autor) |
|---|---|---|
| UTMOS medio (5 frases ID-EN code-switching, CPU FP32) | 4,0728 | 3,4853 (+0,5875) |
| Latencia CPU por frase (FP32) | 112-155 ms | no disponible |
| Val MOS del mejor checkpoint (epoch 1077) | 3,8400 | no disponible |
| Val mel del mejor checkpoint | 0,4117 | no disponible |

No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) porque no son aplicables a un modelo TTS. No inventar métricas adicionales.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; inferencia en CPU ONNX FP32.
- GPU recomendadas: no necesaria. El modelo está diseñado para CPU (portátiles, servidores de bajo coste).
- Cabe en consumer GPU / embebido: sí, 60 MB de pesos; puede ejecutarse también en dispositivos móviles o Raspberry Pi razonablemente potentes.
- Latencia y throughput estimados: 112-155 ms por frase en CPUs de portátil estándar (según la card).
- Opciones de despliegue: el paquete `ArboTTS` (pip instalable desde GitHub, licencia MIT), compatible con `onnxruntime` y con el ecosistema Piper. No se documentan integraciones con vLLM, TGI, Ollama o llama.cpp porque no aplican a un modelo TTS.
- Dependencias de runtime: `espeak-ng` (GPL-3.0-or-later) como fonemizador; la card indica que se puede sustituir por un backend G2P permisivo.

## Comparativa con modelos similares

No hay disponible una comparativa directa publicada en la información proporcionada. Los modelos comparables dentro del ecosistema Piper/VITS bilingüe y comercialmente limpio escasean; el propio autor lo compara con su versión anterior v2.7.2 (UTMOS 3,4853 frente a 4,0728 de v3). Otras alternativas de TTS ligeras en CPU (por ejemplo Piper en inglés puro, o Coqui VITS) no tienen datos de comparación directa en esta card. Se indica "no disponible" para una tabla de benchmark cruzado con terceros, dado que no se aportan cifras.

## Limitaciones y advertencias

- El modelo tiene una sola voz (Nina, femenina); no soporta cambio de hablante ni clonación.
- Aunque la card indica soporte bilingüe id-en, no hay métricas por idioma por separado para detectar si el rendimiento en inglés puro es inferior al de indonesio.
- Riesgo de alucinación fonética o mala pronunciación con jerga, siglas, números o nombres propios no representados en el corpus sintético de 3,86 horas.
- Licencia Apache-2.0 en los pesos es compatible con uso comercial, pero el runtime recomendado `espeak-ng` es GPL-3.0-or-later: para producción comercial conviene revisar la combinación o sustituir el fonemizador, tal como la card indica.
- El repositorio es un *espejo* mantenido por TTSFree4U; conviene para uso en producción depender del repositorio original `arbo-team/arbotts-nina-v3` y fijar la revisión `79ce45d25753e0ab3795199d9b7a9a392e6041ef` para garantizar reproducibilidad.
- La card advierte explícitamente contra el uso del modelo para suplantar la identidad de personas reales sin consentimiento.
- No se conoce la calidad para textos largos: las métricas se han publicado solo sobre 5 frases de benchmark, por lo que el rendimiento en párrafos extensos o en paráfrasis no está validado.
- El espejo en Hugging Face no cuenta con descargas ni likes todavía (0/0), lo que indica poca validación comunitaria por el momento.

## Enlaces

- Repositorio en Hugging Face (espejo): https://huggingface.co/ttsfree/mirror-arbo-team-arbotts-nina-v3
- Repositorio original: https://huggingface.co/arbo-team/arbotts-nina-v3
- Librería Python arboTTS (MIT): https://github.com/ARBO-TEAM/arboTTS
- Model card extendida: https://github.com/ARBO-TEAM/arboTTS/blob/main/MODEL_CARD.md
- Servicio TTSFree4U: https://ttsfree4u.vercel.app
- Dataset de la card: https://huggingface.co/datasets/Ekam/Libra-TTS
- Checkpoint base: https://huggingface.co/rhasspy/piper-checkpoints
