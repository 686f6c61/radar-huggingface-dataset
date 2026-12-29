# unNyx/MiniMax-H3-Video-Uncensored-GGUF.MLX

## Resumen

MiniMax-H3-Video-Uncensored-GGUF.MLX es una cuantización en formato GGUF del sistema generativo omni-modal MiniMax-H3, publicado por el usuario unNyx y derivado del checkpoint original MiniMaxAI/MiniMax-H3. El modelo genera vídeo con audio estéreo nativo de forma conjunta: hasta 15 segundos a 24 FPS con pista de audio de 32 kHz, partiendo de texto, imágenes o referencias multimodales. El repositorio reúne tanto los denoisers como el codificador de texto Qwen3-VL que necesitan.

La publicación es relevante porque permite ejecutar un modelo de generación de vídeo de gran tamaño en hardware de consumo mediante cuantización GGUF compatible con stable-diffusion.cpp y con el ecosistema Unsloth. Incluye dos variantes de denoiser (fl2va_pruned, para texto y cero, una o dos frames; y ref2va_pruned, para referencias de imagen, vídeo y audio) con múltiples niveles de cuantización desde Q2_K hasta Q8_0.

El modelo tiene 20.111.438.744 parámetros totales según los metadatos del Hub, un repositorio de 212,2 GB y soporte de inglés y chino. La licencia es la MiniMax H3 Community License Agreement, con restricciones territoriales que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema generativo omni-modal de vídeo con denoiser de difusión y codificador de texto Qwen3-VL |
| Parametros totales | 20.111.438.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, UD-Q2_K_XL, Q3_K, UD-Q3_K_XL, Q4_K, Q5_0, Q6_K, Q8_0 (denoisers); Q2_K_M, Q4_K_M (text encoder) |
| Idiomas soportados | en, zh |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | GGUF y safetensors (VAEs en FP16/FP32) |

## Arquitectura y entrenamiento

MiniMax-H3 es un sistema generativo omni-modal que produce vídeo y audio estéreo de forma conjunta, no como posprocesado. El runtime se divide en dos mitades: los denoisers de difusión y el codificador de texto Qwen3-VL de 32 mil millones de parámetros. El modelo es del tipo destilado y libre de CFG (cfg-free), por lo que requiere cfg-scale 1.0 y un número reducido de pasos (4-8 en los ejemplos documentados).

Se distribuyen dos checkpoints de denoiser independientes: fl2va_pruned, que acepta texto más cero, una o dos frames (primera y última), y ref2va_pruned, que acepta texto más imágenes, vídeos y audio de referencia. No son configuraciones intercambiables sino checkpoints distintos. El repositorio incluye las cuantizaciones GGUF de ambos, más el codificador de texto compartido en dos niveles (Q2_K_M y Q4_K_M). Los VAEs no se duplican y deben obtenerse de Comfy-Org/MiniMax-H3. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio estéreo nativo de 32 kHz.
- Generación de vídeo a partir de imagen (image-to-video) y de referencias multimodales (imagen, vídeo y audio) mediante el denoiser ref2va_pruned.
- Control de primera y última frame mediante el denoiser fl2va_pruned.
- Generación conjunta de vídeo y audio, no como pista añadida posteriormente.
- Resolución de salida configurable (ejemplo documentado: 960x544 y 640x384) y hasta 124 frames a 24 FPS (15 segundos).
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con stable-diffusion.cpp (sd-cli) y con el ecosistema Unsloth.
- Opciones de offload a CPU (--offload-to-cpu) y backend de text encoder en CPU (--backend te=cpu).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo está orientado a generación de vídeo.

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce vídeo con audio sincronizado de hasta 15 segundos a 24 FPS a partir de una descripción textual, suficiente para anuncios y piezas para redes sociales sin pipeline de audio separado.
- Prototipado rápido de escenas cinematográficas: con fl2va_pruned se pueden fijar primera y última frame para controlar la composición de una toma, útil en previsualización de storyboards.
- Creación de vídeo a partir de imagen de producto: usando ref2va_pruned con una imagen de referencia se anima un producto estático para demos de comercio electrónico.
- Consistencia de personajes con referencias: ref2va_pruned acepta imágenes, vídeos y audio de referencia, lo que permite mantener la apariencia de un personaje entre clips de una misma serie.
- Generación de contenido con audio nativo: la generación conjunta de vídeo y audio evita la desincronización típica de pipelines en dos fases, útil en doblaje y vídeos narrados.
- Investigación en modelos generativos de vídeo en local: las cuantizaciones GGUF permiten ejecutar el modelo en una sola GPU de consumo para experimentación académica sin acceso a clúster.
- Integración en flujos ComfyUI: al usar los VAEs de Comfy-Org/MiniMax-H3 y ser compatible con stable-diffusion.cpp, encaja en pipelines de nodos para generación automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización y del denoiser elegido. El denoiser más pequeño (UD-Q2_K_XL) ocupa 7,51 GiB; el mayor (Q8_0) alcanza 19,97 GiB. El codificador de texto Qwen3-VL añade 12,20 GiB (Q2_K_M) o 16,97 GiB (Q4_K_M), pero puede ejecutarse en CPU con --backend te=cpu.
- GPU recomendadas: el ejemplo documentado indica ejecución en una sola tarjeta con UD-Q2_K_XL a 960x544. Con --backend te=cpu y --offload-to-cpu es viable en GPUs de consumo de gama alta (24 GB de VRAM); para cargar el text encoder en GPU se recomienda hardware de 40-80 GB (A100, H100).
- Cabe en GPU de consumo: sí, con las cuantizaciones Q2 y Q3 y el text encoder en CPU. El repositorio recomienda emparejar Q2_K_M del text encoder con los dos denoisers más pequeños y Q4_K_M con el resto.
- Opciones de despliegue: stable-diffusion.cpp (sd-cli) y el ecosistema Unsloth. También hay checkpoints PyTorch pre-cuantizados en FP8 en unsloth/MiniMax-H3-FP8.
- Latencia y throughput: no disponibles. El ejemplo documentado usa 8 pasos y guidance 1.0 con seed fija, pero no se publican tiempos de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3 (este, GGUF) | 20,11 B | no disponible | minimax-h3-community-license-agreement | GGUF y FP8; compatible con stable-diffusion.cpp y Unsloth |
| MiniMaxAI/MiniMax-H3 (original) | 20,11 B | no disponible | minimax-h3-community-license-agreement | Checkpoint base oficial en Hugging Face |
| unsloth/MiniMax-H3-FP8 | no disponible | no disponible | minimax-h3-community-license-agreement | Checkpoints PyTorch pre-cuantizados FP8 |

No se dispone de datos de rendimiento de benchmarks para comparar contra modelos de generación de vídeo alternativos. Las alternativas indicadas son variantes del mismo modelo base, no modelos comparables independientes.

## Limitaciones y advertencias

- El nombre del repositorio incluye "Uncensored", pero no se documenta qué cambios de censura se han aplicado ni con qué metodología; debe tratarse como no verificado.
- Las cuantizaciones alteran la numerología (el propio repositorio lo declara como Model Derivatives); la calidad puede degradarse respecto al checkpoint original, especialmente en Q2.
- La licencia MiniMax H3 Community License Agreement define un "Applicable Territory" y excluye ciertas jurisdicciones; es obligatorio leer el texto completo antes de cualquier uso comercial.
- El modelo no es un producto oficial de MiniMax ni está respaldado por MiniMax.
- Por ser un modelo destilado y cfg-free, requiere cfg-scale 1.0 y un número bajo de pasos; configuraciones fuera de ese rango abortan.
- Riesgo de alucinación visual y de audio inherente a los modelos generativos de vídeo; no se documentan evaluaciones de sesgo.
- Idiomas limitados a inglés y chino.
- Repositorio de 212,2 GB, con 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto muy reciente y sin validación comunitaria.
- Los VAEs no están incluidos y deben descargarse de Comfy-Org/MiniMax-H3.

## Enlaces

- Repositorio objetivo: https://huggingface.co/unNyx/MiniMax-H3-Video-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Q&A sobre la licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/QA-about-License.md
- Checkpoints FP8: https://huggingface.co/unsloth/MiniMax-H3-FP8
- GGUF de referencia de Unsloth (incluye NOTICE y LICENSE): https://huggingface.co/unsloth/MiniMax-H3-GGUF
- VAEs: https://huggingface.co/Comfy-Org/MiniMax-H3
- Unsloth: https://github.com/unslothai/unsloth/
