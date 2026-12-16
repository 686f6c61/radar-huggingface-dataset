# rigstudio/whisper

## Resumen

`rigstudio/whisper` es un repositorio de espejo que redistribuye dos conversiones a formato ggml del modelo Whisper de OpenAI, empaquetadas para su uso con `whisper.cpp`. El autor, rigstudio, es el desarrollador de la aplicación Editrig (editrig.app), que emplea estos ficheros para generar subtítulos y transcripción de voz. La model card indica explícitamente que no se ha entrenado ni modificado ningún peso: son copias literales de `ggerganov/whisper.cpp` en la revisión `5359861c739e955e79d9a303bcbc70fb988958b1`.

El paquete incluye dos variantes: `ggml-base.bin` (Whisper Base multilingüe, 147.951.465 bytes, aproximadamente 148 MB) y `ggml-large-v3-turbo-q5_0.bin` (Whisper Large v3 Turbo multilingüe cuantizado en q5_0, 574.041.195 bytes, aproximadamente 574 MB). Ambos están orientados a reconocimiento automático del habla (ASR) y su relevancia radica en que ofrecen una distribución ligera y verificable (con hashes SHA-256 publicados) de pesos Whisper listos para ejecutarse en CPU o GPU con `whisper.cpp`, sin dependencias de Python.

La licencia es MIT tanto para las conversiones ggml (autores de whisper.cpp) como para los pesos originales (OpenAI), lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | No disponible en la informacion proporcionada (variantes Base y Large v3 Turbo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | q5_0 para Large v3 Turbo; sin cuantizar para Base |
| Idiomas soportados | Multilingue (sin listado explicito en la informacion proporcionada) |
| Licencia | MIT |
| Formato de pesos | ggml (`.bin`) |

## Arquitectura y entrenamiento

Whisper es un modelo de reconocimiento automático del habla con arquitectura transformer encoder-decoder. El codificador procesa espectrogramas log-Mel de ventanas de audio de 30 segundos y el decodificador genera tokens de texto, con soporte para detección de idioma, transcripción y traducción. La variante Large v3 Turbo reduce el número de capas del decodificador respecto a Large v3 para acelerar la inferencia manteniendo calidad cercana.

Los pesos redistribuidos aquí son conversiones a ggml del proyecto `ggerganov/whisper.cpp`, realizadas por los autores de whisper.cpp, no por rigstudio. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original, número de tokens de audio ni si hubo ajuste por RLHF o DPO; esos datos corresponden a la documentación de OpenAI sobre Whisper y no aparecen en la model card de este repositorio.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en modo multilingüe.
- Detección automática de idioma en la entrada de audio.
- Traducción de audio a texto en inglés (capacidad estándar de Whisper).
- Ejecución mediante `whisper.cpp`, con soporte para CPU y GPU sin dependencias de Python.
- Dos perfiles de calidad/recursos: Base (ligero, ~148 MB) y Large v3 Turbo q5_0 (~574 MB).
- Integración en aplicaciones de subtitulado y entrada de voz (caso de uso declarado por Editrig).
- No se documenta soporte de tool calling, agentes, visión ni audio distinto de ASR.

## Casos de uso

- Subtitulado automático de vídeo en Editrig: la aplicación usa estos ficheros con `whisper.cpp` para generar subtítulos; la variante Base sirve para previsualización rápida y Large v3 Turbo q5_0 para subtítulos finales de mayor calidad.
- Transcripción de reuniones y notas de voz en local: el formato ggml permite ejecutar la transcripción en el dispositivo del usuario sin enviar audio a la nube, con la variante Base en equipos modestos y Large v3 Turbo en equipos con más recursos.
- Dictado por voz en editores de texto: la latencia baja de `whisper.cpp` con modelos cuantizados permite convertir voz en texto en tiempo casi real dentro de una aplicación de escritorio.
- Generación de subtítulos para archivos de vídeo en lote: el modelo Base (~148 MB) permite procesar grandes volúmenes de clips en CPU en pipelines automatizados.
- Investigación y evaluación de ASR: los hashes SHA-256 publicados permiten reproducir experimentos con pesos verificables y comparar Base frente a Large v3 Turbo q5_0 en el mismo entorno `whisper.cpp`.
- Integración en aplicaciones móviles o embebidas: el tamaño reducido de Base y la ausencia de dependencias Python facilitan su empaquetado en apps de escritorio o dispositivos con recursos limitados.
- Traducción de audio a inglés: Whisper puede transcribir y traducir audio en otros idiomas a inglés, útil para generar subtítulos en inglés de contenido en castellano u otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Base (~148 MB de pesos) puede ejecutarse en CPU con menos de 1 GB de RAM; Large v3 Turbo q5_0 (~574 MB de pesos) requiere aproximadamente 1-2 GB de memoria en CPU o VRAM en GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Large v3 Turbo q5_0; no se especifican modelos concretos en la información proporcionada.
- Cabe en GPU de consumo: sí, ambas variantes caben en GPUs de gama de entrada y media (por ejemplo, cualquier GPU con 2 GB o más de VRAM); Base funciona incluso solo en CPU.
- Opciones de despliegue: `whisper.cpp` (librería declarada), con soporte de ejecución en CPU y GPU; no se documentan otras opciones como vLLM, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| rigstudio/whisper (Base) | No disponible (~148 MB en ggml) | Ventanas de 30 s (Whisper) | MIT | ggml | Hugging Face |
| rigstudio/whisper (Large v3 Turbo q5_0) | No disponible (~574 MB en ggml) | Ventanas de 30 s (Whisper) | MIT | ggml | Hugging Face |
| ggerganov/whisper.cpp (origen) | Mismos pesos | Ventanas de 30 s (Whisper) | MIT | ggml | GitHub |
| OpenAI Whisper (original) | No disponible | Ventanas de 30 s | MIT | PyTorch (.pt) | OpenAI / Hugging Face |

La diferencia principal frente al repositorio original de whisper.cpp es que este repositorio aísla únicamente dos ficheros concretos con hashes verificables, pensados para la aplicación Editrig. Frente a los pesos originales de OpenAI, el formato ggml de whisper.cpp está optimizado para inferencia en CPU y dispositivos sin Python.

## Limitaciones y advertencias

- No es un modelo entrenado por rigstudio: son copias sin modificar de `ggerganov/whisper.cpp`; cualquier limitación de Whisper aplica igualmente.
- Riesgo de alucinación en ASR: Whisper puede generar texto plausible en segmentos con silencio, ruido o audio de baja calidad.
- La model card no lista los idiomas soportados de forma explícita; aunque Whisper es multilingüe, la cobertura y calidad por idioma no se detalla en la información proporcionada.
- La variante Large v3 Turbo está cuantizada en q5_0, lo que puede introducir una ligera pérdida de precisión frente a los pesos en punto flotante originales.
- No se documentan restricciones de licencia para uso comercial: MIT permite uso comercial, pero conviene conservar los ficheros de licencia incluidos (`licenses/whisper.cpp-MIT.txt` y `licenses/openai-whisper-MIT.txt`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento continuado más allá de la actualización registrada.
- Para producción conviene verificar los hashes SHA-256 publicados antes de desplegar los ficheros.

## Enlaces

- Hugging Face: https://huggingface.co/rigstudio/whisper
- Repositorio origen de los ficheros: https://github.com/ggerganov/whisper.cpp (revisión `5359861c739e955e79d9a303bcbc70fb988958b1`)
- Aplicación del autor: https://editrig.app
- Pesos originales de OpenAI Whisper: no disponible en la información proporcionada.
