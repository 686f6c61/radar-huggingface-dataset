# Xylolabs/dots.scribe-MLX-6bit

## Resumen

dots.scribe-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo dots.scribe, desarrollado por dots studio y redistribuido por Xylolabs para su ejecución en Apple Silicon. El modelo base resuelve un problema clásico y difícil del reconocimiento automático del habla: la transcripción y diarización de audio con múltiples hablantes que se solapan, el llamado "problema del cóctel". Su propuesta se centra en la detección de alto recall de habla solapada, con un 91,9 % de recall de solapamiento sostenido y un 5,4 % de DER en el benchmark ciego CHiME-8 NOTSOFAR-1.

La arquitectura subyacente es de tipo MoE multimodal (etiqueta `qwen3_omni_moe`), con un codificador de audio de 32 capas y un codificador de visión, lo que permite procesar entradas de audio y también de imagen. Esta variante concreta cuantiza a 6 bits (grupo de 64) las proyecciones del modelo de lenguaje, los expertos MoE, los embeddings y el `lm_head`, mientras que mantiene en BF16 el codificador de audio, el codificador de visión, las normas y los tensores 1D. El resultado ocupa 27,185 GB, frente a los 34,815 GB de la variante de 8 bits, con una degradación medida de la fidelidad respecto a BF16 (KL medio de 0,0087 frente a 0,0042).

Es relevante ahora porque ofrece una vía práctica de ejecutar un modelo de ASR y diarización de gran tamaño en equipos con Apple Silicon mediante MLX, sin depender de GPU NVIDIA, y porque el pipeline de cuantización viene acompañado de métricas de fidelidad reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (etiqueta `qwen3_omni_moe`), con codificador de audio de 32 capas y codificador de visión |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afín MLX con `group_size=64`; router gates en 8 bits; codificadores de audio y visión, normas y tensores 1D en BF16 |
| Idiomas soportados | no disponible (el modelo base documenta inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con mezcla de expertos (MoE), tal como indica la etiqueta de arquitectura `qwen3_omni_moe`. Integra un codificador de audio de 32 capas y un codificador de visión, y genera salidas estructuradas en JSON, RTTM, SRT y VTT, lo que sugiere un mecanismo de transcripción y diarización de tipo "TM2S" (según la documentación del autor original). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La innovación destacada del modelo base es su enfoque "overlap-first": en lugar de tratar el solapamiento de hablantes como un error a evitar, lo detecta de forma explícita con alto recall. En el benchmark ciego CHiME-8 NOTSOFAR-1 (160 sesiones de reunión en canal único) reporta 91,90 % de recall de habla solapada sostenida (`SOR@0.6s`), 5,43 % de `DER@0.25s` y 23,25 % de `tcp@5s`. Esta variante de Xylolabs no reentrena el modelo, solo lo cuantiza; los detalles de calibración y evaluación de la cuantización se documentan en el repositorio (BENCHMARKS.md y accuracy-by-size.csv).

## Capacidades

- Reconocimiento automático del habla (ASR) con transcripción de audio.
- Diarización de hablantes, es decir, identificación de quién habla en cada segmento.
- Detección de habla solapada con alto recall, orientada a escenarios de reunión y conversaciones con múltiples voces simultáneas.
- Generación de salidas estructuradas en JSON, RTTM (diarización), SRT y VTT (subtítulos).
- Procesamiento multimodal: incluye codificador de audio y codificador de visión, por lo que admite entradas de audio e imagen.
- Ejecución nativa en Apple Silicon mediante la librería MLX y `mlx-vlm`.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Transcripción de reuniones con múltiples participantes: el modelo genera transcripción y diarización en una sola pasada, con detección explícita de solapamientos, lo que es adecuado para actas de reuniones donde varias personas hablan a la vez.
- Generación de subtítulos para vídeo: la salida directa en SRT y VTT permite integrar el modelo en un pipeline de postproducción sin conversión intermedia.
- Análisis forense o de calidad de llamadas: la diarización con RTTM facilita separar intervenciones de agente y cliente en grabaciones de centro de contactos.
- Investigación en procesamiento de audio: el alto recall de solapamiento lo hace útil como referencia o componente en estudios sobre separación de fuentes y ASR en entornos ruidosos.
- Prototipado local en Mac: al estar cuantizado en MLX, permite ejecutar el modelo en un Mac con Apple Silicon para pruebas de ASR sin infraestructura de GPU NVIDIA.
- Accesibilidad: transcripción de audio a texto con identificación de hablantes para generar documentos accesibles de charlas, clases o entrevistas.
- Evaluación comparativa de cuantizaciones: las métricas KL y de acuerdo top-1 publicadas permiten usar esta variante como caso de estudio de degradación por cuantización en modelos MoE multimodales.

## Benchmarks y rendimiento

Los únicos datos de benchmarks proporcionados corresponden a la fidelidad de la cuantización respecto a BF16, medidos en NVIDIA H200 en PyTorch (8 bits en FP16, el resto en BF16, TF32 desactivado):

| Build | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 34,815 GB | 0,005419 | 0,003567 | 0,003540 | 0,004175 | 96,95 % | 6/7 |
| Xylolabs MLX 6-bit | 27,185 GB | 0,011045 | 0,007710 | 0,007347 | 0,008701 | 95,75 % | 6/7 |

Del modelo base, la model card cita resultados en CHiME-8 NOTSOFAR-1: 91,90 % de recall de solapamiento sostenido (`SOR@0.6s`), 5,43 % de `DER@0.25s` y 23,25 % de `tcp@5s`. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no son aplicables a un modelo de ASR.

## Requisitos de hardware

- VRAM/espacio de pesos: el repositorio ocupa 27,2 GB en disco; la variante de 8 bits ocupa 34,815 GB. La inferencia en MLX requiere memoria unificada suficiente para cargar los pesos más las activaciones (no se proporciona una cifra exacta de memoria de trabajo).
- GPU recomendadas: el modelo está pensado para Apple Silicon mediante MLX; no se documentan requisitos para GPU NVIDIA en esta variante (la evaluación de fidelidad se hizo en H200, pero no es el destino de despliegue).
- Cabe en GPU de consumo: en Apple Silicon, sí, siempre que el equipo disponga de memoria unificada suficiente para 27,2 GB de pesos más margen; no se especifica el mínimo exacto.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`), con soporte de entrada de audio mediante `--audio`. El modelo base documenta también vLLM v0.32.0 para el checkpoint original, no necesariamente para esta variante MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/dots.scribe-MLX-6bit | no disponible | no disponible | KL medio 0,0087 frente a BF16; top-1 95,75 % | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/dots.scribe-MLX-8bit | no disponible | no disponible | KL medio 0,0042 frente a BF16; top-1 96,95 % | Apache 2.0 | Hugging Face (MLX) |
| dots-studio/dots.scribe (BF16) | no disponible | no disponible | Referencia BF16; 5,43 % DER en CHiME-8 NOTSOFAR-1 | Apache 2.0 | Hugging Face |
| dots-studio/dots.scribe-fp8 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantización a 6 bits introduce degradación medible: el KL medio pasa de 0,0042 (8 bits) a 0,0087, y el acuerdo top-1 baja de 96,95 % a 95,75 %. Para tareas sensibles a la fidelidad textual conviene validar con datos propios.
- El modelo está etiquetado para Apple Silicon y MLX; no es directamente desplegable en ecosistemas CUDA sin conversión.
- El idioma soportado no está declarado en esta ficha; el modelo base documenta inglés, por lo que el uso en castellano no está garantizado.
- No se dispone de información sobre sesgos, riesgo de alucinación en transcripción ni comportamiento en audio de baja calidad más allá de lo reportado en los benchmarks del autor original.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del proyecto; el autor aclara que es un proyecto comunitario independiente no afiliado a Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa de esta variante concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/dots.scribe-MLX-6bit
- Modelo base: https://huggingface.co/dots-studio/dots.scribe
- Revisión upstream: https://huggingface.co/dots-studio/dots.scribe/tree/bb1f044bdc562e2738e748abdb571dc9ceb57008
- Variante 8 bits: https://huggingface.co/Xylolabs/dots.scribe-MLX-8bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/dots.scribe-Tenstorrent-Tensix
- Checkpoint FP8: https://huggingface.co/dots-studio/dots.scribe-fp8
- Colección dots.scribe: https://huggingface.co/collections/dots-studio/dotsscribe
- Repositorio GitHub: https://github.com/studio-dots-ai/dots.scribe
- Documentación de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Demo interactiva: https://studio-dots-ai.github.io/dots.scribe/
- Sitio de dots studio: https://studio.dots.ai/
