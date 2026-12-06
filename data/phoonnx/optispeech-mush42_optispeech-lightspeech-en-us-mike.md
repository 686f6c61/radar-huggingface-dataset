# Phoonnx/optispeech-mush42_optispeech-lightspeech-en-us-mike

## Resumen

Optispeech-lightspeech-en-us-mike es un modelo de síntesis de voz (text-to-speech) en inglés estadounidense, empaquetado por Phoonnx a partir del modelo original de mush42 (OptiSpeech, variante LightSpeech). No es un modelo de lenguaje generativo, sino un sistema acústico TTS que convierte fonemas IPA generados por espeak-ng en audio. Su relevancia radica en que se distribuye en formato ONNX, lo que permite inferencia ligera y multiplataforma sin depender de frameworks de deep learning pesados.

El modelo está pensado para integrarse en el ecosistema phoonnx (y su plugin para OVOS), una librería de TTS basada en ONNX. La entrada no es texto en crudo, sino fonemas espeak en alfabeto IPA, de modo que el front-end de texto (normalización y fonemización) corre a cargo de la librería scriptconv. Esto lo hace adecuado para asistentes de voz locales, sistemas empotrados y pipelines donde se prioriza el rendimiento y la portabilidad sobre la expresividad.

Se trata de un modelo de tamaño reducido (repo de 0,0 GB, pesos ONNX), con licencia MIT y únicamente soporte para en-US. No se dispone de información sobre arquitectura interna detallada, número de parámetros ni datos de entrenamiento más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OptiSpeech (variante LightSpeech), empaquetado ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se detallan variantes) |
| Idiomas soportados | en-US |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card indica que se trata de un modelo OptiSpeech, en concreto la variante LightSpeech para en-US, procedente del repositorio upstream de mush42 (ruta `onnx/lightspeech/en-us`). LightSpeech es una familia de modelos TTS ligeros orientados a inferencia eficiente; sin embargo, la información proporcionada no detalla la arquitectura interna (capas, mecanismos de atención, decoder acústico o vocoder), el número de parámetros ni el volumen y composición del dataset de entrenamiento.

El flujo de inferencia es el siguiente: el texto se normaliza y fonemiza con espeak-ng (a través de `EspeakPhonemizer` de scriptconv), se obtienen fonemas en IPA y el modelo genera la forma de onda. No se documenta en la información disponible si hubo RLHF, DPO ni técnicas de decodificación especulativa; tampoco se especifican innovaciones técnicas adicionales más allá del propio empaquetado ONNX para phoonnx.

## Capacidades

- Síntesis de voz a partir de fonemas espeak en alfabeto IPA para inglés estadounidense (en-US).
- Generación de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Integración con el ecosistema OVOS a través de `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- Normalización y conversión de texto a fonemas delegada a scriptconv (extra `scriptconv[espeak]`).
- Ejecución en formato ONNX, lo que facilita despliegue en entornos sin GPU y en múltiples plataformas.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multimodales (visión, audio de entrada): es exclusivamente TTS.
- Capacidad multilingüe limitada a en-US.

## Casos de uso

- Asistentes de voz locales: el modelo permite sintetizar respuestas en inglés en un asistente OVOS sin depender de servicios en la nube, gracias a su formato ONNX y a la integración directa con el plugin `ovos-tts-plugin-phoonnx`.
- Sistemas empotrados y dispositivos de bajo consumo: al ser un modelo LightSpeech empaquetado en ONNX, puede ejecutarse en CPU en dispositivos tipo Raspberry Pi para lectura de notificaciones o avisos.
- Lectura de textos y accesibilidad: conversión de documentos o mensajes a audio para usuarios con discapacidad visual, usando la normalización de scriptconv para manejar números, abreviaturas y símbolos antes de la fonemización.
- Automatización de locuciones en pipelines: generación por lotes de avisos pregrabados (por ejemplo, mensajes de estado de un sistema) mediante scripts Python que llamen a `synthesize_wav`.
- Prototipado de interfaces conversacionales: validación rápida de flujos de diálogo en inglés con una voz local antes de migrar a soluciones comerciales.
- Integración en aplicaciones de escritorio o CLI: cualquier proyecto Python que necesite TTS offline puede usar phoonnx y este modelo como voz en-US sin coste de licencia (MIT).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX ligero (LightSpeech), es previsible que funcione en CPU, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el empaquetado ONNX sugiere ejecución en CPU sin requisitos de GPU.
- Opciones de despliegue: phoonnx (Python) y el plugin OVOS `ovos-tts-plugin-phoonnx`; requiere espeak-ng instalado (o el extra `phoonnx[espeak]` con el port espyak).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, dentro de la propia colección OptiSpeech de Phoonnx existen otras variantes empaquetadas (misma arquitectura y licencia), pero no se aportan métricas que permitan una comparación cuantitativa. No disponible.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense (en-US); no es multilingüe.
- Requiere espeak-ng para la fonemización; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, según advierte la model card.
- La entrada debe ser texto normalizado y fonemizado correctamente; errores en el front-end (scriptconv) degradan la calidad del audio.
- No se documentan sesgos, pero al ser un modelo entrenado con datos no especificados, puede presentar sesgos de pronunciación o prosodia en dominios no cubiertos.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producir artefactos acústicos o pronunciaciones incorrectas en entradas fuera de distribución.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo upstream (mush42/optispeech) y de espeak-ng, que es GPL, para el componente de fonemización.
- El repositorio tiene un tamaño de 0,0 GB y pocas descargas (102), lo que sugiere poca validación comunitaria; conviene probar exhaustivamente antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/optispeech-mush42_optispeech-lightspeech-en-us-mike
- Modelo upstream (mush42/optispeech): https://huggingface.co/mush42/optispeech/tree/main/onnx/lightspeech/en-us
- Colección OptiSpeech para phoonnx: https://huggingface.co/collections/Phoonnx/optispeech-6af8ea9492a4f8f4e0f1cf30
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- espeak-ng: https://github.com/espeak-ng/espeak-ng
