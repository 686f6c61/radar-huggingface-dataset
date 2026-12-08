# speedykom-group/pokot-tts-v1

## Resumen

Pokot TTS v1 es un modelo de síntesis de voz (text-to-speech) para el idioma pokot (también llamado kupsapiiny, código ISO 639-3 `kpz`), una lengua nilótica hablada en Kenia y Uganda. Lo desarrolla Speedykom GmbH como parte de la plataforma de alerta temprana Husika, orientada a la difusión de mensajes meteorológicos y de emergencia en comunidades que no disponen de recursos lingüísticos digitales. El modelo parte de `facebook/mms-tts-kpz`, el checkpoint de Meta para este idioma dentro de la familia Massively Multilingual Speech (MMS), y se ha ajustado fino sobre grabaciones de campo recogidas con KoboToolbox.

Técnicamente es un modelo VITS (Variational Inference with adversarial learning for end-to-end TTS), una arquitectura end-to-end que combina un codificador de texto, un predictor de duración y un decodificador generativo con vocoder HiFi-GAN integrado, con 36.282.288 parámetros totales (unos 36,3 millones) y pesos en formato safetensors. El ajuste fino se limitó al `text_encoder`, manteniendo el vocoder congelado, sobre un corpus de 592 clips filtrados por calidad.

Su relevancia es doble: por un lado, demuestra un flujo de trabajo reproducible para adaptar un modelo TTS multilingüe de gran cobertura a una lengua de bajos recursos con muy pocos datos; por otro, es un caso práctico de aplicación humanitaria de la IA open source. El autor lo describe explícitamente como experimental y no listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end TTS), con vocoder HiFi-GAN integrado |
| Parámetros totales | 36.282.288 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la entrada es texto fonemizado, no una ventana de contexto de LLM) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | pokot / kupsapiiny (`kpz`) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors |
| Modelo base | facebook/mms-tts-kpz |
| Frecuencia de muestreo | no disponible (accesible vía `model.config.sampling_rate`) |
| Fecha de creación / actualización | 2026-11-03 / 2026-11-05 |
| Descargas / likes | 37 / 0 |

## Arquitectura y entrenamiento

VITS es un modelo generativo end-to-end que predice la forma de onda directamente a partir del texto, sin pipeline separado de alineamiento y vocoder. Internamente integra un codificador de texto, un predictor de duración estocástico, un módulo de flujo normalizador y un decodificador basado en HiFi-GAN. En este ajuste fino solo se entrenó el `text_encoder`; el vocoder HiFi-GAN se mantuvo congelado, lo que reduce el coste computacional y el riesgo de sobreajuste con un corpus pequeño.

El entrenamiento se realizó sobre el dataset `speedykom-group/pokot-speech-dataset-20261103`, con 592 clips filtrados (se excluyeron fragmentos fuera del rango de 2 a 15 segundos, la frase 603 y las frases 1301-1400 por cortes de micrófono confirmados, y se normalizaron las barras en las transcripciones), con particiones 80/10/10 de entrenamiento, validación y test. Se usó AdamW con lr=1e-05, betas=(0.8, 0.99) y weight_decay=0.01, scheduler CosineAnnealingLR, batch efectivo de 16 (4 muestras × 4 pasos de acumulación), hasta 50 épocas con early stopping (paciencia 5 sobre la pérdida mel de validación). La mejor época fue la 10, con una pérdida mel de validación de 4.0650. El entrenamiento se ejecutó en una GPU T4 de Kaggle. No se documenta uso de RLHF ni DPO, algo esperable en un modelo TTS.

## Capacidades

- Síntesis de voz a partir de texto en pokot (kupsapiiny), orientada a mensajes cortos de alerta meteorológica y emergencia.
- Generación de audio end-to-end con salida de forma de onda lista para guardar en WAV.
- Integración con la librería `transformers` mediante las clases `VitsModel` y `AutoTokenizer`.
- Ajuste específico de pronunciación y prosodia para el dominio de grabaciones de campo del proyecto Husika.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo TTS, no un LLM.
- No dispone de capacidades multimodales de entrada (no procesa imágenes, audio de entrada ni vídeo).
- Capacidad multilingüe limitada al idioma objetivo; el texto con cambio de código o fuera del vocabulario puede degradar la salida.

## Casos de uso

- Alertas tempranas de emergencia: generación automática de mensajes de voz en pokot para difusión por radio comunitaria o altavoces en zonas rurales de Kenia y Uganda, aprovechando que el modelo está ajustado al dominio de la plataforma Husika.
- Avisos meteorológicos localizados: conversión de boletines meteorológicos en texto a audio comprensible para población con baja alfabetización, con vocabulario adaptado al corpus de campo.
- Preservación lingüística: creación de material sonoro de referencia en pokot para documentación y archivo de la lengua, con la cautela de que la calidad es experimental.
- Accesibilidad en interfaces comunitarias: lectura en voz alta de formularios o mensajes de KoboToolbox recogidos en campo, integrándose en flujos de trabajo ya existentes del proyecto.
- Investigación en TTS de bajos recursos: base reproducible para estudiar el ajuste fino de modelos MMS con corpus de menos de 1.000 clips y evaluar técnicas de congelación de vocoder.
- Prototipado de asistentes de voz locales: generación de respuestas habladas en pokot en aplicaciones de ayuda humanitaria, siempre con validación por hablantes nativos antes de cualquier despliegue.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test reservado, comparando con el modelo base:

| Métrica | Baseline (`facebook/mms-tts-kpz`) | Pokot TTS v1 | Diferencia |
|---|---|---|---|
| Pérdida mel-espectrograma (L1) | 4,7645 | 4,0194 | −0,7450 |
| MCD (dB, menor es mejor) | 20,43 | 17,88 | −2,55 |

No se han publicado resultados de benchmarks adicionales (MOS, WER de ASR inverso, inteligibilidad subjetiva) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 36,3 millones de parámetros; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una T4, RTX 3060 o superior es más que suficiente. El propio autor entrenó en una T4 de Kaggle.
- Cabe en GPU consumer: sí, en modelos como GTX 1650, RTX 3050, RTX 4060 y superiores, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con PyTorch (flujo documentado por el autor); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para VITS.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un modelo de 36 millones de parámetros, la inferencia es rápida en GPU, pero no se aportan cifras medidas.
- Almacenamiento: el repositorio ocupa 1,7 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| speedykom-group/pokot-tts-v1 | 36,3 M | Pokot (`kpz`) | VITS | CC BY-NC 4.0 | Hugging Face |
| facebook/mms-tts-kpz | no disponible | Pokot (`kpz`) | VITS | CC BY-NC 4.0 (según modelo base) | Hugging Face |
| speedykom-group/pokot-tts-v2 | no disponible | Pokot (`kpz`) | VITS | no disponible | Hugging Face |
| MMS-TTS (otros idiomas de bajos recursos) | ~36 M por checkpoint | Múltiples | VITS | CC BY-NC 4.0 | Hugging Face |

La comparación directa más relevante es con el modelo base `facebook/mms-tts-kpz`, del que este checkpoint mejora la pérdida mel en 0,745 y el MCD en 2,55 dB. El autor menciona también `speedykom-group/pokot-tts-v2`, una versión posterior que parte de un modelo entrenado con grabaciones bíblicas del pokot occidental, pero no se dispone de sus especificaciones ni métricas en la información proporcionada.

## Limitaciones y advertencias

- Calidad experimental: el autor indica explícitamente que el modelo no está listo para producción, al haberse ajustado con solo 592 grabaciones de campo.
- Texto fuera del vocabulario o con cambio de código puede producir audio degradado o inteligibilidad reducida.
- Pendiente de evaluación por hablantes nativos para una valoración final de calidad; no se han publicado métricas subjetivas (MOS) ni pruebas de inteligibilidad.
- Licencia CC BY-NC 4.0: prohíbe el uso comercial. Cualquier despliegue en producto o servicio de pago requiere autorización expresa del titular.
- Restricciones de uso declaradas: no debe emplearse para identificación de hablantes ni para procesar datos personales.
- Riesgo de alucinación en el sentido de prosodia o pronunciación incorrecta en palabras no vistas durante el ajuste fino; no hay mecanismo de verificación interno.
- El vocoder está congelado y no se ha adaptado al dominio, lo que puede limitar la naturalidad frente a un ajuste completo.
- Cobertura limitada a un único idioma; no sustituye a un sistema TTS multilingüe.
- No se documentan sesgos específicos más allá de los derivados del corpus de campo (posible sobrerrepresentación de determinadas voces o acentos regionales).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speedykom-group/pokot-tts-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/speedykom-group/pokot-speech-dataset-20261103
- Modelo base: https://huggingface.co/facebook/mms-tts-kpz
- Versión posterior mencionada: https://huggingface.co/speedykom-group/pokot-tts-v2
- Sitio del autor (Speedykom GmbH): https://speedykom.de
- Paper de VITS: no disponible en la información proporcionada
- Paper de MMS (Massively Multilingual Speech): no disponible en la información proporcionada
