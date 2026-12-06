# Phoonnx/glowtts-de-de-rebecca_braunert_plunkett

## Resumen

Glow-TTS para alemán (de-DE) empaquetado en formato ONNX por Phoonnx. Se trata de un modelo de síntesis de voz (text-to-speech) desarrollado originalmente por Rhasspy dentro del proyecto Larynx, y redistribuido aquí como parte de la colección de voces Glow-TTS de Phoonnx para su uso con la librería `phoonnx` y el ecosistema OVOS. La voz concreta corresponde al corpus de Rebecca Braunert-Plunkett, una hablante nativa de alemán.

El modelo no es un LLM ni un transformer de texto: es un sistema TTS de dos etapas compuesto por un generador de espectrogramas Glow-TTS (basado en normalizing flows y alineamiento monotónico) y un vocoder HiFi-GAN (`hifigan-multi-vctk-small`) que convierte el espectrograma en audio. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja un modelo compacto pensado para inferencia en CPU o GPU modesta.

Su relevancia actual es práctica: permite añadir voz sintética en alemán a asistentes de voz locales (OVOS, Mycroft) sin depender de servicios en la nube, con pesos ONNX listos para ejecución. La información pública disponible es escasa: no hay benchmarks publicados en la ficha, no se declara licencia concreta y el número de descargas es bajo (95).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (generador de espectrogramas) + HiFi-GAN (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase, sin ventana definida) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | alemán (de-DE) |
| Licencia | other (sin licencia registrada; consultar el release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis de voz basado en normalizing flows que genera espectrogramas mel a partir de fonemas, utilizando un alineamiento monotónico aprendido (sin necesidad de atención autoregresiva ni de un aligner externo tipo Tacotron). La arquitectura emplea bloques de flujo invertibles y una búsqueda de alineamiento por programación dinámica durante el entrenamiento, lo que permite una síntesis rápida y paralela. En esta ficha, el modelo se distribuye como grafo ONNX junto con el vocoder HiFi-GAN, que transforma el espectrograma en forma de onda de audio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o ajuste fino por preferencias (no aplicable en la mayoría de pipelines TTS clásicos). El modelo original proviene del proyecto Larynx de Rhasspy (release v1.0) y fue entrenado sobre el corpus de voz de Rebecca Braunert-Plunkett. El front-end de texto lo aporta `scriptconv` mediante el fonemizador `GruutPhonemizer`, que normaliza el texto y lo convierte a fonemas gruut en IPA antes de la inferencia.

## Capacidades

- Síntesis de voz (text-to-speech) en alemán de Alemania (de-DE) a partir de texto plano.
- Generación de espectrogramas mel mediante Glow-TTS y conversión a audio con vocoder HiFi-GAN.
- Fonemización de entrada mediante gruut (alfabeto IPA), con normalización de texto previa vía `scriptconv`.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución local en Python a través de la librería `phoonnx` (modelo ONNX).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un motor TTS.
- No se declaran capacidades multilingües más allá del alemán.

## Casos de uso

- Asistentes de voz locales: integrar la voz en OVOS o Mycroft mediante `ovos-tts-plugin-phoonnx` para que un asistente doméstico responda en alemán sin conexión a internet, aprovechando que el modelo es pequeño (~0,1 GB) y ejecutable en CPU.
- Lectura de notificaciones y alertas: sintetizar mensajes cortos del sistema (recordatorios, correos, estados) en alemán dentro de aplicaciones de escritorio o domótica, con baja latencia al ser un modelo compacto.
- Accesibilidad: convertir texto de pantalla o documentos en audio para usuarios con discapacidad visual que necesiten contenido en alemán, ejecutando la inferencia en local.
- Pruebas de integración de pipelines TTS: usar esta voz como referencia para validar el flujo `scriptconv` + `phoonnx` + vocoder en entornos de desarrollo antes de desplegar otras voces de la colección Glow-TTS.
- Generación de audiolibros o contenido narrado por lotes: procesar grandes volúmenes de texto en alemán con un modelo ligero que no requiere GPU dedicada, aceptando la calidad propia de un TTS no neuronal de última generación.
- Prototipado de interfaces conversacionales: incorporar una voz alemana en demos de chatbots o IVR locales donde se priorice la privacidad y el coste cero de API frente a la naturalidad máxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (~0,1 GB) se espera un consumo muy bajo, apto para CPU.
- GPU recomendadas: no se especifican; el modelo ONNX puede ejecutarse en CPU y, opcionalmente, en GPU consumer (por ejemplo, RTX 3060 o superiores) si el runtime ONNX lo permite.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; también en CPU.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft; al ser ONNX, puede ejecutarse con ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glowtts-de-de-rebecca_braunert_plunkett (este) | Glow-TTS + HiFi-GAN, ONNX | de-DE | fonemas gruut (IPA) | other (sin registrar) | Hugging Face (Phoonnx) |
| Otras voces Glow-TTS de la colección Phoonnx | Glow-TTS + HiFi-GAN, ONNX | varios | fonemas gruut | other | Hugging Face (colección Glow-TTS) |
| Modelos TTS neuronales modernos (p. ej. VITS, Piper) | VITS / end-to-end | varios | texto/fonemas | variable | Hugging Face / repositorios propios |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia sin registrar: la ficha indica "other" y el propio autor recomienda consultar el release upstream antes de usarlo; no hay garantía de uso comercial.
- Calidad de voz limitada por la arquitectura Glow-TTS + HiFi-GAN small, inferior en naturalidad a modelos TTS neuronales end-to-end recientes.
- Solo alemán (de-DE); no soporta otros idiomas ni cambio de voz.
- Requiere fonemización previa con gruut; un texto mal normalizado o con caracteres fuera del alfabeto puede degradar la síntesis.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (MOS, WER) en la información disponible.
- Riesgo de artefactos y pronunciación incorrecta en nombres propios, siglas y palabras extranjeras.
- Modelo orientado a frases; no está diseñado para contextos largos ni para generación de audio extenso en una sola pasada.
- Descargas y adopción muy bajas (95 descargas, 0 likes), lo que implica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-de-de-rebecca_braunert_plunkett
- Release upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_rebecca_braunert_plunkett-glow_tts.tar.gz
- Vocoder: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
