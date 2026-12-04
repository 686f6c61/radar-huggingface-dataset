# pruvost/custom-tts-voices

## Resumen

`pruvost/custom-tts-voices` no es un modelo de lenguaje, sino un repositorio de artefactos de voz (audios de referencia, vectores de estilo, embeddings de locutor y ficheros de configuración) para distintos motores de síntesis de voz integrados en la aplicación Android SherpaOnnxTts. El autor, pruvost, lo publica como soporte de dicha aplicación, optimizada para el NPU Hexagon V79 del Qualcomm Snapdragon 8 Elite presente en el Samsung Galaxy S25 Ultra. El repositorio está etiquetado con `litert`, `sherpa-onnx`, `reverb-tts`, `pocket-tts` y `kokoro`, lo que indica que agrupa perfiles para varios motores TTS heterogéneos bajo una estructura de directorios común.

El contenido se organiza en cinco familias de motores: Reverb-TTS (difusión enmascarada zero-shot a 24 kHz, con códigos del códec Higgs Audio v2), PocketTTS de 100M (FlowLM de Kyutai sobre LiteRT a 24 kHz), Kokoro-82M (StyleTTS2 sobre LiteRT a 24 kHz), Piper TTS (VITS a 22,05 kHz en ONNX para CPU y grafos NPU) y MeloTTS (VITS2 Studio a 44,1 kHz). Cada perfil incluye los ficheros mínimos para clonar o definir una voz: un WAV de referencia, un vector de estilo o embedding, y metadatos en JSON.

La relevancia del repositorio es práctica: sirve como índice remoto (`manifest.json`) que la app Android consulta y descarga bajo demanda, y como plantilla para que terceros añadan voces personalizadas. No contiene pesos de modelos de síntesis completos ni documentación sobre el entrenamiento de los motores subyacentes; el tamaño del repositorio es de 0,1 GB, coherente con audios y vectores pequeños. El 29 de noviembre de 2026 es la fecha de creación declarada y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio de artefactos de voz para varios motores TTS: Reverb-TTS (difusión enmascarada zero-shot), PocketTTS 100M (FlowLM Kyutai), Kokoro-82M (StyleTTS2), Piper (VITS), MeloTTS (VITS2) |
| Parametros totales | No disponible como modelo único; PocketTTS 100M y Kokoro-82M se citan por sus motores respectivos |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (TTS); los audios de referencia son de 3-8 s (Reverb-TTS) y 5-10 s (PocketTTS) |
| Tipos de cuantizacion | No disponible; se mencionan exportaciones float32 (`style.bin`) y modelos ONNX, sin detallar cuantizaciones |
| Idiomas soportados | Francés (`fr-FR`) e inglés (`en-US`) en los perfiles incluidos; no se declara cobertura adicional |
| Licencia | Apache 2.0 |
| Formato de pesos | WAV PCM 16-bit mono 24 kHz, JSON, `style.bin` float32, `style.pt`, `model.onnx`, `speaker_embedding.bin` |
| Frecuencias de muestreo | 24 kHz (Reverb-TTS, PocketTTS, Kokoro), 22,05 kHz (Piper), 44,1 kHz (MeloTTS) |
| Tamano del repositorio | 0,1 GB |
| Libreria / runtime | LiteRT, Sherpa-ONNX |
| Plataforma objetivo | Android, Qualcomm Snapdragon 8 Elite / Hexagon NPU V79 (Samsung Galaxy S25 Ultra) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de ningún modelo. Su función es empaquetar los datos de condicionamiento que cada motor TTS necesita para sintetizar una voz concreta. Para Reverb-TTS, el perfil incluye `voice.json` con la transcripción exacta del audio de referencia y los códigos del códec Higgs Audio v2, junto con `reference.wav` en PCM 16-bit mono a 24 kHz de 3 a 8 segundos. Para PocketTTS, se aporta `voice_prompt.wav` de 5 a 10 segundos a 24 kHz y un `config.json` con el identificador de locutor y el idioma (`fr-FR` o `en-US`). Para Kokoro-82M, el artefacto clave es un vector de estilo exportado en float32 (`style.bin`) generado mediante StyleTTS2, con `style.pt` opcional en PyTorch.

Los otros dos motores siguen esquemas distintos: Piper TTS usa un modelo VITS en ONNX (`model.onnx`) con su `model.onnx.json` de configuración acústica, pensado para CPU, y se mencionan grafos NPU en formato `.bin`; MeloTTS emplea un `speaker_embedding.bin` y `config.json` para perfiles de acento y locutor a 44,1 kHz. La innovación técnica del conjunto no está en un entrenamiento propio, sino en la unificación de cinco pipelines TTS bajo un `manifest.json` que la app Android lee dinámicamente desde Hugging Face y descarga por resolución de rutas, con caché local en el almacenamiento seguro del dispositivo. No hay información sobre datasets, número de tokens, RLHF ni DPO, porque no se entrena ningún modelo en este repositorio.

## Capacidades

- Definición de voces personalizadas para cinco motores TTS distintos: Reverb-TTS, PocketTTS, Kokoro-82M, Piper TTS y MeloTTS.
- Clonación de voz zero-shot en Reverb-TTS a partir de 3-8 segundos de audio de referencia, con códigos del códec Higgs Audio v2 y transcripción.
- Condicionamiento por prompt de voz en PocketTTS con muestras de 5-10 segundos y configuración de idioma `fr-FR` o `en-US`.
- Transferencia de estilo en Kokoro-82M mediante vectores de estilo float32 extraídos con StyleTTS2.
- Perfiles de acento y locutor en MeloTTS a 44,1 kHz.
- Modelos VITS en ONNX para inferencia en CPU con Piper, con mención de grafos NPU.
- Distribución dinámica vía `manifest.json` y descarga bajo demanda desde Hugging Face con caché local en Android.
- Soporte de síntesis en francés e inglés según los perfiles incluidos.
- No incluye tool calling, razonamiento multi-paso ni capacidades de agente: es un repositorio de artefactos de voz, no un modelo generativo de texto.

## Casos de uso

- Aplicaciones Android de lectura en voz alta: la app SherpaOnnxTts descarga perfiles de Kokoro o PocketTTS desde `manifest.json` y sintetiza texto en francés o inglés con la voz elegida por el usuario, aprovechando el NPU Hexagon del Snapdragon 8 Elite.
- Clonación de voz personal en dispositivos móviles: con Reverb-TTS, el usuario graba 3-8 segundos de su voz y el repositorio almacena el `reference.wav`, la transcripción y los códigos del códec para reproducir esa voz en futuras síntesis.
- Narración de audiolibros y contenido largo: los perfiles `fr_narrateur`, `en_storyteller` y `en_cinematic` están pensados para voces narrativas estables, adecuadas para lectura de textos extensos con un timbre consistente.
- Localización de contenido entre francés e inglés: los pares de perfiles `fr-FR`/`en-US` permiten mantener una misma identidad de voz en ambos idiomas en aplicaciones de doblaje o subtitulado hablado.
- Integración en pipelines de accesibilidad: Piper TTS en ONNX permite síntesis en CPU sin GPU dedicada, útil para lectores de pantalla y asistentes de accesibilidad en dispositivos de gama media.
- Prototipado de asistentes conversacionales con voz: los perfiles de Kokoro y MeloTTS sirven para generar respuestas habladas en demos de asistentes, con vectores de estilo y embeddings de locutor listos para cargar.
- Personalización de marca: una empresa puede añadir un perfil de voz propio siguiendo la estructura documentada (WAV de referencia, `config.json` o `style.bin`) y publicarlo en su propio fork del repositorio para que la app lo consuma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MOS, latencia, RTF ni comparativas de calidad entre motores.

## Requisitos de hardware

- Plataforma objetivo declarada: Samsung Galaxy S25 Ultra con Qualcomm Snapdragon 8 Elite y NPU Hexagon V79, sobre la que se optimiza la app SherpaOnnxTts.
- VRAM estimada: no disponible; al tratarse de artefactos de voz (0,1 GB de repositorio) y motores de 82M-100M parámetros, la huella es reducida, pero no se publican cifras de memoria.
- GPU recomendadas: no disponibles. El diseño apunta a inferencia en NPU móvil y CPU (Piper en ONNX), no a GPU de escritorio.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño de los motores citados (Kokoro-82M, PocketTTS 100M), aunque no se confirma en la documentación.
- Opciones de despliegue: LiteRT y Sherpa-ONNX en Android; ONNX Runtime para Piper; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | pruvost/custom-tts-voices | Kokoro-82M (repo original) | Piper TTS (repo oficial) |
|---|---|---|---|
| Tipo | Repositorio de perfiles de voz multi-motor | Modelo TTS StyleTTS2 | Modelo TTS VITS en ONNX |
| Parámetros | No aplica (agrega motores de 82M-100M) | 82M | No disponible |
| Frecuencia de muestreo | 22,05-44,1 kHz según motor | 24 kHz | 22,05 kHz |
| Idiomas | Francés e inglés (perfiles incluidos) | Multilingüe según voces | Multilingüe según voces |
| Licencia | Apache 2.0 | Apache 2.0 (según repo original) | MIT (según repo original) |
| Enfoque | Distribución de voces para app Android | Síntesis con vectores de estilo | Síntesis en CPU con ONNX |
| Disponibilidad | Hugging Face, 0 descargas | Hugging Face, ampliamente usado | Hugging Face y GitHub |

La comparación es estructural: este repositorio no compite con los motores TTS, sino que los empaqueta. No se dispone de datos de rendimiento comparables entre ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no contiene pesos de síntesis completos ni código de inferencia; solo artefactos de condicionamiento y configuración.
- Cobertura lingüística limitada a los perfiles incluidos (francés e inglés); no se declara soporte de castellano ni de otros idiomas.
- Sin métricas de calidad: no hay MOS, latencia ni evaluaciones subjetivas que permitan juzgar la fidelidad de las voces.
- Riesgo de sesgo y representación: las voces incluidas son un conjunto reducido y no documentado en cuanto a diversidad de hablantes, género o acento.
- Riesgo de uso indebido en clonación de voz: Reverb-TTS permite clonación zero-shot con pocos segundos de audio; sin controles de consentimiento, puede facilitar suplantación de identidad. La licencia Apache 2.0 no impone restricciones éticas adicionales.
- Dependencia de la app SherpaOnnxTts y de rutas concretas de Hugging Face; cambios en el `manifest.json` o en la estructura de directorios pueden romper la integración.
- Fecha de creación declarada en 2026 y ausencia de descargas o likes: no hay evidencia de uso en producción ni de mantenimiento continuado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero cada motor subyacente (Kokoro, Piper, MeloTTS, Reverb-TTS, PocketTTS) puede tener su propia licencia que debe verificarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pruvost/custom-tts-voices
- Manifest remoto consumido por la app: https://huggingface.co/pruvost/custom-tts-voices/raw/main/manifest.json
- Resolución de ficheros: https://huggingface.co/pruvost/custom-tts-voices/resolve/main/
- Sherpa-ONNX: https://github.com/k2-fsa/sherpa-onnx
- LiteRT (Google): https://ai.google.dev/edge/litert
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Piper TTS: https://github.com/rhasspy/piper
- MeloTTS: https://github.com/myshell-ai/MeloTTS
- No se han encontrado en la información proporcionada enlaces a papers, blogs o demos específicos de Reverb-TTS ni de PocketTTS.
