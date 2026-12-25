# sandpies/cleantie-v2Sing-hybrid

## Resumen
CleanTie & HandTie v2 es una familia de checkpoints de difusion de un solo archivo (single-file) derivados de MiniMax-H3 Ref2VA, preparados para ComfyUI y orientados a la generacion conjunta de audio y video a partir de imagenes y referencias (pipeline image-to-video). El autor es sandpies, y el repositorio acumula cerca de 100.000 descargas y 56 likes, con un peso total de 1949,2 GB repartido entre multiples variantes.

El modelo resuelve un problema muy concreto: ofrecer checkpoints de MiniMax-H3 Ref2VA listos para usar en 8 pasos (distilacion turbo ya integrada), con cuantizaciones agresivas que permiten ejecutarlos en GPUs de consumo de 16 y 24 GB. Incluye una columna vertebral "V2 Dual-K" (combinacion de FL2VA y Singularity V2 con enrutado dual inyectado, proyeccion adaln en FP32 y proteccion del refinador de tokens) y una calibracion mediante captura hessiana ponderada por sigma en forma de U con 24 elementos y 4 pasadas.

Su relevancia actual radica en que reduce el coste de inferencia de un modelo de difusion audio-video de gran tamano a un checkpoint de 14,26 a 21,41 GiB, con soporte de referencias multiples (ref2va, multi-voice, heavyref) y variantes esteticas especificas (piel mate, escenas explicitas, anime).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion conjunta de audio y video (image-to-video / audio-video-generation), derivado de MiniMax-H3 Ref2VA; mezcla de componentes FL2VA y Singularity V2 (spine Dual-K) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8, w6a8 (W6 HQ), w4w6 (W4W6 Compact), GPTQ, convrot; super-cuantizaciones hessianas de 24 elementos (U-sigma) hasta 14,3 GiB |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (licencia de comunidad de MiniMax-H3, etiquetada como "other") |
| Formato de pesos | safetensors (single-file para `Load Diffusion Model` / `UNETLoader` de ComfyUI); tambien LoRA |

Datos adicionales del repositorio: tamano total 1949,2 GB, creado el 2026-11-22, actualizado el 2026-12-23, 99.962 descargas.

## Arquitectura y entrenamiento
El modelo parte de MiniMax-H3 Ref2VA y se distribuye como checkpoint de difusion de un solo archivo para ComfyUI. La variante V2 emplea un "Dual-K Spine" resultado de la mezcla de FL2VA y Singularity V2, con enrutado dual inyectado en los bloques `b25..49` (orientado a la sujecion de multiples referencias), `adaln_proj` en FP32 y una proteccion denominada NoTR sobre el refinador de tokens. El autor indica que la destilacion turbo esta integrada en los pesos, de modo que la inferencia se realiza en 8 pasos sin apilar LoRAs turbo adicionales.

El proceso de cuantizacion es el elemento tecnico diferenciador: se ha utilizado una captura hessiana ponderada por sigma en forma de U, con 24 elementos y 4 pasadas, para calibrar los pesos. Segun la model card, el error NRMSE medio en INT8 es de 0,2859 % a 0,2875 % sobre el conjunto `H_train`, frente a un 0,4614 % del modelo calibrado y un 0,7600 % de INT8 ingenuo en el conjunto de validacion neutro `H_val`, lo que supone una reduccion del error fuera de muestra del 39,3 %. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Los ajustes de muestreo recomendados son 8 pasos, sampler `lcm` (sigma shift video 12,0 / audio 3,0, orientado a textura de referencia mas fina) o `dpmpp_2m` (shift 10,0 / 3,0, mayor nitidez), con planificador `beta_57` (alpha 0,5, beta 0,7). El stack oficial requiere el codificador de texto `qwen3vl_32b_minimax_h3` y los VAE `minimax_h3_video_vae_fp16` y `minimax_h3_audio_vae_fp32`.

## Capacidades
- Generacion conjunta de audio y video (audio-video-generation) a partir de imagenes de entrada, con pipeline image-to-video.
- Condicionamiento por referencias multiples (ref2va, etiquetas multi-voice y heavyref), pensado para mantener la identidad de personajes y voces entre tomas.
- Generacion en 8 pasos con destilacion turbo integrada en los pesos.
- Variantes de cuantizacion con calidad y consumo de VRAM escalonados: INT8, W6 HQ y W4W6 Compact.
- Variantes esteticas especializadas: HandTie V2 Core (equilibrio entre estabilidad, control de movimiento y fidelidad multi-referencia), HandTie V2 NsfwPLUS (escenas explicitas con mayor movimiento) y SilkTie Pure (piel mate y natural).
- Estilo anime y compatibilidad con LoRA (etiquetas del repositorio).
- Funcionamiento nativo en ComfyUI mediante `UNETLoader` y el nodo `MiniMaxH3SigmaShift`, y compatibilidad con cualquier flujo de trabajo estandar de MiniMax-H3.
- Integracion con la extension ComfyUI-Hand-Tie-Clips (tarjetas de plano, fotos de referencia, union de tomas y descarga automatizada de checkpoints).

## Casos de uso
- Generacion de cortometrajes de personajes con continuidad de identidad: la variante Core combina referencias multiples con enrutado dual en los bloques b25..49, lo que permite reutilizar fotos de referencia del mismo personaje en varias tomas sin reconstruir el flujo.
- Produccion de clips con audio sincronizado: el pipeline genera video y audio de forma conjunta y usa VAE separados para video (FP16) y audio (FP32), por lo que sirve para clips con dialogo o efectos directamente en 8 pasos.
- Prototipado rapido en GPU de consumo de 16 GB: la variante W4W6 Compact (14,26 GiB) permite ejecutar MiniMax-H3 Ref2VA en tarjetas de 16 GB con la distilacion turbo ya integrada.
- Escenas de desnudo o contenido explicito: HandTie V2 NsfwPLUS esta ajustada para escenas explicitas con mayor amplitud de movimiento, evitando la rigidez de las variantes conservadoras.
- Estetica de piel natural en personajes humanoides: SilkTie Pure (8 pasos, INT8) se orienta a un acabado mate y natural de la piel, adecuado para planos cercanos.
- Montaje de secuencias largas sin cortes: la extension ComfyUI-Hand-Tie-Clips permite unir varias generaciones en "saltos" encadenados, con ejemplo publicado de 22 s en tres uniones consecutivas.
- Automatizacion de produccion en estudio de anime: el etiquetado anime, el soporte de LoRA y la compatibilidad con flujos estandar de MiniMax-H3 permiten integrar el checkpoint en cadenas de produccion existentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad en la informacion disponible. El autor solo reporta metricas de error de cuantizacion, que se recogen a continuacion.

| Metrica | Valor |
|---|---|
| NRMSE medio INT8 en `H_train` | 0,2859 % - 0,2875 % |
| NRMSE INT8 calibrado en `H_val` (conjunto neutro) | 0,4614 % |
| NRMSE INT8 ingenuo en `H_val` | 0,7600 % |
| Reduccion de error fuera de muestra | -39,3 % |

## Requisitos de hardware
- VRAM para inferencia, segun checkpoint: 21,41 GiB (HandTie V2 Core INT8), 19,29 GiB (W6 HQ), 14,26 GiB (W4W6 Compact). El autor cita super-cuantizaciones hessianas de 24 elementos que llegan hasta 14,3 GiB.
- GPU recomendadas: 24 GB o mas para el INT8; 24 GB "ajustado" para W6 HQ; 16 GB para W4W6 Compact.
- Compatible con GPU de consumo: si, en tarjetas de 16 GB o superiores (por ejemplo, RTX 4090 para INT8 y 4060 Ti de 16 GB para Compact).
- Opciones de despliegue: ComfyUI con `Load Diffusion Model` (`UNETLoader`) y el nodo `MiniMaxH3SigmaShift`; la extension ComfyUI-Hand-Tie-Clips automatiza la descarga y gestion de archivos. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este formato).
- Latencia y throughput: no disponible; la model card no publica tiempos por clip ni por paso. Se requiere el codificador de texto `qwen3vl_32b_minimax_h3` y los VAE de video y audio del stack oficial, cuyo consumo adicional no se detalla.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizaciones o variantes | Licencia | Disponibilidad |
|---|---|---|---|---|
| CleanTie / HandTie v2 (este) | Difusion audio-video derivada de MiniMax-H3 Ref2VA | bf16, int8, w6a8, w4w6, GPTQ; 14,26-21,41 GiB | MiniMax-H3 Community License | Hugging Face, ComfyUI, ~100.000 descargas |
| MiniMaxAI/MiniMax-H3 (base) | Modelo base de generacion audio-video | Pesos circulados en BF16/FP16 (tamano no disponible) | MiniMax-H3 Community License | Hugging Face oficial |
| Comfy-Org/MiniMax-H3 | Distribucion para ComfyUI del modelo base | no disponible | MiniMax-H3 Community License | Hugging Face |
| WarmBloodAban/Minimax-h3_Singularity | Derivado comunitario de MiniMax-H3 | no disponible | no disponible | Hugging Face |
| Pika-Labs/Pika-H3-Flex | Derivado comunitario de MiniMax-H3 | no disponible | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Licencia: se aplica la MiniMax-H3 Community License Agreement, que restringe determinados usos comerciales y de redistribucion; conviene revisar su texto antes de desplegar en produccion.
- Sesgos conocidos: no se documentan en la model card; al ser un modelo derivado de un base multimodal, los sesgos del modelo original persisten.
- Riesgo de alucinacion: no evaluado; al tratarse de un modelo generativo de video y audio, existe riesgo de artefactos, incoherencias temporales y deriva de identidad, especialmente con referencias multiples.
- Restricciones de contenido: varias variantes (NsfwPLUS, SilkTie Pure, referencias a 10Eros) estan orientadas a contenido explicito, lo que condiciona su uso en entornos corporativos o plataformas con politicas de contenido.
- Ajustes obligatorios: los checkpoints estan destilados para 8 pasos; no deben apilarse LoRAs turbo extra. Usar otro numero de pasos o sampler distinto de `lcm`/`dpmpp_2m` con `beta_57` puede degradar la calidad.
- Dependencia de componentes externos: requiere el codificador de texto `qwen3vl_32b_minimax_h3` y los dos VAE de MiniMax-H3, cuyo consumo de memoria adicional no se especifica.
- Tamano del repositorio: 1949,2 GB en total; descargar el repositorio completo no es viable en entornos con espacio limitado, hay que seleccionar archivos concretos.
- Idiomas soportados: no disponibles; no se documenta el rendimiento linguistico del audio ni el soporte de espanol.
- La model card utiliza un tono informal y autoreferencias como "experimental testing" para la rama V3; la serie V2 se describe como "vetted" (validada) frente a la V3 "experimental", una distincion importante para produccion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid
- Modelo base oficial MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Distribucion para ComfyUI del base: https://huggingface.co/Comfy-Org/MiniMax-H3
- Licencia MiniMax-H3 Community License Agreement: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Extension ComfyUI-Hand-Tie-Clips: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips
- Banner de la familia HandTie/CleanTie/SilkTie: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/resolve/main/assets/ties-banner.png
- Video de ejemplo (22 s en tres uniones): https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/resolve/main/docs/img/v5-talk-through-a-join.mp4
- Notas de version V5.0: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/resolve/main/assets/v5-release-notes.png
- Carpeta v2/Handtie-V2-Core: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/tree/main/v2/Handtie-V2-Core
- Carpeta v2/Handtie-V2-NsfwPLUS: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/tree/main/v2/Handtie-V2-NsfwPLUS
- Modelos base adicionales citados: https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity, https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3, https://huggingface.co/Pika-Labs/Pika-H3-Flex, https://huggingface.co/ZhengmingYu/DMAD, https://huggingface.co/TenStrip/10Eros-Max
