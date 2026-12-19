# the-iron-ryan/deadlock-voice-chat

## Resumen

Deadlock Voice Chat es una colección de voces sintéticas ajustadas (fine-tuned) sobre GPT-SoVITS, un sistema de texto a voz (TTS) de dos etapas que combina un modelo GPT autorregresivo para predecir tokens acústicos con un modelo SoVITS (variational inference con normalizing flows) para generar el audio final. El repositorio, publicado por el usuario the-iron-ryan, contiene 45 voces distintas correspondientes a los héroes del juego Deadlock de Valve, cada una en su propia carpeta con los dos ficheros de pesos (`gpt.ckpt` y `sovits.pth`) y un `delivery.json` que codifica la prosodia de las líneas originales.

El propósito del modelo es alimentar el mod homónimo Deadlock Voice Chat, que convierte el chat de texto escrito por el jugador en voz sintetizada con la voz del héroe seleccionado. Es un caso de uso muy específico: no es un TTS generalista, sino un conjunto de adaptaciones de voz para un videojuego concreto, con 14,8 GB de pesos totales en el repositorio.

La relevancia es acotada pero clara para desarrolladores de mods y entusiastas de TTS: demuestra cómo aplicar fine-tuning de GPT-SoVITS a voces de videojuego con pocos datos (las líneas de diálogo del propio juego) y cómo estructurar un repositorio multi-voz con versionado por tags de git. La model card está en estado de borrador y muchos apartados (método de entrenamiento, limitaciones, licencia, créditos) están sin completar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS (GPT autorregresivo para tokens acústicos + SoVITS con normalizing flows para audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por segmento, no modelo de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible (apartado "License" sin completar en la model card) |
| Formato de pesos | `gpt.ckpt` (checkpoint PyTorch) y `sovits.pth` (state dict PyTorch) por voz |
| Tamano del repositorio | 14,8 GB (45 voces) |
| Modelo base | lj1995/GPT-SoVITS |
| Pipeline | text-to-speech |
| Versiones publicadas | v1 (2026-12-11, 15 voces), v2 (2026-12-13, 45 voces) |

## Arquitectura y entrenamiento

El modelo base GPT-SoVITS es un sistema TTS de dos componentes: un modelo GPT que, dado un prompt de referencia y el texto de entrada, predice la secuencia de tokens semánticos/acústicos, y un modelo SoVITS que convierte esos tokens en waveform mediante un VAE con normalizing flows y un decoder. El fine-tuning se realiza por voz individual, de modo que cada héroe tiene su propio par `gpt.ckpt` + `sovits.pth`.

El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO (en TTS no es habitual). La model card indica explícitamente que el método de entrenamiento está "to fill in" y remite a la guía de desarrollo y notas de investigación del repositorio del mod. El único dato técnico adicional es `delivery.json`, que registra por línea "signos de puntuación y una puntuación de fuerza, sin palabras", es decir, metadatos prosódicos extraídos de las líneas originales del juego para condicionar la entrega de la voz.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés para 45 voces de héroes de Deadlock.
- Condicionamiento prosódico por línea mediante `delivery.json` (puntuación y puntuación de fuerza).
- Voces diferenciadas por personaje, incluyendo dos voces para Sinclair (Henry y Savannah).
- Integración con el mod Deadlock Voice Chat para leer el chat escrito por el jugador en la voz del héroe.
- No soporta tool calling, agentes, razonamiento multi-paso ni visión: es un modelo TTS puro.
- No hay modo "thinking" ni capacidades de audio de entrada (no es speech-to-speech).

## Casos de uso

- Mod de chat por voz en Deadlock: el mod intercepta el chat de texto del jugador y lo sintetiza con la voz del héroe activo usando el par `gpt.ckpt`/`sovits.pth` correspondiente. Es el caso de uso principal y el único documentado por el autor.
- Descarga selectiva por héroe: el comando `uv run dlv-download --hero haze` permite obtener solo una voz (unos pocos cientos de MB) en lugar de los 14,8 GB completos, útil para pruebas o para usuarios con poco espacio.
- Investigación en fine-tuning de TTS con pocos datos: el repositorio sirve como ejemplo reproducible de adaptación de GPT-SoVITS a voces concretas a partir de líneas de diálogo de un videojuego.
- Prototipado de mods narrativos: desarrolladores de mods pueden reutilizar la estructura de carpetas y `delivery.json` para añadir voces nuevas o personajes propios.
- Doblaje amateur de contenido derivado: las voces pueden emplearse en vídeos o fan content del juego (sujeto a las restricciones legales no documentadas).
- Evaluación comparativa de prosodia: `delivery.json` permite estudiar cómo la puntuación y la fuerza condicionan la entrega de la voz sintetizada frente a la original.
- Integración en pipelines TTS locales: al ser pesos PyTorch de GPT-SoVITS, pueden cargarse con el runtime oficial de GPT-SoVITS en lugar de a través del mod.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia general de GPT-SoVITS, la inferencia de una voz suele requerir entre 2 y 4 GB de VRAM en fp16, pero el repositorio no lo especifica.
- GPU recomendadas: no disponible. GPT-SoVITS es un modelo pequeño y suele ejecutarse en GPUs consumer; el autor no indica modelos concretos.
- Cabe en GPU consumer: previsiblemente sí (GPT-SoVITS está diseñado para GPUs de gama media), pero no está confirmado en la información proporcionada.
- Opciones de despliegue: el mod Deadlock Voice Chat (comandos `uv run dlv-download`), y el runtime oficial de GPT-SoVITS. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.
- Almacenamiento: 14,8 GB para el conjunto completo de 45 voces; una sola voz ocupa una fracción de ese total.

## Comparativa con modelos similares

| Modelo | Tipo | Voces / idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Deadlock Voice Chat (este) | Fine-tune de GPT-SoVITS | 45 voces, solo inglés | no disponible | Hugging Face + mod en GitHub |
| GPT-SoVITS (lj1995) | Modelo base TTS | Multi-voz, multilingüe | no disponible en esta ficha | Hugging Face |
| XTTS-v2 (Coqui) | TTS con clonación de voz | Multilingüe | Coqui Public Model License (no comercial) | Hugging Face |
| Bark (Suno) | TTS generativo | Multilingüe | MIT | Hugging Face |

La comparativa es aproximada: este repositorio no es un modelo generalista sino un conjunto de adaptaciones de voz para un juego concreto, por lo que la comparación directa con TTS generalistas solo es válida en términos de arquitectura base (GPT-SoVITS) y no de capacidades. No hay datos de benchmarks que permitan comparar calidad de audio.

## Limitaciones y advertencias

- Licencia sin especificar: el apartado "License" de la model card está sin completar, por lo que no se puede confirmar si el uso comercial está permitido.
- Créditos y aspectos legales sin completar: el autor indica "not affiliated with Valve; voice actor credits; intended use" como pendiente, lo que deja sin resolver los derechos sobre las voces de los actores originales y el uso permitido.
- Model card incompleta: método de entrenamiento, limitaciones y créditos están marcados como "to fill in".
- Solo inglés: el modelo está etiquetado únicamente con `en`.
- Requiere una copia legítima de Deadlock: el repositorio no incluye audio del juego.
- Riesgo de uso indebido: al ser voces clonadas de personajes de un videojuego, su uso fuera del mod puede plantear problemas de derechos de imagen/voz.
- Sin datos de calidad objetiva: no hay benchmarks ni métricas de MOS publicadas.
- Estado "work in progress": el propio autor advierte que la página está en borrador y que los métodos pueden cambiar.
- Riesgo de alucinación no aplica en el sentido habitual (es TTS), pero sí existe riesgo de artefactos acústicos propios de GPT-SoVITS en textos fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/the-iron-ryan/deadlock-voice-chat
- Repositorio del mod: https://github.com/the-iron-ryan/deadlock-voice-chat
- Guía de desarrollo: https://github.com/the-iron-ryan/deadlock-voice-chat/blob/master/docs/development.md
- Notas de investigación: https://github.com/the-iron-ryan/deadlock-voice-chat/blob/master/docs/research.md
- Modelo base GPT-SoVITS: https://huggingface.co/lj1995/GPT-SoVITS
