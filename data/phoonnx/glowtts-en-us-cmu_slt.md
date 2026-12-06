# Phoonnx/glowtts-en-us-cmu_slt

## Resumen

Glow-TTS en-US cmu_slt es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, originalmente desarrollado por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con la librería de inferencia phoonnx. El modelo convierte fonemas del inglés estadounidense (generados mediante el fonemizador gruut, en alfabeto IPA) en espectrogramas mel, que posteriormente son convertidos a audio por el vocoder HiFi-GAN multi-VCTK small. Se trata, por tanto, de un pipeline TTS en dos etapas: el modelo acústico Glow-TTS y el vocoder neuronal.

El modelo está orientado exclusivamente al inglés estadounidense (en-US) y a la voz cmu_slt, una de las voces del corpus CMU Arctic. No es un modelo de lenguaje generativo ni un sistema multimodal: es un componente especializado de síntesis de voz pensado para integrarse en asistentes de voz, sistemas de lectura en voz alta o pipelines de audio automatizados. Su relevancia actual radica en su empaquetado ligero (0,1 GB), su formato ONNX listo para producción y su integración directa con el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.

La ficha se elabora a partir de la información disponible en la model card y en los metadatos de Hugging Face. No se han publicado especificaciones detalladas de entrenamiento, benchmarks ni datos de rendimiento en la información proporcionada, por lo que dichos apartados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acústico) + HiFi-GAN multi-VCTK small (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-US (inglés estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Voz | cmu_slt (corpus CMU Arctic) |
| Tamano del repo | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis de voz de tipo normalizing flow que genera espectrogramas mel a partir de secuencias de fonemas. A diferencia de los modelos autorregresivos tipo Tacotron, Glow-TTS emplea un mecanismo de alineamiento monotónico (MAS, Monotonic Alignment Search) que permite un entrenamiento paralelo y una inferencia más rápida y estable. La arquitectura combina un encoder de texto con bloques de flow invertibles que transforman una distribución latente en el espectrograma de salida.

El modelo aquí presentado es una conversión a ONNX del checkpoint original de Rhasspy (Larynx v1.0, voz en-us_cmu_slt), empaquetado por Phoonnx. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino, más allá de que la voz proviene del corpus CMU Arctic (cmu_slt). El vocoder asociado, HiFi-GAN multi-VCTK small, es un generador neuronal que convierte el espectrograma mel en forma de onda de audio. La innovación principal del empaquetado es la distribución en ONNX y la integración con el front-end de texto scriptconv/gruut para la normalización y fonemización.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense (en-US), con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generación de espectrogramas mel mediante Glow-TTS y conversión a audio mediante HiFi-GAN.
- Integración con el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Uso programático en Python a través de `TTSModelManager` de la librería phoonnx.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje.
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe: limitada a en-US; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz domésticos (OVOS/Mycroft): el modelo se integra como plugin TTS (`ovos-tts-plugin-phoonnx`) y permite que un asistente de voz local sintetice respuestas en inglés estadounidense sin depender de servicios en la nube, gracias a su formato ONNX y su tamaño reducido.

- Lectura en voz alta de documentos: puede emplearse para convertir texto plano o artículos en audio WAV, previa normalización y fonemización con scriptconv/gruut, en aplicaciones de accesibilidad o podcasts automatizados.

- Sistemas de respuesta interactiva de voz (IVR): al ser un modelo ligero (0,1 GB) y ejecutable en CPU, es adecuado para sintetizar mensajes pregrabados dinámicamente en centralitas telefónicas o sistemas de atención automatizada en inglés.

- Generación de audio para prototipos y pruebas: desarrolladores que necesiten audio sintético en inglés para tests de pipelines de ASR, traducción o subtitulado pueden usar este modelo como generador rápido y local.

- Integración en aplicaciones de escritorio o embebidas: el formato ONNX y la librería phoonnx permiten desplegar el modelo en entornos sin GPU, lo que facilita su inclusión en aplicaciones de escritorio, Raspberry Pi u otros dispositivos de recursos limitados.

- Investigación en TTS y evaluación de vocoders: al estar empaquetado con HiFi-GAN multi-VCTK small, sirve como referencia para comparar calidad de síntesis, latencia y naturalidad frente a otros modelos Glow-TTS o vocoders alternativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo (0,1 GB) sugiere que el modelo puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; al ser un modelo ONNX ligero, cualquier GPU con soporte ONNX Runtime es suficiente, aunque no es necesario para inferencia básica.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el tamaño reducido del modelo y del vocoder.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Glow-TTS en-US cmu_slt (este modelo) | Glow-TTS + HiFi-GAN | en-US | 0,1 GB | ONNX | other (sin registrar) | Hugging Face (Phoonnx) |
| Glow-TTS original Rhasspy (Larynx v1.0) | Glow-TTS + vocoder | en-US | no disponible | tar.gz | no disponible | GitHub Rhasspy |
| Otros modelos Glow-TTS de la colección Phoonnx | Glow-TTS + HiFi-GAN | varios | variable | ONNX | other | Hugging Face (colección Phoonnx) |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la información proporcionada. La comparativa se limita a características estructurales y de disponibilidad.

## Limitaciones y advertencias

- Licencia: la model card indica "other" y advierte de que no hay licencia registrada; es imprescindible consultar la licencia del release upstream de Rhasspy antes de cualquier uso comercial.
- Idioma: el modelo solo sintetiza inglés estadounidense (en-US); no soporta otros idiomas ni acentos distintos al de la voz cmu_slt.
- Entrada restringida: espera fonemas gruut en alfabeto IPA, no texto libre directo; requiere el front-end scriptconv/gruut para la normalización y fonemización.
- Calidad de voz: al estar basado en una única voz del corpus CMU Arctic, la naturalidad y expresividad pueden ser limitadas en comparación con modelos TTS neuronales más recientes.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero pueden producirse artefactos acústicos o pronunciaciones incorrectas ante entradas fuera del dominio o fonemas no vistos.
- Sesgos: no se documentan sesgos específicos, pero la voz cmu_slt tiene características demográficas concretas que pueden no representar diversidad de hablantes.
- Producción: el modelo está empaquetado para phoonnx y OVOS; su uso fuera de ese ecosistema requiere integración manual con ONNX Runtime y el vocoder correspondiente.
- Fecha de creación y actualización en Hugging Face (2026) no aporta información sobre la fecha real de entrenamiento del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-cmu_slt
- Upstream Rhasspy Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_slt-glow_tts.tar.gz
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
