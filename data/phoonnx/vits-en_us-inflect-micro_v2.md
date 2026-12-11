# Phoonnx/vits-en_us-inflect-micro_v2

## Resumen

vits-en_us-inflect-micro_v2 es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su librería de inferencia ONNX del mismo nombre. El modelo original procede de owensong/inflect-micro-v2-onnx y ha sido reempaquetado para integrarse en el ecosistema phoonnx, que incluye soporte para Python y para el asistente de voz OVOS. Está pensado para la síntesis de voz en inglés estadounidense a partir de fonemas espeak en alfabeto IPA.

Se trata de un modelo de tamano micro (la denominación "micro" en el nombre lo indica), orientado a despliegues ligeros y de baja latencia donde el coste computacional es prioritario frente a la calidad de voz máxima. Su relevancia radica en que se distribuye en formato ONNX, lo que facilita la ejecución en entornos sin GPU dedicada y su integración en pipelines de asistentes de voz embebidos.

La ficha se basa exclusivamente en la información disponible en la model card y los metadatos de Hugging Face; muchos datos técnicos (número de parámetros, contexto de entrenamiento, benchmarks) no están publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en formato ONNX) |
| Idiomas soportados | inglés estadounidense (en-us) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Librería de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normales y un discriminador adversarial entrenado con pérdidas GAN y de reconstrucción. Genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado.

El modelo es una conversión a ONNX del modelo de owensong (inflect-micro-v2), reempaquetado por Phoonnx. No se dispone de información sobre el corpus de entrenamiento, el número de horas de audio, el número de tokens ni si se aplicaron técnicas de RLHF o fine-tuning adicional. La variante "micro" sugiere un tamano reducido de parámetros, pero el autor no publica la cifra exacta. La entrada no es texto crudo: phoonnx utiliza la librería scriptconv para normalizar el texto y convertirlo a fonemas espeak (IPA) mediante `EspeakPhonemizer`, por lo que el modelo espera fonemas como entrada.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés estadounidense a partir de texto normalizado.
- Conversión de texto a fonemas espeak en alfabeto IPA como paso previo a la síntesis.
- Generación de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx` para asistentes de voz.
- Ejecución en navegador mediante phoonnx.js (VITS con entrada espeak o unicode).
- No soporta tool calling, function calling, agentes, visión ni audio de entrada.
- Capacidad multilingüe limitada al inglés estadounidense.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede integrarse en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz `inflect/micro-en` en `mycroft.conf`, para dar respuestas habladas en inglés en dispositivos de bajos recursos.
- Síntesis en el navegador: mediante phoonnx.js se puede ejecutar el modelo en el cliente sin servidor, útil para aplicaciones web de lectura de texto o accesibilidad que requieran privacidad y baja latencia.
- Lectura de notificaciones y alertas: al ser un modelo micro en ONNX, puede generar avisos cortos en tiempo real en sistemas de monitorización o domótica sin consumir recursos de GPU.
- Prototipado de interfaces conversacionales: desarrolladores que construyan un asistente de voz en inglés pueden usar esta voz como base para pruebas de concepto antes de invertir en modelos de mayor calidad.
- Generación de audio para pruebas automatizadas: en pipelines de CI/CD de sistemas de voz, el modelo puede sintetizar utterances de prueba para validar el reconocimiento de voz o la lógica de diálogo.
- Aplicaciones de accesibilidad offline: al ejecutarse con ONNX y sin dependencia de servicios en la nube, puede proporcionar lectura de texto a voz en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo "micro" en ONNX, es probable que quepa en CPU sin GPU dedicada, pero el autor no publica cifras.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Cabe en consumer GPU: previsiblemente sí, dado el tamano reducido y el formato ONNX, aunque no hay confirmación oficial.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| vits-en_us-inflect-micro_v2 (este) | VITS | en-us | ONNX | Apache 2.0 | no disponible |
| owensong/inflect-micro-v2-onnx | VITS | en-us | ONNX | Apache 2.0 | no disponible |
| Otras voces de la colección Phoonnx VITS | VITS | variable | ONNX | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense; no es multilingüe.
- La entrada debe ser fonemas espeak en IPA; el texto crudo requiere el front-end de scriptconv.
- Si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No hay información publicada sobre sesgos, riesgo de alucinación (en TTS, pronunciación incorrecta o entonación anómala) ni calidad de voz objetiva.
- El modelo es de tamano "micro", por lo que la calidad de voz será inferior a la de modelos VITS de mayor tamano; no apto para producción de audio de alta fidelidad sin evaluación previa.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream (owensong/inflect-micro-v2-onnx) y de las dependencias (espeak-ng, scriptconv).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-inflect-micro_v2
- Modelo upstream: https://huggingface.co/owensong/inflect-micro-v2-onnx
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
