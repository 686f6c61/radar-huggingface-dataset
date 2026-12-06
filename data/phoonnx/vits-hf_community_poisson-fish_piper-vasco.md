# Phoonnx/vits-hf_community_poisson-fish_piper-vasco

## Resumen

El modelo `Phoonnx/vits-hf_community_poisson-fish_piper-vasco` es una voz de síntesis de voz (text-to-speech) basada en la arquitectura VITS, empaquetada por el proyecto Phoonnx para su uso con su librería de inferencia ONNX homónima. El modelo original procede de `poisson-fish/piper-vasco`, una voz del ecosistema Piper, y ha sido adaptado al formato y a las convenciones de Phoonnx. Su autor de empaquetado es Phoonnx y el autor de la voz original es poisson-fish.

El modelo resuelve el problema de convertir texto en audio inteligible en inglés estadounidense (`en-US`), recibiendo como entrada fonemas generados por espeak-ng en alfabeto IPA. Es relevante para desarrolladores que integran TTS en asistentes de voz, sistemas de accesibilidad o pipelines de audio, especialmente dentro del ecosistema OVOS/Mycroft, donde Phoonnx ofrece un plugin de integración directa.

El repositorio pesa aproximadamente 0,1 GB, lo que corresponde a un modelo VITS ligero pensado para inferencia eficiente en CPU. La licencia es MIT. La información pública disponible sobre esta ficha concreta es limitada: no se detallan parámetros, contexto ni datos de entrenamiento más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo ocupa ~0,1 GB) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta. Emplea normalización de flujo y decodificación por muestreo, lo que permite generar audio de forma rápida y con calidad razonable sin necesidad de vocoder externo. La entrada del modelo son fonemas en alfabeto IPA generados por espeak-ng, no texto en bruto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo original proviene de `poisson-fish/piper-vasco`, una voz del ecosistema Piper, y Phoonnx se limita a empaquetarlo para su librería. La innovación destacable es el empaquetado ONNX ligero y la integración con el front-end de texto `scriptconv`, que normaliza el texto y lo convierte en fonemas espeak antes de la inferencia.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense (`en-US`).
- Generación de audio en formato WAV mediante `synthesize_wav`.
- Entrada basada en fonemas IPA generados por espeak-ng (o el port espyak).
- Integración con el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Uso en navegador a través de `phoonnx.js` con entrada espeak o unicode.
- Normalización y conversión de texto mediante `scriptconv`.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz en OVOS/Mycroft: la voz se selecciona en `mycroft.conf` mediante el plugin de Phoonnx, lo que permite respuestas habladas en inglés en asistentes domésticos autoalojados.
- Accesibilidad web: convertir texto de artículos o interfaces en audio para usuarios con discapacidad visual, usando la inferencia ONNX ligera en servidor o navegador.
- Lectura de notificaciones y alertas: generar avisos hablados en sistemas de monitorización o domótica donde se requiere baja latencia y modelo pequeño (~0,1 GB).
- Pruebas de integración TTS en CI/CD: al ser un modelo ONNX pequeño y con licencia MIT, se puede incluir en pipelines de test para validar la síntesis sin dependencias pesadas.
- Prototipado de aplicaciones de audio: desarrolladores que necesitan una voz inglesa funcional rápidamente pueden cargarla con `TTSModelManager` y generar WAV en pocas líneas.
- Demos en navegador: mediante `phoonnx.js` se puede ofrecer síntesis de voz en el cliente sin backend, útil para demos interactivas o aplicaciones educativas.
- Generación de audiolibros o contenido narrado de bajo volumen: para textos en inglés donde no se requiere una voz de alta expresividad y prima la eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo ONNX de ~0,1 GB, la inferencia puede ejecutarse en CPU sin GPU dedicada; en GPU el consumo de VRAM es mínimo (por debajo de 1 GB en la mayoría de configuraciones).
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente. Para CPU, un procesador moderno de escritorio es adecuado.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS), `phoonnx.js` (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-hf_community_poisson-fish_piper-vasco | VITS | en-US | MIT | ONNX | Hugging Face |
| poisson-fish/piper-vasco (upstream) | VITS | en-US | MIT (según upstream) | ONNX | Hugging Face |
| Otras voces VITS de la colección Phoonnx | VITS | variable | MIT (según cada modelo) | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada. La comparativa se limita a arquitectura, idioma, licencia y formato.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense (`en-US`); no es multilingüe.
- La entrada debe ser texto normalizado y convertido a fonemas espeak; sin espeak-ng instalado, el port espyak puede producir fonemas distintos y pronunciar mal algunas palabras.
- Es un modelo TTS, no un modelo de lenguaje: no razona, no genera código ni mantiene conversaciones.
- No se han publicado métricas de calidad (MOS) ni benchmarks; la calidad subjetiva no está documentada en la información disponible.
- Riesgo de pronunciación incorrecta en palabras fuera del vocabulario o con grafías ambiguas, inherente a los sistemas basados en fonemas espeak.
- La licencia MIT permite uso comercial, pero se recomienda verificar los términos del repositorio upstream `poisson-fish/piper-vasco`.
- El modelo está empaquetado para Phoonnx; su uso fuera de esa librería requiere adaptar la carga ONNX y el front-end de fonemas.
- No hay información sobre sesgos de voz (género, acento) ni sobre la composición del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_poisson-fish_piper-vasco
- Upstream: https://huggingface.co/poisson-fish/piper-vasco/tree/main/onnx
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
