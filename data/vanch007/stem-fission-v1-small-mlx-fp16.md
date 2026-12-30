# vanch007/stem-fission-v1-Small-mlx-fp16

## Resumen

Stem Fission `v1-Small` en formato MLX `float16` es una conversión del modelo `facebook/stem-fission` de Meta FAIR (444M de parámetros) para separación de fuentes musicales en cuatro pistas (voz, batería, bajo y "other"). La conversión, publicada por `vanch007`, permite ejecutar la inferencia íntegramente en Apple Silicon con MLX, sin PyTorch ni TorchCodec en tiempo de ejecución, y con un tamaño de pesos de 846,1 MB en un repositorio de 0,9 GB.

La relevancia de esta variante radica en su eficiencia en hardware de consumo: según las mediciones del autor en un M3 Max de 128 GB, procesa una canción completa de 3 minutos y cuatro pistas en 54,69 s (3,29× tiempo real) con un pico de memoria Metal de 5,03 GB, lo que la hace viable en Macs de 16 GB o 18 GB. Además, la cuantización en `float16` con acumulación de varianza en `float32` dentro de `RMSNorm` mantiene una paridad de 55-63 dB de SNR frente a la referencia PyTorch `fp32` en CPU.

Se trata de un modelo de audio-audio de la familia Stem Fission, con licencia MIT y disponibilidad en Hugging Face bajo la librería `mlx-audio`. No se dispone de información sobre idiomas soportados, benchmarks estandarizados ni datos de entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Stem Fission (audio encoder derivado de PupuM2D); detalles internos no disponibles |
| Parámetros totales | 443.548.752 (~444M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantización | `float16` (MLX); el modelo base soporta `fp32` y `bfloat16` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX `safetensors` (846,1 MB) |
| Pipeline | `audio-to-audio` |
| Librería | `mlx-audio` |
| Modelo base | `facebook/stem-fission` |
| Tamaño del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

La documentación disponible indica que Stem Fission `v1-Small` es un modelo de separación de fuentes musicales de 444M de parámetros cuyo codificador de audio deriva de PupuM2D (también MIT). La conversión a MLX emplea pesos `float16` y preserva acumulación de varianza en `float32` dentro de `RMSNorm`, lo que según el autor aporta entre 20 y 22 dB de SNR adicional respecto a `bfloat16` al mismo tamaño.

No se han publicado en la información proporcionada detalles sobre el conjunto de datos de entrenamiento, número de tokens o frames, composición del corpus musical, ni sobre el uso de técnicas de alineamiento como RLHF o DPO. Los pesos originales provienen del checkpoint oficial de Meta FAIR con prefijos SHA-256 `da2aaa09` y `967e9642`, y el trabajo asociado está referenciado con el identificador `arXiv:2612.27694`.

## Capacidades

- Separación de audio musical en cuatro pistas: `vocals`, `drums`, `bass` y `other`.
- Procesamiento de audio estéreo a 44,1 kHz (según los benchmarks del autor).
- Control de calidad de inferencia mediante el parámetro `quality` (`medium`, `highest`).
- Inferencia sin dependencias de PyTorch ni TorchCodec (solo MLX y `mlx-audio`).
- Ejecución en Apple Silicon con aceleración Metal.
- Integración programática mediante Python (`StemFission.from_pretrained`) y CLI (`mlx_audio.sts.generate`).
- No se documentan capacidades de texto, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- **Producción musical y remezclas**: separar una mezcla en pistas individuales para reeditar voces, sustituir batería o reequilibrar el bajo sin contar con los archivos originales del proyecto.
- **Karaoke y versiones instrumentales**: generar automáticamente la pista `vocals` aislada o su complemento instrumental para publicar versiones sin voz en plataformas de audio.
- **Muestreo y creación de librerías**: extraer `drums` o `bass` de grabaciones para construir bancos de samples con fines creativos o educativos.
- **Procesado en local en Macs de consumo**: ejecutar la separación de una canción de 3 minutos en 54,69 s con 5,03 GB de pico de memoria, lo que permite integrar el modelo en flujos de trabajo de estudio en un Mac de 16 GB o 18 GB.
- **Análisis musicológico y de audio**: obtener pistas aisladas para estudios de armonía, transcripción de bajo o análisis rítmico de la batería.
- **Preprocesado para otros modelos de audio**: generar versiones limpias de voz o de acompañamiento antes de alimentar sistemas de reconocimiento, transcripción o generación musical.
- **Automatización por lotes con CLI**: procesar directorios de canciones con `mlx_audio.sts.generate` en pipelines locales sin depender de servicios en la nube.
- **Investigación en separación de fuentes**: servir como referencia reproducible en Apple Silicon con paridad verificada frente a la implementación PyTorch en CPU (55-63 dB de SNR).

## Benchmarks y rendimiento

El autor publica mediciones propias frente a la referencia oficial `facebookresearch/stem-fission` en PyTorch `fp32` sobre CPU, con audio estéreo a 44,1 kHz en un M3 Max de 128 GB.

| Prueba | MLX `float16` | Referencia PyTorch | Mejora |
|---|---|---|---|
| SNR `vocals` (coro 8 s) | 62,42 dB | — | — |
| SNR `drums` (coro 8 s) | 63,18 dB | — | — |
| SNR `bass` (coro 8 s) | 59,19 dB | — | — |
| SNR `other` (coro 8 s) | 55,22 dB | — | — |
| Tiempo 30 s, `medium` | 11,02 s (2,72× RT) | 13,80 s (MPS `fp16`) / 11,94 s (MPS `bf16`) | 1,25× frente a MPS `fp16` |
| Tiempo 8 s | — | 32,80 s (CPU) | 13,7× |
| Canción completa 180 s, `medium`, 4 pistas | 54,69 s (3,29× RT) | — | — |
| 30 s, `highest`, 4 pistas | 21,54 s (1,39× RT) | — | — |

Recursos observados en la ejecución de 180 s: carga del modelo en 0,043 s, pico de memoria Metal de 5,03 GB (4,93 GB en la prueba de 30 s en `highest`) y pico de RSS de 1,96 GB.

No se han publicado resultados de benchmarks estandarizados (SDR, BLEU, MMLU u otros) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: 5,03 GB de pico en Metal para una canción completa de 3 minutos y 4 pistas; 4,93 GB en la inferencia de 30 s con calidad `highest`.
- **Macs recomendados**: el autor indica que cabe holgadamente en Macs de 16 GB o 18 GB con un navegador abierto; verificado en M3 Max de 128 GB. Para el modelo hermano `v1-Large` (1,97 GB, 10,19 GB de Metal) recomienda 24 GB o más.
- **GPUs de consumo**: no se documenta soporte para GPUs NVIDIA, AMD o ROCm; la conversión está dirigida exclusivamente a Apple Silicon mediante MLX.
- **Opciones de despliegue**: `mlx-audio` (CLI `mlx_audio.sts.generate` y API Python `StemFission`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 2,72× tiempo real en 30 s con calidad `medium`, 3,29× tiempo real en 180 s con `medium`, y 1,39× tiempo real con `highest` en 30 s (M3 Max 128 GB).
- **Almacenamiento**: repositorio de 0,9 GB; pesos `float16` de 846,1 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Peso | Memoria pico | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|---|
| `vanch007/stem-fission-v1-Small-mlx-fp16` | 444M | 846,1 MB | 5,03 GB (Metal) | MIT | Apple Silicon (MLX) | Inferencia sin PyTorch ni TorchCodec |
| `vanch007/stem-fission-v1-Large-mlx-fp16` | 1.034M (1,034B) | 1,97 GB | 10,19 GB (Metal) | MIT | Apple Silicon (MLX) | Recomendado para Macs de 24 GB o más |
| `vanch007/stem-fission-dereverb-v1-Large-mlx-fp16` | 909M | 1,73 GB | No disponible | MIT | Apple Silicon (MLX) | Especializado en dereverberación de voz, no en separación de 4 pistas |
| `facebook/stem-fission` `v1-Small` | 444M | No disponible | No disponible | MIT | PyTorch (CPU/MPS/CUDA según implementación) | Checkpoint oficial de Meta FAIR, referencia de paridad |

No se han proporcionado datos comparativos frente a otros modelos de separación de fuentes (por ejemplo, Demucs o Spleeter) en la información disponible.

## Limitaciones y advertencias

- **Alcance funcional**: el modelo está especializado en separación de cuatro pistas; no genera texto, no procesa imagen y no dispone de capacidades de razonamiento o tool calling.
- **Plataforma**: la conversión MLX está pensada exclusivamente para Apple Silicon; no se documenta funcionamiento en GPUs NVIDIA, AMD ni en entornos Linux con CUDA.
- **Idiomas y datos de entrenamiento**: no se ha publicado información sobre idiomas, géneros musicales cubiertos ni composición del corpus de entrenamiento, por lo que el rendimiento fuera de la distribución musical esperada es desconocido.
- **Alucinación y artefactos**: no se han publicado métricas estandarizadas de SDR ni evaluaciones cualitativas sobre artefactos en pasajes complejos; las cifras disponibles son de SNR frente a la referencia PyTorch, no de calidad perceptual.
- **Dependencia de `mlx-audio`**: requiere una versión de `mlx-audio` con soporte específico para el módulo `stem_fission`, lo que condiciona la reproducibilidad en versiones futuras o anteriores de la librería.
- **Modelo recién publicado**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por la comunidad es inexistente.
- **Licencia MIT**: permite uso comercial y redistribución siempre que se mantenga la atribución y el texto de licencia; conviene verificar también las condiciones del modelo base `facebook/stem-fission` y de PupuM2D, ambos citados como MIT.
- **Calidad frente a velocidad**: el modo `highest` reduce el throughput a 1,39× tiempo real, lo que debe tenerse en cuenta en flujos de producción por lotes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/stem-fission-v1-Small-mlx-fp16
- Modelo base: https://huggingface.co/facebook/stem-fission
- Repositorio oficial de Meta FAIR: https://github.com/facebookresearch/stem-fission
- Librería `mlx-audio`: https://github.com/Neywa-Labs/mlx-audio
- Codificador PupuM2D: https://github.com/sizigi/PupuM2D
- Modelo hermano `v1-Large`: https://huggingface.co/vanch007/stem-fission-v1-Large-mlx-fp16
- Modelo hermano `dereverb-v1-Large`: https://huggingface.co/vanch007/stem-fission-dereverb-v1-Large-mlx-fp16
- Referencia bibliográfica citada: `arXiv:2612.27694`
