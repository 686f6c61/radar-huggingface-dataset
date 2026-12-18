# RedRoman/Omni-H3-AV

## Resumen

Omni-H3-AV es un conjunto de adaptadores y checkpoints de restauración audio-video publicado por Zihao He y Songhua Liu (School of Artificial Intelligence, Shanghai Jiao Tong University) bajo el identificador RedRoman/Omni-H3-AV. No es un modelo fundacional propio, sino un conjunto de LoRAs y refinadores entrenados sobre el modelo base MiniMaxAI/MiniMax-H3 (denominado Open-H3 en la documentación) para realizar restauración universal de vídeo y audio: superresolución, colorización, restauración de audio y procesamiento conjunto audio-vídeo.

El repositorio incluye cuatro checkpoints en formato safetensors con precisión original de evaluación: un LoRA visual de etapa 1 (r=128, 596,4 M de parámetros, F32), un refinador VAE de vídeo 3D opcional de etapa 2 (471.539 parámetros, F32), una red BandSplitGridNet de audio de etapa 1 (24,7 M de parámetros, F32, 24 bandas, 32 kHz) y un LoRA de audio de etapa 2 (r=128, 596,4 M de parámetros, BF16, 40 Hz). El tamaño total del repositorio es de 3,7 GB.

Su relevancia radica en que propone un pipeline de restauración audio-vídeo escalable a horizontes largos ("infinite horizons") mediante componentes training-free como el motor de streaming PhaseLock-NativeMask (3×17), ShotMemoryBank, una puerta Dual-Route semántico-física y un Tonal-Notch Music Guard, todo ello bajo licencia MIT. El modelo requiere descargar por separado el modelo base Open-H3, un slice de refinador pre-mergeado y un clasificador de audio AudioSet AST.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) visual y de audio, con LoRA y refinador VAE 3D; red BandSplitGridNet para audio |
| Parametros totales | No disponible como modelo único; los adaptadores suman aproximadamente 1.218 M de parámetros (596,4 M visual LoRA + 471.539 refinador + 24,7 M audio BandSplitGridNet + 596,4 M audio LoRA) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en F32 y BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Omni-H3-AV se construye sobre el modelo base Open-H3 (MiniMaxAI/MiniMax-H3), que aporta el Video DiT, el Audio DiT, el VAE de vídeo 3D, el VAE de audio y el vocoder BigVGAN. Sobre esa base se entrenan cuatro módulos: un LoRA visual de rango 128 (etapa 1, CFG=1.0, 28 pasos), un refinador BoundedVideoVAERefiner3D opcional de etapa 2 (con restricción |ΔI|≤0.25 y α=0.35), una red BandSplitGridNet de audio (24 bandas, 32 kHz) y un LoRA de audio de rango 128 (etapa 2, 40 Hz, 24 pasos, σ_start∈[0.40,0.75]). Los LoRAs se entrenaron sobre Open-H3 con el slice de refinador de rango 384 (ranks 0:384 de Efficient-Large-Model/Open-H3-Regenerate-2K) fusionado en los pesos base del DiT.

La innovación técnica destacable es el conjunto de componentes training-free que no requieren pesos adicionales: el motor de streaming PhaseLock-NativeMask (3×17) para procesar vídeo de forma indefinida, el ShotMemoryBank para coherencia entre planos, una puerta Dual-Route semántico-física que utiliza un clasificador AudioSet AST congelado para vetar modalidades, y un Tonal-Notch Music Guard para proteger contenido musical. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Restauración de vídeo: superresolución, colorización y restauración general de vídeo mediante el LoRA visual y el refinador VAE 3D.
- Restauración de audio: procesamiento de audio a 32 kHz con 24 bandas mediante BandSplitGridNet y el LoRA de audio a 40 Hz.
- Restauración conjunta audio-vídeo: pipeline unificado que sincroniza y restaura ambas modalidades.
- Streaming de horizonte largo: el motor PhaseLock-NativeMask (3×17) permite procesar secuencias de vídeo de duración indefinida.
- Coherencia entre planos: ShotMemoryBank mantiene consistencia temporal en secuencias con múltiples planos.
- Protección de contenido musical: Tonal-Notch Music Guard evita degradar audio musical.
- Veto semántico-físico: la puerta Dual-Route con clasificador AudioSet AST decide qué modalidades procesar.
- Generación por difusión: los DiT subyacentes operan con pasos de difusión configurables (28 pasos en visual, 24 en audio).

## Casos de uso

- Restauración de archivo audiovisual histórico: el pipeline permite superresolver y colorizar grabaciones antiguas de vídeo mientras restaura simultáneamente la pista de audio a 32 kHz, con el refinador VAE 3D controlando la fidelidad de color (|ΔI|≤0.25).
- Mejora de vídeo de vigilancia o baja calidad: el LoRA visual de etapa 1 con CFG=1.0 y 28 pasos puede aplicarse a grabaciones de cámaras de baja resolución para superresolución, y el motor PhaseLock-NativeMask permite procesar streams largos sin cortes.
- Postproducción de cine y televisión: el ShotMemoryBank mantiene coherencia entre planos al restaurar secuencias con múltiples cortes, y el Tonal-Notch Music Guard protege las bandas musicales de la degradación durante la restauración de audio.
- Restauración de audio para podcast y música: BandSplitGridNet con 24 bandas y 32 kHz restaura grabaciones degradadas, y la puerta Dual-Route con AudioSet AST evita procesar contenido que no necesita restauración.
- Digitalización de fondos fílmicos: el pipeline audio-vídeo conjunto restaura tanto la imagen como la banda sonora de películas antiguas en una sola pasada, con el refinador VAE 3D opcional para ajuste fino de color.
- Procesamiento de vídeo en streaming de larga duración: el motor PhaseLock-NativeMask (3×17) permite restaurar transmisiones o grabaciones de horas sin necesidad de segmentar manualmente, manteniendo coherencia temporal.
- Mejora de contenido generado por IA: los LoRAs de rango 128 sobre Open-H3 pueden aplicarse a vídeos y audios sintéticos para corregir artefactos de difusión y mejorar la calidad final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los adaptadores suman aproximadamente 1.218 M de parámetros; el LoRA visual en F32 ocupa 2,22 GiB, el LoRA de audio en BF16 ocupa 1,11 GiB, BandSplitGridNet 94,19 MiB y el refinador 1,80 MiB. A esto hay que añadir la VRAM del modelo base Open-H3 (Video DiT, Audio DiT, VAE de vídeo 3D, VAE de audio y vocoder BigVGAN), cuyo tamaño no se especifica en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada. Dado que el modelo base es un DiT de vídeo y audio, se requiere una GPU con suficiente VRAM para cargar el modelo base completo más los adaptadores.
- Cabe en consumer GPU: no disponible; depende del tamaño del modelo base Open-H3, que no se detalla.
- Opciones de despliegue: el repositorio proporciona una CLI propia (`python3 -m omni_h3_av.cli verify-safetensors --weights-dir weights/`) y código en GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Omni-H3-AV es un conjunto de adaptadores de restauración audio-vídeo sobre Open-H3, y no se han incluido datos de alternativas de la misma categoría (restauración de vídeo/audio con DiT) en la información disponible.

## Limitaciones y advertencias

- Requiere dependencias externas no redistribuidas: el modelo base MiniMaxAI/MiniMax-H3 (Video DiT, Audio DiT, VAE 3D, VAE de audio, BigVGAN), el slice de refinador pre-mergeado `open_regen_2k_refiner_rank384_bf16.safetensors` de Efficient-Large-Model/Open-H3-Regenerate-2K y el clasificador AudioSet AST de MIT/ast-finetuned-audioset-10-10-0.4593. Sin ellos los adaptadores no son funcionales.
- Los LoRAs se entrenaron sobre Open-H3 con el slice de refinador de rango 384 fusionado en los pesos base; usar los adaptadores sin ese merge puede degradar la calidad.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación, limitaciones de contexto o idioma.
- La licencia MIT permite uso comercial, pero las dependencias externas (modelo base Open-H3, refinador y clasificador AudioSet) tienen sus propias licencias que deben verificarse por separado.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica que es un modelo recién publicado y poco validado por la comunidad.
- No se han publicado benchmarks que permitan verificar el rendimiento real del pipeline.
- El refinador VAE 3D de etapa 2 es opcional y aplica una restricción de cambio de intensidad (|ΔI|≤0.25) que puede limitar la magnitud de la colorización o restauración.

## Enlaces

- Hugging Face: https://huggingface.co/RedRoman/Omni-H3-AV
- Paper (arXiv): https://arxiv.org/abs/2612.10365
- Código (GitHub): https://github.com/RedRoman/Omni-H3-AV
- Project Page (demos interactivas): https://redroman.github.io/Omni-H3-AV/
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Refinador base: https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K
- Clasificador AudioSet AST: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
