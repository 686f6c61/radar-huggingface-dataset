# Phoonnx/vits-piper_de_DE-karlsson-low

## Resumen

Phoonnx/vits-piper_de_DE-karlsson-low es un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, originalmente desarrollado por Rhasspy dentro del proyecto piper-voices y reempaquetado por Phoonnx para su librería ONNX de TTS. El modelo toma texto en alemán (de-DE) y produce audio sintetizado, usando fonemas generados por espeak-ng como entrada intermedia. Se trata de la variante "low" de la voz karlsson, lo que implica un modelo compacto y de baja latencia pensado para ejecución en dispositivos modestos.

El modelo no es un LLM ni un sistema de razonamiento: es un sintetizador neuronal end-to-end de la familia VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), que combina un encoder de texto, un decoder acústico y un vocoder en una sola red. Su relevancia radica en que permite integrar TTS alemán de calidad razonable en asistentes de voz, aplicaciones de accesibilidad o sistemas embebidos sin depender de servicios en la nube.

El paquete está orientado al ecosistema phoonnx/OVOS (Open Voice OS), lo que facilita su uso como plugin de TTS en asistentes de voz open source. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; variante "low" de piper) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema de síntesis de voz end-to-end que integra en una sola red un encoder de texto condicionado por alineamiento monotónico, un decoder basado en flujo normalizador y un vocoder generativo adversarial (GAN). Esta combinación permite generar audio de forma directa desde fonemas sin necesidad de un vocoder separado, reduciendo la latencia y la complejidad del pipeline.

El modelo procede del proyecto piper-voices de Rhasspy, concretamente de la voz `de_DE/karlsson` en su variante `low`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La entrada de texto se procesa mediante espeak-ng para obtener fonemas en IPA, que son la representación que consume el modelo. La variante "low" indica un compromiso entre calidad y eficiencia computacional, adecuada para hardware limitado.

## Capacidades

- Síntesis de voz a partir de texto en alemán (de-DE).
- Generación de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Fonemización mediante espeak-ng o el port espyak (con posibles diferencias fonéticas).
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecución en navegador mediante phoonnx.js (voces VITS con entrada espeak o unicode).
- Normalización y conversión de texto mediante la librería scriptconv.
- No soporta tool calling, agentes, razonamiento multi-paso ni visión: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz open source: integración como motor TTS en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en alemán en un asistente doméstico autoalojado.
- Accesibilidad: lectura de texto en pantalla para usuarios germanohablantes con discapacidad visual, ejecutándose localmente sin conexión a internet.
- Sistemas embebidos y dispositivos de bajo consumo: la variante "low" y el formato ONNX permiten desplegar TTS en Raspberry Pi u otros dispositivos con recursos limitados.
- Aplicaciones de navegador: uso de phoonnx.js para sintetizar voz en el cliente sin backend, útil en demos interactivas o aplicaciones web offline.
- Generación de audiolibros o contenido narrado: síntesis por lotes de textos largos divididos en frases, con salida WAV para su post-procesado.
- Prototipado de interfaces conversacionales: pruebas rápidas de UX de voz en alemán en entornos de desarrollo sin coste de API.
- Localización de contenidos: conversión de documentación o mensajes de sistema al alemán hablado en pipelines automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa ~0,1 GB, por lo que el modelo es muy ligero y probablemente quepa en menos de 1 GB de memoria.
- GPU recomendadas: no se especifican; al ser un modelo "low" en ONNX, puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU consumer: sí, con alta probabilidad en cualquier GPU con al menos 1-2 GB de memoria; también en CPU.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), OVOS mediante plugin, y ejecución ONNX Runtime subyacente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-piper_de_DE-karlsson-low | VITS | de-DE | MIT | ONNX | Hugging Face |
| Otras voces piper-voices (p. ej. de_DE thorsten) | VITS | de-DE | MIT (upstream) | ONNX | Hugging Face |
| Modelos TTS comerciales en la nube | propietaria | multilingue | propietaria | API | Servicio |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo soporta alemán (de-DE); no es multilingüe.
- La calidad corresponde a la variante "low" de piper, inferior a variantes "medium" o "high" en naturalidad.
- Depende de espeak-ng para la fonemización; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Riesgo de pronunciación incorrecta en palabras extranjeras, siglas o nombres propios no cubiertos por la fonemización.
- No es un modelo generativo de texto: no razona, no responde preguntas ni ejecuta herramientas.
- Licencia MIT, lo que permite uso comercial, pero se recomienda verificar la licencia upstream de piper-voices.
- No se dispone de información sobre sesgos acústicos, cobertura de hablantes ni evaluación subjetiva (MOS).
- El modelo está empaquetado para phoonnx; su uso fuera de ese ecosistema requiere adaptar el pipeline de fonemización y ejecución ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-piper_de_DE-karlsson-low
- Upstream piper-voices (karlsson low): https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE/karlsson/low
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
