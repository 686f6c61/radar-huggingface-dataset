# zakaton/fastspeech2-onnx

## Resumen

`zakaton/fastspeech2-onnx` es una conversión a formato ONNX del modelo FastSpeech 2, un sistema de síntesis de voz (text-to-speech) no autorregresivo basado en transformer que genera mel-espectrogramas a partir de secuencias de fonemas. FastSpeech 2 fue propuesto originalmente por Microsoft Research en el artículo "FastSpeech 2: Fast and High-Quality End-to-End Text to Speech" (2020), y esta versión concreta la publica el usuario zakaton en Hugging Face bajo licencia Apache 2.0.

El modelo resuelve el problema de la síntesis de voz rápida y paralela: al no depender de decodificación autorregresiva, puede generar todos los frames de espectrograma a la vez, lo que reduce la latencia frente a modelos tipo Tacotron. La conversión a ONNX permite ejecutar la inferencia con runtimes ligeros como ONNX Runtime, sin necesidad de PyTorch, lo que facilita el despliegue en entornos de producción y en dispositivos con recursos limitados.

La información publicada es muy escasa: el repositorio ocupa 1.0 GB, no declara pipeline, idiomas ni parámetros, y la model card únicamente incluye la etiqueta de licencia. No se dispone de datos sobre el checkpoint original, el dataset de entrenamiento ni el vocabulario de fonemas utilizado, por lo que muchos campos de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech 2 (transformer no autorregresivo, text-to-mel) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica en TTS; limitado por longitud de fonemas) |
| Tipos de cuantizacion | no disponible (formato ONNX; admite cuantizacion INT8 via ONNX Runtime, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

FastSpeech 2 es una arquitectura encoder-decoder no autorregresiva. El encoder transforma la secuencia de fonemas en representaciones ocultas y el decoder genera el mel-espectrograma completo en paralelo. A diferencia de FastSpeech 1, FastSpeech 2 predice directamente la duración, el pitch (F0) y la energía de cada fonema como variables objetivo durante el entrenamiento, lo que reduce el gap entre el texto y el audio real y mejora la expresividad. Suele acompañarse de un vocoder externo (por ejemplo HiFi-GAN) que convierte el mel-espectrograma en forma de onda.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, el vocabulario de fonemas ni si se aplicaron técnicas de destilación o ajuste fino. El autor solo publica los pesos en ONNX; se desconoce si la conversión incluye el vocoder o únicamente el modelo acústico, y tampoco se documenta el preprocesado de texto (normalización, G2P) necesario para usar el modelo.

## Capacidades

- Síntesis de voz a partir de texto (previa conversión a fonemas), generando mel-espectrogramas.
- Generación paralela de todos los frames de audio, lo que permite baja latencia en inferencia.
- Control explícito de duración, pitch y energía por fonema, lo que posibilita ajustes de prosodia si el runtime lo expone.
- Ejecución mediante ONNX Runtime, sin dependencia de PyTorch.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es un modelo multimodal: no procesa visión, audio de entrada ni texto generativo.
- Capacidades multilingües: no disponibles; dependen del vocabulario de fonemas del checkpoint original, que no se documenta.

## Casos de uso

- Lectura de textos en aplicaciones de accesibilidad: el modelo convierte texto en mel-espectrogramas que, junto a un vocoder, permiten generar audio para lectores de pantalla con baja latencia gracias a su decodificación paralela.
- Asistentes de voz embebidos: al estar en ONNX, puede desplegarse con ONNX Runtime en dispositivos con recursos limitados (por ejemplo, Raspberry Pi o móviles) para respuestas habladas sin conexión.
- Generación de audiolibros y contenido narrado por lotes: la inferencia no autorregresiva permite procesar grandes volúmenes de texto de forma eficiente en CPU o GPU.
- Sistemas de anuncios y avisos automatizados: integración en pipelines de TTS para generar mensajes pregrabados dinámicamente (transporte, retail, telefonía).
- Prototipado de pipelines TTS en investigación: sirve como componente acústico para experimentar con vocoders (HiFi-GAN, WaveGlow) y comparar prosodia controlando duración y pitch.
- Pruebas de despliegue multiplataforma: al ser ONNX, permite validar el mismo modelo en Windows, Linux y entornos web (onnxruntime-web), útil para equipos que evalúan portabilidad antes de adoptar un TTS en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 1.0 GB, por lo que la huella en memoria del modelo acústico es del orden de cientos de MB a 1 GB según precisión (FP32/FP16).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP32; tarjetas como RTX 3060, RTX 4090, A100 o H100 son más que suficientes para el modelo acústico. El vocoder externo añade requisitos adicionales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna; también es viable en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), onnxruntime-web, integración con servidores de inferencia compatibles con ONNX (Triton Inference Server). No es compatible directamente con vLLM, llama.cpp ni Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; dependerán del hardware, del vocoder y de la longitud del texto.

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Licencia | Contexto/idiomas | Disponibilidad |
|---|---|---|---|---|---|
| zakaton/fastspeech2-onnx | FastSpeech 2 (no autorregresivo) | ONNX | Apache 2.0 | no disponible | Hugging Face |
| FastSpeech 2 original (Microsoft) | FastSpeech 2 | PyTorch | MIT (código) | multiidioma según checkpoint | Repositorio oficial y checkpoints de la comunidad |
| Tacotron 2 | Seq2seq autorregresivo | PyTorch | varía según implementación | inglés principalmente | Implementaciones comunitarias (NVIDIA, Coqui) |
| VITS | VAE + flow + GAN end-to-end | PyTorch | MIT (implementación) | multiidioma según checkpoint | Coqui TTS y comunidad |

La comparación cuantitativa de parámetros y calidad (MOS) no está disponible para esta conversión concreta. Frente a Tacotron 2, FastSpeech 2 ofrece inferencia paralela y menor latencia; frente a VITS, que genera audio directamente sin vocoder separado, FastSpeech 2 requiere un vocoder adicional pero permite un control más explícito de prosodia.

## Limitaciones y advertencias

- La model card no documenta el checkpoint original, el dataset ni el vocabulario de fonemas, lo que dificulta reproducir la inferencia sin información adicional del autor.
- Se desconoce si el archivo ONNX incluye solo el modelo acústico o también el vocoder; sin vocoder no se obtiene audio final.
- No hay información sobre idiomas soportados ni sobre sesgos del corpus de entrenamiento; podría reproducir sesgos de pronunciación o prosodia del dataset original.
- Riesgo de artefactos y errores de pronunciación en palabras fuera del vocabulario o en textos con números, siglas y símbolos si no se aplica una normalización de texto adecuada.
- El repositorio tiene 0 descargas y 0 likes, y no hay evidencia de validación por la comunidad; conviene evaluar la calidad antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias del código y datos originales de FastSpeech 2 y del vocoder que decida acoplar.
- No apto para tareas de generación de texto, razonamiento ni agentes; es exclusivamente un componente TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zakaton/fastspeech2-onnx
- Artículo original de FastSpeech 2 (Microsoft Research): https://arxiv.org/abs/2006.04558
- Repositorio oficial de FastSpeech 2 (Microsoft): https://github.com/microsoft/DeepSpeed/tree/master (no disponible un enlace directo confirmado en la información proporcionada)
- Documentación de ONNX Runtime: https://onnxruntime.ai/
