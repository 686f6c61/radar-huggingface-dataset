# sahillatif0/sindhi-tts

## Resumen

Sindhi StyleTTS2 es un modelo de sintesis de voz (text-to-speech) para sindhi en escritura perso-arabe (سنڌي), desarrollado por el usuario sahillatif0. Se basa en la arquitectura StyleTTS2 con decodificador HiFi-GAN a 24 kHz, partiendo de los pesos de `yl4579/StyleTTS2-LibriTTS`, y se distribuye exportado a ONNX en cuantizacion INT8 para inferencia local tanto en CPU como en GPU sin dependencia de PyTorch en tiempo de ejecucion.

El modelo cubre las 52 letras del alfabeto sindhi perso-arabe, incluidas implosivas (ٻ ڄ ڏ ڳ), retroflejas (ٽ ٺ ڊ ڍ ڻ ڙ) y aspiradas, y se ha entrenado con unos 18 horas de audio de estudio (12.000 clips, 6.000 de voz femenina y 6.000 masculina, 24 kHz mono) procedentes del dataset AI4Bharat Rasa. Incluye un lexico de 8.158 entradas perso-arabe a IPA y vectores de estilo de hablante de 256 dimensiones para dos voces (femenina y masculina).

Su relevancia radica en que el sindhi cuenta con muy pocos recursos TTS abiertos: este modelo ofrece una alternativa ligera (~144,5 MB en INT8) con licencia Apache 2.0, ejecutable en maquinas sin GPU, orientada a narracion, asistentes y audio educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 con decodificador HiFi-GAN a 24 kHz, exportado a ONNX |
| Parametros totales | no disponible (tamano del checkpoint INT8: ~144,5 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | INT8 (archivo `sindhi_styletts2_int8.onnx`) |
| Idiomas soportados | sindhi (sd), escritura perso-arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8); vectores de estilo en NumPy (`.npy`), lexico en JSON |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2, un sistema TTS no autoregresivo que combina un modelo acustico con un decodificador vocoder HiFi-GAN a 24 kHz. El autor indica que los pesos se inicializaron (warm-start) a partir de `yl4579/StyleTTS2-LibriTTS`. El texto perso-arabe se convierte a fonemas mediante un lexico de 8.158 entradas perso-arabe a IPA (`lexicon.json`) y, para palabras fuera del lexico, mediante reglas G2P contextuales. El alineamiento de texto y audio se realizo con un `AuxiliaryASR` especifico para sindhi con un CTC de evaluacion de 0,0155 y una exactitud del 90,58 %.

El entrenamiento uso 12.000 clips de estudio (~18 horas) del dataset AI4Bharat Rasa, repartidos en 6.000 clips de voz femenina y 6.000 de voz masculina, a 24 kHz mono. El checkpoint seleccionado es la epoca 2, con Val Mel de 0,261, Val Dur de 0,633 y Val F0 de 1,546, elegido mediante prueba de escucha humana por su pronunciacion sindhi mas natural. La exportacion a ONNX con cuantizacion INT8 permite ejecucion en CPU sin PyTorch. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz (texto a audio) en sindhi perso-arabe a 24 kHz mono PCM.
- Cobertura completa del alfabeto sindhi: implosivas, retroflejas y aspiradas (52 letras).
- Dos voces predefinidas mediante vectores de estilo de 256 dimensiones: `sindhi_female` y `sindhi_male`.
- Conversion grafema-fonema mediante lexico de 8.158 entradas y reglas contextuales de respaldo.
- Ejecucion en CPU y GPU mediante ONNX Runtime (CUDA, DirectML, CoreML o CPU).
- Inferencia sin dependencia de PyTorch.
- Interfaz por linea de comandos (`sindhi-tts speak`) y API Python (`SindhiTTSOnnx`).
- No se documentan capacidades de razonamiento, codigo, vision, tool calling ni agentes (no aplica a un modelo TTS).

## Casos de uso

- Narracion de noticias y boletines en sindhi: el modelo sintetiza texto perso-arabe con dos voces y 24 kHz de calidad, adecuado para generar audios informativos de forma automatica.
- Asistentes de voz locales sin GPU: gracias al ONNX INT8 de ~144,5 MB, puede desplegarse en portatiles o dispositivos embebidos para responder con voz en sindhi.
- Audio educativo y materiales de alfabetizacion: la cobertura de las 52 letras y del lexico permite generar ejercicios de pronunciacion y lecciones narradas.
- Accesibilidad para personas con discapacidad visual: conversion de articulos y documentos en sindhi a audio mediante la API Python.
- Integracion en aplicaciones moviles o de escritorio: los formatos ONNX y NumPy permiten empaquetar el modelo en apps nativas con ONNX Runtime (CoreML en iOS, DirectML en Windows).
- Prototipado de interfaces conversacionales multilingues: combinado con un LLM, puede aportar la capa de salida de voz en sindhi para demos y pruebas de concepto.
- Generacion de audiolibros y contenido web: sintesis por lotes mediante CLI (`sindhi-tts speak --voice ... --out ...`) para procesar textos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion aportados por el autor son metricas internas de entrenamiento: Val Mel 0,261, Val Dur 0,633 y Val F0 1,546 en la epoca 2; y para el alineador AuxiliaryASR, CTC de evaluacion 0,0155 y exactitud del 90,58 %.

## Requisitos de hardware

- VRAM estimada: el checkpoint INT8 ocupa ~144,5 MB, mas el lexico (~258 KB) y los vectores de voz (~1,2 KB); cabe holgadamente en cualquier GPU de consumo actual, incluso integradas.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA, DirectML o CoreML); no se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- CPU: disenado explicitamente para inferencia CPU-only sin PyTorch; el requisito de RAM no se detalla.
- Despliegue: ONNX Runtime con `device="auto"` (CUDA, DirectML, CoreML o CPU); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos TTS comparables para sindhi en la informacion proporcionada. Como referencia contextual, el modelo se apoya en StyleTTS2 (`yl4579/StyleTTS2-LibriTTS`, licencia MIT segun el repositorio original), pero no se han facilitado datos comparativos de parametros, contexto ni rendimiento frente a alternativas.

## Limitaciones y advertencias

- Entrenado exclusivamente con voz de estudio limpia (AI4Bharat Rasa); el rendimiento en audio ruidoso, voz espontanea o acentos no documentados no esta garantizado.
- Las palabras perso-arabe sin vocales fuera de `lexicon.json` recurren a reglas G2P contextuales, lo que puede provocar errores de pronunciacion; anadir diacriticos (اِعراب) mejora la desambiguacion.
- Solo cubre el idioma sindhi en escritura perso-arabe; no soporta otros idiomas ni otras variantes de escritura.
- Solo dos voces predefinidas (femenina y masculina); no se documenta clonacion de voz.
- Riesgo de alucinacion acustica o artefactos en textos fuera de dominio, no evaluado en la informacion disponible.
- No se detallan sesgos del dataset de entrenamiento mas alla de la distribucion por genero (6.000 clips por voz).
- Licencia Apache 2.0: permite uso comercial con atribucion; los datos de AI4Bharat Rasa tienen sus propias condiciones que conviene verificar.
- El checkpoint elegido corresponde a la epoca 2, seleccionado por prueba de escucha humana; conviene validar la calidad en el dominio concreto de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sahillatif0/sindhi-tts
- StyleTTS2 (repositorio original): https://github.com/yl4579/StyleTTS2
- StyleTTS2-LibriTTS (checkpoint base): https://huggingface.co/yl4579/StyleTTS2-LibriTTS
- AI4Bharat Rasa (dataset de voz): no disponible como enlace en la informacion proporcionada
