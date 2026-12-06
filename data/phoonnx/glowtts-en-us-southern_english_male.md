# Phoonnx/glowtts-en-us-southern_english_male

## Resumen

Glow-TTS en-US southern english male es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado por Phoonnx en formato ONNX para su uso con la librería `phoonnx`. El modelo genera espectrogramas a partir de fonemas IPA (procesados mediante el fonemizador gruut) y delega la síntesis de audio final en el vocoder HiFi-GAN multi-VCTK small, que se descarga automáticamente junto con la voz.

Se trata de un modelo específico para inglés estadounidense con una voz masculina de acento sureño (southern english male), orientado a aplicaciones de asistencia por voz en el ecosistema OVOS/Mycroft. Su relevancia radica en que permite integrar TTS local y ligero (el repositorio ocupa 0,1 GB) en asistentes de voz sin depender de servicios en la nube, aunque su licencia no está claramente definida y debe verificarse en el repositorio upstream de Rhasspy antes de cualquier uso comercial.

El modelo no dispone de parámetros publicados, ventana de contexto ni datos de entrenamiento documentados en la información disponible. Es una pieza de infraestructura TTS más que un modelo de lenguaje, y su uso está pensado exclusivamente para síntesis de voz a partir de texto en inglés estadounidense.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, text-to-spectrogram) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo indica formato ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; verificar upstream en Rhasspy Larynx) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small (Phoonnx) |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que aprende una correspondencia directa entre secuencias de fonemas y espectrogramas mel, sin necesidad de alineamiento externo ni de un modelo autoregresivo de duración. La arquitectura emplea un encoder de texto y un decoder de flujo invertible que transforma una distribución latente simple en el espectrograma objetivo, lo que permite una síntesis rápida y paralela. En este caso, la salida del modelo se pasa al vocoder HiFi-GAN multi-VCTK small para obtener la forma de onda final.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino. El modelo procede del release v1.0 de Rhasspy Larynx (`en-us_southern_english_male-glow_tts.tar.gz`), un proyecto de TTS local para asistentes de voz. Phoonnx se limita a empaquetar los pesos en ONNX e integrar el front-end de texto mediante `scriptconv` y el fonemizador gruut.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés estadounidense con voz masculina de acento sureño.
- Conversión de texto a fonemas IPA mediante el fonemizador gruut integrado en `scriptconv`.
- Generación de espectrogramas mel a partir de fonemas, con síntesis de audio final mediante HiFi-GAN.
- Integración con el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución local en formato ONNX, sin dependencia de servicios en la nube.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No es un modelo multilingüe: solo en-US.

## Casos de uso

- Asistente de voz local en OVOS/Mycroft: el modelo se selecciona como voz en `mycroft.conf` y sintetiza respuestas del asistente en inglés estadounidense sin enviar texto a la nube, lo que es adecuado por su ejecución ONNX local y su tamaño reducido (0,1 GB).
- Síntesis de voz en aplicaciones de escritorio o Raspberry Pi: al ser un modelo ONNX ligero con vocoder small, puede ejecutarse en hardware de bajos recursos para leer notificaciones o textos cortos.
- Generación de audiolibros o contenido narrado en inglés con acento sureño: se puede usar para producir locuciones con una voz masculina concreta, pasando frases por `voice.synthesize_wav` y guardando los WAV resultantes.
- Pruebas de accesibilidad y lectores de pantalla: integración en pipelines que conviertan texto de interfaz en audio para usuarios con discapacidad visual, aprovechando la síntesis local y la ausencia de cuotas de API.
- Prototipado de interfaces conversacionales: útil para validar flujos de diálogo en inglés antes de invertir en voces comerciales, dado que el modelo es gratuito y se instala con `pip install --pre phoonnx "scriptconv[gruut]"`.
- Investigación en TTS y comparación de vocoders: sirve como referencia de Glow-TTS con HiFi-GAN small para experimentos académicos sobre calidad de síntesis y latencia en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,1 GB, por lo que la huella de memoria es muy reducida y probablemente inferior a 1 GB en CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeño, puede ejecutarse en CPU y en GPUs consumer de gama baja.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria, aunque no hay datos oficiales.
- Opciones de despliegue: `phoonnx` (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| Glow-TTS en-US southern english male (este modelo) | Glow-TTS + HiFi-GAN small | en-US | ONNX | other (sin registrar) | Fonemas IPA |
| Glow-TTS en-US (otras voces Larynx) | Glow-TTS + vocoder | en-US | ONNX | other | Fonemas IPA |
| Piper (Rhasspy) | VITS | Multiidioma | ONNX | MIT (mayoritariamente) | Fonemas |
| Coqui TTS (XTTS) | VITS/autoregresivo | Multiidioma | PyTorch | MPL 2.0 / Coqui CPML | Texto/fonemas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explícitamente que no hay licencia registrada y recomienda verificar el release upstream de Rhasspy antes de usarlo; esto supone un riesgo para uso comercial.
- Sesgos de voz: al ser una voz masculina de acento sureño de EE. UU., no es adecuada para aplicaciones que requieran otras voces, géneros o acentos.
- Cobertura lingüística limitada: solo en-US; no soporta otros idiomas ni cambio de código.
- Dependencia del front-end: requiere el fonemizador gruut y la librería `scriptconv`; errores en la normalización de texto pueden degradar la síntesis.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir prosodia o pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento.
- Sin datos de entrenamiento ni benchmarks: no es posible evaluar su calidad objetiva frente a alternativas sin pruebas propias.
- Uso en producción: al ser un modelo pequeño y sin mantenimiento documentado, conviene validar la calidad de audio y la latencia en el hardware objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-southern_english_male
- Repositorio upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_southern_english_male-glow_tts.tar.gz
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
