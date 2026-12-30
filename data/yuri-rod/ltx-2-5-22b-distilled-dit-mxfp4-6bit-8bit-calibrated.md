# yuri-rod/LTX-2.5-22B-Distilled-DiT-MXFP4-6bit-8bit-Calibrated

## Resumen

LTX-2.5 22B Distilled DiT MXFP4/Q6/Q8 Calibrated es una cuantización de precisión mixta, calibrada con activaciones en BF16, del difusor (DiT) destilado de 22B parámetros de Lightricks LTX-2.5, empaquetada en un único fichero safetensors de 13,20 GB para la librería MLX de Apple Silicon. El autor es yuri-rod (yuribarreira) y el modelo deriva de `Lightricks/LTX-2.5`, con la licencia comunitaria `ltx-2.x-community-license`.

El problema que resuelve es la huella de memoria: el DiT en BF16 ocupa unos 38 GB, lo que impide ejecutarlo en equipos Apple Silicon de memoria unificada moderada. Esta versión reduce el peso a 13,20 GB combinando capas en MXFP4 (4 bits, grupo de 32), Q6 (6 bits, grupo de 64, afín) y Q8 (8 bits, grupo de 64, afín), manteniendo en BF16 las proyecciones de frontera, normalizaciones, modulaciones AdaLN y proyecciones de salida.

Es relevante porque demuestra que una asignación no uniforme de bits guiada por momentos diagonales de activación (`H_diag`) consigue un compromiso distinto al de una cuantización uniforme: frente a Q6 uniforme (15,96 GB) reduce el tamaño un 17 % y mejora el tiempo de pared end-to-end (70,28 s frente a 74,69 s), a costa de una fidelidad de vídeo inferior respecto a BF16 (coseno de vídeo 0,896 frente a 0,987).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) destilado, cuantización mixta MXFP4/Q6/Q8 sobre MLX |
| Parámetros totales | 22B (según el nombre del modelo; desglose exacto no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 (bits=4, group_size=32, escalas uint8), Q6 (bits=6, group_size=64, afín), Q8 (bits=8, group_size=64, afín); capas de frontera en BF16 |
| Idiomas soportados | en, de, es, fr, ja, ko, zh, it, pt |
| Licencia | ltx-2.x-community-license (`other`) |
| Formato de pesos | safetensors (MLX); 13,20 GB para el DiT |
| Reparto de capas | 584 en MXFP4, 807 en Q6, 241 en Q8 (sobre 1.632 lineales de `transformer_blocks`) |
| Tamaño del repositorio | 13,2 GB |
| Librería | mlx |
| Pipeline | text-to-video |

## Arquitectura y entrenamiento

El modelo es un cuantización de `transformer-distilled.safetensors`, el DiT destilado de 22B de LTX-2.5. No se ha reentrenado: el proceso es de calibración y cuantización post-entrenamiento. Se ejecutaron 24 pasadas BF16 del DiT sobre 8 prompts audiovisuales fuera de muestra (sin solapamiento con el conjunto de evaluación) en timesteps temprano (`sigma=0.90`), medio (`0.50`) y tardío (`0.15`), acumulando segundos momentos diagonales `H_diag = E[x^2]` para las 1.632 capas lineales de `transformer_blocks`.

La asignación de bits parte de MXFP4 uniforme (`bits=4, group_size=32`, escalas uint8, sin `.biases`) y promueve capas (`mxfp4 -> q6 -> q8`) según la mayor reducción de error ponderada por `H_diag` por byte, con un presupuesto objetivo de 13,20 GB. Posteriormente se aplicó un refinamiento de recorte afín con búsqueda en rejilla por grupo (`alpha` en {1.0, 0.98, 0.95, 0.92}) sobre 19 capas afines, que cambió el error ponderado total en menos de 0,01 %. El resultado se ejecuta con los kernels Metal estándar `nn.QuantizedLinear`, sin dequantizador personalizado. El mapa completo de capas está en `quantization_policy.json`.

Con posiciones RoPE activadas, el error de cuantización total ponderado por `H_diag` es de 2,138e4 para esta mezcla y de 3,100e4 para Q6 uniforme, medido sobre los mismos 8 prompts de calibración.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), imagen (image-to-video) y de audio/vídeo combinados (text-to-audio-video, image-to-audio-video), según las etiquetas del repositorio.
- Generación conjunta de vídeo y audio en una misma pasada del DiT (la calibración y los benchmarks miden paridad separada de vídeo y audio).
- Soporte multilingüe en 9 idiomas: inglés, alemán, español, francés, japonés, coreano, chino, italiano y portugués.
- Modo destilado (`--distilled`) para reducir pasos de denoising.
- Control de prompt negativo con NAG (`--nag --negative-prompt`) para suprimir audio no deseado en modo destilado.
- Decodificador de vídeo seleccionable, incluido `--video-decoder diffusion`, con ejecución por tiles para resoluciones altas.
- Ejecución en memoria baja (`--low-ram`) para equipos con memoria unificada limitada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión (más allá de la condición image-to-video).

## Casos de uso

- Generación de vídeo corto en local sin GPU dedicada: con 13,20 GB de DiT más los componentes no DiT, el modelo cabe en un Mac de memoria unificada alta y permite crear clips 768x512x97 a 24 fps en unos 70 s de pared (media de 12 clips en M5 Pro de 64 GiB), útil para prototipado creativo offline.
- Producción de clips con audio sincronizado: al cubrir text-to-audio-video e image-to-audio-video, sirve para generar piezas con ambiente sonoro (por ejemplo, tono de habitación en un retrato con luz de ventana) sin una cadena separada de audio.
- Iteración rápida en estudios pequeños con Apple Silicon: la combinación de destilado y cuantización mixta reduce el tiempo por paso a 5,216 s y el tiempo medio de pared a 70,28 s, por debajo de Q6 (74,69 s) y Q8 (74,19 s) en el mismo hardware.
- Renderizado por tiles a resolución alta: con `--video-decoder diffusion` se han medido 1280x704x97 en 416,1 s con 2 tiles y 1152x768x121 en 551,6 s con 3 tiles y 0,0 MB de swap, adecuado para piezas de mayor resolución en equipos de 64 GiB.
- Localización de prompts audiovisuales: el soporte de 9 idiomas permite generar el mismo guion en inglés, español, francés, alemán, italiano, portugués, japonés, coreano o chino para campañas multiidioma.
- Investigación en cuantización de difusores: el repositorio incluye `scripts/calibrate_dit_mixed.py`, los 8 prompts de calibración y `quantization_policy.json`, lo que permite reproducir la asignación de bits y comparar políticas de precisión mixta.
- Generación de vídeo a partir de imagen para flujos de storyboard: la etiqueta image-to-video y el modo `--nag` con prompt negativo permiten animar fotogramas clave controlando artefactos no deseados (por ejemplo, "plastic smooth skin" o "background music").

## Benchmarks y rendimiento

Paridad de una sola pasada del DiT frente a BF16 (Apple M5 Pro, 64 GiB de RAM unificada, macOS 27.2.1, Python 3.13.18, mlx 0.32.2; latentes aleatorios fijos y embeddings de texto, `sigma=0.72`, semilla 2026, con posiciones RoPE):

| Variante | Tamaño DiT | Coseno vídeo | RMSE vídeo | Coseno audio | RMSE audio |
|---|---:|---:|---:|---:|---:|
| Q8 (afín g64) | 20,59 GB | 0,998559 | 0,05783 | 0,999828 | 0,01231 |
| MXFP8 (g32) | 20,02 GB | 0,988055 | 0,16601 | 0,997458 | 0,04764 |
| Mezcla calibrada (este repo) | 13,20 GB | 0,895729 | 0,48357 | 0,990567 | 0,09083 |
| Q6 (afín g64) | 15,96 GB | 0,987388 | 0,17152 | 0,998246 | 0,03940 |
| MXFP4 (g32) | 10,74 GB | 0,876412 | 0,52283 | 0,964224 | 0,17626 |
| Q4 (afín g64) | 11,32 GB | 0,894526 | 0,49041 | 0,971729 | 0,15998 |

Promediado sobre las semillas 2026, 7 y 99, el coseno de vídeo es 0,970 para Q6, 0,838 para la mezcla calibrada y 0,830 para Q4.

Benchmark end-to-end de 48 clips (6 escenarios x 2 semillas, 12 clips por variante):

| Variante | Tiempo medio de pared | Denoise medio | Segundos por paso | Pico MLX | Delta máx. de swap | Clips silenciosos |
|---|---:|---:|---:|---:|---:|---:|
| Mezcla calibrada (este repo) | 70,28 s | 57,38 s | 5,216 s | 29,45 GB | 0,0 MB | 0 |
| Q8 | 74,19 s | 60,88 s | 5,535 s | 29,45 GB | 0,0 MB | 0 |
| Q6 | 74,69 s | 61,12 s | 5,557 s | 29,45 GB | 0,0 MB | 0 |
| Q4 | 75,17 s | 61,32 s | 5,575 s | 29,45 GB | 0,0 MB | 0 |

Notas visuales del autor: frente a Q4, la mezcla calibrada es más nítida en piel, ojos y superficies húmedas, y mantiene la composición de escena y la estructura de manos de Q6/Q8 en planos de diálogo donde Q4 emborrona manos y cambia el fondo; en algunas semillas puede desplazar el encuadre o la orientación del sujeto respecto a Q8.

## Requisitos de hardware

- VRAM/RAM unificada: el DiT cuantizado ocupa 13,20 GB en disco y en memoria; en el benchmark end-to-end el pico de MLX fue de 29,45 GB, incluyendo los componentes no DiT (fijados a `dgrauet/ltx-2.5-mlx-q8`).
- Hardware de referencia: Apple M5 Pro con 64 GiB de memoria unificada, con 0,0 MB de swap en las 12 ejecuciones por variante.
- Cabe en GPU de consumo: no en el sentido habitual, porque el formato es MLX y está orientado a Apple Silicon; no se han publicado pruebas en GPU NVIDIA o AMD.
- Equipos Apple Silicon recomendados: memoria unificada de 32 GiB como mínimo práctico y 64 GiB para trabajar con margen (el pico medido es 29,45 GB).
- Despliegue: `ltx-2-mlx` 0.19.0 o superior; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI al ser un modelo de difusión en MLX.
- Latencia y throughput: 5,216 s por paso de denoise y 70,28 s de pared medios por clip en el benchmark de 48 clips; 162,5 s para 768x512x97 sin tiles, 416,1 s para 1280x704x97 con 2 tiles y 551,6 s para 1152x768x121 con 3 tiles usando `--video-decoder diffusion`.

## Comparativa con modelos similares

| Variante (mismo modelo base, distinta cuantización) | Tamaño DiT | Coseno vídeo (1 pasada) | Tiempo medio de pared | Licencia |
|---|---:|---:|---:|---|
| Mezcla calibrada (este repo) | 13,20 GB | 0,895729 | 70,28 s | ltx-2.x-community-license |
| Q6 uniforme | 15,96 GB | 0,987388 | 74,69 s | ltx-2.x-community-license |
| Q8 | 20,59 GB | 0,998559 | 74,19 s | ltx-2.x-community-license |
| MXFP4 uniforme | 10,74 GB | 0,876412 | no disponible | ltx-2.x-community-license |
| Q4 uniforme | 11,32 GB | 0,894526 | 75,17 s | ltx-2.x-community-license |

No se proporcionan comparativas con otros modelos de generación de vídeo de la competencia (por ejemplo, otros text-to-video de tamaño parecido); esos datos no están disponibles en la información consultada.

## Limitaciones y advertencias

- Fidelidad inferior a Q6 y Q8: el coseno de vídeo de una pasada es 0,896 frente a 0,987 de Q6 y 0,999 de Q8, y promediado sobre tres semillas baja a 0,838. Si la paridad exacta de semilla con Q8 es crítica, el autor recomienda usar la versión Q6.
- Desplazamiento de encuadre: en algunas semillas la mezcla puede cambiar el encuadre o la orientación del sujeto respecto a Q8.
- Medición dependiente de RoPE: el autor advierte de que una tabla anterior, medida sin posiciones, sobrestimaba la paridad de vídeo de este repositorio.
- Calibración y evaluación comparten los mismos 8 prompts: las cifras de error ponderado por `H_diag` (2,138e4 frente a 3,100e4) proceden del mismo conjunto usado para calibrar.
- Dependencia de terceros: requiere `ltx-2-mlx` 0.19.0 o superior y los componentes no DiT de otro repositorio (`dgrauet/ltx-2.5-mlx-q8`) para una ejecución completa.
- Ecosistema restringido: formato MLX y kernels Metal; no hay soporte publicado para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Licencia comunitaria: `ltx-2.x-community-license` con `license: other`; las condiciones de uso comercial no se detallan en la información disponible y deben consultarse en el fichero `LICENSE`.
- Riesgo de alucinación y sesgos: no hay datos publicados sobre sesgos, tasas de alucinación visual o fallos en manos y texto dentro de vídeo más allá de las notas cualitativas del autor.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados.
- Longitud de contexto y número exacto de parámetros activos o de pasos de muestreo no están disponibles en la documentación proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yuri-rod/LTX-2.5-22B-Distilled-DiT-MXFP4-6bit-8bit-Calibrated
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Versión Q6 uniforme del mismo autor: https://huggingface.co/yuribarreira/LTX-2.5-22B-Distilled-DiT-6bit
- Pack MLX Q8 con los componentes no DiT: https://huggingface.co/dgrauet/ltx-2.5-mlx-q8
- Paper de referencia (etiqueta arxiv): arxiv:2601.03233
- Script de calibración y prompts de calibración: `scripts/calibrate_dit_mixed.py` y `benchmarks/calibration_prompts` dentro del repositorio
- Mapa de capas cuantizadas: `quantization_policy.json` dentro del repositorio
