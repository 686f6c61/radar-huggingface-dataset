# yuribarreira/LTX-2.5-Distilled-MLX-Mixed-Calibrated

## Resumen

LTX-2.5-Distilled-MLX-Mixed-Calibrated es una cuantización en precisión mixta del DiT destilado de 22B de Lightricks/LTX-2.5, publicada por el usuario yuribarreira para ejecutarse sobre Apple Silicon mediante la librería MLX. El paquete empaqueta capas MXFP4, Q6 y Q8 calibradas por activaciones en un único archivo safetensors de 13,20 GB (frente a los 42 GB del modelo BF16 original), lo que permite generar vídeo con audio en equipos de memoria unificada moderada sin salir del ecosistema Metal.

La relevancia del modelo es práctica: demuestra que una asignación greedy de bits guiada por segundas derivadas diagonales de activaciones (H_diag) reduce el error de cuantización un 31 % respecto a un Q6 uniforme siendo 2,76 GB más pequeño, con una pérdida de fidelidad frente a BF16 inferior al 1,3 % en coseno de vídeo y al 1,1 % en coseno de audio. Es un artefacto de inferencia, no un modelo entrenado desde cero: hereda arquitectura, datos y licencia del LTX-2.5 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) destilado, cuantizado en precisión mixta |
| Parametros totales | 22B (modelo base LTX-2.5) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (bits=4, group_size=32), Q6 (bits=6, group_size=64, affine), Q8 (bits=8, group_size=64, affine); embeddings, normas, modulaciones AdaLN y proyecciones de salida en BF16 |
| Idiomas soportados | en, de, es, fr, ja, ko, zh, it, pt |
| Licencia | ltx-2.x-community-license |
| Formato de pesos | safetensors (13,20 GB) |

## Arquitectura y entrenamiento

El componente cuantizado es el transformer destilado (`transformer-distilled.safetensors`) de Lightricks/LTX-2.5, un DiT de 22B para generación conjunta de vídeo y audio. La cuantización se realizó en tres fases: primero se ejecutaron 24 forwards BF16 sobre 8 prompts audiovisuales fuera de muestra en timesteps temprano (sigma=0,90), medio (0,50) y tardío (0,15), acumulando H_diag = E[x²] en las 1.632 capas lineales de `transformer_blocks`; después se asignó el presupuesto de 13,20 GB con un criterio greedy de reducción de error ponderado por byte, resultando en 584 capas MXFP4, 807 capas Q6 y 241 capas Q8; por último se refinó el recorte affine con búsqueda de alpha en {1,0; 0,98; 0,95; 0,92} sobre 19 capas.

El error ponderado por H_diag bajó de 6,400e5 (MXFP4 uniforme) y 2,421e4 (Q6 uniforme) a 1,664e4. El mapa completo de capas está en `quantization_policy.json`. No se dispone de datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado.
- Generación de vídeo a partir de imagen (image-to-video) con audio.
- Generación de audio a partir de texto e imagen (text-to-audio-video, image-to-audio-video).
- Modo destilado (`--distilled`) para reducir pasos de denoising.
- Control de prompt negativo con `--nag` para suprimir elementos no deseados (música de fondo, piel plástica).
- Decodificador de vídeo en modo `diffusion` con soporte de tiled rendering para resoluciones altas.
- Multilingüe en 9 idiomas declarados (en, de, es, fr, ja, ko, zh, it, pt).
- No se documentan tool calling, function calling ni capacidades de agente.

## Casos de uso

- Generación de clips publicitarios en local: con 13,20 GB de pesos y 29,45 GB de pico en MLX, un M5 Pro de 64 GiB puede producir clips 768x512x97 en unos 70 s medios, suficiente para iterar creativamente sin coste de API.
- Prototipado de vídeo con audio para redes sociales: el soporte nativo de audio-vídeo evita un pipeline separado de TTS y sincronización, generando room tone o diálogo junto a la imagen.
- Postproducción de imagen fija a vídeo: la modalidad image-to-video permite animar fotografías o keyframes con movimiento y sonido coherentes en un solo paso.
- Investigación en cuantización de modelos de difusión: el repositorio incluye política de capas y métricas de paridad frente a BF16, útil como referencia reproducible para estudiar asignación de bits guiada por activaciones.
- Evaluación de pipelines MLX en Apple Silicon: sirve como banco de pruebas para medir throughput (5,216 s/paso), swap y pico de memoria en distintos tamaños de salida (768x512x97, 1280x704x97, 1152x768x121).
- Generación de vídeo en entornos con restricciones de privacidad: al ejecutarse íntegramente en local sobre Metal, los prompts y el material audiovisual no salen del equipo.
- Creación de contenido multilingüe: los 9 idiomas declarados permiten generar prompts y audio en español, francés, alemán, japonés, coreano, chino, italiano y portugués sin cambiar de modelo.

## Benchmarks y rendimiento

Paridad de una pasada del DiT frente a BF16 (Apple M5 Pro, 64 GiB, mlx 0.32.2):

| Variante | Tamano DiT | Video Cos | Video RMSE | Audio Cos | Audio RMSE |
|---|---:|---:|---:|---:|---:|
| Q8 (affine g64) | 20,59 GB | 0,999805 | 0,02390 | 0,999681 | 0,01574 |
| MXFP8 (g32) | 20,02 GB | 0,992870 | 0,14793 | 0,994663 | 0,06530 |
| Mixed Calibrated (este repo) | 13,20 GB | 0,987724 | 0,21676 | 0,989421 | 0,09092 |
| Q6 (affine g64) | 15,96 GB | 0,986826 | 0,20015 | 0,996734 | 0,05065 |
| MXFP4 (g32) | 10,74 GB | 0,984554 | 0,21650 | 0,970633 | 0,15176 |
| Q4 (affine g64) | 11,32 GB | 0,816431 | 0,71769 | 0,968157 | 0,15504 |

Benchmark end-to-end de 48 clips (6 escenarios x 2 semillas, 12 clips por variante):

| Variante | Tiempo medio | Denoise medio | s/paso | Pico MLX | Swap delta | Clips silenciosos |
|---|---:|---:|---:|---:|---:|---:|
| Mixed Calibrated (este repo) | 70,28 s | 57,38 s | 5,216 s | 29,45 GB | 0,0 MB | 0 |
| Q8 | 74,19 s | 60,88 s | 5,535 s | 29,45 GB | 0,0 MB | 0 |
| Q6 | 74,69 s | 61,12 s | 5,557 s | 29,45 GB | 0,0 MB | 0 |
| Q4 | 75,17 s | 61,32 s | 5,575 s | 29,45 GB | 0,0 MB | 0 |

Tiempos de decodificación de vídeo en modo diffusion sin swap: 768x512x97 en 162,5 s (sin tiles), 1280x704x97 en 416,1 s (2 tiles) y 1152x768x121 en 551,6 s (3 tiles).

## Requisitos de hardware

- VRAM/unified RAM estimada: 13,20 GB de pesos; pico medido de 29,45 GB en MLX durante la generación a 768x512x97.
- Hardware de referencia: Apple M5 Pro con 64 GiB de memoria unificada, macOS 27.2.1, Python 3.13.18 y mlx 0.32.2.
- No cabe en GPU consumer NVIDIA por el uso de kernels Metal/MLX; requiere Apple Silicon.
- Despliegue: librería `ltx-2-mlx` con soporte de precisión mixta por capa, cargador MXFP4 y `BlockStreamer`; los componentes no DiT se toman de un pack existente como `dgrauet/ltx-2.5-mlx-q8`.
- Throughput medido: 5,216 s por paso de denoising, 57,38 s de denoise medio por clip de 97 frames a 24 fps.
- Swap observado: 0,0 MB en todos los tamaños probados gracias a `--low-ram`.

## Comparativa con modelos similares

| Variante | Tamano DiT | Video Cos | Audio Cos | Tiempo medio | Licencia |
|---|---:|---:|---:|---:|---|
| Mixed Calibrated (este repo) | 13,20 GB | 0,987724 | 0,989421 | 70,28 s | ltx-2.x-community-license |
| Q6 uniforme | 15,96 GB | 0,986826 | 0,996734 | 74,69 s | ltx-2.x-community-license |
| Q8 uniforme | 20,59 GB | 0,999805 | 0,999681 | 74,19 s | ltx-2.x-community-license |
| MXFP4 uniforme | 10,74 GB | 0,984554 | 0,970633 | no disponible | ltx-2.x-community-license |
| Q4 uniforme | 11,32 GB | 0,816431 | 0,968157 | 75,17 s | ltx-2.x-community-license |

## Limitaciones y advertencias

- El modelo es una cuantización, no un modelo nuevo: hereda todos los sesgos y limitaciones del LTX-2.5 original, no documentados en la información disponible.
- Riesgo de alucinación visual y de audio inherente a los modelos de difusión; el autor recomienda usar `--nag` con prompt negativo para suprimir artefactos como música no deseada o piel plástica.
- En algunas semillas la composición o la orientación del sujeto puede diferir respecto a Q8; si se necesita paridad exacta por semilla, el autor recomienda el pack Q6 uniforme.
- La cuantización Q4 uniforme degrada gravemente la fidelidad (coseno de vídeo 0,816), por lo que no es una alternativa válida a este pack.
- Licencia LTX-2.x Community License: no es una licencia permisiva estándar; es necesario revisar sus términos antes de uso comercial. Si se combina con el codificador de texto Gemma de un pack LTX-2.5, aplican también los términos de Gemma y su política de uso prohibido.
- Requiere una versión de `ltx-2-mlx` con soporte de precisión mixta por capa, MXFP4 y `BlockStreamer`; versiones anteriores no cargarán el archivo.
- Solo ejecutable en Apple Silicon con MLX; no hay pesos GGUF ni soporte para CUDA documentado.
- El repositorio no incluye los componentes no DiT (VAE, codificador de texto); hay que combinarlo con otro pack, lo que añade dependencias y requisitos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/yuribarreira/LTX-2.5-Distilled-MLX-Mixed-Calibrated
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Variante Q6 uniforme: https://huggingface.co/yuribarreira/LTX-2.5-22B-Distilled-DiT-6bit
- Pack MLX Q8 de referencia: https://huggingface.co/dgrauet/ltx-2.5-mlx-q8
- Paper referenciado en tags: arxiv:2601.03233 (no verificado)
