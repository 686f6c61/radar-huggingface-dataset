# Yakimask/yakifull-duplex

## Resumen

Yakifull-duplex es una aplicación de conversación por voz en tiempo real (full-duplex) para Android y Windows desarrollada por el usuario Yakimask, distribuida a través de Hugging Face. No se trata de un modelo de lenguaje en sentido estricto, sino de un paquete de software que orquesta tres componentes: un modelo de reconocimiento de voz en japonés (Moonshine), un LLM de conversación en formato GGUF que el usuario debe descargar por separado (Qwen3 0.6B o Gemma 4 E2B IT) y un motor de síntesis de voz (VOICEVOX CORE 0.17.1). El repositorio ocupa 0,4 GB e incluye el APK de Android (unos 82 MB) y el ejecutable para Windows x64.

La aplicación resuelve el problema de montar un asistente conversacional de voz completamente local, sin depender de servicios en la nube, detectando el final del turno del usuario y respondiendo con latencia baja. La versión 0.1.8 introduce generación de respuesta y síntesis de voz en paralelo, con reproducción desde el primer bloque de audio, y soporte de síntesis dividida de VOICEVOX CORE 0.17.1. Está orientada exclusivamente al idioma japonés.

Es relevante ahora porque demuestra un patrón de despliegue en el que un LLM pequeño (0,6B a 2B parámetros efectivos) se integra en un pipeline de voz sobre hardware de consumo, con cuantización GGUF y ejecución on-device. No obstante, el proyecto tiene cero descargas y cero likes en el momento de la consulta, y no publica licencia ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación de orquestación (no es un modelo único); integra ASR Moonshine, LLM GGUF externo y TTS VOICEVOX CORE 0.17.1 |
| Parametros totales | No aplica al repositorio; los LLM compatibles van de 0,6B (Qwen3) a 2B efectivos (Gemma 4 E2B IT) |
| Parametros activos | No disponible (Gemma 4 E2B IT es presumiblemente MoE, pero no se confirma en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (Qwen3 0.6B, ~640 MB) y Q4_K_M (Gemma 4 E2B IT, ~3,1 GB) |
| Idiomas soportados | Japonés (ja) |
| Licencia | No disponible |
| Formato de pesos | GGUF para el LLM; APK para Android; ZIP con ejecutable para Windows x64; modelos ONNX y VVM para VOICEVOX |
| Plataformas | Android 10 o superior (ARM64, arm64-v8a); Windows 10 (1903+) y Windows 11 x64 |
| Tamano del repositorio | 0,4 GB |
| Version distribuida | 0.1.8 |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por el autor, sino una aplicación que encadena componentes de terceros. El pipeline consta de cuatro etapas: captura de micrófono con procesado de audio para llamadas, reconocimiento de voz mediante el modelo japonés Moonshine (descargado automáticamente en el primer arranque), generación de respuesta con un LLM GGUF elegido por el usuario y síntesis de voz con VOICEVOX CORE 0.17.1 usando las voces de Zundamon y Shikoku Metan. La detección de fin de turno se controla mediante un umbral configurable ("終話しきい値") en los ajustes.

La innovación técnica declarada en la versión 0.1.8 es la paralelización entre la generación del texto de respuesta y la síntesis de voz, apoyada en la síntesis dividida de VOICEVOX CORE 0.17.1, de modo que la reproducción comienza con el primer bloque de audio en lugar de esperar a la frase completa. La aplicación también admite interjecciones de acompañamiento ("うん", "へー") y un modo Thinking desactivable, disponible en las familias Qwen 3 y Gemma 4. No se proporcionan datos sobre tokens de entrenamiento, composición del dataset ni técnicas de alineación, porque el autor no entrena ningún modelo propio.

## Capacidades

- Conversación de voz full-duplex en japonés con detección automática del final del turno del usuario.
- Reconocimiento de voz local en japonés mediante Moonshine, sin conexión tras la descarga inicial.
- Generación de respuestas de texto con LLM GGUF local (Qwen3 0.6B o Gemma 4 E2B IT, entre otros compatibles).
- Síntesis de voz local con VOICEVOX CORE 0.17.1, incluyendo voces de Zundamon y Shikoku Metan.
- Reproducción de audio en streaming desde el primer bloque sintetizado, con generación y TTS en paralelo.
- Interjecciones de acompañamiento configurables durante el turno del usuario.
- Modo Thinking opcional en modelos Qwen 3 y Gemma 4.
- Procesado de audio orientado a llamadas, con eficacia dependiente del dispositivo de audio de Windows.
- Ajuste de umbral de fin de conversación, procesado de voz y selección de voz.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio de entrada más allá del micrófono.

## Casos de uso

- Asistente conversacional local en Android: el usuario instala el APK, descarga un GGUF de Qwen3 0.6B y mantiene conversaciones por voz sin enviar audio ni texto a la nube, adecuado para entornos con requisitos de privacidad.
- Prácticas de conversación en japonés: la combinación de ASR Moonshine, LLM local y TTS VOICEVOX permite mantener diálogos hablados con retroalimentación de voz, útil para aprendizaje de idioma o ensayo de entrevistas.
- Demostración de pipelines de voz on-device: investigadores pueden usar la aplicación como referencia funcional de cómo encadenar ASR, LLM cuantizado y TTS en ARM64 con latencia controlada.
- Prototipado de interfaces de voz para Windows: el ejecutable x64 con selección de GGUF sirve para validar interacciones manos libres en un escritorio sin infraestructura de servidores.
- Evaluación comparativa de LLM pequeños en japonés: al permitir intercambiar el GGUF, se pueden contrastar Qwen3 0.6B Q8 y Gemma 4 E2B IT Q4 en la misma interfaz de voz y con el mismo pipeline de ASR/TTS.
- Kiosco o terminal de información en japonés: sobre un dispositivo Android 10+ fijo, el modo full-duplex con interjecciones y umbral de fin de turno ajustable permite atender consultas breves de forma conversacional.
- Integración en flujos de accesibilidad: la respuesta hablada local con voces sintéticas y la entrada por micrófono ofrecen una vía de interacción para usuarios con dificultades de lectura en pantalla, siempre que el dispositivo soporte ARM64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas de latencia, throughput, WER del ASR ni calidad de respuesta del LLM en la model card.

## Requisitos de hardware

- Android 10 o superior sobre ARM64 (arm64-v8a); no se soportan dispositivos ARMv7 ni x86.
- Windows 10 (1903+) o Windows 11 en x64, con Microsoft Visual C++ Redistributable x64 instalado (MSVCP140.dll, VCRUNTIME140.dll).
- Almacenamiento: APK de ~82 MB más el GGUF elegido (unos 640 MB para Qwen3 0.6B Q8_0 o unos 3,1 GB para Gemma 4 E2B IT Q4_K_M) y los cuatro artefactos de VOICEVOX (dos bibliotecas .so, 0.vvm y diccionario Open JTalk 1.11).
- Memoria: no se especifica RAM mínima; por el tamaño de los GGUF, Qwen3 0.6B Q8_0 requiere del orden de 1 GB adicional y Gemma 4 E2B IT Q4_K_M del orden de 3-4 GB, estimación no confirmada por el autor.
- VRAM: no aplica en el caso Android; en Windows la inferencia es por CPU según la información disponible, sin requisitos de GPU documentados.
- GPU recomendadas: no disponible.
- Despliegue: aplicación nativa propia (APK y ejecutable Windows); no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, aunque el formato GGUF sugiere un runtime compatible con llama.cpp internamente.
- Latencia y throughput: no disponibles; la única referencia cualitativa es la reproducción desde el primer bloque de audio en la versión 0.1.8.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelo integrado | Plataformas | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|---|
| Yakifull-duplex | Aplicación de voz full-duplex | Qwen3 0.6B / Gemma 4 E2B IT (GGUF) | Android ARM64, Windows x64 | Japonés | No disponible | No disponible |
| Alternativas de asistentes de voz locales | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre proyectos comparables directos en la documentación proporcionada, por lo que la comparativa se limita a la caracterización del propio proyecto. Cualquier comparación con otros asistentes de voz on-device requeriría datos que el autor no publica.

## Limitaciones y advertencias

- El repositorio registra cero descargas y cero likes, y la licencia no está declarada: no hay autorización explícita para uso comercial ni para redistribución.
- Solo soporta japonés; no hay capacidades multilingües documentadas.
- La calidad final depende de componentes de terceros (Moonshine, VOICEVOX, el GGUF elegido), no del autor del repositorio; los fallos de ASR o de síntesis no son atribuibles a un modelo propio.
- El procesado de audio para llamadas varía según el dispositivo de audio de Windows, según advierte el propio autor.
- Requiere descarga inicial de Moonshine con conexión a internet y descarga manual del GGUF y de los cuatro artefactos de VOICEVOX; el proceso de instalación es largo y propenso a errores de rutas y nombres de archivo.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad; al ser un LLM pequeño de 0,6B-2B, es esperable una fiabilidad limitada en razonamiento complejo, si bien el autor no aporta datos al respecto.
- El modo Thinking está desactivado por defecto y solo se aplica a familias concretas (Qwen 3 y Gemma 4); en otros GGUF puede no funcionar.
- La fecha de creación del repositorio (2026-11-19) y la referencia a "Gemma 4" deben tratarse con cautela: no se dispone de verificación independiente de esos componentes en la información proporcionada.
- No hay benchmarks, métricas de latencia ni pruebas de estrés publicadas, lo que impide evaluar su idoneidad para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yakimask/yakifull-duplex
- VOICEVOX CORE 0.17.1 (Android ARM64): https://github.com/VOICEVOX/voicevox_core/releases/download/0.17.1/voicevox_core-android-arm64-0.17.1.zip
- VOICEVOX CORE 0.17.1 (Windows x64): https://github.com/VOICEVOX/voicevox_core/releases/download/0.17.1/voicevox_core-windows-x64-0.17.1.zip
- VOICEVOX ONNX Runtime 1.23.2 (Android ARM64): https://github.com/VOICEVOX/onnxruntime-builder/releases/download/voicevox_onnxruntime-1.23.2/voicevox_onnxruntime-android-arm64-1.23.2.tgz
- VOICEVOX ONNX Runtime 1.23.2 (Windows x64): https://github.com/VOICEVOX/onnxruntime-builder/releases/download/voicevox_onnxruntime-1.23.2/voicevox_onnxruntime-win-x64-1.23.2.tgz
- Modelo de voz VOICEVOX 0.vvm: https://github.com/VOICEVOX/voicevox_vvm/releases/download/0.17.1/0.vvm
- Diccionario Open JTalk 1.11: https://github.com/r9y9/open_jtalk/releases/download/v1.11.1/open_jtalk_dic_utf_8-1.11.tar.gz
- Qwen3 0.6B GGUF (Q8_0): https://huggingface.co/Qwen/Qwen3-0.6B-GGUF/resolve/main/Qwen3-0.6B-Q8_0.gguf
- Gemma 4 E2B IT GGUF (Q4_K_M): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF/resolve/main/gemma-4-E2B-it-Q4_K_M.gguf
- Visual C++ Redistributable x64: https://aka.ms/vc14/vc_redist.x64.exe
- Guía de instalación de APK en Android: https://support.google.com/pixelphone/answer/7391672
