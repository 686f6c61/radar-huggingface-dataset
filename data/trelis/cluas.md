# Trelis/Cluas

## Resumen

Cluas (v1) es un modelo de reconocimiento automático del habla (ASR) para irlandés (Gaeilge) e inglés, desarrollado por Trelis Research. Se construye a partir de `Qwen/Qwen3-ASR-1.7B` mediante preentrenamiento continuado con 100 millones de tokens en irlandés y ajuste fino sobre 312 horas de audio multidiálecto en irlandés e inglés, incluyendo habla del Gaeltacht con licencia CC BY 4.0 procedente de Canúint.ie, debates parlamentarios y pódcasts y radio comunitaria no profesional.

El modelo tiene 2.038.052.480 parámetros (aproximadamente 2.0B) y se distribuye bajo licencia Apache-2.0. Su principal valor diferencial es la producción de ortografía irlandesa completa (fadas, mutaciones, mayúsculas y puntuación) manteniendo una precisión sólida en inglés, con detección automática de idioma entre irlandés e inglés. Además, permite controlar el formato de números y la conservación de muletillas mediante indicaciones en el prompt del sistema.

El repositorio incluye pesos en BF16, cuantización 4-bit para CUDA (NF4 con bitsandbytes) y variantes MLX de 8 y 4 bits para Apple Silicon, lo que facilita el despliegue tanto en GPUs de consumo como en Macs con chip M. Está pensado para investigadores y desarrolladores que necesitan transcripción precisa de irlandés en entornos de producción o investigación lingüística.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal para ASR (basado en Qwen3-ASR; encoder de audio + decoder de lenguaje) |
| Parámetros totales | 2.038.052.480 (~2.0B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuración de servicio usa `--max-model-len 4096`) |
| Tipos de cuantización | BF16, 4-bit NF4 (CUDA, bitsandbytes), MLX 8-bit, MLX 4-bit |
| Idiomas soportados | irlandés (ga), inglés (en); detección automática entre ambos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 4-bit NF4, MLX 8-bit, MLX 4-bit) |

## Arquitectura y entrenamiento

Cluas se basa en la arquitectura Qwen3-ASR, un modelo multimodal que combina un encoder de audio con un decoder de lenguaje de tipo transformer. El modelo parte de `Qwen/Qwen3-ASR-1.7B` y se somete a un preentrenamiento continuado con 100 millones de tokens en irlandés, seguido de un ajuste fino supervisado sobre 312 horas de audio multidiálecto en irlandés e inglés. El corpus de entrenamiento incluye habla del Gaeltacht con licencia CC BY 4.0 (Canúint.ie), debates parlamentarios y grabaciones de pódcasts y radio comunitaria no profesional, lo que aporta variedad de acentos y registros.

El modelo emplea un esquema de prompt con tokens especiales para controlar el comportamiento: `<digits>`/`<nodigits>` para el formato de números, `<nofiller>`/`<filler>` para conservar o eliminar muletillas, y `<verbatim>` para transcripción literal. La detección de idioma se activa dejando vacío el prefill del asistente. La inferencia admite decodificación por haz (beam search) con `num_beams=4` en BF16, y el modelo se integra con `transformers >= 5.22`, vLLM (con `vllm[audio] >= 0.34.0`) y `mlx-audio` en Apple Silicon. No se detalla en la información disponible si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en irlandés e inglés con salida de ortografía irlandesa completa (fadas, mutaciones, mayúsculas y puntuación).
- Detección automática de idioma entre irlandés e inglés.
- Control del formato de números: dígitos o números escritos con palabras en irlandés.
- Control de muletillas: conservar o eliminar hesitaciones como `um`, `em`, `eh`.
- Transcripción literal (verbatim) mediante indicación en el prompt del sistema.
- Procesamiento de audio en múltiples formatos (WAV, MP3, FLAC, M4A, OGG) mediante el script auxiliar `transcribe.py`.
- Segmentación automática de grabaciones de más de 30 segundos.
- Soporte de decodificación por haz (beam search) para mejorar la precisión.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de archivos de audio en irlandés para investigación lingüística: el modelo produce ortografía completa con fadas y mutaciones, adecuado para corpus de estudio del gaélico.
- Subtitulado y documentación de debates parlamentarios: gracias a su entrenamiento con debates, puede transcribir sesiones con múltiples hablantes y registros formales.
- Archivado de pódcasts y radio comunitaria: el modelo maneja audio no profesional y multidiálecto, útil para digitalizar y buscar contenido en emisoras locales.
- Atención al ciudadano en irlandés: integrado en sistemas de transcripción de llamadas o mensajes de voz para servicios públicos en regiones Gaeltacht.
- Transcripción bilingüe automática en entornos educativos: con detección automática de idioma, puede procesar clases o conferencias que alternan irlandés e inglés.
- Despliegue en dispositivos de consumo: la variante 4-bit NF4 requiere solo 1.42 GB de descarga y 1.52–1.80 GB de VRAM, por lo que cabe en GPUs de 8 GB o en una Colab T4 para prototipos y pruebas.
- Transcripción local en Apple Silicon: las variantes MLX 8-bit y 4-bit permiten ejecutar el modelo en Macs M1/M2/M3/M4 con velocidades de 13.5x y 19.3x tiempo real respectivamente.

## Benchmarks y rendimiento

| Variante | Modern Irish (n=64) WER | Modern Irish (n=64) CER | Modern Irish (n=49) WER | Modern Irish (n=49) CER | Notas |
|---|---:|---:|---:|---:|---|
| BF16 (`main`) | 27.02% | 15.43% | 28.84% | 16.47% | `num_beams=4`; 163.5x RT en A100 PCIe con vLLM |
| MLX 8-bit | 27.91% | 14.83% | 29.73% | 15.69% | 13.5x RT en M4 Pro |
| MLX 4-bit | 28.55% | 15.30% | 30.36% | 16.26% | 19.3x RT en M4 Pro |
| 4-bit NF4 (CUDA) | 27.61% | 14.82% | 29.29% | 15.64% | 1.52–1.80 GB VRAM pico |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1.52–1.80 GB en la variante 4-bit NF4 (CUDA); el tamaño de descarga BF16 es de 3.89 GB.
- GPU recomendadas: A100 PCIe (163.5x tiempo real con vLLM en BF16), GPUs Ada/Hopper (L4, L40S, RTX 4090, H100) para FP8 dinámico con vLLM.
- Cabe en GPU de consumo: sí, la variante 4-bit NF4 cabe en GPUs de 8 GB y en una Colab T4; las variantes MLX están pensadas para Apple Silicon (M1/M2/M3/M4).
- Opciones de despliegue: `transformers >= 5.22`, vLLM con `vllm[audio] >= 0.34.0`, `mlx-audio` en Apple Silicon, bitsandbytes para 4-bit NF4.
- Latencia y throughput: 163.5x tiempo real en A100 PCIe con vLLM (BF16); 13.5x tiempo real en M4 Pro con MLX 8-bit; 19.3x tiempo real en M4 Pro con MLX 4-bit.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cluas (v1) | ~2.0B | no disponible | ga, en | Apache-2.0 | safetensors, MLX, 4-bit NF4 |
| Qwen3-ASR-1.7B (base) | ~1.7B | no disponible | no disponible | no disponible | safetensors |
| Whisper large-v3 | ~1.55B | 30 s de audio | multilingüe (incluye ga) | MIT | safetensors, GGUF |
| Otros modelos ASR para irlandés | no disponible | no disponible | ga | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre Cluas y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en irlandés moderno presenta tasas de error de palabra (WER) en torno al 27–30% según la variante, lo que puede ser insuficiente para aplicaciones que requieran transcripción perfecta.
- El modelo está especializado en irlandés e inglés; no se garantiza su funcionamiento en otros idiomas.
- No se detallan sesgos conocidos ni riesgos específicos de alucinación en la información disponible, aunque al ser un modelo de ASR el riesgo principal es la transcripción incorrecta de audio con ruido o acentos no representados en el corpus.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las licencias de los datos de entrenamiento (parte del corpus es CC BY 4.0).
- La longitud de contexto no está especificada; la configuración de servicio con vLLM usa `--max-model-len 4096`, lo que puede limitar transcripciones muy largas sin segmentación.
- El script auxiliar `transcribe.py` segmenta automáticamente audios de más de 30 segundos, pero no se detalla el comportamiento en grabaciones extremadamente largas.
- Las variantes MLX están limitadas a Apple Silicon; las variantes CUDA 4-bit requieren bitsandbytes.

## Enlaces

- [Hugging Face: Trelis/Cluas](https://huggingface.co/Trelis/Cluas)
- [Script transcribe.py](https://huggingface.co/Trelis/Cluas/raw/main/transcribe.py)
- [Demo en Spaces: Trelis/Cluas](https://huggingface.co/spaces/Trelis/Cluas)
- [API de transcripción por lotes de Trelis](https://trelis.com/api/batch-transcription/)
- [API de ASR en streaming de Trelis](https://trelis.com/api/streaming-asr/)
- [Modelo base: Qwen/Qwen3-ASR-1.7B](https://huggingface.co/Qwen/Qwen3-ASR-1.7B)
- [arXiv:2604.10736](https://arxiv.org/abs/2604.10736)
