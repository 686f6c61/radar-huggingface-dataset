# yuribarreira/LTX-2.5-Distilled-MLX-Q6

## Resumen

LTX-2.5-Distilled-MLX-Q6 es una cuantización de 6 bits en formato MLX del modelo de generación de vídeo LTX-2.5 (22B, DiT destilado) de Lightricks, publicada por el usuario yuribarreira. El checkpoint contiene únicamente el transformer DiT destilado (`transformer-distilled.safetensors`), cuantizado con cuantización afín de 6 bits y grupo de 64, con un tamaño resultante de 15,96 GB. No es un modelo autónomo: se usa como reemplazo directo del DiT dentro de un pack MLX de LTX-2.5 que incluya VAE, vocoder, upscalers, connector y el codificador de texto Gemma.

El objetivo del autor es ofrecer un equilibrio entre tamaño y fidelidad: frente al Q8 (20,59 GB) ahorra 4,63 GB (22,5 %) manteniendo una similitud visual alta con BF16, y evita la degradación visible que muestra el Q4 uniforme. Está orientado a Apple Silicon (probado en un M5 Pro con 64 GiB de memoria unificada) mediante la librería `ltx-2-mlx`. El modelo base genera vídeo (texto a vídeo, imagen a vídeo y variantes con audio) a partir de prompts de texto en varios idiomas.

La relevancia actual es doble: por un lado, permite ejecutar un modelo de vídeo de 22B en hardware de consumo Apple con memoria unificada; por otro, la model card publica métricas detalladas de paridad numérica frente a BF16 y de rendimiento extremo a extremo, lo que facilita evaluar el impacto real de la cuantización antes de adoptarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) destilado, cuantizado en MLX |
| Parametros totales | 22B (modelo base); checkpoint DiT cuantizado de 15,96 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afín, `bits=6, group_size=64, mode="affine"`; capas 2D `.weight` dentro de `transformer_blocks` cuantizadas, resto en BF16 |
| Idiomas soportados | en, de, es, fr, ja, ko, zh, it, pt (según tags de la model card) |
| Licencia | ltx-2.x-community-license (licencia comunitaria de LTX-2.x); términos adicionales de Gemma al usar su codificador de texto |
| Formato de pesos | safetensors (MLX), 7.355 tensores |
| Libreria | mlx (`ltx-2-mlx`) |
| Pipeline | text-to-video (también image-to-video, audio-video, text-to-audio-video, image-to-audio-video según tags) |
| Tamano del repo | 16,0 GB |
| Modelo base | Lightricks/LTX-2.5 (relación: quantized) |

## Arquitectura y entrenamiento

El modelo base Lightricks/LTX-2.5 es una arquitectura DiT (Diffusion Transformer) de 22B parámetros en su variante destilada. La destilación reduce el número de pasos de denoising necesarios para generar vídeo, lo que se traduce en inferencias más rápidas. Esta publicación no entrena un modelo nuevo: parte de `ltx-2.5-22b-distilled-transformer-bf16.safetensors` (commit `49b093a39c19`) y aplica cuantización afín de 6 bits con grupo de 64 a las 1.632 capas lineales 2D `.weight` dentro de `transformer_blocks`, sin excepciones de empaquetado. Los embeddings de frontera, normalizaciones, modulaciones AdaLN/timestep y proyecciones de salida se mantienen en BF16 para preservar la estabilidad numérica.

La model card no detalla el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base. Como innovación técnica destacable del checkpoint, el autor publica métricas de paridad por paso frente a BF16 (coseno y RMSE para vídeo y audio) y un benchmark extremo a extremo de 48 clips (6 escenarios × 2 semillas, 12 clips por variante), lo que permite cuantificar el coste de la cuantización en calidad y latencia.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución configurable (por ejemplo, 768×512, 1280×704, 1152×768) y número de frames y tasa de frames ajustables (ejemplo de la model card: 97 frames a 24 fps).
- Generación de vídeo a partir de imagen (image-to-video) y variantes con audio (text-to-audio-video, image-to-audio-video), según los tags del repositorio.
- Generación conjunta de vídeo y audio: la model card reporta métricas de paridad específicas para audio (coseno y RMSE), lo que indica que el DiT participa en la generación de audio.
- Control de prompt negativo mediante `--nag --negative-prompt`, que según el autor suprime música de fondo no deseada de forma más fiable que indicarlo en el prompt positivo.
- Decodificación de vídeo con decodificador de difusión opcional (`--video-decoder diffusion`) para mejorar la nitidez de piel y tejidos a cambio de mayor tiempo de decodificación.
- Soporte multilingüe de prompts en nueve idiomas (en, de, es, fr, ja, ko, zh, it, pt) a través del codificador de texto Gemma.
- Modo de bajo consumo de memoria (`--low-ram`) para ejecución en Apple Silicon con memoria unificada limitada.
- No se mencionan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo es exclusivamente de generación de vídeo/audio.

## Casos de uso

- Generación de vídeo en local en Apple Silicon: el checkpoint de 15,96 GB cabe en equipos con 32-64 GiB de memoria unificada y permite generar clips de 768×512×97 frames en unos 74,7 s de media (61,1 s de denoising) en un M5 Pro de 64 GiB, sin swap.
- Prototipado de pipelines texto a vídeo con audio: al incluir generación de audio y soportar prompt negativo vía NAG, es adecuado para crear clips con diálogo o ambiente sonoro controlado sin depender de servicios en la nube.
- Iteración creativa con seeds reproducibles: la model card reporta paridad frame a frame frente a Q8 en caras, manos, iluminación y geometría de fondo, lo que permite mantener la misma semilla entre variantes de cuantización durante el ajuste de prompts.
- Evaluación de cuantizaciones en producción: las métricas publicadas (coseno de vídeo 0,9868, RMSE 0,2002; coseno de audio 0,9967, RMSE 0,0507 frente a BF16) sirven como referencia para decidir entre Q6, Q8 o la variante mixta calibrada según el presupuesto de memoria y la exigencia de fidelidad.
- Generación de vídeo de mayor resolución por tiles: la model card verifica 1280×704×97 en 416,1 s con 2 tiles y 1152×768×121 en 551,6 s con 3 tiles, útil para clips de mayor resolución en un único equipo.
- Integración en aplicaciones de escritorio macOS: al ser un archivo DiT reemplazable dentro de un pack MLX, se puede sustituir el transformer de un pipeline existente (`dgrauet/ltx-2.5-mlx-q8`) sin cambiar el resto de componentes, reduciendo el espacio en disco en 4,63 GB respecto a Q8.
- Investigación sobre cuantización de modelos de difusión: el repositorio incluye `quantization_policy.json` con el mapa por tensor, útil para estudiar el impacto de la cuantización afín de 6 bits en transformers de difusión.

## Benchmarks y rendimiento

Paridad de una pasada del DiT frente a BF16 (medido en Apple M5 Pro, 64 GiB, macOS 27.2.1, Python 3.13.18, mlx 0.32.2, con componentes no-DiT fijados a `dgrauet/ltx-2.5-mlx-q8`):

| Variante | Tamano DiT | Video Cos | Video RMSE | Audio Cos | Audio RMSE |
|---|---:|---:|---:|---:|---:|
| Q8 (affine g64) | 20,59 GB | 0,999805 | 0,02390 | 0,999681 | 0,01574 |
| MXFP8 (g32) | 20,02 GB | 0,992870 | 0,14793 | 0,994663 | 0,06530 |
| Mixed Calibrated | 13,20 GB | 0,987724 | 0,21676 | 0,989421 | 0,09092 |
| Q6 (este repo) | 15,96 GB | 0,986826 | 0,20015 | 0,996734 | 0,05065 |
| MXFP4 (g32) | 10,74 GB | 0,984554 | 0,21650 | 0,970633 | 0,15176 |
| Q4 (affine g64) | 11,32 GB | 0,816431 | 0,71769 | 0,968157 | 0,15504 |

Benchmark extremo a extremo de 48 clips (6 escenarios × 2 semillas, 12 clips por variante):

| Variante | Media pared | Media denoise | Seg/paso | Pico MLX | Delta swap máx. | Clips silenciosos |
|---|---:|---:|---:|---:|---:|---:|
| Mixed Calibrated | 70,28 s | 57,38 s | 5,216 s | 29,45 GB | 0,0 MB | 0 |
| Q8 | 74,19 s | 60,88 s | 5,535 s | 29,45 GB | 0,0 MB | 0 |
| Q6 (este repo) | 74,69 s | 61,12 s | 5,557 s | 29,45 GB | 0,0 MB | 0 |
| Q4 | 75,17 s | 61,32 s | 5,575 s | 29,45 GB | 0,0 MB | 0 |

Tiempos de decodificación con `--video-decoder diffusion` en M5 Pro 64 GB: 162,5 s sin tiles para 768×512×97; 416,1 s con 2 tiles para 1280×704×97; 551,6 s con 3 tiles para 1152×768×121, con 0,0 MB de swap.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint DiT ocupa 15,96 GB; el pico de MLX medido durante la inferencia extremo a extremo es de 29,45 GB, incluyendo el resto del pack (VAE, vocoder, upscalers, connector y codificador Gemma).
- Hardware de referencia: Apple M5 Pro con 64 GiB de memoria unificada; el autor indica 0,0 MB de swap en todas las variantes medidas.
- No es compatible con CUDA: requiere Apple Silicon y la librería `mlx` (con soporte nativo de cuantización de 6 bits y por capa en `ltx-2-mlx`).
- No cabe en GPU de consumo NVIDIA; no se han publicado requisitos para otras plataformas.
- Despliegue: `ltx-2-mlx` (comando `ltx-2-mlx generate`), con flags `--distilled`, `--low-ram`, `--nag`, `--negative-prompt`, `--video-decoder diffusion`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,557 s por paso de denoising, 61,12 s de denoising medio y 74,69 s de tiempo total medio para el escenario de 48 clips en M5 Pro 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Paridad vídeo (cos / RMSE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-Distilled-MLX-Q6 (este repo) | 22B (DiT) | 15,96 GB | 0,986826 / 0,20015 | ltx-2.x-community-license | Hugging Face, MLX |
| LTX-2.5 Q8 (affine g64) | 22B (DiT) | 20,59 GB | 0,999805 / 0,02390 | ltx-2.x-community-license | Hugging Face, MLX |
| LTX-2.5 Mixed Calibrated (MXFP4+Q6+Q8) | 22B (DiT) | 13,20 GB | 0,987724 / 0,21676 | ltx-2.x-community-license | Hugging Face, MLX |
| LTX-2.5 Q4 (affine g64) | 22B (DiT) | 11,32 GB | 0,816431 / 0,71769 | ltx-2.x-community-license | Hugging Face, MLX |
| Lightricks/LTX-2.5 (BF16 base) | 22B (DiT) | no disponible | referencia | ltx-2.x-community-license | Hugging Face |

No se dispone de datos de modelos de vídeo de otras familias (por ejemplo, Wan, HunyuanVideo o Veo) en la información proporcionada, por lo que la comparativa se limita a las variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- El repositorio contiene solo el transformer DiT destilado; no es un modelo autónomo y requiere un pack MLX completo de LTX-2.5 (VAE, vocoder, upscalers, connector y codificador Gemma) para funcionar.
- La cuantización Q6 introduce una pérdida de fidelidad medible frente a BF16 (coseno de vídeo 0,9868 frente a 0,9998 en Q8; RMSE 0,2002 frente a 0,0239). El autor indica que se mantiene visualmente cercano a Q8 en caras, manos, iluminación y geometría de fondo, pero no es paridad exacta.
- El Q4 uniforme muestra una degradación visible en las mismas semillas (coseno de vídeo 0,8164), por lo que no se recomienda como alternativa de menor tamaño si se busca calidad.
- La licencia ltx-2.x-community-license es una licencia comunitaria con condiciones específicas; no es una licencia permisiva estándar y debe revisarse antes de uso comercial. Al usar el codificador de texto Gemma del pack, se aplican además sus términos de uso y su política de usos prohibidos.
- El checkpoint está orientado exclusivamente a Apple Silicon con MLX; no hay soporte CUDA ni de otras librerías de inferencia.
- Los datos de entrenamiento, composición del dataset, número de tokens y uso de RLHF/DPO del modelo base no están disponibles en la información proporcionada.
- El rendimiento medido corresponde a un único equipo (M5 Pro, 64 GiB) y a escenarios concretos; no hay datos de latencia en otros equipos Apple.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas de sesgo ni de seguridad en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/yuribarreira/LTX-2.5-Distilled-MLX-Q6
- Variante mixta calibrada: https://huggingface.co/yuribarreira/LTX-2.5-22B-Distilled-DiT-MXFP4-6bit-8bit-Calibrated
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Pack MLX de referencia (componentes no-DiT): https://huggingface.co/dgrauet/ltx-2.5-mlx-q8
- Artículo arXiv referenciado en los tags: arxiv:2601.03233 (no se ha verificado el contenido en la información disponible)
