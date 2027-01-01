# RLDResearch/rld-h3-turbo

## Resumen

RLD H3 Turbo es una extensión de código abierto para ComfyUI que acelera y amplía la generación de vídeo con MiniMax-H3, un modelo de difusión vídeo-audio de tercera generación. Lo desarrolla RLD Research (RLD TECHNOLOGIES LLC) y se publica bajo licencia MIT únicamente para el código: el repositorio de Hugging Face no incluye pesos, voces grabadas ni material de entrenamiento, que deben obtenerse por separado de Comfy-Org, Lakonik y TaoLiveAIGC bajo sus propias condiciones.

El proyecto propone dos bloques funcionales. El primero es un sampler de tres pasos (`turbo_3step`) con atención nativa Spark-Attn y adaptador PI-4 que genera un plano corto de 124 fotogramas a 24 fps; según las mediciones históricas del autor, tarda 15,80 s en una RTX PRO 6000 Blackwell Server Edition de 96 GB, frente a 27,82 s del sampler PI-4 de cuatro pasos con recarga de pesos (factor 1,76×). El segundo es PrefixStream, que permite extender un plano mediante ventanas de 175 fotogramas con 22 fotogramas de solape (preset `prefixstream_t1p`) y rehacer una única ventana intermedia o final restaurando un archivo portable `.clipbin` (preset `prefixstream_reshoot`) sin regenerar el resto de la toma.

Su relevancia actual es que convierte un modelo de vídeo-audio de gran tamaño en un flujo editable y reproducible en ComfyUI, con ahorro de tiempo y capacidad de edición local de tomas largas. No obstante, el propio autor advierte de que los datos son ejecuciones de investigación históricas y que la réplica independiente del paquete y del conjunto público de 16 escenas está pendiente de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de red neuronal propio; es un conjunto de nodos, samplers y scripts para ComfyUI que orquestan MiniMax-H3 (difusión vídeo-audio) y pi-H3 1.5. Usa atención nativa Spark-Attn y adaptador PI-4 |
| Parametros totales | No disponible (el paquete no incluye pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de generación de 124 fotogramas en `turbo_3step` y 175 fotogramas por ventana en `prefixstream_t1p` |
| Tipos de cuantizacion | No especificados para el propio paquete; los archivos esperados de MiniMax-H3 incluyen int8, NVFP4/AWQ e fp32 según el componente |
| Idiomas soportados | No disponible (los textos de prompts y documentación están en inglés y chino) |
| Licencia | MIT para el código del repositorio; los modelos MiniMax-H3 y RefVSR tienen términos de investigación restrictivos, incluido el uso comercial |
| Formato de pesos | No se empaquetan pesos. Archivos esperados en ComfyUI: `.safetensors` (diffusion_models, text_encoders, vae, loras) y archivos `.clipbin` con SHA-256 para portabilidad |

## Arquitectura y entrenamiento

RLD H3 Turbo no entrena un modelo nuevo: es una capa de inferencia optimizada sobre MiniMax-H3 y pi-H3 1.5 dentro de ComfyUI. El nodo de generación usa atención nativa Spark-Attn, un adaptador PI-4 con escala final 1/3 en `turbo_3step` y 1/2 en `hq_4step`, y un sampler de flujo de tres pasos que reduce el coste por plano respecto al sampler PI-4 de cuatro pasos. Para vídeo emplea DWD y para audio el VAE de audio de H3; `H3FastSaveVideo` transmite RGB y audio a un único proceso FFmpeg que produce AAC estéreo a 48 kHz y H.264 BT.709, con reintento a libx264 si NVENC falla.

La parte de tomas largas la aporta PrefixStream v2.10.0: avanza en ventanas de 175 fotogramas con 22 fotogramas arrastrados, muestreo de tres pasos y radio de flujo 3 para escenas de cámara fija con habla y movimientos pequeños de mesa. La edición de una ventana se realiza restaurando un archivo `.clipbin` que contiene prompts, imágenes de referencia, índices, ficheros latentes y ventanas comprimidas con PCM de audio; las cachés no modificadas se reutilizan byte a byte. El editor público utiliza contexto izquierdo y una imagen de referencia extra a la derecha para ediciones de primera o media ventana, dejando libre uno de los nueve huecos de imagen. No se documenta un proceso de entrenamiento ni un conjunto de datos, ya que el proyecto no entrena pesos.

## Capacidades

- Generación de vídeo-audio corto a partir de una imagen de referencia y un prompt de texto (`client.shot`), con presets `turbo_3step` (124 fotogramas a 24 fps) y `hq_4step` (cuatro pasos, para inspección más cercana).
- Extensión de tomas largas mediante `client.stream`, que genera ventanas de 175 fotogramas con solape de 22 y produce un MP4 junto a un archivo `.clipbin` de archivo.
- Regenración selectiva de una sola ventana (`client.reshoot`) sobre un `.clipbin` existente, con reutilización de cachés del resto de la toma.
- Soporte para cámara fija con locución y pequeños movimientos sobre mesa (`prefixstream_t1p`).
- Edición guiada por imagen mediante un hueco de referencia adicional a la derecha en la primera ventana o en ventanas intermedias.
- Puente (`bridge=`) para consumir cargas de un selector de imagen aguas arriba en el editor público.
- Codificación de salida H.264 BT.709 con audio AAC estéreo a 48 kHz mediante FFmpeg, con modo automático NVENC o libx264.
- Portabilidad de borradores entre máquinas mediante `.clipbin`, con verificación de integridad por SHA-256.
- Cliente Python (`rld_h3_turbo.client`) que comparte directorios de entrada y salida con el servidor de ComfyUI por defecto en `http://localhost:8188`.

## Casos de uso

- Generación de planos cortos en producción audiovisual: con `turbo_3step` se obtiene un plano de 124 fotogramas a 24 fps a partir de una imagen de referencia y un prompt, reduciendo el tiempo de muestreo frente al sigue siendo de cuatro pasos del adaptador PI-4.
- Tomas dialogadas con cámara fija: `prefixstream_t1p` mantiene ventanas de 175 fotogramas con solape de 22, lo que permite encadenar locución y gestos pequeños sin reiniciar el plano completo.
- Corrección quirúrgica de una toma: `reshoot` regenera una única ventana (primera, media o final) restaurando un `.clipbin` y reutiliza las cachés no modificadas, útil cuando falla un gesto o una transición.
- Revisión distribuida entre estaciones: el archivo `.clipbin` reúne prompts, referencias, latentes y ventanas comprimidas con PCM, de modo que un editor puede trasladar la toma a otro equipo con la misma pila instalada.
- Automatización de pruebas en CI para el pipeline de generación: los scripts de control offline y el protocolo de 16 escenas permiten ejecutar comprobaciones reproducibles de nodos y parches sin depender de pesos reales.
- Integración de un selector de imagen aguas arriba: el editor acepta cargas mediante `bridge=` y reserva un hueco libre de los nueve disponibles, encajando en flujos existentes de ComfyUI.
- Refinado opcional con TaoMate-RefVSR: instalando la extensión y su UNet oficial, LoRA PCA r16 y upsampler, se añade una etapa de superresolución sobre los planos generados.

## Benchmarks y rendimiento

| Medida | turbo_3step (3 pasos) | PI-4 con recarga | PI-4 en caliente |
|---|---|---|---|
| Tiempo para 124 fotogramas a 704 × 1248 en RTX PRO 6000 Blackwell Server Edition (96 GB) | 15,80 s | 27,82 s | 24,72 s |
| Mejora frente a PI-4 con recarga | 1,76× | — | — |
| Mejora frente a PI-4 en caliente | 1,56× | — | — |

El autor advierte explícitamente de que estas cifras son ejecuciones de investigación históricas, no garantizan una mejora general de 2× y que la réplica independiente del paquete y del conjunto de 16 escenas está pendiente. Se han usado ediciones intermedias con doble restricción latente cuya PSNR decodificada está en el rango de 37,54 a 38,39 dB, resultado de referencia que no se garantiza en la ruta guiada por imagen. El resto de métricas (MMLU, HumanEval, GSM8K y similares) no se publica en la información disponible.

## Requisitos de hardware

- Las mediciones se obtuvieron en una RTX PRO 6000 Blackwell Server Edition de 96 GB; no se documentan tiempos de referencia para GPUs de consumo.
- No se indican requisitos mínimos de VRAM del paquete, pero el inventario de pesos implica cargar `Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors` (difusión, int8), `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (codificador de texto de 32B), `minimax_h3_video_vae_int8_convrot.safetensors`, `minimax_h3_audio_vae_fp32.safetensors` y `pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors` (LoRA). No es viable en GPUs de consumo asequibles según esos tamaños.
- Requiere Python 3.10 o superior en el entorno de ComfyUI y `ffmpeg` y `ffprobe` accesibles en la línea de comandos para la codificación de salida.
- Pila recomendada: ComfyUI v0.50.0, comfy-kitchen 0.2.45, ComfyUI-piFlow y, para tomas largas, PrefixStream v2.10.0. TaoMate-RefVSR es opcional para refinado.
- El paquete se instala como paquete editable (`pip install -e .`) dentro de `custom_nodes/rld-h3-turbo` y añade el menú de nodos RLD/H3.
- `keep_hot=True` evita la expulsión explícita de pesos entre envíos, aunque ComfyUI todavía puede descargar pesos bajo presión de memoria.
- Latencia y throughput: los únicos datos publicados son los tiempos del apartado de benchmarks (15,80 s por plano de 124 fotogramas en `turbo_3step` en el hardware indicado).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / parámetros | Contexto o ventana | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RLD H3 Turbo | Capa de optimización e inferencia para MiniMax-H3 en ComfyUI | No contiene pesos | 124 fotogramas (`turbo_3step`); 175 por ventana (PrefixStream) | 15,80 s por plano en RTX PRO 6000 96 GB; 1,76× frente a PI-4 con recarga | MIT para el código; MiniMax-H3 y RefVSR restrictivos | Hugging Face y GitHub; requieren descargar pesos aparte |
| MiniMax-H3 (Comfy-Org) | Modelo de difusión vídeo-audio base | No disponible en la información | No disponible | No disponible | Términos de investigación con restricción comercial | Hugging Face `Comfy-Org/MiniMax-H3` |
| pi-H3 1.5 (Lakonik) | Adaptador y pila de inferencia | No disponible | No disponible | Referencia PI-4 de cuatro pasos: 27,82 s con recarga y 24,72 s en caliente en el mismo hardware | No disponible | Hugging Face `Lakonik/pi-H3` |
| TaoMate-RefVSR | Superresolución de refinado | No disponible | No disponible | No disponible | No disponible | Hugging Face `TaoLiveAIGC/TaoMate-RefVSR` |

No se dispone de otros modelos comparables con datos verificados en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye pesos, voces grabadas ni material de entrenamiento; hay que obtenerlos de terceros bajo sus licencias, que en el caso de MiniMax-H3 y RefVSR restringen el uso comercial. La licencia MIT solo cubre el código de RLD H3 Turbo.
- Las mediciones de rendimiento son históricas y no han sido replicadas de forma independiente; el autor indica que la réplica de la pila y del conjunto de 16 escenas está pendiente.
- Los archivos de compilación esperados combinan cuantizaciones documentadas de terceros (int8, NVFP4/AWQ, fp32); cualquier diferencia en esos archivos puede invalidar la inferencia o la precisión de los plazos.
- El formato `.clipbin` detecta corrupción con SHA-256, pero no autentica al remitente: hay que inspeccionar su contenido antes de compartirlo.
- Los píxeles de salida pueden variar cerca de las uniones entre ventanas y durante la codificación; las cachés reutilizadas no se regeneran.
- El editor reserva uno de los nueve huecos de imagen y depende de izquierda como contexto; las ediciones guiadas por imagen (primera o media ventana) no garantizan los valores PSNR reportados para ediciones con doble restricción latente.
- El reintento a libx264 solo cubre la codificación; no evita fallos de NVENC en fases anteriores.
- `keep_hot=True` no impide que ComfyUI descargue pesos si hay presión de memoria, lo que puede alterar tiempos y resultados esperados.
- No se especifican sesgos, cobertura idiomática ni riesgos de alucinación del modelo base en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RLDResearch/rld-h3-turbo
- Repositorio en GitHub: https://github.com/sdpwh7-ux/rld-h3-turbo
- Licencia MIT: https://huggingface.co/RLDResearch/rld-h3-turbo/blob/main/LICENSE
- Nota de investigación en inglés: docs/hf_blog_en.md
- Informe técnico en chino: docs/hf_blog_zh.md
- Medidas agregadas: assets/measurements.csv
- Protocolo de 16 escenas: benchmarks/run_rld_h3_bench16.py
- Comprobaciones offline: docs/offline_checks.md
- Sitio del autor: https://rldgo.com
- Contacto: contact@rldgo.com
- MiniMax-H3 en Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- pi-H3 en Lakonik: https://huggingface.co/Lakonik/pi-H3
- TaoMate-RefVSR: https://huggingface.co/TaoLiveAIGC/TaoMate-RefVSR
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- ComfyUI-piFlow: https://github.com/Lakonik/ComfyUI-piFlow
- PrefixStream: https://github.com/knoic/ComfyUI-MiniMaxH3-PrefixStream
- ComfyUI-TaoMate-RefVSR: https://github.com/1Kynx/ComfyUI-TaoMate-RefVSR
