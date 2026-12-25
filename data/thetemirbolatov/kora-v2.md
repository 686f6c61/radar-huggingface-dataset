# thetemirbolatov/kora-v2

## Resumen

Kora v2 es un modelo de clasificación de audio especializado en detección de voz sintética (anti-spoofing) en ruso, desarrollado por Muhammad Temirbolatov (@thetemirbolatov). Su tarea es binaria: distinguir locución humana auténtica (clase 0) de voz generada o clonada por IA (clase 1). Es la segunda generación de la familia Kora y parte del fine-tuning de `thetemirbolatov/kora-v1`.

El modelo emplea un backbone WavLM (`WavLMForSequenceClassification`, linaje `microsoft/wavlm-base`) con 94,7 millones de parámetros y procesa audio mono a 16 kHz en ventanas de 4,0 segundos (64.000 muestras). Está pensado para despliegue en dispositivo y entornos de baja latencia, sin enviar flujos de voz a APIs en la nube.

Su relevancia radica en la generalización frente a generadores nuevos: incorpora ataques de clonación zero-shot con Coqui XTTS-v2, síntesis ultraligera con KittenTTS-2 y prosodia emocional real (Aniemore RESD), además de degradaciones de canal telefónico (Opus 8-16 kbps, GSM de banda estrecha y ruido de micrófono). En su conjunto de evaluación propio declara un 99,17 % de exactitud y un F1 de 0,9924.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM (`WavLMForSequenceClassification`, linaje `microsoft/wavlm-base`) |
| Parametros totales | 94.579.314 (94,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4,0 segundos de audio (64.000 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card no documenta cuantizaciones GGUF/INT8) |
| Idiomas soportados | ruso (`ru`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 6,8 GB, pesos declarados ~378 MB); config y preprocessor_config en formato `transformers` |

Otros datos de la model card: entrada en PCM mono a 16.000 Hz, tarea de clasificación binaria de audio, pipeline `audio-classification`, librería `transformers`.

## Arquitectura y entrenamiento

Kora v2 es un clasificador de secuencia basado en WavLM, el modelo preentrenado de Microsoft orientado a tareas de habla con representaciones robustas a ruido y reverberación. Sobre el backbone se añade una cabeza de clasificación para dos clases (humano auténtico frente a sintético/clonado). No es un modelo generativo ni un MoE: se trata de un encoder acústico de ~95 M de parámetros que emite logits por ventana de 4 segundos.

El fine-tuning se realizó de forma continua sobre 12.000 muestras equilibradas: 8.000 muestras nuevas de la v2 (incluidas 2.000 locuciones clonadas en ruso con Coqui XTTS-v2 condicionadas a referencias de hablantes reales, 2.000 generadas con KittenTTS-2, un motor ONNX de menos de 25 M de parámetros, y datos de habla emocional de `Aniemore/resd`) más 4.000 muestras de replay de `kora-v1-dataset` para mitigar olvido catastrófico. Todo el corpus fue degradado con Opus a 8-16 kbps, filtrado GSM de banda estrecha (300-3.400 Hz) y ruido de micrófono añadido, de modo que el modelo aprende patrones de artefacto que sobreviven a canales telefónicos. Se entrenó 2 épocas (1.350 pasos) con AdamW, learning rate 1e-5, batch 16 y precisión mixta FP16. No se documenta uso de RLHF ni DPO, al no ser un modelo de lenguaje.

## Capacidades

- Clasificación binaria de audio: salida de probabilidad para "humano auténtico" y "voz sintética/clonada".
- Detección de deepfakes de voz y de clonación zero-shot (Coqui XTTS-v2).
- Detección de sintetizadores ultraligeros (KittenTTS-2, motores ONNX de menos de 25 M de parámetros).
- Robustez a canal telefónico: Opus 8-16 kbps, GSM 300-3.400 Hz y ruido de micrófono.
- Tolerancia a prosodia emocional y conversacional real (datos RESD) para reducir falsos positivos en habla no neutra.
- Ejecución local en dispositivo, sin dependencia de APIs externas de voz.
- No soporta tool calling, agentes, visión, generación de texto ni razonamiento multilingüe: es un modelo puramente discriminativo de audio en ruso.

## Casos de uso

- Antifraude en telefonía: verificación de llamadas entrantes sospechosas en centros de atención o líneas bancarias; al estar entrenado con degradaciones Opus y GSM, mantiene precisión en audio de calidad telefónica real.
- Protección de identidad en banca y telecomunicaciones: detección de intentos de clonación de la voz de clientes o empleados antes de autorizar operaciones sensibles.
- Moderación de contenido en plataformas de audio en ruso: filtrado de audios, notas de voz y podcasts generados sintéticamente para etiquetado o bloqueo.
- Verificación de autenticidad en medios: análisis de entrevistas, declaraciones o grabaciones periodísticas para señalar posibles montajes de voz.
- Seguridad en sistemas de autenticación biométrica por voz: capa anti-spoofing previa a un sistema de verificación de hablante, ya que detecta clonación personalizada.
- Auditoría de pipelines de TTS internos: control de calidad para comprobar que las voces generadas por los propios sistemas de síntesis son detectadas correctamente.
- Investigación en forense de audio: generación de etiquetas automáticas a gran escala sobre archivos de audio en ruso antes de revisión humana.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente, `verified: false`):

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| Kora v2 | Audio anti-spoofing multigenerador (ruso) | Kora-v2-MultiGenerator-Eval (custom) | Validation Accuracy | 0,9917 (99,17 %) |
| Kora v2 | Audio anti-spoofing multigenerador (ruso) | Kora-v2-MultiGenerator-Eval (custom) | Validation F1 | 0,9924 |

Evolución del entrenamiento declarada en la model card:

| Paso | Epoca | Training Loss | Validation Loss | Validation Accuracy | Validation F1 |
|---|---|---|---|---|---|
| 250 | 0,37 | 0,121798 | 0,172174 | 96,08 % | 0,9652 |
| 500 | 0,74 | 0,052085 | 0,102731 | 98,08 % | 0,9827 |
| 750 | 1,11 | 0,021344 | 0,052427 | 99,00 % | 0,9909 |
| 1000 | 1,48 | 0,022522 | 0,050182 | 99,17 % | 0,9924 |
| 1250 | 1,85 | 0,053970 | 0,050306 | 99,17 % | 0,9924 |

Dato adicional declarado: la exactitud en prueba ciega sobre KittenTTS-2 pasó del 75,0 % en Kora v1 al 100,0 % en Kora v2. No se han publicado resultados de benchmarks sobre conjuntos estándar (por ejemplo ASVspoof) en la informacion disponible.

## Requisitos de hardware

- Memoria en inferencia: con pesos FP32 (~378 MB) el modelo ocupa alrededor de 0,4-0,6 GB de VRAM o RAM; en FP16 se reduce aproximadamente a la mitad (~190 MB).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100); el modelo es sobrado para hardware consumer.
- Cabe en CPU: sí, con latencia mayor; también en GPU integrada o en dispositivos embebidos.
- Opciones de despliegue: `transformers` (AutoFeatureExtractor + AutoModelForAudioClassification), inferencia PyTorch; existe soporte de exportación a ONNX implícito en la línea de trabajo del autor, aunque no documentado en la model card; vLLM, llama.cpp, Ollama y TGI no aplican a este tipo de modelo.
- Latencia y throughput: no disponible de forma medida; el autor lo describe como de baja latencia y apto para ejecución en dispositivo, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Idioma | Licencia | Nota |
|---|---|---|---|---|---|---|
| Kora v2 | WavLM + cabeza binaria | 94,7 M | 4,0 s, 16 kHz mono | ruso | Apache-2.0 | Exactitud declarada 99,17 % en su eval propio |
| Kora v1 (thetemirbolatov) | Predecesor WavLM | no disponible | no disponible | ruso | Apache-2.0 | 75,0 % en prueba ciega con KittenTTS-2 frente al 100,0 % de la v2 |
| WavLM base (microsoft) | Backbone preentrenado | ~94 M | variable | multilingüe/inglés | MIT | No es anti-spoofing; requiere fine-tuning |
| Modelos ASVspoof de la comunidad | Varios (AASIST, RawNet2, etc.) | 1-100 M | segmentos cortos | mayoritariamente inglés | varias | No se dispone de comparación directa en la informacion proporcionada |

No disponible comparativa pública con modelos anti-spoofing rusos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado solo con habla aislada en ruso; no se ha validado en otros idiomas.
- Música y banda sonora: la model card advierte de que los vídeos con música de fondo o efectos Foley pueden reducir la confianza de detección; recomienda aplicar VAD o separación de voz antes de clasificar.
- Ventana fija de 4 segundos: los audios más largos deben segmentarse; la decisión se toma por ventana y no se documenta agregación global.
- Evaluación propia: las métricas (99,17 % de exactitud, F1 0,9924) provienen de un conjunto custom declarado por el autor y marcado como no verificado; no hay evaluación independiente sobre ASVspoof u otros benchmarks estándar.
- Riesgo de falsos positivos en habla muy procesada, susurrada o con efectos vocales no presentes en el corpus de entrenamiento.
- Contexto de detección adversarial: como todo detector anti-spoofing, es sensible a ataques adaptativos (voces sintéticas ajustadas para evadir al detector) y a nuevos generadores no vistos.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; no hay cláusulas de uso restringido adicionales documentadas.
- No es un modelo generativo: no admite prompt, tool calling ni razonamiento; solo devuelve dos probabilidades por ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thetemirbolatov/kora-v2
- Modelo predecesor: https://huggingface.co/thetemirbolatov/kora-v1
- Perfil del autor: https://huggingface.co/thetemirbolatov
- Backbone: `microsoft/wavlm-base` (https://huggingface.co/microsoft/wavlm-base)
- Dataset de emociones citado: `Aniemore/resd` (https://huggingface.co/datasets/Aniemore/resd)
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni repositorios adicionales.
