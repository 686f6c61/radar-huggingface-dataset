# pujiimr/aigrow-tts-jawa

## Resumen

aigrow-tts-jawa es un modelo de síntesis de voz (text-to-speech) para javanés y para indonesio con acento javanés, desarrollado por el usuario pujiimr. Se distribuye como un único fichero ONNX de 61 MB y emplea la arquitectura Piper VITS a 22,05 kHz, con conversión de texto a fonemas IPA mediante `espeak-ng`. Su objetivo es ofrecer una voz ligera, de baja latencia y apta para uso comercial en un idioma con escasa representación en el ecosistema TTS open source.

El modelo parte de un checkpoint base de `rhasspy/piper-voices` (voz indonesia `news_tts/medium`, licencia MIT) y se reentrena con 198 clips de estudio de un solo hablante (voz `jvm_05522`, 13,16 minutos) procedentes de OpenSLR 41, el corpus elaborado por Google y la Universitas Gadjah Mada. El entrenamiento se realizó en dos fases sobre una NVIDIA A100-SXM4 de 40 GB, con una segunda etapa de pulido del vocoder que redujo la pérdida de mel de validación de 0,521 a 0,489.

Es relevante porque demuestra que es posible adaptar una voz TTS comercial-friendly a un idioma regional de Indonesia con menos de 15 minutos de audio y un presupuesto de cómputo moderado, manteniendo inferencia en CPU a entre 25 y 31 veces tiempo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Piper VITS (22,05 kHz), entrada por fonemas IPA mediante `espeak-ng` |
| Parámetros totales | No disponible (tamaño del fichero ONNX: 61 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS) |
| Tipos de cuantización | No disponible; se distribuye un único fichero ONNX de precisión no especificada |
| Idiomas soportados | Javanés (jv) e indonesio con logat javanés (id) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`aigrow_tts_jawa.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Piper VITS, un VAE condicional con prior normalizador de flujo y discriminador de dominio completo, adaptado por Rhasspy para TTS ligero. La entrada de texto se convierte a fonemas IPA con `espeak-ng`, lo que permite reutilizar el modelo para textos en javanés y en indonesio escrito. La salida es audio mono a 22,05 kHz generado por el vocoder integrado en el pipeline Piper.

El entrenamiento se dividió en dos etapas sobre una GPU NVIDIA A100-SXM4 de 40 GB. La etapa 1 ejecutó 500 épocas con `segment_size=8192` y alcanzó `val_mel = 0,521` y `val_mos = 2,351`. La etapa 2, dedicada al pulido del vocoder, añadió 600 épocas con `segment_size=16384` y precisión mixta `bf16-mixed` (aproximadamente 152 pasadas de vocoder en total), lo que llevó a `val_mel = 0,489` y `val_mos = 2,886`. El conjunto de entrenamiento consta de 198 clips de estudio de un único hablante (`jvm_05522`) con una duración total de 13,16 minutos y una mediana de UTMOS de 3,36, procedentes de OpenSLR 41. No se documentan etapas de RLHF ni de DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en javanés y en indonesio.
- Conversión de texto a fonemas IPA mediante `espeak-ng`, lo que facilita la pronunciación coherente en ambos idiomas.
- Generación de audio a 22,05 kHz en formato WAV mediante la API `PiperVoice.synthesize_wav`.
- Inferencia en CPU con `onnxruntime` a aproximadamente 25-31 veces tiempo real.
- Modelo de un solo hablante: la voz es fija y no se documenta control de hablante ni clonación.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión, audio de entrada ni modo thinking.

## Casos de uso

- Atención al cliente en javanés: el modelo permite leer respuestas de un chatbot en voz alta en javanés o en indonesio con acento javanés, con latencia baja en CPU gracias a su velocidad de 25-31 veces tiempo real, adecuado para servicios telefónicos o IVR regionales.
- Audiolibros y lectura de noticias locales: al generar audio a 22,05 kHz a partir de texto en javanés, sirve para locutar boletines, artículos o comunicados en medios comunitarios y radios locales de Java.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o aplicaciones móviles que necesitan una voz javanesa ligera y ejecutable sin GPU.
- Avisos públicos y megafonía: la licencia CC BY-SA 4.0 permite uso comercial con atribución, por lo que se puede emplear en anuncios de transporte, aeropuertos o comercios en regiones javanófonas.
- Asistentes de voz embebidos: con 61 MB en ONNX y ejecución en CPU, cabe en dispositivos de borde (Raspberry Pi, altavoces inteligentes) que necesitan síntesis local sin conexión.
- Generación de contenido educativo: creación de materiales de aprendizaje de javanés con pronunciación controlada por fonemas IPA, útil para aplicaciones de idiomas y plataformas educativas.
- Doblaje y prototipado de vídeo: generación rápida de voces en off para vídeos cortos o demos en javanés antes de una locución profesional.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de validación del entrenamiento, no benchmarks comparativos estándar como MMLU o HumanEval (que no aplican a un modelo TTS).

| Métrica | Etapa 1 (500 épocas) | Etapa 2 (pulido de vocoder) |
|---|---|---|
| `val_mel` | 0,521 | 0,489 |
| `val_mos` | 2,351 | 2,886 |
| UTMOS mediano del dataset | 3,36 | 3,36 |

Velocidad de inferencia declarada: aproximadamente 25-31 veces tiempo real en CPU con `onnxruntime`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un fichero ONNX de 61 MB y ejecución en CPU, la huella de memoria es reducida y no requiere GPU.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU con `onnxruntime`, por lo que cualquier GPU con soporte ONNX Runtime (A100, H100, RTX 4090, etc.) puede acelerar la inferencia, aunque no se aportan cifras.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna, aunque no se documenta latencia por modelo.
- Opciones de despliegue: librería `piper-tts` (paquete `piper-tts` de Python), `onnxruntime` para ejecución directa del fichero ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 25-31 veces tiempo real en CPU, lo que implica que un segundo de audio se genera en torno a 30-40 ms en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aigrow-tts-jawa | Piper VITS, ONNX | Javanés e indonesio | 61 MB | CC BY-SA 4.0 | Hugging Face |
| rhasspy/piper-voices (`id_ID-news_tts-medium`) | Piper VITS | Indonesio | No disponible en la información | MIT | Hugging Face |
| OpenSLR 41 (corpus base) | Dataset de audio | Javanés | 13,16 min usados | CC BY-SA 4.0 | OpenSLR |

No se dispone de datos de benchmarks ni de otros modelos TTS en javanés en la información proporcionada para realizar una comparación más amplia.

## Limitaciones y advertencias

- Modelo de un solo hablante: la voz está fijada a la del hablante `jvm_05522` y no se documenta control de estilo, emoción ni clonación.
- Dataset muy pequeño: 198 clips y 13,16 minutos de audio limitan la cobertura fonética y prosódica; es previsible una calidad inferior a modelos entrenados con horas de audio.
- `val_mos` de 2,886 en la etapa final indica una calidad percibida moderada, por debajo del UTMOS mediano del dataset (3,36) y lejos de valores de referencia de TTS de alta calidad.
- Dependencia de `espeak-ng` para la conversión a fonemas IPA: errores de transcripción en palabras javanés complejas pueden degradar la pronunciación.
- Licencia CC BY-SA 4.0: el uso comercial está permitido, pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar productos propietarios.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de pronunciación incorrecta o de artefactos de audio en textos fuera de dominio.
- No se documentan pruebas con textos largos ni con puntuación compleja; la estabilidad más allá de frases cortas no está verificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/pujiimr/aigrow-tts-jawa
- Dataset asociado: https://huggingface.co/datasets/pujiimr/aigrow-tts-jawa-dataset
- Corpus OpenSLR 41: https://openslr.org/41/
- Checkpoint base Rhasspy Piper Voices: https://huggingface.co/rhasspy/piper-voices
