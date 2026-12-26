# turbomrr/avatar-models-v1

## Resumen

`turbomrr/avatar-models-v1` es un repositorio agregado publicado por el usuario turbomrr que reúne copias idénticas a nivel de byte de los ficheros que la aplicación de escritorio TurboMRR descarga para su función "Your avatar". No es un modelo entrenado por el autor, sino un bundle de componentes de terceros organizado por carpetas (`componente/ruta`) que cubre la cadena completa de un avatar hablante: detección de puntos faciales, generación de cara parlante, VAE, síntesis de voz y transcripción de audio.

El repositorio ocupa 8,3 GB y se sirve con la librería `diffusers` en formato `safetensors`. Su interés práctico está en que fija versiones exactas (con commit) de cada componente upstream, lo que permite reproducir el pipeline de la aplicación sin depender de que los repos originales mantengan esas revisiones. La licencia no es única: cada archivo conserva la licencia de su upstream (Apache-2.0, MIT), y el autor no declara una licencia propia para el conjunto.

Es relevante ahora porque los pipelines de avatares en tiempo real combinan varios modelos pequeños de distinta naturaleza (visión, difusión/generación, ASR y TTS) y la reproducibilidad de esas combinaciones es un problema real de ingeniería: este repositorio actúa como lockfile de pesos más que como modelo individual.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio agregado; los componentes incluyen modelos de detección facial MediaPipe, MuseTalk para talking-head, VAE de difusión, TTS Qwen3-TTS y ASR Whisper) |
| Parametros totales | no disponible (el repositorio contiene varios modelos; tamaños declarados por nombre: Qwen3-TTS 1.7B y 0.6B, Whisper Tiny, MuseTalk, VAE SD) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (denominación de los repos `tts_large` y `tts_small`, `mlx-community/Qwen3-TTS-12Hz-*-Base-8bit`); no disponible para el resto |
| Idiomas soportados | no disponible |
| Licencia | no disponible como conjunto; por componente: Apache-2.0 (face_landmarker, tts_large, tts_small, whisper_tiny), MIT (musetalk, musetalk_src, sd_vae) |
| Formato de pesos | safetensors (repo alojado con librería diffusers); tamaño del repo 8,3 GB |

## Arquitectura y entrenamiento

No se trata de un modelo único con un entrenamiento propio, sino de un contenedor de componentes. La model card enumera siete entradas con su repositorio upstream y su commit concreto: `litert-community/MediaPipe-FaceLandmarker` (commit `cfb66f44...`), `TMElyralab/MuseTalk` (commit `b32b9e5e...`), una segunda copia de `TMElyralab/MuseTalk` bajo `musetalk_src` (commit `69963839...`), `stabilityai/sd-vae-ft-mse` (commit `31f26fde...`), `mlx-community/Qwen3-TTS-12Hz-1.7B-Base-8bit` (commit `e7dd0585...`), `mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit` (commit `50f45ef0...`) y `openai/whisper-tiny` (commit `169d4a43...`).

La model card indica que MuseTalk 1.5 se entrenó con el dataset HDTF (licencia CC BY 4.0) y cita el trabajo de Zhang et al., "Flow-guided One-shot Talking Face Generation with a High-resolution Audio-visual Dataset" (HDTF), CVPR 2021. No se proporcionan datos de entrenamiento del resto de componentes, ni número de tokens, ni si hubo RLHF o DPO. Tampoco hay innovaciones técnicas declaradas por el autor del repositorio; la contribución es la fijación de versiones y el empaquetado con la disposición `<component>/<path>`.

## Capacidades

- Detección de puntos faciales mediante el modelo MediaPipe Face Landmarker, adecuado para localizar la cara y sus gestos en vídeo.
- Generación de cara parlante (talking-head) con MuseTalk a partir de audio y una imagen o vídeo de referencia.
- Decodificación de imagen con el VAE `sd-vae-ft-mse` de Stability AI.
- Síntesis de voz (TTS) con dos variantes de Qwen3-TTS a 12 Hz en cuantización 8-bit: 1,7B y 0,6B parámetros.
- Reconocimiento automático de voz con Whisper Tiny de OpenAI.
- Hay dos copias de MuseTalk (una de ellas como código fuente en `musetalk_src`), lo que sugiere que el pipeline incluye tanto los pesos como su implementación.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Reproducción del pipeline de avatar de TurboMRR: fijar las versiones exactas de MediaPipe, MuseTalk, VAE, Qwen3-TTS y Whisper permite reconstruir el comportamiento de la aplicación de escritorio sin depender de cambios en los repos upstream.
- Investigación en generación de caras parlantes: el bundle desplegable en `safetensors` y con `diffusers` sirve como entorno de partida reproducible para experimentar con MuseTalk 1.5 junto con el VAE y el detector facial.
- Evaluación comparada de TTS en local: las dos variantes de Qwen3-TTS (1,7B y 0,6B en 8-bit) permiten medir el compromiso entre calidad y coste de inferencia en una misma tubería.
- Prototipos de asistente con voz y transcripción: la combinación de Whisper Tiny (entrada de audio) con Qwen3-TTS (salida de voz) más el generador de cara cubre un ciclo completo de conversación hablada.
- Archivado y auditoría de licencias: al documentar la licencia por componente y el commit exacto, el repositorio sirve como inventario de cumplimiento para productos derivados.
- Integración en una aplicación de escritorio offline: los componentes son modelos pequeños (Whisper Tiny, Qwen3-TTS 0,6B y 1,7B en 8-bit) pensados para ejecutarse en local, lo que encaja con casos de uso sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia, el repositorio completo ocupa 8,3 GB en disco, pero no se informa de la memoria necesaria por componente.
- GPU recomendadas: no disponible. La model card no indica GPU compatibles.
- Ejecución en GPU de consumo: no disponible. El uso de los ficheros `mlx-community` para Qwen3-TTS sugiere ejecución en Apple Silicon (MLX), pero ello no está confirmado por el autor.
- Opciones de despliegue: el repositorio se publica bajo la librería `diffusers` y formato `safetensors`; no se lista compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo / repositorio | Tipo | Licencia | Disponibilidad |
|---|---|---|---|
| `turbomrr/avatar-models-v1` | Bundle de componentes de avatar (MediaPipe, MuseTalk, VAE, Qwen3-TTS, Whisper Tiny), 8,3 GB, safetensors | No disponible como conjunto; por componente Apache-2.0 y MIT | Hugging Face, 0 descargas, 0 likes |
| `TMElyralab/MuseTalk` | Generador de cara parlante (componente individual) | MIT | Upstream de referencia |
| `stabilityai/sd-vae-ft-mse` | VAE de decodificación de imagen | MIT | Upstream de referencia |
| `openai/whisper-tiny` | Reconocimiento automático de voz | Apache-2.0 | Upstream de referencia |
| `mlx-community/Qwen3-TTS-12Hz-1.7B-Base-8bit` | TTS 1,7B en 8-bit para MLX | Apache-2.0 | Upstream de referencia |

No hay datos de rendimiento comparado disponibles; por tanto, la comparativa se limita a licencia, empaquetado y disponibilidad.

## Limitaciones y advertencias

- El modelo card no declara pipeline, idiomas ni licencia propia del conjunto; cada componente conserva su licencia upstream (Apache-2.0 o MIT), por lo que el uso comercial debe revisarse componente a componente.
- MuseTalk 1.5 se entrenó con HDTF, que requiere atribución bajo CC BY 4.0 según la propia model card.
- Existen dos copias de MuseTalk en commits distintos (`b32b9e5e` y `69963839`), lo que puede complicar la trazabilidad de qué versión se usa en tiempo de ejecución.
- Al tratarse de copias idénticas de pesos de terceros, el repositorio no aporta mejoras propias de calidad ni control sobre sesgos; los riesgos de sesgo y alucinación (en la generación de voz y en el ASR) coinciden con los de cada modelo upstream.
- No hay información sobre rendimiento, latencia ni requisitos de VRAM; no es posible garantizar su ejecución en un hardware concreto sin pruebas.
- Riesgo de generación de contenido sintético falso (deepfakes) por la combinación de TTS y cara parlante; en uso en producción debe evaluarse la adecuación a la normativa aplicable sobre contenido generado.
- El repositorio no declara un proceso de mantenimiento: los enlaces a versiones upstream fijas no se actualizarán automáticamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turbomrr/avatar-models-v1
- Componentes upstream referenciados en la model card:
  - https://huggingface.co/litert-community/MediaPipe-FaceLandmarker
  - https://huggingface.co/TMElyralab/MuseTalk
  - https://huggingface.co/stabilityai/sd-vae-ft-mse
  - https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-1.7B-Base-8bit
  - https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit
  - https://huggingface.co/openai/whisper-tiny
- Referencia del dataset de entrenamiento de MuseTalk 1.5: Zhang et al., "Flow-guided One-shot Talking Face Generation with a High-resolution Audio-visual Dataset" (HDTF), CVPR 2021 (sin URL proporcionada en la información disponible).
