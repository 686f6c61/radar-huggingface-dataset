# WaveCut/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-NInfer-all

## Resumen

Muse Glimmer 1.5 30B Uncensored NVFP4 NInfer-all es una conversión en formato propietario NInfer v4 de Muse Glimmer 1.5 30B Uncensored, un modelo multimodal (image-text-to-text) de 30.000 millones de parámetros derivado de Meta's Muse Glimmer 1.5 30B al que se ha aplicado una ablación direccional (abliteration) para eliminar los rechazos del modelo base. El trabajo lo publica el usuario WaveCut sobre el modelo editado por OpenUncensored, y empaqueta en un único archivo de 17,98 GiB los pesos NVFP4 del modelo de texto, la torre de visión, el drafter DFlash2 y la componente de ablación.

La relevancia de esta ficha radica en dos factores: por un lado, la cuantización NVFP4 (formato FP4 de NVIDIA con escalas E4M3 por bloque y multiplicador FP32) permite ejecutar un modelo de 30B con visión y decodificación especulativa en una GPU de 24 GB, como una RTX 3090; por otro, el modelo solo funciona con el motor NInfer-all (versión 2026-12-19.6 o posterior), lo que lo convierte en una opción de despliegue muy específica y no portable a vLLM, llama.cpp u Ollama.

El repositorio tiene un uso muy limitado (22 descargas, 3 likes) y se publicó en diciembre de 2026, por lo que debe considerarse una conversión experimental de nicho más que un artefacto con adopción contrastada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + torre de visión) con drafter DFlash2 para decodificación especulativa; no disponible el detalle interno |
| Parámetros totales | 30B (según el nombre del modelo); no disponible el desglose exacto |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens en las pruebas del autor; ejemplo de ejecución con `--max-context 8192` |
| Tipos de cuantización | NVFP4 (E2M1 con escalas E4M3 por bloque y multiplicador FP32) en matrices de texto; MXFP8 (E8M0) y NVFP4 fc1 más tensores BF16 en la torre de visión; BF16 en convolución y selector del drafter; vectores de ablación en FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` (NInfer v4), archivo único de 17,98 GiB; el repo completo ocupa 19,3 GB |

## Arquitectura y entrenamiento

El modelo es una conversión de Muse Glimmer 1.5 30B (Meta), un modelo multimodal image-text-to-text, sobre el que OpenUncensored aplicó una edición de ablación direccional documentada en `abliteration_edit.safetensors`. La conversión de WaveCut preserva los pesos NVFP4 originales de Meta tal como están almacenados: cada matriz de texto mantiene sus códigos E2M1, sus escalas de bloque E4M3 y su multiplicador FP32, y los MLP conservan sus escalas de entrada calibradas. La torre de visión mantiene sus matrices MXFP8 (códigos y escalas E8M0), su fc1 en NVFP4 y sus tensores BF16. La tabla de tokens y la cabeza ganan 64 filas de ceros, hasta 202.112 entradas.

La innovación técnica principal es la componente de ablación: para cada capa se almacena un vector unitario `v` y una fuerza `s` para la atención y el MLP, y el motor calcula `o − s·v·(v·o)` sobre la salida de cada subcapa antes de su post-norm, en FP32, replicando en tiempo de ejecución la edición de OpenUncensored. Además, el archivo incluye el drafter DFlash2 (pesos NVFP4, convolución y selector BF16) para decodificación especulativa, y el tokenizador y la plantilla de chat de la release. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento configurable (`--reasoning-effort low` en el ejemplo de la model card) y etiquetas think.
- Comprensión de imágenes y vídeo: el pipeline es image-text-to-text y la guía del motor menciona texto, imágenes y vídeo.
- Decodificación especulativa mediante el drafter DFlash2 incluido en el mismo archivo.
- Contexto largo: hasta 131.072 tokens con caché KV en F16 o en formato `sk4v4`.
- Comportamiento sin rechazos (uncensored/abliterated) por diseño de la edición direccional.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Otras capacidades especiales (audio, thinking mode extendido): no disponible.

## Casos de uso

- Inferencia multimodal en una sola GPU de consumo: el modelo cabe en una RTX 3090 de 24 GB (20,5 GiB de pesos con torre de visión y drafter), lo que permite desplegar un modelo de 30B con visión en hardware asequible sin infraestructura de servidor.
- Procesamiento de documentos con imágenes y contexto largo: con 131.072 tokens de contexto y soporte de imagen, se pueden analizar contratos, informes o expedientes completos con figuras y tablas en una única petición.
- Generación de descripciones y análisis de vídeo: el pipeline image-text-to-text y la guía del motor cubren vídeo, útil para etiquetado automático de material audiovisual o resúmenes de clips.
- Servicio de chat con baja latencia: `ninfer-serve` con el drafter DFlash2 acelera la generación mediante decodificación especulativa, adecuado para endpoints interactivos con `--reasoning-effort low`.
- Investigación sobre alineación y seguridad: la componente de ablación explícita (vector `v` y fuerza `s` por capa) permite estudiar el efecto de la edición direccional en el comportamiento de rechazo sin reentrenar.
- Evaluación comparativa de cuantización FP4: al conservar los pesos NVFP4 originales de Meta, sirve para medir la pérdida de calidad de NVFP4 frente a BF16 en tareas de texto y visión.
- Prototipado en local con Docker: la imagen `ghcr.io/iamwavecut/ninfer-all` permite levantar el modelo en Linux o Windows sin compilar el motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 20,5 GiB de pesos en una RTX 3090 de 24 GB, incluyendo torre de visión y drafter (2,6 GiB corresponden al drafter). Con una secuencia y caché F16 de 131.072 tokens quedan 1,38 GiB libres; con `--kv-dtype sk4v4` a 131.072 tokens quedan 3,08 GiB.
- GPU recomendadas: RTX 3090 (24 GB) es el caso probado por el autor; no se documentan otras GPU. El formato NVFP4 requiere CUDA y, presumiblemente, arquitecturas NVIDIA compatibles con FP4, aunque la model card no detalla la lista.
- Cabe en GPU de consumo: sí, en una RTX 3090 de 24 GB según las cifras del autor.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-19.6 o posterior (binarios Linux/Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card menciona el uso del drafter DFlash2 para decodificación especulativa, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor |
|---|---|---|---|---|---|
| WaveCut/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-NInfer-all (este) | 30B | hasta 131.072 tokens | NVFP4 + MXFP8 (visión) | apache-2.0 | NInfer-all |
| WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all | 30B | hasta 131.072 tokens (según guía del motor) | NVFP4 | apache-2.0 | NInfer-all |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | pesos sin cuantizar (edición en `abliteration_edit.safetensors`) | no disponible | no disponible |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | NVFP4 | no disponible | no disponible |

La diferencia entre este modelo y la versión sin ablación de WaveCut es únicamente la componente `ablation`: los bytes de los pesos son idénticos y el motor aplica la edición en tiempo de ejecución. No se dispone de datos de rendimiento comparativo entre variantes.

## Limitaciones y advertencias

- Dependencia total del motor NInfer-all: el formato `.ninfer` no es portable a otros runtimes, lo que limita el despliegue a Linux/Windows con ese binario o su imagen Docker.
- Modelo abliterado: la eliminación de rechazos implica que puede generar contenido dañino, ilegal o sensible sin filtros; requiere controles externos si se expone a usuarios.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks; el efecto de la cuantización NVFP4 y de la ablación sobre la precisión no está cuantificado.
- Idiomas soportados no documentados: no se puede asumir un buen rendimiento multilingüe.
- Licencia apache-2.0 declarada en el repo, pero el modelo base de Meta y la edición de OpenUncensored no tienen licencia documentada en la información disponible; conviene verificar los términos antes de uso comercial.
- Adopción mínima (22 descargas, 3 likes) y publicación reciente: no hay evidencia comunitaria de estabilidad en producción.
- El autor solicita patrocinio para costear las GPU de desarrollo, lo que sugiere que el proyecto puede no tener continuidad garantizada.
- El contexto máximo de 131.072 tokens se documenta con caché F16 o `sk4v4`; con otras configuraciones de caché el margen de VRAM puede reducirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-NInfer-all
- Modelo base editado: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Pesos NVFP4 originales de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Versión sin ablación en NInfer v4: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all
- Motor NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release 2026-12-19.6: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-19.6
- Guía de Muse Glimmer en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html
- Contacto del autor: https://selit.ski/#contact
