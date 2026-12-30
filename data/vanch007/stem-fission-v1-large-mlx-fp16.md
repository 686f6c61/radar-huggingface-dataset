# vanch007/stem-fission-v1-Large-mlx-fp16

## Resumen

Stem Fission `v1-Large` (MLX `float16`) es una conversión a Apple Silicon del modelo `facebook/stem-fission` `v1-Large` de Meta FAIR, orientada a la separación de fuentes musicales en cuatro pistas (vocals, drums, bass y other como residuo). El checkpoint original cuenta con 1.034.064.688 parámetros y esta versión lo porta al framework MLX en precisión `float16` (1,97 GB de pesos, 2,1 GB de repositorio) para ejecutarse sin PyTorch ni TorchCodec en tiempo de inferencia.

El modelo resuelve el problema clásico del audio-to-audio: dado un tema musical estéreo a 44,1 kHz, aislar cada componente para tareas de remezcla, producción, transcripción o eliminación de voz. Su relevancia actual radica en que ofrece una ruta de inferencia completamente nativa en macOS con GPU Metal, lo que permite ejecutar un separador de 1.000 millones de parámetros en equipos de consumo Apple con 24 GB o más de memoria unificada.

Se distribuye bajo licencia MIT, con soporte en la librería `mlx-audio` y una API de Python (`StemFission.from_pretrained`) más una CLI (`mlx_audio.sts.generate`). Existen checkpoints hermanos de menor tamaño y una variante específica de dereverberación vocal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de separación de fuentes de audio basado en encoder de audio (derivado de PupuM2D) con separadores por pista; detalles internos no disponibles |
| Parametros totales | 1.034.064.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio en ventanas; presets con overlap de 4x) |
| Tipos de cuantizacion | `float16` (única incluida en este repositorio) |
| Idiomas soportados | No disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva del checkpoint `facebook/stem-fission` de Meta FAIR, documentado en el paper `arXiv:2612.27694`. El audio encoder procede del proyecto PupuM2D (también MIT). No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco se especifica si la arquitectura es transformer pura, híbrida o de otro tipo.

La innovación práctica de esta conversión es la portabilidad a MLX: el modelo ejecuta los tres separadores (vocals, drums, bass) de forma independiente y calcula `other` como residuo (`mixture - (vocals + drums + bass)`), con un error máximo de suma de 0,0 y un SNR de suma de 158,37 dB. El pipeline admite presets de calidad (`medium`, `highest`) con múltiples pasadas y solapamiento 4x para refinamiento.

## Capacidades

- Separación de audio musical en cuatro pistas: `vocals`, `drums`, `bass` y `other` (residuo).
- Extracción selectiva de pistas: se pueden solicitar subconjuntos (por ejemplo `["vocals", "other"]`) para omitir separadores y acelerar la inferencia unas 2,67 veces.
- Procesamiento de audio estéreo a 44,1 kHz.
- Presets de calidad: `medium` y `highest` (3 pasadas × 4x overlap).
- Mode de refinamiento con múltiples pasadas (3 pasadas verificadas en los benchmarks de paridad).
- Inferencia nativa en Apple Silicon con Metal, sin PyTorch ni TorchCodec.
- API Python (`StemFission.from_pretrained`) y CLI (`mlx_audio.sts.generate`).
- No dispone de tool calling, agentes, visión, razonamiento textual ni capacidades multilingües: es un modelo puramente audio-to-audio.

## Casos de uso

- **Karaoke y eliminación de voz**: ejecutar `model.generate("song.wav", stems=["vocals", "other"])` para obtener la pista vocal aislada y la instrumental residual; el subconjunto de dos pistas es 2,67 veces más rápido que los tres separadores completos.
- **Remezcla y producción musical en macOS**: separar un tema de 3 minutos en 4 pistas (tiempo medido: 646,48 s en preset `medium` sobre M3 Max) para rebalancear volúmenes, sustituir la batería o procesar el bajo por separado en un DAW.
- **Transcripción y análisis musical**: aislar `vocals` para alimentar un sistema de reconocimiento de voz o de letras, o `drums`/`bass` para transcripción rítmica y armónica, reduciendo el ruido de las demás fuentes.
- **Dereverberación vocal en producción**: combinar la salida de `vocals` con el checkpoint hermano `dereverb-v1-Large` para limpiar reverberación en grabaciones antes de su publicación.
- **Preprocesado en pipelines de datos de audio**: integrar la CLI en scripts batch que procesen carpetas de temas y generen datasets etiquetados por pista para investigación en MIR (Music Information Retrieval).
- **Prototipado en investigación sin GPU NVIDIA**: usar MLX para reproducir resultados del paper `arXiv:2612.27694` en un Mac portátil con 24 GB o más, evitando dependencias de CUDA.
- **Evaluación de calidad con presets**: emplear `highest` (3 pasadas × 4x overlap, 708,64 s para 30 s de audio) para material de referencia o validación de paridad (51,65 dB SNR frente a la referencia PyTorch fp32 CPU).

## Benchmarks y rendimiento

Datos medidos en un Mac con M3 Max de 128 GB frente a la referencia oficial `facebookresearch/stem-fission` PyTorch `fp32` CPU sobre una pista estéreo de 44,1 kHz:

| Metrica | Valor |
|---|---|
| Paridad (8 s, vocals, float16 vs PyTorch fp32 CPU, 3 pasadas) | 51,65 dB SNR (max_abs 1,93e-3, mean_abs 1,40e-4) |
| Velocidad (30 s, medium, 4 pistas) | 124,08 s (0,24x tiempo real) |
| Pico Metal (30 s, medium, 4 pistas) | 10,09 GB |
| Pico RSS (30 s, medium, 4 pistas) | 2,24 GB |
| Subconjunto vocals-only (30 s, medium) | 46,47 s (0,65x tiempo real), 2,67x más rápido |
| Tema completo (180 s, medium, 4 pistas) | 646,48 s (0,28x tiempo real) |
| Pico Metal (180 s, medium, 4 pistas) | 10,19 GB |
| Pico RSS (180 s, medium, 4 pistas) | 2,88 GB |
| Preset `highest` (30 s, 4 pistas, 3 pasadas × 4x overlap) | 708,64 s (0,04x tiempo real) |
| Pico Metal (highest) | 10,09 GB |
| Error de suma del residuo `other` | sum_max_abs_err 0,0; sum_snr 158,37 dB |

No se han publicado en la información disponible resultados de benchmarks estándar de separación (SDR/SIR/SAR) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- **VRAM/memoria unificada**: pico Metal de 10,09 a 10,19 GB según duración; recomendado 24 GB o más en Mac. En equipos de 16/18 GB es necesario cerrar pestañas de navegador pesadas y descargar modelos previos (como `dereverb-v1-Large`).
- **GPU**: Apple Silicon con Metal (medido en M3 Max). No se documenta soporte para GPU NVIDIA, AMD ni CPU fuera de la referencia PyTorch oficial.
- **¿Cabe en GPU de consumo?**: sí, en Apple Silicon de gama alta con 24 GB o más de memoria unificada. Para Macs de 16 GB existe el checkpoint hermano `stem-fission-v1-Small-mlx-fp16` (446M parámetros, 846,1 MB, 5,03 GB de Metal).
- **Opciones de despliegue**: `mlx-audio` (Python y CLI). No se documentan vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de texto.
- **Latencia y throughput**: 0,24x tiempo real en `medium` (4 pistas), 0,65x en vocals-only y 0,04x en `highest`; es decir, más lento que el tiempo real salvo con subconjuntos de pistas en equipos de gama alta.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| `vanch007/stem-fission-v1-Large-mlx-fp16` (este) | 1.034.064.688 | safetensors MLX fp16 | MIT | Apple Silicon (MLX) | 4 pistas, 1,97 GB, pico Metal ~10 GB |
| `vanch007/stem-fission-v1-Small-mlx-fp16` | 444M | safetensors MLX fp16 | MIT | Apple Silicon (MLX) | 846,1 MB, 3 min en 54,7 s, 5,03 GB Metal; ideal para 16 GB |
| `vanch007/stem-fission-dereverb-v1-Large-mlx-fp16` | 909M | safetensors MLX fp16 | MIT | Apple Silicon (MLX) | 1,73 GB, específico de dereverberación vocal |
| `facebook/stem-fission` (original) | 1.034M (v1-Large) | PyTorch | MIT | PyTorch (CPU/GPU) | Referencia oficial; requiere PyTorch y TorchCodec |

No se dispone de comparativa con otros separadores de la misma categoría (por ejemplo Demucs o Spleeter) en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos**: no hay información sobre la composición del dataset de entrenamiento ni sobre sesgos por género musical, idioma vocal o tipo de grabación.
- **Alucinación/artefactos**: la separación puede introducir artefactos de reconstrucción; el residuo `other` se calcula por sustracción y puede acumular errores de las tres pistas.
- **Contexto y duración**: el modelo procesa ventanas con solapamiento 4x; el preset `highest` es 15 veces más lento que `medium` (708,64 s frente a 124,08 s para 30 s), lo que limita su uso interactivo.
- **Idiomas**: no disponible; no aplica a un modelo de audio, pero las pistas vocales en idiomas poco representados en el entrenamiento podrían degradar la separación.
- **Licencia**: MIT para código y pesos según la model card; se cita atribución a Meta FAIR Stem Fission (`arXiv:2612.27694`) y a PupuM2D (MIT). Verificar los términos del checkpoint original antes de uso comercial en producción.
- **Dependencias**: requiere la versión de `mlx-audio` con soporte para `stem_fission` (repositorio de Neywa-Labs); sin ese soporte, el modelo no carga.
- **Hardware**: pico Metal de ~10 GB y pico RSS de ~2,9 GB; no funciona en Macs de 8 GB y en 16 GB obliga a liberar memoria antes de cargar el modelo.
- **Paridad**: la verificación de 51,65 dB SNR se realizó solo sobre 8 s y la pista `vocals`; no consta validación de paridad para `drums`, `bass` u otras duraciones.
- **Metadatos de procedencia**: los pesos se convirtieron desde checkpoints oficiales con prefijos SHA-256 `8045edcd` / `9b7b98a7` / `d6cba0a7` / `ebeedc44`; no se publican hashes completos ni scripts de conversión en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/stem-fission-v1-Large-mlx-fp16
- Modelo base: https://huggingface.co/facebook/stem-fission
- Repositorio oficial: https://github.com/facebookresearch/stem-fission
- Paper: `arXiv:2612.27694`
- Librería `mlx-audio`: https://github.com/Neywa-Labs/mlx-audio
- Encoder PupuM2D: https://github.com/sizigi/PupuM2D
- Checkpoint hermano Small: https://huggingface.co/vanch007/stem-fission-v1-Small-mlx-fp16
- Checkpoint hermano dereverb: https://huggingface.co/vanch007/stem-fission-dereverb-v1-Large-mlx-fp16
