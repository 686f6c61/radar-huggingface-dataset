# Phoonnx/vits-en_us-cave_johnson

## Resumen

vits-en_us-cave_johnson es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX por Phoonnx para su biblioteca de TTS homónima. El modelo original fue entrenado por davet2001 y deriva del repositorio `davet2001/cave_johnson1`; Phoonnx se limita a convertirlo y distribuirlo con un front-end de texto basado en espeak-ng. La voz resultante sintetiza inglés estadounidense (en-US) a partir de fonemas IPA generados por espeak-ng.

El modelo resuelve un caso concreto: ofrecer una voz TTS ligera, ejecutable localmente y sin dependencias de servicios en la nube, integrable en asistentes de voz y aplicaciones Python. Su relevancia actual radica en el ecosistema en el que se inserta: phoonnx, scriptconv y el plugin `ovos-tts-plugin-phoonnx` para OVOS, que permiten desplegar la voz en asistentes domésticos de código abierto.

El repositorio ocupa 0,1 GB y la licencia es MIT. No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplicable en TTS) ni los datos exactos de entrenamiento más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference TTS, extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no detalla variantes) |
| Idiomas soportados | en-US |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo condicionado por normalizing flows y un discriminador adversarial multiperiodo durante el entrenamiento. El modelo parte de fonemas IPA como entrada, lo que traslada la normalización del texto al front-end (espeak-ng mediante scriptconv) y libera al modelo de aprender reglas de pronunciación directamente desde grafemas.

No se dispone de información sobre el número de tokens, la composición del dataset, la duración del audio de entrenamiento ni si se aplicaron técnicas de RLHF o ajuste fino posteriores. El autor original es davet2001 y el modelo deriva de `davet2001/cave_johnson1`; Phoonnx realiza el empaquetado ONNX y la integración con su pipeline de phonemización. No se documentan innovaciones técnicas adicionales más allá del propio empaquetado para inferencia ONNX.

## Capacidades

- Síntesis de voz en inglés estadounidense (en-US) a partir de texto.
- Generación de audio WAV mediante `voice.synthesize_wav()` en Python.
- Entrada basada en fonemas IPA producidos por espeak-ng (o por el port espyak incluido en el extra `phoonnx[espeak]`).
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx` y configuración en `mycroft.conf`.
- Ejecución en navegador a través de phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, agentes, razonamiento multi-step, visión ni audio de entrada.
- No es un modelo multilingüe: solo en-US.

## Casos de uso

- Asistentes de voz domésticos con OVOS: la voz se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`, lo que permite respuestas habladas locales sin enviar texto a servicios externos.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: el modelo sintetiza frases cortas en en-US con latencia baja al ejecutarse en ONNX sobre CPU, adecuado para mensajes breves del sistema.
- Generación de audiolibros o podcasts de prototipo: se puede iterar sobre texto en inglés y producir WAV por frase con `synthesize_wav`, útil para maquetas antes de recurrir a voces comerciales.
- Accesibilidad web: phoonnx.js permite ejecutar la voz en el navegador con entrada unicode o espeak, de modo que una página puede ofrecer lectura en voz alta sin backend.
- Pruebas automatizadas de pipelines TTS: al ser un modelo pequeño (0,1 GB) y con licencia MIT, sirve como voz de referencia en tests de integración de sistemas de voz sin coste de API.
- Sistemas embebidos y Raspberry Pi: el formato ONNX y el tamaño reducido permiten desplegar la voz en dispositivos con recursos limitados para avisos hablados en inglés.
- Prototipado de interfaces conversacionales: combinado con scriptconv para normalización de texto, se puede integrar en un pipeline Python que convierta respuestas de un LLM en audio en en-US.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es de 0,1 GB y está pensado para ejecución en CPU mediante ONNX Runtime.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) podría ejecutarlo, aunque no es necesario.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del repositorio.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Dependencia externa: espeak-ng instalado en el sistema (por ejemplo, `apt install espeak-ng`) o el extra `phoonnx[espeak]` con el port espyak.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto / tamano |
|---|---|---|---|---|---|
| vits-en_us-cave_johnson (este) | VITS | en-US | MIT | ONNX | 0,1 GB |
| Otras voces VITS de la colección Phoonnx | VITS | variable (mayoritariamente en) | variable según upstream | ONNX | no disponible |
| Piper (voces comunitarias) | VITS | múltiples | MIT / otras | ONNX | no disponible |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) entre estas alternativas en la información proporcionada. La comparación se limita a arquitectura, licencia y formato de distribución.

## Limitaciones y advertencias

- Solo sintetiza inglés estadounidense; no admite otros idiomas.
- Requiere espeak-ng o el port espyak; este último puede producir fonemas distintos y provocar pronunciaciones incorrectas en algunas palabras, según advierte la model card.
- No se documentan sesgos específicos de la voz ni del dataset de entrenamiento; al ser una voz derivada de un corpus concreto, puede reflejar las características del hablante original.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producir prosodia o pronunciación incorrecta en palabras fuera del dominio de entrenamiento.
- No se especifican limitaciones de longitud de entrada; el uso previsto es por frase.
- Licencia MIT: permite uso comercial, pero la model card remite a los términos del release upstream (`davet2001/cave_johnson1`), que conviene revisar.
- Para producción, verificar la calidad de la phonemización con espeak-ng frente a espyak y validar la pronunciación de nombres propios y términos técnicos.
- No apto para tareas de razonamiento, código, visión ni agentes; es exclusivamente un modelo TTS.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-cave_johnson
- Modelo upstream: https://huggingface.co/davet2001/cave_johnson1
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
