# Yakimask/CycleDiffusion

## Resumen
CycleDiffusion (también escrito CyclingDiffusion en la documentación del autor) es un motor de inferencia no oficial para StreamDiffusionV2, publicado por el usuario Yakimask. No aporta pesos nuevos: reutiliza exactamente los pesos de StreamDiffusionV2 (Wan 1.3B, BF16, 512 × 512, 1 paso) e introduce más de 20 optimizaciones de ejecución en el pipeline de video-a-video, sin recurrir a destilación, cuantización INT8 ni TensorRT.

Su relevancia radica en que consigue ejecutar generación de video en tiempo real sobre una única RTX 3060 de 12 GB, un hardware de gama media. Según las mediciones del autor (18 de diciembre de 2026, mismo PC), pasa de 2,81 fps totales y 3,04 fps en régimen estacionario con StreamDiffusionV2 sin modificar a 6,29 fps totales y 9,22 fps estacionarios, con caídas de calidad medibles en detalle facial, contornos finos y zonas luminosas.

El repositorio está etiquetado para Windows x64 y GPUs de arquitectura sm_86 (generación RTX 30), con soporte declarado de japonés e inglés y licencia Apache 2.0.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de Wan 1.3B con encoder/decoder temporal, sobre el pipeline StreamDiffusionV2 |
| Parámetros totales | 1.3B (modelo base Wan 1.3B; no incluye el text encoder de 11 GB, que se carga una vez y se libera) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de video-a-video, no de texto; procesa 4 fotogramas por bloque sobre clips de 81 o más fotogramas) |
| Tipos de cuantización | BF16 únicamente (el autor indica que no emplea INT8 ni TensorRT) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos originales de StreamDiffusionV2 (unos 23,2 GB), descargados mediante `fetch_weights.py` desde la distribución oficial; el repo no aloja pesos (tamaño 0,0 GB) |

## Arquitectura y entrenamiento
El modelo no entrena nada nuevo: los pesos son idénticos a los de StreamDiffusionV2, un pipeline de difusión de video-a-video de un solo paso construido sobre el DiT Wan 1.3B. La aportación de CycleDiffusion es exclusivamente de inferencia y se organiza en tres bloques: entrada (encoder), cuerpo (DiT) y salida (decoder).

En la entrada destaca "Pedal Skip", que evita calcular fotogramas reconstruibles por interpolación a partir de los fotogramas contiguos, con un factor de agresividad ajustado dinámicamente entre 0,75 y 1,30 según el cambio observado en los dos fotogramas siguientes; además se reutilizan bloques de las etapas 512, 256 y 128 cuando el movimiento es pequeño (con un límite de tres reutilizaciones consecutivas y cancelación tras movimiento brusco), se fusionan operaciones CUDA (reducción 3×3×3 temporal en un solo pase, normalización+activación, suma residual), se usa Winograd en la etapa 128 y se reescribe la reducción 2× a una convolución sin filas ni columnas sobrantes. En el DiT se aplica RoPE en un único kernel, un atajo en la actualización de KV cache cuando ya está saturada, y FlashAttention 2.7.4; el autor descartó recortar posiciones en el DiT porque reducía la coincidencia de contorno de 64,593 % a 42,372 % en el clip de boxeo.

En la salida, "Spotlight Decode" puntúa regiones de 16 × 16 según movimiento, máximo movimiento e incremento de brillo y solo ejecuta el cálculo real en 16 (etapas 128 y 256) o 20 (etapa 512) regiones; los 8 bloques residuales de las etapas de ampliación se sustituyen por una aproximación lineal ajustada con los primeros fotogramas; se fusionan ampliación 2× y convolución en cuatro fases; se calculan 3 fotogramas y se interpolan 4; y se añaden corrección de estelas y compensación de brillo. El pipeline solapa CPU y GPU con copia asíncrona con 4 búferes. No hay datos públicos sobre el corpus de entrenamiento de Wan 1.3B en la información disponible, ni de RLHF o DPO.

## Capacidades
- Generación de video a partir de video (video-to-video) a 512 × 512 en un solo paso de difusión, con pesos de Wan 1.3B en BF16.
- Ejecución en tiempo real sobre una sola GPU de 12 GB, con los valores reportados por el autor (6,29 fps totales, 9,22 fps estacionarios en un clip de boxeo de 81 fotogramas).
- Interpolación implícita: el decoder calcula internamente 3 fotogramas y entrega 4, generando el restante a partir del movimiento.
- Reducción adaptativa del trabajo por contenido: el número de fotogramas procesados en la entrada varía según el movimiento (24 de 81 en el clip "bird", 27 de 81 en "original", 72 de 81 en "boxing").
- Control de la calidad frente a la velocidad: comprobaciones por ejecución de las optimizaciones activadas, registradas en `features.json`, que abortan la ejecución si alguna deja de aplicarse.
- Soporte de indicaciones textuales en inglés (la indicación de referencia usada en las mediciones es "A futuristic cybernetic robot, detailed metallic surface, cinematic lighting"), con almacenamiento en caché de indicaciones fijas para evitar recargar el text encoder de 11 GB.
- Reprocesado de video pregrabado y entrada desde cámara según la documentación del pipeline, aunque las mediciones publicadas excluyen la latencia de lectura/escritura y de captura de cámara.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión generalista, audio ni matemáticas; es un motor de video-a-video.

## Casos de uso
- Estilización de video en directo o casi en directo: con 9,22 fps estacionarios en una RTX 3060, es viable aplicar un estilo visual fijo a una retransmisión o a una webcam en equipos de gama media sin GPU profesional.
- Prototipado de filtros generativos para creadores de contenido: el flujo de un paso, con indicación fija cacheada, reduce el coste por iteración frente a un pipeline de difusión multi-paso y permite probar estilos con presupuestos de 12 GB de VRAM.
- Investigación en optimización de inferencia: las 22 técnicas documentadas con ficheros fuente concretos (`fusion_entry.py`, `select67.py`, `dit_rotate.cu`, `phase_up.py`, etc.) sirven como base reproducible para mediciones de ablación sobre un mismo clip y un mismo hardware.
- Benchmarking comparativo de pipelines de video: el repositorio incluye tres videos de referencia ("boxing", "bird", "original") de 81 fotogramas, la opción `--baseline` y métricas de coincidencia de contorno en movimiento, estelas y coincidencia de brillo, lo que facilita comparar configuraciones.
- Evaluación de la relación calidad/velocidad en hardware de consumo: los datos de 24, 27 y 72 fotogramas procesados frente a 81 muestran el compromiso entre contenido en movimiento y tasa de refresco, útil para decidir umbrales en producto.
- Aplicaciones de transmisión de 512 × 512 en un único equipo: al no usar INT8 ni TensorRT, se evitan las dependencias de compilación asociadas y el despliegue se limita a Windows x64, sm_86, Python 3.13, PyTorch 2.6.0+cu124 y FlashAttention 2.7.4.post1.
- Análisis de artefactos y control de calidad: las métricas de estela y coincidencia de brillo permiten detectar en el propio pipeline cuándo el contenido supera los umbrales de fidelidad aceptables.

## Benchmarks y rendimiento
Mediciones del autor con StreamDiffusionV2 como referencia (18 de diciembre de 2026, mismo PC, clip de boxeo, 81 imágenes, una ejecución por configuración):

| Métrica | StreamDiffusionV2 | CycleDiffusion |
|---|---:|---:|
| FPS totales | 2,81 | 6,29 |
| FPS estacionarios | 3,04 | 9,22 |
| Encoder / 4 fotogramas | 386,51 ms | 124,16 ms |
| DiT / 4 fotogramas | 263,04 ms | 222,45 ms |
| Decoder / 4 fotogramas | 663,64 ms | 82,04 ms |

Calidad frente a StreamDiffusionV2 como referencia (3 clips de 81 fotogramas):

| Clip | Fotogramas procesados | FPS estacionarios | FPS totales | Coincidencia de contorno en movimiento | Estelas | Coincidencia de brillo |
|---|---:|---:|---:|---:|---:|---:|
| Bird | 24 / 81 | 10,87 | 7,01 | 82,44 % | 1,53 % | 4,25 % |
| Original | 27 / 81 | 10,57 | 6,90 | 72,75 % | 5,60 % | 16,41 % |
| Boxing | 72 / 81 | 8,94 | 6,16 | 61,23 % | 5,68 % | 57,62 % |

Experimento descartado: reducir un 25 % de posiciones en la entrada del DiT bajó el tiempo por 4 fotogramas de 220,54 ms a 161,87 ms (media de 3 videos), pero empeoró la coincidencia de contorno del clip de boxeo de 64,593 % a 42,372 % y aumentó las estelas de 4,431 % a 7,955 %.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes de video como VBench) en la información disponible.

## Requisitos de hardware
- VRAM: los pesos ocupan unos 23,2 GB en disco y el pipeline está ajustado para caber en 12 GB en BF16. El text encoder de 11 GB se ejecuta una sola vez en GPU y se libera de inmediato; las indicaciones fijas se pueden almacenar y reutilizar.
- GPU recomendadas (verificadas): NVIDIA de arquitectura sm_86, como la RTX 3060 de 12 GB. Los kernels CUDA propios están compilados para esa generación; el autor declara no haber validado otras GPU ni Linux.
- Elevación a otras GPU: no disponible. No hay datos publicados sobre A100, H100, RTX 4090 ni serie 40, y los kernels personalizados están orientados a sm_86.
- Entre las GPU de consumo, la RTX 3060 de 12 GB es el objetivo declarado; no hay soporte confirmado para variantes de 8 GB.
- Despliegue: entorno Windows x64 con Python 3.13, PyTorch 2.6.0+cu124 y FlashAttention 2.7.4.post1, con parches sobre el código upstream fijado a un commit concreto y pesos obtenidos con `fetch_weights.py`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son runtimes de texto, no aplicables a este pipeline de difusión).
- Latencia y rendimiento estimados: 124,16 ms por 4 fotogramas en encoder, 222,45 ms en DiT y 82,04 ms en decoder; el tiempo total equivale a 6,29 fps en el clip de boxeo. Estas cifras excluyen la carga del modelo, la lectura y escritura del video y la latencia de cámara.
- Entrada requerida: video de 81 fotogramas o más, reducido a 512 × 512; indicaciones de texto fijas o almacenadas.

## Comparativa con modelos similares
| Modelo / motor | Parámetros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CycleDiffusion (sobre StreamDiffusionV2 + Wan 1.3B) | 1,3B (+ text encoder de 11 GB auxiliar) | 512 × 512, bloques de 4 fotogramas, clips de 81+ fotogramas | 6,29 fps totales / 9,22 fps estacionarios (RTX 3060 12 GB) | Apache 2.0 | Repo de 0,0 GB: solo código y parches; pesos desde la distribución oficial de StreamDiffusionV2 |
| StreamDiffusionV2 (referencia) | 1,3B (Wan 1.3B) | 512 × 512, BF16, 1 paso | 2,81 fps totales / 3,04 fps estacionarios | Apache 2.0 | Upstream público en GitHub |
| Otros pipelines de video-a-video de difusión de una pasada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones con otros motores de video en tiempo real (por ejemplo, variantes basadas en SDXL-Turbo o modelos de difusión de video de mayor tamaño) en la información proporcionada.

## Limitaciones y advertencias
- Es un proyecto no oficial y de un solo autor, con 0 descargas y 0 likes en el momento de la consulta, y una fecha de creación y actualización del 18 de diciembre de 2026; no existe validación independiente de los resultados.
- Las mediciones son de una sola ejecución por configuración en un único equipo; no hay intervalos de confianza ni repeticiones.
- Las cifras de fps incluyen la interpolación y excluyen la carga de modelos, la lectura y escritura de video y la latencia de cámara; la tasa real en producción será inferior.
- No se verifica que los pesos sean exactamente los originales de StreamDiffusionV2 más allá de la afirmación del autor; el repo no aloja pesos (0,0 GB), por lo que hay que obtenerlos de una fuente externa y su integridad no está comprobada aquí.
- Dependencia de un fork no oficial con parches sobre un commit fijado del upstream y de kernels CUDA propios: el mantenimiento y la actualización con nuevas versiones de PyTorch no están garantizados.
- Compatibilidad limitada a Windows x64 y sm_86; Linux y otras generaciones de GPU no están probadas, lo que restringe el despliegue en producción estándar.
- Degradación de calidad explícitamente reconocida: pérdida de detalle facial, contornos finos y zonas luminosas; en el clip de boxeo, las caras y los bordes se vuelven más suaves y aparecen estelas tenues en los puños; la coincidencia de brillo cae al 57,62 % en ese clip.
- Comportamiento dependiente del contenido: la tasa de salida varía por clip (10,87 fps en "bird" frente a 8,94 fps en "boxing") porque el número de fotogramas procesados se adapta al movimiento; la previsibilidad de latencia es reducida.
- La salida depende de que las comprobaciones de activación de optimizaciones no fallen: si una técnica deja de aplicarse, la ejecución se detiene, lo que puede provocar fallos en entornos modificados.
- Idiomas documentados: japonés e inglés; el texto de la indicación de referencia está en inglés. No hay datos sobre otros idiomas.
- La licencia Apache 2.0 cubre el código del repositorio, pero el uso comercial de los pesos de Wan 1.3B depende de la licencia de su distribución oficial, no detallada en la información disponible.
- Etiquetas de tarea como "benchmarking" y "cuda" indican que el objetivo es la medición de prestaciones; el autor declara explícitamente no reclamar novedad técnica, sino combinar ideas existentes.

## Enlaces
- Hugging Face: https://huggingface.co/Yakimask/CycleDiffusion
- README principal (japonés): https://huggingface.co/Yakimask/CycleDiffusion/blob/main/README.md
- README en inglés: https://huggingface.co/Yakimask/CycleDiffusion/blob/main/README_en.md
- Documentación de arquitectura: docs/Architecture.md
- Resultados de medición: BENCHMARKS.md
- Experimentos comparativos: docs/Experiments.md
- Trabajo relacionado: docs/RelatedWork.md
- Nota sobre código upstream: upstream/NOTICE.md
- Instrucciones de instalación: SETUP.md
- Script de descarga de pesos: fetch_weights.py
- Videos de comparación: assets/compare_boxing.webp, assets/compare_bird.webp, assets/compare_original.webp (y sus versiones .mp4)
- Código fuente destacado: src/fusion_entry.py, src/sweep_gate.py, src/late_gate.py, src/adaptive_motion.py, src/motion_guard512.py, src/shared_windows.py, src/win_encoder.py, src/norm_act.cu, src/norm_reuse.cu, src/residual96.cu, src/block_act.cu, src/winograd.py, src/dit_rotate.cu, src/dit_fast.py, src/local_fa2.py, src/select67.py, src/cpu_select.py, src/split67.py, src/adopt_split67.py, src/folded_matrix.py, src/phase_up.py, src/temporal88.py, src/history_mid.py, src/clear26.py, src/light74.py, src/pipeline.py, src/fusion_check.py
- Repositorio upstream StreamDiffusionV2: no disponible en la información proporcionada (el autor indica obtenerlo fijado a un commit concreto desde SETUP.md)
