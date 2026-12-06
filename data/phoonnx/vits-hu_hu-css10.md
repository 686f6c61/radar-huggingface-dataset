# Phoonnx/vits-hu_hu-css10

## Resumen

vits-hu_hu-css10 es un modelo de síntesis de voz (text-to-speech) de la familia VITS, desarrollado originalmente por Coqui a partir del corpus CSS10 para húngaro (hu-HU). El modelo se distribuye empaquetado en formato ONNX por el proyecto Phoonnx, una biblioteca de TTS basada en ONNX que facilita su ejecución en Python y en el ecosistema OVOS (Open Voice OS). El repositorio en Hugging Face tiene un tamaño de 0,1 GB y acumula 80 descargas.

El modelo resuelve la conversión de texto a voz para húngaro mediante una arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), que combina un codificador de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado de forma conjunta. La entrada de texto se procesa a nivel de grafemas mediante el fonemizador `GraphemePhonemizer` de la librería scriptconv.

Es relevante para desarrolladores que necesiten TTS en húngaro dentro de pipelines ligeros y desplegables en CPU, ya que el empaquetado ONNX elimina la dependencia del framework original de Coqui y permite integrarlo en asistentes de voz y aplicaciones OVOS. La licencia BSD-3-Clause facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | húngaro (hu-HU) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | caracteres (grafemas) |
| Libreria | phoonnx |
| Pipeline | text-to-speech |
| Autor original | Coqui |
| Empaquetado por | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de síntesis de voz que integra en un único modelo un codificador de texto, un prior variacional condicionado por alineamientos monotónicos, un decoder generativo basado en flujos normalizadores inversos y un discriminador multiperiodo entrenado de forma adversarial. Este diseño permite generar waveforms directamente desde texto sin necesidad de un vocoder separado, y produce voz con prosodia natural gracias al modelado variacional latente.

El modelo original fue entrenado por Coqui sobre el corpus CSS10 para húngaro, un dataset de audio de dominio público con grabaciones de un único hablante. No se dispone de información sobre el número exacto de tokens, horas de audio, composición del dataset ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). El empaquetado de Phoonnx convierte los pesos originales a ONNX y añade el front-end de texto basado en grafemas mediante scriptconv, sin reentrenamiento adicional.

## Capacidades

- Síntesis de voz en húngaro (hu-HU) a partir de texto en caracteres.
- Generación de audio WAV mediante `synthesize_wav` en la API de phoonnx.
- Procesamiento de texto de entrada mediante normalización y conversión a grafemas con `GraphemePhonemizer` de scriptconv.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`) configurable mediante `mycroft.conf`.
- Ejecución en Python mediante la librería phoonnx, con soporte ONNX.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No dispone de modo thinking ni capacidades multimodales.
- Capacidad multilingüe limitada exclusivamente al húngaro.

## Casos de uso

- Asistentes de voz en húngaro sobre OVOS: el modelo se integra como plugin `ovos-tts-plugin-phoonnx` y permite dotar de voz a asistentes domésticos en húngaro sin depender de servicios en la nube, gracias a su formato ONNX ejecutable en CPU.
- Lectura de textos y notificaciones: aplicaciones de accesibilidad que conviertan texto a voz para usuarios húngaros, con latencia baja al no requerir GPU.
- Sistemas de megafonía y anuncios automatizados: generación de avisos pregrabados o dinámicos en húngaro para transporte, comercio o industria, donde el modelo produce audio WAV listo para reproducir.
- Integración en pipelines de Python: uso de `TTSModelManager` para cargar la voz `coqui/hu-css10-vits` y sintetizar frases en aplicaciones de escritorio o servidores ligeros.
- Prototipado de interfaces conversacionales en húngaro: desarrollo de chatbots de voz o IVR que necesiten una capa de síntesis local y de código abierto con licencia permisiva.
- Generación de contenido educativo: creación de material de aprendizaje de húngaro con pronunciación sintetizada para cursos, aplicaciones de idiomas o podcasts automatizados.
- Pruebas de integración en CI/CD: validación de pipelines de audio en entornos de integración continua gracias al reducido tamaño del repositorio (0,1 GB) y a la ausencia de dependencias de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que funcione en CPU sin GPU dedicada, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño reducido sugiere que podría ejecutarse en cualquier equipo, pero no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-hu_hu-css10 (este) | VITS | húngaro (hu-HU) | BSD-3-Clause | ONNX | no aplica | Hugging Face, 80 descargas |
| Otros modelos VITS de la colección Phoonnx | VITS | varios | según modelo | ONNX | no aplica | Hugging Face (colección VITS) |
| Modelos TTS de Coqui originales | VITS / Tacotron2 | varios | según modelo | PyTorch | no aplica | GitHub Coqui TTS |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a aspectos de licencia, formato y disponibilidad.

## Limitaciones y advertencias

- El modelo solo soporta húngaro (hu-HU); no es multilingüe.
- Al ser un modelo TTS entrenado sobre un corpus de un único hablante (CSS10), la voz generada está limitada a esa identidad vocal y no permite cambio de hablante.
- Riesgo de pronunciación incorrecta en palabras fuera del vocabulario o en textos con números, siglas o símbolos no normalizados correctamente por el front-end de grafemas.
- No se dispone de información sobre sesgos acústicos o de prosodia del corpus original.
- La licencia BSD-3-Clause permite uso comercial, pero se recomienda verificar las condiciones del corpus CSS10 subyacente.
- El modelo está empaquetado para phoonnx; su uso fuera de esta librería requiere conversión manual desde ONNX.
- No se han publicado métricas objetivas (MOS, WER) en la información disponible, por lo que la calidad percibida no está cuantificada.
- El repositorio tiene pocas descargas (80) y ningún like, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hu_hu-css10
- Modelo original Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--hu--css10--vits.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
