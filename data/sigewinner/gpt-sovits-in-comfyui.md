# sigewinner/GPT-sovits-in-ComfyUI

## Resumen

GPT-sovits-in-ComfyUI, publicado por el usuario sigewinner bajo el nombre de "GPT-SoVITS Studio for ComfyUI", es una integración no oficial de GPT-SoVITS (proyecto original de RVC-Boss y contribuidores) en forma de nodos modulares para ComfyUI. No es un modelo de pesos en sí: el repositorio incluye código Python y tres workflows editables (entrenamiento de voz, cover de canción y texto a voz) que conectan ComfyUI con el runtime nativo de GPT-SoVITS para Windows. No distribuye voces, audios ni pesos de modelo.

El paquete resuelve el problema de orquestar dentro de ComfyUI tres tareas de audio: clonación y entrenamiento de voz a partir de una grabación de un solo hablante, conversión de voz cantada (song cover) con separación vocal e instrumental, y síntesis de voz (TTS) a partir de un guion y una voz guardada. Es relevante para desarrolladores que ya trabajan con pipelines de ComfyUI y quieren incorporar TTS y conversión de voz sin montar un servidor TTS independiente.

El repositorio está etiquetado como text-to-speech y voice-conversion, con licencia MIT, 0 descargas y 1 like en el momento de la consulta. Los idiomas soportados no están declarados a nivel de repositorio; la model card menciona chino, inglés, chino + inglés y mandarín en el flujo de TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible a nivel de repositorio; integra el runtime GPT-SoVITS v2Pro (arquitectura del proyecto upstream GPT-SoVITS) |
| Parametros totales | No disponible (los pesos no se distribuyen en este repositorio) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; en TTS la referencia de audio admite 3 a 10 segundos (se usan los primeros 9 segundos si no hay transcripción) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles a nivel de repositorio; la model card cita chino, inglés, chino + inglés y mandarín |
| Licencia | MIT (código de la integración); el runtime externo, las herramientas y los pesos de `lj1995/GPT-SoVITS` tienen sus propios términos |
| Formato de pesos | No se distribuyen pesos; la integración referencia el snapshot fijado de `lj1995/GPT-SoVITS` y checkpoints GPT por personaje. Salida de audio en FLAC |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo propio: es una capa de nodos de ComfyUI que invoca el runtime nativo de GPT-SoVITS v2Pro para Windows (build portable 20250604, NVIDIA). El flujo de entrenamiento parte de una grabación de un solo hablante y un nombre de personaje; guarda la voz en `models/gpt_sovits/` sin sobrescribir personajes existentes. El modo por defecto es "Full training" y existe la opción "Review only" para inspeccionar la transcripción sin entrenar.

En la primera extracción de características, entrenamiento o conversión, el paquete comprueba los 14 archivos de la familia v2 en `ComfyUI/models/gpt_sovits/pretrained` (carpeta compartida con Anomalous_TTS). Si faltan, se copian desde la carpeta legacy o desde la instalación portable y, en su defecto, se descargan de un snapshot fijado de `lj1995/GPT-SoVITS`. No hay descargas al arrancar ni durante "Review only". El TTS selecciona por defecto el último checkpoint GPT del personaje y, si no existe, usa la base v2; la opción "Trained only" exige un par de entrenamiento completo.

## Capacidades

- Entrenamiento de voz a partir de una grabación de un solo hablante y guardado del personaje en `models/gpt_sovits/`.
- Síntesis de voz (TTS) a partir de un guion y una voz guardada, con salida en FLAC en `output/audio/gsv/tts`.
- Conversión de voz cantada (song cover) con separación vocal e instrumental y mezcla final en `output/audio/gsv/cover_*.flac`.
- Separación vocal que devuelve pistas AUDIO independientes para la instrumental y la voz.
- Referencia de audio opcional de 3 a 10 segundos con idioma de referencia y transcripción configurable; si la grabación supera los 9 segundos sin transcripción se usan los primeros 9 segundos.
- Soporte de grabaciones completas mediante los nodos nativos Load Audio y Trim Audio Duration (start_index 0 y duración 86400 para hasta 24 horas; duración 0 no es válida).
- Idiomas citados en la model card: chino, inglés, chino + inglés y mandarín (frontend ligero de pronunciación para mandarín).
- Integración con nodos nativos de audio y vídeo de ComfyUI (Load Video, Trim Video, Get Video Components) para procesar la banda sonora de un vídeo.
- No se declaran capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Clonación de voz para doblaje interno: grabar una locución de un solo hablante, ejecutar el workflow 01 Voice Training y reutilizar la voz guardada en el workflow 03 para generar locuciones de guiones nuevos en FLAC.
- Producción de covers musicales: cargar una canción, aplicar Vocal Separation, sustituir la rama vocal por la voz clonada y mezclar con la instrumental mediante Merge Audio; el resultado se guarda como `cover_*.flac`.
- Doblaje de vídeo dentro de ComfyUI: usar Load Video, Trim Video y Get Video Components para extraer el audio, separarlo y sustituir la voz manteniendo la instrumental.
- Generación de audiolibros o pódcast con una voz consistente: entrenar una voz una vez y generar capítulos por lotes con el nodo de TTS, ajustando el batch size a 1 en equipos con poca VRAM.
- Prototipado de asistentes de voz en pipelines de ComfyUI: el grafo de TTS usa directamente el runtime local de GPT-SoVITS, sin servidor TTS ni extensión Anomalous, lo que simplifica la integración en flujos de generación de contenido.
- Ajuste fino de etapas concretas: abrir el subgrafo de entrenamiento o conversión permite modificar etapas individuales (por ejemplo, extracción de características o conversión) sin rehacer el flujo completo.
- Revisión de transcripciones antes de entrenar: el modo "Review only" permite inspeccionar la transcripción del dataset sin lanzar el entrenamiento, útil para validar la calidad de la grabación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas objetivas (MOS, WER, similitud de hablante) ni comparativas numéricas con otros sistemas TTS.

## Requisitos de hardware

- Entorno: Windows con ComfyUI, PyTorch y un frontend que soporte subgrafos, nodos nativos de audio y nodos primitivos.
- Runtime obligatorio: build portable de GPT-SoVITS v2Pro para Windows (20250604, NVIDIA), con su runtime y herramientas juntos; se localiza mediante la variable de entorno `GSV_PORTABLE` o colocando la carpeta `GPT-SoVITS-v2pro-20250604-nvidia50` junto a la carpeta de ComfyUI.
- También se requiere el runtime separado de GPT-SoVITS, UVR y ASR.
- VRAM estimada: no disponible. La model card solo indica reducir el batch size a 1 en equipos con poca VRAM.
- GPU recomendadas: no disponible; el build referenciado es para NVIDIA.
- Despliegue: ComfyUI con el paquete en `ComfyUI/custom_nodes/ComfyUI_GSV_Studio` y dependencias instaladas con `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / proyecto | Tipo | Contexto / referencia de audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| GPT-SoVITS Studio for ComfyUI (este repositorio) | Integración de nodos ComfyUI para GPT-SoVITS | Referencia de 3 a 10 segundos (máx. 9 s sin transcripción) | MIT (código); runtime y pesos con términos propios | Hugging Face y GitHub (sigewinner/ComfyUI-GSV-Studio) |
| GPT-SoVITS (RVC-Boss) | Sistema TTS y conversión de voz upstream | No disponible en la información proporcionada | No disponible en la información proporcionada | GitHub (RVC-Boss/GPT-SoVITS) |
| Anomalous_TTS | Extensión de ComfyUI que comparte carpeta de pretrained | No disponible | No disponible en la información proporcionada | Mencionada en la model card |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos sistemas.

## Limitaciones y advertencias

- El repositorio no distribuye voces, audios ni pesos de modelo; el usuario debe aportar sus propias grabaciones y descargar el runtime y los archivos pretrained.
- Requiere Windows y el build portable de GPT-SoVITS v2Pro; no se documenta soporte para Linux o macOS.
- Depende de la variable de entorno `GSV_PORTABLE` o de una ubicación concreta de carpeta; si el runtime no se encuentra, los nodos fallan.
- Solo se puede tener una instalación del paquete en `custom_nodes`; se advierte de mantener una única copia.
- La duración 0 en Trim Audio Duration es inválida; para grabaciones completas hay que usar start_index 0 y duración 86400.
- En la conversión de voz cantada, los archivos de salida se escriben en `output/audio/gsv/` con patrón `cover_*.flac`; conviene revisar la mezcla antes de publicar.
- Riesgo de uso indebido de voces: la model card exige usar solo voces y grabaciones con permiso y cargar únicamente checkpoints de confianza.
- Los términos de los pesos de `lj1995/GPT-SoVITS`, el runtime externo, UVR, ASR y cualquier dataset o voz son independientes de la licencia MIT del código de integración.
- Los idiomas soportados no están declarados a nivel de repositorio; los datos disponibles citan chino, inglés, chino + inglés y mandarín, por lo que el soporte de castellano no está confirmado.
- No se han publicado benchmarks ni estimaciones de VRAM, latencia o throughput.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy baja y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/sigewinner/GPT-sovits-in-ComfyUI
- Repositorio fuente: https://github.com/sigewinner/ComfyUI-GSV-Studio
- Workflows de ejemplo: https://github.com/sigewinner/ComfyUI-GSV-Studio/tree/main/example_workflows
- Proyecto original GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
- Archivos pretrained: https://huggingface.co/lj1995/GPT-SoVITS
