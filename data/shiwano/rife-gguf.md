# shiwano/rife-gguf

## Resumen

RIFE 4.26 for imaging.cpp es una conversión a formato GGUF del modelo de interpolación de fotogramas de vídeo RIFE (Real-Time Intermediate Flow Estimation), desarrollado originalmente por Huang et al. (arXiv:2011.06294, ECCV 2022) y empaquetado por el usuario shiwano para su uso con el runtime imaging.cpp. No es un modelo de lenguaje: es una red neuronal de visión por computador especializada en generar fotogramas intermedios entre dos imágenes consecutivas, lo que permite duplicar la tasa de fotogramas de un vídeo manteniendo su duración.

El modelo base es hzwer/RIFE (concretamente la versión RIFEv4.26_0921) y contiene 6.199.328 parámetros en pesos completos. La conversión elimina tensores de entrenamiento, aplana las escalas residuales y reescribe las convoluciones transpuestas como convoluciones seguidas de PixelShuffle. Se distribuyen dos variantes: F32 (23,7 MiB, recomendada) y F16 (11,9 MiB, con pesos de convolución en F16 y sesgos/escalas en F32).

Su relevancia es práctica: permite ejecutar interpolación de fotogramas en local con un runtime ligero (imaging.cpp) sin depender de PyTorch, con ficheros de menos de 24 MiB y licencia MIT, lo que facilita integrarlo en pipelines de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RIFE 4.26 (IFNet, red convolucional de estimación de flujo óptico intermedio) |
| Parametros totales | 6.199.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | F32 y F16 (dos ficheros GGUF) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | GGUF (ggml), compatible con imaging.cpp |

## Arquitectura y entrenamiento

RIFE (Real-Time Intermediate Flow Estimation) es una red convolucional que estima el flujo óptico intermedio entre dos fotogramas y sintetiza el fotograma central mediante warping bidireccional. La versión 4.26 corresponde al checkpoint RIFEv4.26_0921 publicado por hzwer en el repositorio Practical-RIFE. La conversión a GGUF elimina los tensores usados solo en entrenamiento, aplana las escalas residuales y transforma las convoluciones transpuestas en convoluciones seguidas de PixelShuffle, de modo que el runtime imaging.cpp pueda ejecutar la inferencia sin dependencias de PyTorch.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens (no aplica), ni sobre si hubo etapas de refinamiento con datos sintéticos o reales. La referencia técnica es el artículo de Huang et al. (ECCV 2022), que describe el método de estimación de flujo intermedio en tiempo real.

## Capacidades

- Interpolación de fotogramas entre dos imágenes del mismo tamaño, generando el punto medio RGB8 en `image.png`.
- Interpolación de vídeo a tasa de fotogramas constante: duplica la tasa de fotogramas manteniendo la duración, con salida en FFV1 silencioso (`video.avi`).
- Soporte de corte por fotograma (`--cut N`) para omitir la interpolación antes del fotograma fuente N (indexado desde cero).
- Procesamiento por lotes de pares de imágenes mediante la CLI de imaging.cpp.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para interpolación de vídeo.
- Requiere FFmpeg y ffprobe para el modo vídeo.

## Casos de uso

- Duplicación de tasa de fotogramas en postproducción: convertir material grabado a 30 fps en 60 fps sin cambiar la duración, usando `imaging-cli -m rife-f32.gguf -i input.mp4 -o output/video`. El modelo es adecuado porque está diseñado específicamente para estimar el fotograma intermedio con flujo óptico.
- Restauración de vídeo de archivo: interpolar fotogramas en grabaciones antiguas de baja tasa para mejorar la percepción de fluidez antes de reescalado o estabilización.
- Generación de cámara lenta: interpolar entre fotogramas para obtener vídeo a cámara lenta sin necesidad de grabar a alta velocidad, manteniendo la duración original.
- Pipelines de vídeo en local sin GPU dedicada: al ocupar menos de 24 MiB en F32 y 11,9 MiB en F16, el modelo cabe en cualquier equipo y se ejecuta con imaging.cpp sin PyTorch.
- Integración en herramientas de edición o conversión por lotes: la CLI permite procesar pares de imágenes (`-i first.png --next second.png -o output/pair`) dentro de scripts de automatización.
- Prototipado e investigación en interpolación de vídeo: el formato GGUF y la licencia MIT facilitan reproducir experimentos y comparar variantes F32/F16 sin depender de frameworks pesados.
- Corrección de cortes en secuencias: usar `--cut 42` para evitar artefactos de interpolación en transiciones de escena antes del fotograma indicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; por el tamaño de los pesos (23,7 MiB en F32, 11,9 MiB en F16) el modelo es muy ligero y cabe en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se especifican en la información; cualquier GPU con soporte para el runtime imaging.cpp es suficiente.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de los ficheros.
- Opciones de despliegue: imaging.cpp (CLI `imaging-cli`), con builds que soporten la arquitectura `rife-4.26`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo base hzwer/RIFE (checkpoint RIFEv4.26_0921) es la fuente original de esta conversión; las alternativas de interpolación de vídeo (por ejemplo, otros métodos de flujo óptico) no se detallan en la información disponible.

## Limitaciones y advertencias

- Es un modelo de visión especializado: no realiza tareas de lenguaje, razonamiento ni generación de texto.
- Solo interpola entre dos imágenes del mismo tamaño; no se documentan modos de entrada con tamaños distintos.
- El modo vídeo requiere FFmpeg y ffprobe instalados.
- La salida de vídeo es FFV1 silencioso (`video.avi`), sin pista de audio.
- Puede generar artefactos en transiciones de escena; la opción `--cut` permite omitir la interpolación antes de un fotograma concreto.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma porque no aplican a este tipo de modelo.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright de hzwer (Copyright (c) 2021 hzwer) según el repositorio Practical-RIFE.
- Requiere una build de imaging.cpp que soporte la arquitectura `rife-4.26`; versiones anteriores pueden no cargar el fichero.

## Enlaces

- Hugging Face: https://huggingface.co/shiwano/rife-gguf
- Modelo base: https://huggingface.co/hzwer/RIFE
- Checkpoint original (RIFEv4.26_0921.zip): https://huggingface.co/hzwer/RIFE/resolve/01fdc7e97404120c243c3ea7b427046e5dc7643e/RIFEv4.26_0921.zip
- Repositorio Practical-RIFE: https://github.com/hzwer/Practical-RIFE/tree/bbfd2ea90910789a860ea3e2b32a240cd577b75e
- Runtime imaging.cpp: https://github.com/shiwano/imaging.cpp
- Paper: https://arxiv.org/abs/2011.06294
