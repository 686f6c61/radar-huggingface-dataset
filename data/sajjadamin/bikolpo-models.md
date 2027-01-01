# sajjadamin/bikolpo-models

## Resumen

Bikolpo Offline Models es un repositorio de paquetes de modelos ligeros empaquetados para su uso sin conexión en la aplicación de teclado para Android Bikolpo (`com.sajjadamin.bikolpo`). Lo mantiene el usuario `sajjadamin` y agrupa tres componentes: detección de actividad de voz (VAD) basada en Silero, reconocimiento automático de voz (ASR) offline para varios idiomas y restauración de puntuación y mayúsculas multilingüe en formato ONNX.

El valor técnico del repositorio no está en un modelo nuevo ni entrenado desde cero, sino en la distribución cuantizada y comprimida de modelos de terceros (TinyASR de Telegram Messenger, Silero VAD y `punct_cap_seg_47_language` de 1-800-BAD-CODE) para su inclusión en un teclado móvil offline. Los paquetes cubren bangla, inglés, árabe, hindi, maratí y urdú en ASR, además de un modelo de puntuación de 47 idiomas en INT8.

Es relevante porque ofrece una referencia práctica de despliegue edge/offline: modelos ONNX muy pequeños, tokenizador SentencePiece Unigram de 64k y paquetes `.tzf.gz` versionados, con licencia Apache-2.0 y tamaño total del repositorio de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos ONNX heterogéneos: Silero VAD, ASR TinyASR (familia no detallada) y restaurador de puntuación tipo transformer (arquitectura exacta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (modelo de puntuación `punct_47lang_int8.onnx`); tipo de cuantización de los paquetes ASR no disponible |
| Idiomas soportados | ASR: bangla, inglés, ruso, ucraniano, árabe, hindi, urdú y maratí (según los paquetes `bn`, `en-ru-uk`, `ar`, `hi-mr-ur`); puntuación: 47 idiomas |
| Licencia | Apache-2.0 (componentes upstream con Apache-2.0 y MIT) |
| Formato de pesos | ONNX (`.onnx.gz`), paquetes ASR propietarios `.tzf.gz`, tokenizador SentencePiece `.model.gz` |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio. Los componentes proceden de proyectos upstream: TinyASR para reconocimiento de voz offline y Silero VAD para detección de actividad de voz, ambos de Telegram Messenger y liberados bajo Apache-2.0 / MIT. La restauración de puntuación y mayúsculas proviene de `1-800-BAD-CODE/punct_cap_seg_47_language` (Apache-2.0), con la distribución cuantizada en INT8 procedente de `kawshikbuet17/bangla-punctuation-restoration-models`.

No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas concretas. La única innovación de despliegue destacable es el empaquetado: compresión gzip de pesos ONNX, cuantización INT8 del modelo de puntuación y uso de SentencePiece Unigram con vocabulario de 64k, todo orientado a ejecución offline en Android.

## Capacidades

- Detección de actividad de voz (VAD) con Silero VAD compartido entre todos los idiomas.
- Reconocimiento automático de voz offline para bangla, inglés, ruso, ucraniano, árabe, hindi, urdú y maratí.
- Restauración de puntuación y capitalización en 47 idiomas mediante un modelo ONNX INT8.
- Tokenización mediante SentencePiece Unigram con vocabulario de 64k.
- Ejecución completamente offline en dispositivos Android.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a los idiomas cubiertos por los paquetes incluidos.

## Casos de uso

- Dictado por voz en teclados Android: el paquete VAD detecta inicio y fin de habla y el paquete ASR del idioma correspondiente transcribe localmente, sin enviar audio a servidores.
- Transcripción offline en condiciones de baja conectividad: los paquetes `.tzf.gz` y ONNX permiten transcribir audio en dispositivos sin red, útil para aplicaciones de notas o mensajería en zonas con cobertura limitada.
- Restauración de puntuación en transcripciones ASR: el modelo `punct_47lang_int8.onnx` añade signos y mayúsculas a salidas de ASR sin puntuar, mejorando la legibilidad antes de insertar el texto en un campo de entrada.
- Procesamiento previo de audio con VAD en pipelines móviles: Silero VAD permite segmentar grabaciones y descartar silencios antes de invocar el ASR, reduciendo consumo de CPU y batería.
- Corrección de texto en aplicaciones de mensajería: el modelo de puntuación de 47 idiomas puede aplicarse a texto introducido por teclado o por voz para normalizar capitalización y signos.
- Prototipado de reconocimiento de voz para idiomas de bajos recursos: los paquetes de bangla, hindi, urdú y maratí sirven como base para pruebas de ASR offline en esos idiomas dentro de entornos Android.
- Distribución empaquetada para aplicaciones: el formato `.tzf.gz` versionado permite gestionar actualizaciones de modelos por idioma en una app móvil sin recompilar el binario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño total del repositorio es de 0,2 GB, por lo que los modelos individuales son ligeros y aptos para memoria unificada de móviles y GPUs de gama baja.
- GPU recomendadas: no disponibles; el diseño está orientado a CPU/GPU integrada en Android mediante ONNX.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU de consumo (el repositorio completo ocupa 0,2 GB), aunque no hay especificaciones oficiales del autor.
- Opciones de despliegue: ONNX Runtime (Android y escritorio), integración en la app Bikolpo; soporte de vLLM, llama.cpp, Ollama o TGI no disponible (son modelos de voz, no LLM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bikolpo Offline Models | VAD + ASR + puntuación empaquetados | Bangla, inglés, ruso, ucraniano, árabe, hindi, urdú, maratí (ASR); 47 idiomas (puntuación) | ONNX, `.tzf.gz`, SentencePiece | Apache-2.0 | Hugging Face (repo sajjadamin/bikolpo-models) |
| TinyASR (TelegramMessenger) | ASR offline | No disponible en esta ficha | No disponible | Apache-2.0 / MIT | Hugging Face (upstream) |
| Silero VAD | VAD | Independiente de idioma | ONNX | MIT | Hugging Face (upstream) |
| `punct_cap_seg_47_language` (1-800-BAD-CODE) | Puntuación y capitalización | 47 idiomas | ONNX / modelo original | Apache-2.0 | Hugging Face (upstream) |

Bikolpo actúa como agregador y cuantizador de estos modelos upstream, no como alternativa independiente.

## Limitaciones y advertencias

- El repositorio no contiene modelos entrenados por el autor; es un espejo y empaquetado de modelos de terceros. Los créditos y licencias upstream deben respetarse (Apache-2.0 y MIT).
- No hay datos publicados de precisión (WER), latencia ni cobertura real de los paquetes ASR.
- Los paquetes ASR parecen cubrir únicamente los idiomas enumerados; el resto de idiomas no está soportado por los paquetes listados.
- El modelo de puntuación está cuantizado a INT8, lo que puede introducir una pérdida de precisión no cuantificada frente al modelo original.
- Riesgo de alucinación y errores de transcripción: no se documenta ninguna evaluación, por lo que no puede garantizarse calidad en producción.
- La arquitectura exacta de ASR y puntuación no está documentada en la model card.
- No se indica si los paquetes `.tzf.gz` son un formato propietario de la app Bikolpo; su interoperabilidad con otras herramientas no está confirmada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sajjadamin/bikolpo-models
- Repositorio de la aplicación Bikolpo para Android: https://github.com/sajjad-amin/bikolpo-keyboard-android
- TinyASR (TelegramMessenger): https://huggingface.co/TelegramMessenger/TinyASR
- Modelo de puntuación upstream: https://huggingface.co/1-800-BAD-CODE/punct_cap_seg_47_language
- Distribución cuantizada de puntuación: https://huggingface.co/kawshikbuet17/bangla-punctuation-restoration-models
