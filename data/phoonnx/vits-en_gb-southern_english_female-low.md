# Phoonnx/vits-en_gb-southern_english_female-low

## Resumen

vits-en_gb-southern_english_female-low es un modelo de síntesis de voz (text-to-speech) de la familia VITS, desarrollado originalmente por Rhasspy como parte del proyecto Piper y empaquetado por Phoonnx para su librería ONNX de TTS. El modelo convierte texto en inglés británico (variante southern English, voz femenina) en audio, recibiendo como entrada fonemas generados por espeak-ng en alfabeto IPA. Su relevancia radica en que es una voz ligera (categoría "low" de Piper) empaquetada en formato ONNX, lo que permite inferencia local en CPU sin dependencias de GPU.

El modelo se distribuye con licencia MIT y un tamaño de repositorio de aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues embebidos, asistentes de voz locales y sistemas con recursos limitados. Está integrado en el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, y también puede ejecutarse en navegador a través de phoonnx.js. La voz procede del repositorio upstream rhasspy/piper-voices, en la ruta `en/en_GB/southern_english_female/low`.

Se trata, por tanto, de una pieza de infraestructura TTS más que de un modelo de lenguaje: no genera texto ni razona, sino que sintetiza habla a partir de fonemas. Su interés práctico está en la ligereza, la licencia permisiva y la disponibilidad de pesos ONNX listos para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por fonemas) |
| Tipos de cuantizacion | no disponible (pesos ONNX de categoria "low") |
| Idiomas soportados | en-GB (ingles britanico, variante southern English, voz femenina) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. En este caso, el modelo no recibe texto crudo sino fonemas en alfabeto IPA generados por espeak-ng, lo que separa la normalización lingüística (a cargo de scriptconv) de la síntesis acústica.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre el uso de técnicas de RLHF o DPO (no aplicables en un modelo TTS). La variante "low" indica una configuración de menor tamaño dentro de la familia Piper, orientada a inferencia rápida en CPU. El empaquetado para phoonnx añade una capa de gestión de modelos y un front-end de texto basado en `EspeakPhonemizer` de scriptconv.

## Capacidades

- Síntesis de voz a partir de texto en inglés británico (en-GB), con voz femenina de variante southern English.
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que requiere instalar espeak-ng o el extra `phoonnx[espeak]` (port espyak).
- Generación de audio WAV mediante `voice.synthesize_wav(text, wav_file)`.
- Integración con OVOS a través de `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- Ejecución en navegador mediante phoonnx.js, con entrada espeak o unicode.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No es un modelo multilingüe: solo cubre en-GB.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS y permite generar respuestas habladas en un asistente doméstico sin conexión a la nube, gracias a su formato ONNX y su licencia MIT.
- Lectura de notificaciones y alertas en sistemas embebidos: al ser una voz "low" de ~0,1 GB, cabe en dispositivos con almacenamiento reducido y puede sintetizar mensajes cortos en CPU.
- Síntesis en navegador para aplicaciones web accesibles: mediante phoonnx.js, se puede ofrecer lectura de contenido en inglés británico sin enviar texto a servidores externos.
- Generación de audiolibros o podcasts de bajo coste: la licencia MIT permite uso comercial y la síntesis por lotes de textos largos es viable en CPU, aunque la calidad "low" limita el resultado a contenido no crítico.
- Pruebas de integración en pipelines de CI/CD: el pequeño tamaño del repositorio permite descargar el modelo en tests automatizados para verificar la cadena texto-fonema-audio con espeak-ng.
- Prototipado de interfaces conversacionales: sirve para validar flujos de diálogo con voz femenina en-GB antes de invertir en una voz de mayor calidad o en un modelo neuronal más pesado.
- Accesibilidad en aplicaciones de escritorio: lectura en voz alta de documentos en inglés británico en herramientas locales, sin dependencia de APIs propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; el modelo está pensado para CPU con pesos ONNX de categoría "low" (~0,1 GB de repositorio).
- GPU recomendadas: no se especifican; el modelo no requiere GPU y puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: phoonnx (Python), `ovos-tts-plugin-phoonnx` (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-en_gb-southern_english_female-low (este modelo) | VITS | en-GB | ~0,1 GB (repo) | MIT | ONNX | Hugging Face, phoonnx, OVOS |
| Otras voces Piper en_GB (p. ej., variantes medium/high de piper-voices) | VITS | en-GB | mayor que "low" | MIT (upstream) | ONNX | Hugging Face (rhasspy/piper-voices) |
| Modelos TTS neuronales de mayor tamano (p. ej., familias tipo Tacotron/FastSpeech) | no disponible | varios | no disponible | variable | variable | variable |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés británico (en-GB) con voz femenina southern English; no es multilingüe.
- La categoría "low" implica menor calidad acústica que las variantes medium o high de Piper.
- Requiere espeak-ng instalado; con el port espyak algunos fonemas difieren y ciertas palabras pueden pronunciarse mal.
- La entrada debe ser texto en en-GB; el front-end de scriptconv normaliza el texto, pero errores de normalización afectan a la pronunciación.
- Riesgo de pronunciación incorrecta en nombres propios, siglas y palabras extranjeras.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Licencia MIT, lo que permite uso comercial; el upstream declara MIT en la model card de rhasspy/piper-voices.
- El modelo fue creado y actualizado en noviembre de 2026 según los metadatos de Hugging Face; conviene verificar la vigencia del empaquetado y de las dependencias (phoonnx en estado `--pre`).
- Para producción con calidad de voz alta, evaluar variantes de mayor tamaño antes de desplegar esta voz "low".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_gb-southern_english_female-low
- Upstream Piper voices (en_GB/southern_english_female/low): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/southern_english_female/low
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
