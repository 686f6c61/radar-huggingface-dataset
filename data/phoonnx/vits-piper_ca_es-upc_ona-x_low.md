# Phoonnx/vits-piper_ca_ES-upc_ona-x_low

## Resumen

El modelo `vits-piper_ca_ES-upc_ona-x_low` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX por el proyecto Phoonnx para su uso con su librería de TTS homónima. El modelo original procede del repositorio `rhasspy/piper-voices`, concretamente de la voz `ca_ES/upc_ona/x_low`, desarrollada por Rhasspy (el proyecto Piper) a partir de datos del corpus UPC-Ona. Se trata, por tanto, de una voz en catalán central (ca-ES) de calidad baja ("x_low"), pensada para síntesis rápida y ligera.

La relevancia de este empaquetado reside en que Phoonnx facilita la integración del modelo en Python y en el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`, con una API sencilla (`TTSModelManager`, `voice.synthesize_wav`) y soporte para el front-end fonémico de espeak-ng. Al estar en formato ONNX, el modelo es ejecutable en CPU sin dependencias de frameworks de deep learning pesados, lo que lo hace adecuado para asistentes de voz locales, dispositivos embebidos y sistemas de bajo consumo.

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica en TTS) ni los datos exactos de entrenamiento más allá de la procedencia del corpus UPC-Ona. La model card es fundamentalmente una guía de empaquetado e integración, no una ficha técnica detallada del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference TTS, extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada de texto variable) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el sufijo "x_low" indica calidad baja del modelo Piper) |
| Idiomas soportados | catalán (ca-ES) |
| Licencia | MIT |
| Formato de pesos | ONNX (librería phoonnx) |

## Arquitectura y entrenamiento

El modelo subyacente es VITS (Conditional Variational Autoencoder with Adversarial Learning for End-to-End Text-to-Speech), una arquitectura generativa que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado de forma conjunta. VITS produce audio de forma directa a partir de fonemas, sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue. La variante "x_low" de Piper corresponde a un modelo de baja capacidad, optimizado para velocidad e inferencia en recursos limitados.

La entrada de texto no es texto plano directo: Phoonnx normaliza el texto mediante `scriptconv` y lo convierte a fonemas con `EspeakPhonemizer` (espeak-ng, alfabeto IPA) antes de alimentar el modelo. Esto implica que la calidad de la síntesis depende de la corrección de la fonemización con espeak-ng; la model card advierte que el port `espyak` puede diferir de espeak-ng y producir errores de pronunciación. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o fine-tuning adicionales más allá del entrenamiento VITS original sobre el corpus UPC-Ona.

## Capacidades

- Síntesis de voz (text-to-speech) en catalán central (ca-ES) a partir de texto.
- Fonemización de entrada mediante espeak-ng (IPA) a través de `scriptconv`.
- Generación de audio WAV mediante `voice.synthesize_wav`.
- Integración con el ecosistema OVOS como plugin de TTS (`ovos-tts-plugin-phoonnx`).
- Ejecución en formato ONNX, apta para CPU y entornos sin GPU.
- Disponibilidad de ejecución en navegador mediante `phoonnx.js` (demo en tigregotico.pt/demo).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo puramente TTS).
- Capacidad multilingüe: limitada al catalán (ca-ES).

## Casos de uso

- Asistentes de voz locales en catalán: integrar la voz en OVOS o en una aplicación Python para responder oralmente a consultas, aprovechando la inferencia ONNX en CPU y la licencia MIT para distribución.
- Lectura de textos y accesibilidad: convertir artículos, noticias o documentos a audio para personas con discapacidad visual o para consumo en movilidad, con una voz catalana nativa y sin dependencia de servicios en la nube.
- Sistemas de anuncios y megafonía: generar avisos pregrabados o dinámicos en catalán para transporte público, comercios o edificios, donde la baja latencia del modelo x_low es suficiente y el coste computacional es mínimo.
- Prototipado de interfaces conversacionales: usar la voz como componente TTS en un pipeline de chatbot o asistente doméstico durante fases de desarrollo, sustituyéndola por una voz de mayor calidad ("low" o "medium") en producción si se requiere más naturalidad.
- Aplicaciones embebidas y de bajo consumo: desplegar en Raspberry Pi u otros dispositivos con CPU modesta gracias al formato ONNX y al reducido tamaño del modelo x_low.
- Generación de audiolibros o contenido educativo en catalán: sintetizar capítulos o materiales didácticos de forma automatizada, con la posibilidad de ejecutar en lote sin GPU.
- Pruebas de integración en navegador: emplear `phoonnx.js` para demos web de TTS en catalán sin backend, útil para validar experiencias de usuario antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para ejecución en CPU en formato ONNX. El consumo de memoria es reducido por tratarse de una variante "x_low".
- GPU recomendadas: no necesarias; cualquier GPU compatible con ONNX Runtime puede acelerar la inferencia, pero no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? Sí, con holgura, al ser un modelo ligero; también funciona en CPU sin GPU.
- Opciones de despliegue: phoonnx (Python), `ovos-tts-plugin-phoonnx` (OVOS), `phoonnx.js` (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS VITS.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la variante x_low está optimizada para baja latencia en recursos limitados, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Calidad | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-piper_ca_ES-upc_ona-x_low (este) | VITS | ca-ES | x_low | MIT | ONNX (phoonnx) | Hugging Face |
| Otras voces Piper ca_ES (upc_ona low/medium, etc.) | VITS | ca-ES | low / medium | MIT (según repo Piper) | ONNX | rhasspy/piper-voices |
| Voces VITS de otras lenguas empaquetadas por Phoonnx | VITS | varias | variable | MIT (según upstream) | ONNX | Colección VITS de Phoonnx |

No se dispone de datos de benchmarks que permitan comparar el rendimiento objetivo (MOS, latencia, WER de fonemización) con alternativas. La comparación se limita a parámetros estructurales y de licencia.

## Limitaciones y advertencias

- Calidad de voz baja ("x_low"): la naturalidad y expresividad son limitadas en comparación con variantes "low", "medium" o "high" de Piper; no es adecuada para producciones que exijan alta fidelidad sonora.
- Dependencia de espeak-ng: la fonemización se realiza con espeak-ng; si se usa el port `espyak`, algunos fonemas difieren y pueden provocar pronunciaciones incorrectas.
- Idioma único: solo catalán (ca-ES); no soporta otros idiomas ni cambio de voz o estilo.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre el corpus UPC-Ona puede reflejar las características demográficas y de grabación de dicho corpus (no detalladas en la información disponible).
- Riesgo de alucinación: no aplica en el sentido de generación de texto; sin embargo, puede producir pronunciaciones erróneas o artefactos ante texto no normalizado, siglas, números o palabras extranjeras.
- Licencia MIT: permite uso comercial y redistribución, pero conviene verificar la licencia del modelo upstream en `rhasspy/piper-voices` y las condiciones del corpus UPC-Ona.
- Caveat para producción: el sufijo "x_low" y el tamaño reducido del repo (0.0 GB reportado) sugieren un modelo muy pequeño; validar la calidad perceptual antes de desplegarlo en aplicaciones de cara al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-piper_ca_ES-upc_ona-x_low
- Modelo upstream (Piper, ca_ES/upc_ona/x_low): https://huggingface.co/rhasspy/piper-voices/tree/main/ca/ca_ES/upc_ona/x_low
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
