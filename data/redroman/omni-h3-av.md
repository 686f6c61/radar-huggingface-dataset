# RedRoman/Omni-H3-AV

## Resumen

Omni-H3-AV es un conjunto de adaptadores y checkpoints de restauración de audio y vídeo desarrollado por Zihao He y Songhua Liu, del School of Artificial Intelligence de la Shanghai Jiao Tong University. No es un modelo base autónomo, sino una colección de cuatro pesos especializados (dos LoRA de rango 128, un refinador VAE 3D y una red BandSplitGridNet) que se aplican sobre el modelo fundacional MiniMax-H3 para realizar tareas de restauración audiovisual: superresolución, colorización, eliminación de ruido y recuperación de audio degradado.

El modelo se apoya en una arquitectura de diffusion transformer (DiT) heredada de MiniMax-H3, con una rama visual y otra de audio, más un VAE de vídeo 3D y un vocoder BigVGAN. La propuesta diferencial es el escalado de la restauración a horizontes "infinitos" mediante componentes sin entrenamiento adicional (un motor de streaming PhaseLock-NativeMask, un ShotMemoryBank, una compuerta Dual-Route semántico-física y un Tonal-Notch Music Guard), lo que permite procesar secuencias largas sin reentrenar.

Es relevante ahora porque aborda de forma conjunta la restauración de vídeo y audio en un único pipeline, un problema habitualmente tratado por separado, y porque publica los pesos en safetensors con hashes SHA-256 verificables, lo que facilita la reproducibilidad bit a bit. El repositorio ocupa 1,3 GB y se distribuye bajo licencia MIT, aunque depende de pesos externos que no se redistribuyen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con ramas visual y de audio sobre MiniMax-H3; incluye VAE de vídeo 3D, VAE de audio y vocoder BigVGAN |
| Parametros totales | 596.377.600 (LoRA visual r=128) + 596.377.600 (LoRA audio r=128) + 24.679.242 (BandSplitGridNet) + 471.539 (refinador VAE 3D); los pesos base de MiniMax-H3 no se incluyen |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el motor de streaming PhaseLock-NativeMask está diseñado para secuencias largas, sin cifra publicada) |
| Tipos de cuantizacion | no disponible; los checkpoints se distribuyen en F32 y BF16 |
| Idiomas soportados | no disponible (modelo audiovisual, no centrado en texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Omni-H3-AV se construye sobre el modelo fundacional MiniMax-H3 (Open-H3), del que hereda el Video DiT, el Audio DiT, el VAE de vídeo 3D, el VAE de audio y el vocoder BigVGAN. Sobre esa base se entrenan dos LoRA de rango 128 (una para la rama visual y otra para la de audio), un refinador VAE 3D opcional (`BoundedVideoVAERefiner3D`, con cota `|ΔI|≤0.25` y `α=0.35`) y una red BandSplitGridNet de 24 bandas a 32 kHz para el tratamiento del audio. Los LoRA se entrenaron sobre una rebanada del refinador de rango 384 (`ranks 0:384` de Open-H3-Regenerate-2K) fusionada en los pesos del DiT base.

El pipeline se organiza en dos etapas: una primera de restauración visual y de audio mediante los LoRA y la BandSplitGridNet, y una segunda opcional de refinado con el VAE 3D. La innovación principal no reside en los pesos, sino en los componentes sin entrenamiento que acompañan al modelo: el motor de streaming PhaseLock-NativeMask (3×17), el ShotMemoryBank para mantener coherencia entre planos, una compuerta Dual-Route semántico-física que utiliza un clasificador AudioSet AST congelado para vetar audio incoherente, y un Tonal-Notch Music Guard para preservar la música. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Restauración de vídeo: superresolución, eliminación de ruido, corrección de artefactos de compresión y colorización.
- Restauración de audio: reducción de ruido, recuperación de bandas perdidas y mejora de calidad mediante BandSplitGridNet a 32 kHz.
- Procesamiento conjunto de audio y vídeo en un mismo pipeline, con coherencia entre ambas modalidades.
- Procesamiento de secuencias largas mediante el motor de streaming PhaseLock-NativeMask, orientado a horizontes extensos.
- Coherencia entre planos gracias al ShotMemoryBank.
- Control de coherencia semántica del audio mediante la compuerta Dual-Route con clasificador AudioSet AST.
- Preservación de contenido musical mediante Tonal-Notch Music Guard.
- Refinado opcional de la salida visual con el VAE 3D (`BoundedVideoVAERefiner3D`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Restauración de archivo audiovisual: recuperación de grabaciones antiguas o degradadas combinando superresolución, colorización y limpieza de audio en un solo paso, aprovechando que el modelo trata ambas modalidades de forma conjunta.
- Remasterización de material de cine o televisión: el refinador VAE 3D opcional permite un segundo pase de mejora visual con cota de cambio (`|ΔI|≤0.25`) para evitar artefactos agresivos.
- Limpieza de audio en producciones musicales: el Tonal-Notch Music Guard y la BandSplitGridNet permiten reducir ruido preservando la música, útil en postproducción.
- Recuperación de vídeo doméstico o de vigilancia: el motor de streaming permite procesar secuencias largas sin cortes, manteniendo coherencia entre planos mediante ShotMemoryBank.
- Mejora de material para plataformas de streaming: superresolución y reducción de artefactos de compresión para catálogos con bitrates bajos.
- Investigación en restauración multimodal: al publicarse los pesos con hashes verificables y licencia MIT, sirve como base reproducible para experimentos de restauración audio-vídeo.
- Preprocesado para pipelines de visión por computador: mejorar la calidad de vídeo de entrada antes de tareas de detección o segmentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los LoRA suman aproximadamente 3,3 GB en sus dtypes originales (2,22 GiB en F32 para el visual y 1,11 GiB en BF16 para el de audio), a lo que hay que añadir los pesos base de MiniMax-H3, no incluidos en el repositorio.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base y el procesamiento de vídeo, se requerirían GPU de datacenter (A100, H100) o equivalentes, aunque no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; el refinador VAE 3D y la BandSplitGridNet son ligeros, pero el DiT base condiciona el requisito.
- Opciones de despliegue: el repositorio incluye un CLI propio (`python3 -m omni_h3_av.cli verify-safetensors`) y se distribuye como paquete instalable con `pip install -e .`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni-H3-AV | Adaptadores sobre DiT audiovisual | ~1,2 mil millones (suma de adaptadores) | no disponible | MIT | Pesos en Hugging Face, base externa |
| MiniMax-H3 (base) | DiT audiovisual fundacional | no disponible | no disponible | según modelo base | Hugging Face (MiniMaxAI) |
| Open-H3-Regenerate-2K | Rebanada de refinador | rango 384 | no disponible | no disponible | Hugging Face (Efficient-Large-Model) |

No se dispone de datos de rendimiento comparativo con alternativas de restauración audiovisual en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar los pesos base de MiniMax-H3, la rebanada del refinador de rango 384 y el clasificador AudioSet AST, que no se redistribuyen en este repositorio.
- Los LoRA se entrenaron sobre una base con la rebanada del refinador fusionada; usarlos sobre la base sin esa fusión puede degradar los resultados.
- No se documentan sesgos conocidos, pero al ser un modelo audiovisual entrenado sobre datos no especificados, puede reproducir sesgos presentes en ellos.
- Riesgo de alucinación visual y de audio: la restauración generativa puede inventar detalles no presentes en la fuente original.
- No se especifican los idiomas ni la composición del dataset de entrenamiento, lo que limita la evaluación de cobertura.
- La licencia MIT permite uso comercial, pero las dependencias externas (MiniMax-H3, Open-H3-Regenerate-2K, AST) tienen sus propias licencias que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la publicación es reciente (diciembre de 2026), por lo que no hay validación comunitaria.
- No se han publicado benchmarks, lo que impide comparar su rendimiento real con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/RedRoman/Omni-H3-AV
- Código: https://github.com/RedRoman/Omni-H3-AV
- Página del proyecto: https://redroman.github.io/Omni-H3-AV/
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Refinador de base: https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K
- Clasificador AudioSet AST: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
