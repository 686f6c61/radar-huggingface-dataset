# ttsfree/mirror-openvoiceos-model-exports-vits-mt_mt-cv-graphemes

## Resumen

Mirror no modificado de `OpenVoiceOS-Model-Exports/vits-mt_mt-cv-graphemes`, un modelo de síntesis de voz (text-to-speech) en maltés (`mt-MT`) basado en VITS de Coqui, entrenado sobre Mozilla Common Voice y exportado a ONNX para su uso con la librería phoonnx. El repositorio lo mantiene el usuario `ttsfree` para la aplicación TTSFree4U, con el fin de que las voces sigan funcionando si el repositorio de origen se mueve o desaparece. No añade cambios ni nueva licencia: todos los derechos permanecen en los autores originales.

Técnicamente es un modelo TTS acústico VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) que trabaja con entrada de grafemas, es decir, caracteres del texto normalizados, sin conversión a fonemas. El export ONNX ocupa aproximadamente 64 MB (64 225 687 bytes) y el repositorio completo ronda los 0,1 GB. Su relevancia es acotada pero práctica: permite síntesis de voz offline y ligera en dispositivos con recursos limitados, integrable en entornos OpenVoiceOS/OVOS y en cualquier pipeline que consuma ONNX Runtime sin dependencias pesadas de Python.

Al tratarse de un mirror sin pipeline declarado en la plataforma y con un único archivo de pesos, la información disponible es escasa: no hay datos de arquitectura interna detallada, número de parámetros, dataset en tokens ni benchmarks publicados en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS, v0.8.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (export ONNX estándar; sin variantes cuantizadas documentadas) |
| Idiomas soportados | maltés (`mt-MT`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (`model.onnx`, 64 225 687 bytes) |
| Entrada de texto | grafemas (caracteres normalizados) |
| Librería de ejecución | phoonnx (Python y plugin OVOS `ovos-tts-plugin-phoonnx`) |
| Tamano del repo | ~0,1 GB |
| Pipeline en HF | no disponible |

## Arquitectura y entrenamiento

El modelo es un VITS de Coqui, procedente del paquete `tts_models--mt--cv--vits.zip` publicado en la release v0.8.0 de Coqui TTS. VITS es una arquitectura end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional y un decodificador generativo entrenados de forma adversarial junto con un discriminador, lo que permite generar audio directamente desde el texto sin un modelo acústico y vocoder separados. En este caso, el front-end de texto es de tipo `graphemes`: phoonnx delega la normalización en la librería `scriptconv` (`GraphemePhonemizer` de `scriptconv.phonemizers.base`), que entrega los caracteres del texto al modelo.

El entrenamiento se realizó sobre Mozilla Common Voice (dataset con licencia CC0), según indican las notas de atribución de TTSFree4U. No se documentan en la información disponible el número de horas de audio, el número de tokens, la composición exacta del dataset ni si hubo etapas de ajuste adicional. El export a ONNX lo realiza OpenVoiceOS-Model-Exports y el mirror verifica los archivos por SHA-256 contra la revisión fijada `42871703c985d87642c10e0112edaf9981023a0b` del repositorio de origen.

## Capacidades

- Síntesis de voz (text-to-speech) en maltés (`mt-MT`) a partir de texto en grafemas.
- Generación de audio en formato WAV mediante `voice.synthesize_wav(text, wav_file)` de phoonnx.
- Ejecución offline sobre ONNX Runtime, sin necesidad de GPU ni de servicios en la nube.
- Integración nativa con OpenVoiceOS mediante el plugin `ovos-tts-plugin-phoonnx` y configuración en `mycroft.conf`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo TTS.
- No se documentan capacidades de clonación de voz, control de emoción, estilo ni hablantes múltiples.
- No se documenta soporte multilingüe más allá del maltés.

## Casos de uso

- Asistentes de voz en OpenVoiceOS/OVOS: configurando `ovos-tts-plugin-phoonnx` con la voz `coqui/mt-cv-vits` en `mycroft.conf`, el asistente responde en maltés con síntesis local y sin conexión.
- Síntesis de voz en dispositivos embebidos: el modelo ONNX de ~64 MB puede ejecutarse con ONNX Runtime en Raspberry Pi u otros SBC para lectura de notificaciones, avisos o menús en maltés.
- Lectura de contenido en maltés para accesibilidad: integración en lectores de pantalla o aplicaciones que conviertan texto a audio para usuarios con discapacidad visual.
- Generación de audio para aplicaciones educativas en maltés: locuciones para ejercicios de idioma, flashcards o material de aprendizaje, generadas bajo demanda sin coste de API.
- Automatización de avisos en comercio o transporte: anuncios pregrabados o dinámicos (paradas, turnos, mensajes institucionales) generados localmente y almacenados en caché.
- Pruebas de integración de pipelines TTS: como modelo ligero de referencia para validar el flujo `scriptconv` → phoonnx → ONNX Runtime antes de desplegar voces más pesadas.
- Archivado y continuidad de servicio: el mirror garantiza que la voz siga descargándose aunque el repositorio original cambie de ubicación, útil para builds reproducibles con la revisión fijada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX de ~64 MB, el uso de memoria es reducido y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; el modelo puede correr en CPU sin GPU dedicada. Cualquier GPU compatible con ONNX Runtime (por ejemplo RTX 4090, A100, H100) lo ejecutaría con holgura, aunque no hay datos oficiales de rendimiento.
- GPU de consumo: cabe en cualquier GPU de consumo y en la mayoría de SBC con CPU ARM, dado el tamaño del archivo.
- Opciones de despliegue: `phoonnx` (Python) y el plugin `ovos-tts-plugin-phoonnx` en OpenVoiceOS; también puede cargarse directamente con ONNX Runtime si se implementa el preprocesado de grafemas con `scriptconv`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son para LLM, no para VITS).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `vits-mt_mt-cv-graphemes` (este) | VITS / Coqui | mt-MT | BSD-3-Clause | ONNX | Mirror en HF y repo origen |
| `tts_models--mt--cv--vits` (Coqui v0.8.0) | VITS / Coqui | mt-MT | BSD-3-Clause | PyTorch (`.zip`) | Release de GitHub de Coqui |
| Otras voces VITS de la colección Phoонnx/VITS | VITS / Coqui | varios | BSD-3-Clause (según autor) | ONNX | Colección en Hugging Face |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a otros motores TTS (por ejemplo, XTTS, VITS multi-locutor o modelos de otras arquitecturas); la comparativa se limita a la disponibilidad y formato.

## Limitaciones y advertencias

- Repositorio mirror sin mantenimiento propio: el contenido se copia de OpenVoiceOS-Model-Exports y no se actualiza ni corrige salvo reposición del origen.
- Sin pipeline declarado en la plataforma y sin métricas publicadas: no hay evidencia de calidad subjetiva (MOS) ni de inteligibilidad medida en la información disponible.
- Un modelo entrenado solo con Common Voice puede presentar limitaciones en vocabulario, nombres propios y dominios especializados, además de un sesgo hacia las características demográficas del corpus (no documentado en la ficha).
- El front-end de grafemas puede fallar con abreviaturas, números o símbolos no normalizados; depende de `scriptconv` para la normalización.
- Licencia BSD-3-Clause permite uso comercial siempre que se conserve el aviso de copyright y la cláusula de atribución; el mirror no añade ninguna licencia nueva.
- No apto para tareas fuera de la síntesis de voz: no genera texto, no razona y no tiene contexto conversacional.
- Al no estar disponibles los parámetros internos, no se puede estimar con precisión el consumo de recursos ni la latencia en hardware concreto.
- Advertencia de seguridad: como mirror sin maintainer propio, conviene verificar la integridad del archivo `model.onnx` (SHA-256 documentado: `837ffe1d774ee5886881e051eba97706c5228f5e09c750cf9fcc6551341967c7`) antes de usarlo en producción.

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/ttsfree/mirror-openvoiceos-model-exports-vits-mt_mt-cv-graphemes
- Repositorio de origen: https://huggingface.co/OpenVoiceOS-Model-Exports/vits-mt_mt-cv-graphemes
- Aplicación TTSFree4U: https://ttsfree4u.vercel.app
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Paquete original Coqui TTS v0.8.0: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--mt--cv--vits.zip
- Colección de voces VITS de Phoонnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
