# Phoonnx/vits-yo-openbible-low

## Resumen

vits-yo-openbible-low es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI y empaquetado por Phoonnx para su librería de inferencia ONNX. El modelo genera audio en yoruba (`yo`) a partir de texto codificado en fonemas IPA mediante el fonemizador Epitran. Su propósito es proporcionar una voz sintética utilizable en asistentes de voz y sistemas de lectura en yoruba, integrándose en el ecosistema OVOS/Mycroft.

El modelo forma parte de la colección de voces VITS de Phoonnx, que adapta los antiguos voices de Mimic3 a un formato ONNX moderno. La variante "low" hace referencia a una configuración de menor calidad y tamaño, orientada a entornos con recursos limitados. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo compacto apto para despliegue en dispositivos de gama baja.

La relevancia de este modelo radica en su carácter especializado: cubre un idioma con pocos recursos (yoruba) dentro de un ecosistema de código abierto, con licencia CC-BY-SA-4.0 y un pipeline de inferencia ligero basado en ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; variante "low" sugiere modelo reducido) |
| Idiomas soportados | yoruba (`yo`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. El modelo genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado. La entrada de texto se procesa mediante Epitran, que convierte el texto en yoruba a fonemas IPA antes de la inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino. El modelo procede del repositorio mimic3-voices de Mycroft AI, concretamente de la voz `yo/openbible_low`, entrenada presumiblemente sobre datos de la Biblia en yoruba ("openbible"). La variante "low" indica una configuración de menor calidad o tamaño respecto a otras variantes del mismo idioma.

## Capacidades

- Síntesis de voz (text-to-speech) en yoruba a partir de texto escrito.
- Conversión de texto a fonemas IPA mediante Epitran antes de la síntesis.
- Generación de audio en formato WAV mediante la API de phoonnx.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo de razonamiento.
- Capacidad multilingüe limitada exclusivamente al yoruba.

## Casos de uso

- Asistentes de voz en yoruba: el modelo puede integrarse en OVOS para proporcionar respuestas habladas en yoruba, configurándose mediante `mycroft.conf` con el plugin `ovos-tts-plugin-phoonnx`.
- Lectura de textos en yoruba: conversión de documentos o artículos a audio para accesibilidad, usando la API `synthesize_wav` de phoonnx.
- Sistemas de información pública: anuncios automatizados en yoruba en transporte, aeropuertos o servicios públicos, gracias a su bajo consumo de recursos.
- Aplicaciones educativas: generación de audio para el aprendizaje del yoruba o para materiales didácticos en zonas con baja conectividad, al ser un modelo compacto (0,1 GB).
- Integración en dispositivos embebidos: al usar ONNX y un modelo "low", puede desplegarse en hardware de gama baja o sin GPU dedicada.
- Localización de contenidos: doblaje automático de contenido textual a voz en yoruba para medios digitales o radio comunitaria.
- Investigación en TTS de bajos recursos: como punto de partida para experimentos con idiomas de bajos recursos dentro del ecosistema phoonnx/scriptconv.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de un modelo ONNX de aproximadamente 0,1 GB, es probable que funcione en CPU sin GPU dedicada.
- GPU recomendadas: no disponible; no se requieren GPU de gama alta para un modelo de este tamaño.
- Cabe en GPU consumer: previsiblemente sí, en cualquier GPU con al menos unos cientos de MB de memoria, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, y ONNX Runtime como backend subyacente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-yo-openbible-low (este) | yoruba | VITS | ~0,1 GB | CC-BY-SA-4.0 | ONNX |
| Otras voces VITS de Phoonnx (coleccion) | varios | VITS | variable | variable | ONNX |
| Voces originales Mimic3 (Mycroft AI) | varios | VITS | variable | variable | varios |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta yoruba; no es multilingüe.
- La variante "low" implica menor calidad de audio respecto a variantes de mayor tamaño del mismo idioma.
- Requiere preprocesamiento con Epitran (`scriptconv[epitran]`); sin este paso, la entrada de texto no es válida.
- Riesgo de pronunciación incorrecta en palabras fuera del dominio de entrenamiento (presumiblemente texto bíblico).
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribución y compartir bajo la misma licencia las obras derivadas.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling.
- No se dispone de información sobre sesgos, alucinaciones (no aplica en el sentido de LLM) ni métricas de calidad objetivas.
- El modelo fue creado en 2026 según los metadatos de Hugging Face; verificar la vigencia del repositorio upstream.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-yo-openbible-low
- Repositorio upstream (MycroftAI/mimic3-voices, voz yo/openbible_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/yo/openbible_low
- phoonnx (librería de inferencia): https://github.com/TigreGotico/phoonnx
- scriptconv (normalización y fonemizadores): https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
