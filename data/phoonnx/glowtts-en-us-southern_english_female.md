# Phoonnx/glowtts-en-us-southern_english_female

## Resumen

Glow-TTS en inglés estadounidense (variante de acento sureño, voz femenina) empaquetado en formato ONNX para la librería phoonnx. El modelo original procede de Rhasspy, concretamente del proyecto Larynx v1.0, y este repositorio lo redistribuye listo para su uso en Python y en el ecosistema OVOS (Open Voice OS). No es un modelo de lenguaje ni un transformer generativo de texto: es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, que convierte fonemas en un espectrograma mel que después se transforma en audio mediante un vocoder separado.

El modelo trabaja sobre fonemas del fonemizador gruut en alfabeto IPA, no sobre texto plano, por lo que requiere un front-end de normalización y conversión de texto a fonemas (scriptconv con el extra gruut) antes de la inferencia. El vocoder asociado es hifigan-multi-vctk-small, que phoonnx descarga automáticamente junto con la voz. El repositorio pesa aproximadamente 0,1 GB, lo que refleja un modelo compacto orientado a despliegue ligero en dispositivos y asistentes de voz.

Su relevancia es limitada pero concreta: cubre una necesidad muy específica (una voz femenina con acento sureño de EE. UU. en inglés) dentro de un ecosistema de asistentes de voz open source como OVOS/Mycroft. No compite con los grandes sistemas TTS neuronales modernos en naturalidad ni en cobertura lingüística, sino que aporta una pieza empaquetada y reproducible para pipelines de voz existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por fonemas) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | ingles estadounidense (en-US), variante de acento sureño |
| Licencia | other (no se registra licencia concreta; consultar el release upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis de voz basado en normalizing flows que aprende una correspondencia directa entre secuencias de fonemas y espectrogramas mel, sin necesidad de alineamientos externos ni de un modelo de atención autorregresivo como en Tacotron. La alineación entre texto y audio se resuelve mediante búsqueda de la ruta más probable (monotonic alignment search), lo que da lugar a un proceso de inferencia paralelo y rápido en comparación con los TTS autorregresivos. La salida del modelo es un espectrograma que se convierte en forma de onda mediante el vocoder HiFi-GAN.

En este caso concreto, el modelo procede del proyecto Larynx de Rhasspy (versión v1.0) y ha sido reempaquetado por Phoonnx en formato ONNX para su ejecución con su librería homónima. La model card no proporciona detalles sobre el conjunto de datos de entrenamiento, el número de tokens o pasos, ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables en este tipo de modelo). Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de Glow-TTS y del empaquetado ONNX.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés estadounidense con acento sureño y voz femenina.
- Conversión de fonemas gruut (IPA) a espectrograma mel y, mediante el vocoder HiFi-GAN, a audio WAV.
- Integración con la librería phoonnx para Python y con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalización y fonemización de texto a cargo de scriptconv (extra gruut), no del propio modelo.
- Generación de audio en formato WAV mediante la API `synthesize_wav`.
- No incluye tool calling, razonamiento multi-paso, visión, audio de entrada ni modo thinking: es exclusivamente un motor TTS.
- No soporta otros idiomas distintos del inglés estadounidense.

## Casos de uso

- Asistentes de voz domésticos con OVOS o Mycroft: el modelo se selecciona como módulo TTS en `mycroft.conf` y proporciona una voz femenina con acento sureño para respuestas habladas, aprovechando la integración nativa del plugin.
- Síntesis de voz en aplicaciones Python ligeras: mediante `TTSModelManager` y `synthesize_wav` se puede generar audio a partir de texto normalizado en un script, con un repositorio de solo 0,1 GB adecuado para entornos con recursos limitados.
- Generación de avisos y notificaciones pregrabadas: para sistemas que necesitan locuciones cortas y repetitivas (alarmas, recordatorios, anuncios de estado) con una voz concreta y consistente.
- Prototipado de interfaces conversacionales: permite validar flujos de voz en inglés estadounidense antes de invertir en modelos TTS comerciales, gracias a su licencia abierta (sujeta a verificación upstream) y a su despliegue sencillo.
- Accesibilidad y lectura de contenido: conversión de texto a voz para aplicaciones de lectura asistida en inglés, con la ventaja de que el modelo es pequeño y puede ejecutarse en local sin depender de servicios en la nube.
- Investigación y evaluación de TTS: sirve como referencia reproducible de Glow-TTS en formato ONNX para comparar calidad, latencia y naturalidad frente a otros sistemas en experimentos académicos.
- Integración en pipelines de voz existentes basados en fonemas: al aceptar fonemas gruut IPA, encaja en arquitecturas que ya realizan normalización y fonemización con scriptconv, evitando duplicar el front-end.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad (MOS, MCD, WER), latencia ni throughput, y no se dispone de comparaciones numéricas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (~0,1 GB) y la arquitectura Glow-TTS más HiFi-GAN small, es esperable que quepa en GPU de gama baja e incluso en CPU, pero no se aportan cifras oficiales.
- GPU recomendadas: no disponible. Un modelo de este tamaño no requiere GPU de datacenter (A100, H100); es plausible su ejecución en GPU consumer e incluso en CPU, aunque no se documenta.
- ¿Cabe en GPU consumer? Sí, previsiblemente en cualquier GPU consumer moderna e incluso en hardware integrado, dado el tamaño del modelo; sin datos oficiales de VRAM.
- Opciones de despliegue: librería phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; ejecución mediante ONNX Runtime. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx glowtts-en-us-southern_english_female | Glow-TTS + HiFi-GAN | en-US (sureño, femenino) | ONNX | other (sin licencia registrada) | Hugging Face, phoonnx |
| Otras voces Larynx v1.0 (Rhasspy) | Glow-TTS + HiFi-GAN | en-US y otros | tar.gz / ONNX | según release upstream | GitHub Rhasspy, colección Phoonnx |
| Piper (Rhasspy) | VITS | múltiples | ONNX | según modelo | GitHub Rhasspy |
| Coqui TTS (p. ej. VITS, Tacotron2) | VITS, Tacotron2, etc. | múltiples | PyTorch / ONNX | MPL-2.0 (código) | GitHub Coqui |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a arquitectura, idioma, formato y licencia.

## Limitaciones y advertencias

- Licencia incierta: la model card indica "other" y advierte explícitamente de que no se registra licencia para este modelo, por lo que debe consultarse el release upstream de Rhasspy antes de cualquier uso, especialmente comercial.
- Cobertura lingüística muy restringida: solo inglés estadounidense con acento sureño; no soporta otros idiomas ni variantes regionales.
- Dependencia de un front-end externo: requiere fonemización con gruut (IPA) mediante scriptconv; un texto mal normalizado o fuera de inglés producirá una síntesis incorrecta.
- Calidad de voz limitada: Glow-TTS con HiFi-GAN small es una tecnología anterior a los TTS neuronales actuales; la naturalidad y prosodia pueden ser inferiores a sistemas más recientes.
- Riesgo de alucinación no aplicable en el sentido de generación de texto, pero sí de pronunciaciones erróneas o artefactos acústicos en fonemas no vistos durante el entrenamiento.
- Sesgos: no documentados; al ser una voz sintética concreta, puede no representar adecuadamente variaciones de pronunciación o habla no nativa.
- Sin datos de benchmarks ni de latencia: no es posible garantizar umbrales de calidad o rendimiento en producción sin evaluación propia.
- Proyecto de nicho con pocas descargas (89) y sin likes: menor comunidad y soporte que otros ecosistemas TTS.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-southern_english_female
- Release upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_southern_english_female-glow_tts.tar.gz
- phoonnx (librería): https://github.com/TigreGotico/phoonnx
- scriptconv (normalización y fonemización): https://github.com/TigreGotico/scriptconv
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder hifigan-multi-vctk-small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
