# twok/whisp-large-v3-turbo-ggml

## Resumen

whisp-large-v3-turbo-ggml es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario twok, distribuido en formato GGML cuantizado a q5_0 para su uso en whisper.cpp. Se construye como la media ponderada, peso a peso, de dos modelos públicos: Whisper large-v3-turbo de OpenAI y TheWhisper large-v3-turbo de TheStage AI, sin ningún entrenamiento adicional. El objetivo es reducir los errores de transcripción en inglés indio, otros acentos del inglés y hindi respecto al original de OpenAI, manteniendo el mismo tamaño y velocidad.

El archivo ocupa 574 MB (0,6 GB en el repositorio) y se compone de una única cuantización q5_0 lista para cargar con `whisper-cli`. Es el modelo de voz por defecto de whisp, una aplicación de dictado y notas de reuniones de código abierto para macOS. Su relevancia radica en que ofrece una mejora medible en acentos no estadounidenses y en el manejo de listas de nombres en el prompt sin aumentar el coste computacional ni el espacio en disco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), sin datos específicos de capas en la información disponible |
| Parámetros totales | No disponible (574 MB en q5_0; el tamaño de parámetros original no se detalla) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en tokens; ventana de audio estándar de 30 segundos |
| Tipos de cuantización | q5_0 (única versión publicada) |
| Idiomas soportados | Inglés (en) e hindi (hi); otros idiomas de Whisper permanecen en los pesos pero no han sido evaluados |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGML (`.bin`), compatible únicamente con whisper.cpp |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper de OpenAI, un transformer encoder-decoder diseñado para transcripción de audio en ventanas de 30 segundos. No se ha realizado ningún entrenamiento nuevo: cada peso es la media aritmética de los pesos correspondientes de Whisper large-v3-turbo (MIT, OpenAI) y TheWhisper large-v3-turbo (CC BY 4.0, TheStage AI, que es el mismo modelo tras un entrenamiento adicional). Los dos vocabularios difieren en 582 entradas; en esos casos se toma el valor de TheWhisper directamente, ya que promediar palabras distintas carece de sentido.

El proceso de creación es reproducible con el script `average.py` del repositorio whisp, que solo requiere numpy, y el workflow de GitHub Actions asociado documenta los archivos de entrada exactos. El resultado se almacena en cuantización q5_0 y se valida con el hash SHA-256 `839d87a8b9a60795f6ffeb06f778e30c626dd6665556edf64fc124d58db322df`.

## Capacidades

- Transcripción de voz a texto en inglés e hindi con detección automática de idioma (`-l auto`) o selección manual (`-l en`, `-l hi`).
- Mejora específica en inglés indio: reduce la tasa de palabras erróneas del 4,1 % al 3,1 % frente a Whisper large-v3-turbo.
- Mejora en acentos ingleses internacionales: del 19,0 % al 13,5 % de palabras erróneas.
- Mejora sustancial en hindi: del 34,1 % al 16,2 % de palabras erróneas con el idioma fijado en hindi.
- Soporte de listas de nombres mediante el parámetro `--prompt`, con mejor precisión (45 aciertos frente a 42) y mayor propensión a insertar nombres erróneos (10 frente a 1) que el modelo base.
- Compatible con whisper.cpp y aplicaciones construidas sobre él; no es cargable en Transformers ni en faster-whisper.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio más allá de la transcripción.

## Casos de uso

- Dictado en macOS: la aplicación whisp lo utiliza como modelo por defecto para transcribir dictados en tiempo real, aprovechando su tamaño reducido (574 MB) y su compatibilidad con Apple Silicon.
- Actas de reuniones: transcripción de grabaciones de reuniones en inglés con acentos internacionales, donde la reducción de errores en acentos no estadounidenses (del 19,0 % al 13,5 %) mejora la calidad del texto generado.
- Atención al cliente en India: transcripción de llamadas en inglés indio con una tasa de error del 3,1 %, adecuada para agentes que procesan conversaciones con nombres propios y terminología local.
- Subtitulado de contenido en hindi: generación de subtítulos con el idioma fijado en hindi, con la tasa de error reducida a la mitad respecto al modelo original de OpenAI.
- Integración en pipelines de transcripción offline: al ser un único archivo GGML de 574 MB ejecutable con `whisper-cli`, se puede desplegar en entornos sin GPU y sin dependencias de Python.
- Procesamiento de listas de nombres en dominios concretos: mediante `--prompt` se pueden indicar nombres de personas, productos o lugares para mejorar su transcripción en grabaciones de dominio específico.
- Aplicaciones de notas de voz en dispositivos con recursos limitados: su tamaño permite ejecutarlo en un MacBook Air M3 con 16 GB de RAM junto a otras aplicaciones.

## Benchmarks y rendimiento

Resultados del autor (palabras escritas incorrectamente, menor es mejor; todos los modelos en q5_0 con whisper.cpp, ventana de 30 segundos, en un MacBook Air M3 con 16 GB):

| Prueba | Whisper large-v3-turbo | Este modelo | TheWhisper |
|---|---|---|---|
| Inglés indio, 256 grabaciones | 4,1 % | 3,1 % | 3,0 % |
| Acentos ingleses internacionales, 240 grabaciones | 19,0 % | 13,5 % | 12,2 % |
| Hindi, 100 grabaciones, idioma fijado en hindi | 34,1 % | 16,2 % | 7,2 % |
| Nombres de una lista en el prompt, 49 pronunciados por voces sintéticas | 42 aciertos | 45 aciertos | 40 aciertos |
| Frases con un nombre de la lista insertado por error, 40 intentos | 1 | 10 | 18 |

Las grabaciones provienen de Monsoon en-IN, EdAcc y Monsoon hi-IN. El autor advierte que la mezcla al 50 % se eligió sobre estas mismas grabaciones, por lo que los resultados en datos propios serán algo inferiores.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el archivo q5_0 ocupa 574 MB, por lo que la huella de memoria es del orden de ese tamaño más el overhead de whisper.cpp.
- GPU recomendadas: no se especifican; el autor lo ejecuta en un MacBook Air M3 con 16 GB de memoria unificada, lo que indica que cabe en hardware de consumo.
- Opciones de despliegue: whisper.cpp y aplicaciones basadas en él (como whisp). No es compatible con vLLM, TGI, Ollama, Transformers ni faster-whisper.
- Latencia y throughput: no disponibles de forma explícita; el autor afirma que mantiene el mismo tamaño y velocidad que Whisper large-v3-turbo.

## Comparativa con modelos similares

| Modelo | Tamaño (q5_0) | Contexto de audio | Inglés indio (error) | Acentos (error) | Hindi (error) | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Whisper large-v3-turbo | Mismo | 30 s | 4,1 % | 19,0 % | 34,1 % | MIT | GGML / original |
| TheWhisper large-v3-turbo | Mismo | 30 s | 3,0 % | 12,2 % | 7,2 % | CC BY 4.0 | GGML / original |
| Este modelo | 574 MB | 30 s | 3,1 % | 13,5 % | 16,2 % | CC BY 4.0 | GGML |

Según el autor, TheWhisper es mejor para hindi y ligeramente mejor para acentos, mientras que este modelo está pensado para usuarios que hablan principalmente inglés y pasan listas de nombres en el prompt, ya que TheWhisper inserta nombres no pronunciados con más frecuencia y transcribe todas las muletillas.

## Limitaciones y advertencias

- Nombres en el prompt: una palabra común que coincida con un nombre de la lista puede recibir mayúscula o ser sustituida por el nombre.
- Nombres indios, comida y lugares: sin mejora respecto a Whisper large-v3-turbo (65 % de aciertos frente a 68 % en una prueba con voces sintéticas).
- Mezcla hindi-inglés: el idioma debe elegirse por frase, no por grabación; palabras inglesas dentro de hindi pueden salir en devanagari y ocasionalmente una palabra mezcla ambos alfabetos.
- Silencios: como otros modelos Whisper, puede escribir "Thank you." cuando nadie habla; se recomienda anteponer un detector de voz.
- Ventanas cortas: con un `--audio-ctx` pequeño en whisper.cpp estándar el modelo se repite; whisp aplica un parche a whisper.cpp para evitarlo.
- Otros idiomas: no probados; se desconoce si el promedio los ha mejorado o empeorado.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria; hay que acreditar a TheStage AI y a OpenAI según las condiciones de sus respectivas licencias.
- Ni OpenAI ni TheStage AI han creado ni respaldan este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twok/whisp-large-v3-turbo-ggml
- Whisper large-v3-turbo (OpenAI): https://huggingface.co/openai/whisper-large-v3-turbo
- TheWhisper large-v3-turbo (TheStage AI): https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Conversión de TheWhisper para whisper.cpp (cstr): https://huggingface.co/cstr/thewhisper-large-v3-turbo-GGML
- Conversión oficial de Whisper para whisper.cpp: https://huggingface.co/ggerganov/whisper.cpp
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Aplicación whisp: https://github.com/twok020101/whisp
- Script `average.py`: https://github.com/twok020101/whisp/blob/main/models/average.py
- Workflow de construcción: https://github.com/twok020101/whisp/blob/main/.github/workflows/speech-model.yml
- Documentación del modelo de voz en whisp: https://github.com/twok020101/whisp/blob/main/docs/speech-model.md
- Dataset Monsoon en-IN: https://huggingface.co/datasets/VoiceArena/MonsoonASR-Open-ASR-leaderboard-en-IN
- Dataset EdAcc: https://huggingface.co/datasets/edinburghcstr/edacc
- Dataset Monsoon hi-IN: https://huggingface.co/datasets/VoiceArena/MonsoonASR-Open-ASR-leaderboard-hi-IN
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
