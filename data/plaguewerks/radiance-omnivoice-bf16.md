# Plaguewerks/radiance-omnivoice-bf16

## Resumen

OmniVoice 0.6B es un modelo de texto a voz (TTS) multilingüe desarrollado por Xiaomi Corp. (k2-fsa) que combina diseño de voz (*voice design*) y clonación de voz zero-shot en más de 600 idiomas. Se basa en un LM de difusión bidireccional Qwen3-0.6B con decodificación por difusión enmascarada discreta, junto con un códec de audio HiggsAudioV2 DAC y un codificador semántico HuBERT. El modelo genera audio mono a 24 kHz y 16 bits, con hasta 60 segundos por intervención a una tasa de 25 Hz (960 muestras por fotograma).

Esta ficha corresponde al contenedor `radiance-omnivoice-bf16` publicado por Plaguewerks, que empaqueta el checkpoint original `k2-fsa/OmniVoice` en un único fichero `.rad` de 1,67 GiB para el motor de inferencia radiance, orientado a GPUs AMD RDNA4 con ROCm. El contenedor convierte a bf16 el LM de difusión Qwen3-0.6B, los embeddings y cabezas de audio, las tablas RVQ plegadas y el transformer HuBERT, manteniendo en f32 las normas RMSNorm, el codificador/decodificador DAC, el extractor CNN de HuBERT, `encoder_semantic` y el cuantizador RVQ. Es relevante porque ofrece una vía de despliegue optimizada para hardware AMD con requisitos de VRAM reducidos (2,39 GiB totales con arena de activación) y una API compatible con `POST /v1/audio/speech` de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM de difusion bidireccional Qwen3-0.6B + codec HiggsAudioV2 DAC + HuBERT semantico + RVQ de 8 codebooks |
| Parametros totales | 0,6B (LM Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos principales); f32 en normas, DAC, CNN de HuBERT, encoder_semantic y cuantizador RVQ |
| Idiomas soportados | 600+ idiomas (codigos ISO como `en`, `zh`, `es`, `fr`, `de`, `ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor propietario de radiance); repo de 1,8 GB, fichero `omnivoice-bf16.rad` de 1,67 GiB |
| Frecuencia de audio | 24 kHz mono, 16 bits; hasta 60 s por intervencion (25 Hz, 960 muestras/fotograma) |
| Motor de inferencia | radiance (AMD RDNA4, ROCm) |

## Arquitectura y entrenamiento

El modelo emplea un LM de difusión bidireccional basado en Qwen3-0.6B que genera tokens discretos de audio mediante difusión enmascarada, a una tasa de 25 Hz. El audio se decodifica con el códec HiggsAudioV2 DAC y se apoya en un codificador semántico HuBERT para la clonación zero-shot. La cuantización vectorial usa 8 codebooks RVQ cuyas tablas (`embed`, `project_out`, `fc2`) se pliegan en doble precisión a dos tablas de búsqueda bf16 (`rvq_embed`). El contenedor también pliega la norma de pesos `pos_conv_embed` de HuBERT en sus pesos de convolución agrupada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La verificación frente a la implementación PyTorch original (`k2-fsa/OmniVoice` en bf16 y f32) muestra paridad exacta en el recuento de fotogramas del `RuleDurationEstimator` y comportamiento de generación coincidente tanto en diseño de voz como en clonación zero-shot.

## Capacidades

- Generación de voz a partir de texto con diseño de voz mediante atributos del hablante (género, edad, tono, acento/dialecto, susurro).
- Clonación de voz zero-shot a partir de referencias de audio de hasta 30 segundos, con caché LRU de 8 ranuras de tokens de referencia.
- Multilingüe: más de 600 idiomas mediante códigos ISO.
- 13 etiquetas nativas no verbales: `[laughter]`, `[sigh]`, `[confirmation-en]`, `[question-en]`, `[question-ah]`, `[question-oh]`, `[question-ei]`, `[question-yi]`, `[surprise-ah]`, `[surprise-oh]`, `[surprise-wa]`, `[surprise-yo]`, `[dissatisfaction-hnn]`.
- Control de velocidad (`speed` de 0,25 a 4,0) y de duración (`duration` en segundos o `max_new_tokens` en fotogramas a 25 Hz, hasta 60 s).
- Control de calidad/latencia mediante `num_inference_steps` (32 por defecto, 16 para respuestas de baja latencia) y `guidance_scale` (2,0 por defecto, 1,0 desactiva CFG).
- API compatible con `POST /v1/audio/speech` de OpenAI, con formatos de salida `wav` o `pcm`.
- No se mencionan capacidades de tool calling, agentes ni visión.

## Casos de uso

- Atención al cliente automatizada: generación de respuestas habladas en múltiples idiomas con voces consistentes mediante un clip ancla de 5-8 s generado por diseño de voz y reutilizado en `references` en turnos posteriores.
- Audiolibros y narración multilingüe: síntesis de hasta 60 segundos por intervención con control de tono, edad y acento, adecuado para contenido largo dividido en segmentos.
- Clonación de voz para accesibilidad: reproducción de la voz de un usuario a partir de una referencia de hasta 30 s, usando el codificador dual DAC + HuBERT incluido.
- Generación de avisos y alertas de baja latencia: con 16 pasos de inferencia se obtiene un aviso de 1,7 s en 0,09 s (RTF 0,023) en una Radeon AI PRO R9700, apto para respuestas casi en tiempo real.
- Doblaje y localización de contenido: cambio de idioma mediante el parámetro `language` manteniendo el timbre de voz con `references`.
- Sistemas de interacción por voz en producción: integración mediante la API compatible con OpenAI (`/v1/audio/speech`) en pipelines existentes sin reescribir clientes.
- Generación de expresiones no verbales: inserción de etiquetas como `[laughter]` o `[sigh]` para dotar de naturalidad a diálogos sintéticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor sí reporta métricas de latencia y throughput en una Radeon AI PRO R9700 (`gfx1201`):

| Escenario | Pasos | Duracion generada | Tiempo | RTF |
|---|---|---|---|---|
| Voice design | 32 | 5,5 s | 0,24 s | 0,043 |
| Voice design | 32 | 1,7 s | 0,17 s | no disponible |
| Voice design | 16 | 5,5 s | 0,13 s | 0,023 |
| Voice design | 16 | 1,7 s | 0,09 s | no disponible |
| Clonacion zero-shot (ref. 6,5 s) | 32 | no disponible | 0,41 s en frio | no disponible |
| Clonacion zero-shot (cache) | 32 | no disponible | 0,23-0,35 s | no disponible |

## Requisitos de hardware

- VRAM estimada: 2,39 GiB totales con arena de activación (1,66 GiB de pesos estáticos).
- GPU recomendadas: AMD RDNA4 con ROCm, específicamente verificada en Radeon AI PRO R9700 (`gfx1201`). Requiere una tarjeta.
- Cabe en GPU de consumo AMD RDNA4; no se indica compatibilidad con GPUs NVIDIA ni con CUDA.
- Opciones de despliegue: motor radiance con soporte `arch/omnivoice` (issue StillDeadcode/radiance#628), servidor HTTP con API compatible con OpenAI.
- Latencia y throughput: RTF 0,043 con 32 pasos y RTF 0,023 con 16 pasos en Radeon AI PRO R9700; clonación zero-shot en 0,41 s en frío y 0,23-0,35 s con caché.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `k2-fsa/OmniVoice` (Apache 2.0) es la alternativa directa en formato PyTorch, frente a este contenedor `.rad` optimizado para ROCm y RDNA4.

| Modelo | Parametros | Contexto | Licencia | Formato | Hardware |
|---|---|---|---|---|---|
| Plaguewerks/radiance-omnivoice-bf16 | 0,6B | no disponible | Apache 2.0 | `.rad` | AMD RDNA4, ROCm |
| k2-fsa/OmniVoice | 0,6B | no disponible | Apache 2.0 | PyTorch (bf16/f32) | no disponible |

## Limitaciones y advertencias

- El contenedor requiere una versión de radiance con soporte `arch/omnivoice` (issue abierto StillDeadcode/radiance#628); sin ese soporte no es desplegable.
- Dependencia de hardware AMD RDNA4 con ROCm: no hay indicación de funcionamiento en NVIDIA/CUDA ni en otras arquitecturas AMD.
- La clonación de voz plantea riesgos de uso indebido (suplantación, deepfakes); no se documentan salvaguardas en la model card.
- El límite de 60 segundos por intervención obliga a segmentar audios largos.
- No se documentan sesgos conocidos ni tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero el contenedor es una copia modificada del checkpoint original; conviene revisar el fichero `LICENSE` del repositorio.
- El modelo no soporta tool calling, agentes ni visión según la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el soporte comunitario es mínimo.

## Enlaces

- Hugging Face: https://huggingface.co/Plaguewerks/radiance-omnivoice-bf16
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Issue de soporte `arch/omnivoice`: https://codeberg.org/StillDeadcode/radiance/issues/628
