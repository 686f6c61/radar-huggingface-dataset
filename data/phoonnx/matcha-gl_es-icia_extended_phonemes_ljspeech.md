# Phoonnx/matcha-gl_es-icia_extended_phonemes_ljspeech

## Resumen

Matcha-gl_es-icia_extended_phonemes_ljspeech es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura Matcha-TTS, desarrollado originalmente por Proxecto Nós y empaquetado por Phoonnx en formato ONNX para su uso con la librería phoonnx. El modelo está especializado en la generación de voz en gallego (gl-ES) y toma como entrada fonemas en el alfabeto Cotovia, lo que le permite una pronunciación controlada y consistente con la fonética de esa lengua.

El modelo resuelve el problema de disponer de TTS de calidad para una lengua de bajos recursos como el gallego, ofreciendo una alternativa ligera (el repositorio ocupa 0,1 GB) y con licencia permisiva Apache 2.0. Su empaquetado en ONNX y su integración con phoonnx y OVOS facilitan el despliegue en entornos Python y en asistentes de voz de código abierto sin depender de infraestructura pesada.

Es relevante ahora porque cubre un hueco en el ecosistema TTS open source para lenguas peninsulares distintas del castellano, con un pipeline completo que incluye normalización de texto y fonemización mediante scriptconv. No se dispone de información sobre el número de parámetros ni sobre datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (modelo acústico condicionado por fonemas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por fonemas, no por tokens de contexto largo) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | gallego (gl-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas Cotovia (alfabeto Cotovia) |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo se basa en Matcha-TTS, una arquitectura de síntesis de voz que combina un modelo acústico de flujo continuo con un vocoder, condicionado por secuencias de fonemas. La entrada no es texto en bruto sino fonemas generados por el fonemizador Cotovia (CotoviaPhonemizer de scriptconv_copyleft.phonemizers.gl), lo que desacopla la normalización lingüística del modelo acústico y permite controlar la pronunciación.

El modelo upstream es proxectonos/Nos_TTS-icia-extended-matcha-phonemes-ljspeech, desarrollado por Proxecto Nós. No se proporcionan en la documentación disponible datos sobre el número de horas de audio de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino específico. La innovación destacable es el empaquetado en ONNX para inferencia ligera y la integración con el ecosistema phoonnx/OVOS.

## Capacidades

- Síntesis de voz en gallego (gl-ES) a partir de texto.
- Conversión de texto a fonemas Cotovia mediante scriptconv antes de la síntesis.
- Generación de audio en formato WAV mediante la API `synthesize_wav`.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecución mediante inferencia ONNX, sin necesidad de GPU dedicada.
- No se documentan capacidades de clonación de voz, control de estilo, emoción ni multilingüismo más allá del gallego.

## Casos de uso

- Asistentes de voz en gallego: el modelo puede integrarse en OVOS como módulo TTS para responder a usuarios en gl-ES, aprovechando el plugin nativo y la configuración vía mycroft.conf.
- Lectura de contenido web o documentos: síntesis de artículos, noticias o textos administrativos en gallego para accesibilidad o consumo en audio.
- Sistemas de navegación o avisos por voz: generación de locuciones cortas y repetibles en gallego con bajo coste computacional gracias al formato ONNX.
- Audiolibros y podcast automatizados: conversión de textos largos en gallego a audio, encadenando la síntesis por fragmentos con la API de phoonnx.
- Investigación en TTS para lenguas de bajos recursos: el modelo sirve como base reproducible (licencia Apache 2.0) para experimentos de fonemización y síntesis en gallego.
- Integración en aplicaciones Python: uso directo mediante `TTSModelManager` y `voice.synthesize_wav` en pipelines de generación de audio bajo demanda.
- Prototipado de interfaces conversacionales: despliegue rápido en entornos sin GPU al ejecutarse en ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,1 GB y el formato ONNX permite ejecución en CPU.
- GPU recomendadas: no se especifican; al ser un modelo ligero en ONNX, es viable en CPU y en GPU consumer de gama baja.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de memoria, aunque no se documentan cifras exactas.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| matcha-gl_es-icia_extended_phonemes_ljspeech | Gallego (gl-ES) | Matcha-TTS | ONNX | Apache 2.0 | Fonemas Cotovia |
| proxectonos/Nos_TTS-icia-extended-matcha-phonemes-ljspeech | Gallego (gl-ES) | Matcha-TTS | no disponible | Apache 2.0 | Fonemas Cotovia |
| Otros modelos Matcha-TTS de la colección Phoonnx | Variable | Matcha-TTS | ONNX | Variable | Fonemas del idioma correspondiente |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta gallego (gl-ES); no es multilingüe.
- Requiere entrada en fonemas Cotovia; el texto en bruto debe pasar por scriptconv, lo que añade una dependencia adicional.
- No se documentan métricas de calidad (MOS, WER) ni benchmarks, por lo que la evaluación objetiva queda pendiente.
- Riesgo de alucinación acústica o pronunciación incorrecta en palabras fuera del vocabulario o en nombres propios no cubiertos por el fonemizador.
- No se documentan sesgos específicos, pero al entrenarse presumiblemente con voces limitadas puede presentar sesgos de género, acento o registro.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo upstream y de las dependencias (scriptconv_copyleft) para producción.
- El número de descargas (110) y de likes (0) es bajo, lo que sugiere poca validación comunitaria.
- No se dispone de información sobre latencia ni throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/matcha-gl_es-icia_extended_phonemes_ljspeech
- Modelo upstream: https://huggingface.co/proxectonos/Nos_TTS-icia-extended-matcha-phonemes-ljspeech
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
