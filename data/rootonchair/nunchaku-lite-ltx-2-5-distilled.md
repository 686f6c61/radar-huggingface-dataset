# rootonchair/nunchaku-lite-ltx-2.5-distilled

## Resumen

`rootonchair/nunchaku-lite-ltx-2.5-distilled` es una cuantizacion a 4 bits del transformer del modelo de generacion de video texto-a-video LTX-2.5 (distilled, 22B parametros) de Lightricks. El autor, rootonchair, redistribuye unicamente los pesos del transformer en dos variantes: NVFP4 para GPUs Blackwell (RTX 50xx) e INT4 con rotacion Hadamard para el resto de GPUs CUDA (A100, etc.). El resto del pipeline (text encoder, VAEs, vocoder y diffusion decoder) se toma del modelo base en bf16.

La relevancia de esta ficha radica en que ofrece una alternativa mas rapida y ligera que los checkpoints cuantizados oficiales de Lightricks (INT8 y NVFP4), con ficheros de 10,6-11,2 GiB frente a 17,4-20,0 GiB, y con carga directa en Diffusers mediante `LTX2VideoTransformer3DModel` y una llamada a `patch_transformer`. En Blackwell, el paso del transformer NVFP4 es 1,83x mas rapido que bf16 y 1,39x mas rapido que el INT8 de Lightricks.

La contrapartida es una fidelidad inferior respecto a bf16 (PSNR de 21,12 dB frente a 26,09 dB del INT8 oficial en Blackwell), por lo que la eleccion depende de si prima la velocidad y el consumo de VRAM o la maxima cercania al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (LTX-2.5 distilled), cuantizado a 4 bits con rama low-rank bf16 de rango 32 (SVDQuant) |
| Parametros totales | 22B (modelo base LTX-2.5 distilled); solo se distribuye el transformer cuantizado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (Blackwell) e INT4 con rotacion Hadamard de entrada (otras CUDA) |
| Idiomas soportados | no disponible |
| Licencia | ltx-2.x-community-license-agreement (uso comercial restringido; ver limitaciones) |
| Formato de pesos | safetensors (`svdq-fp4_r32-ltx-2.5-distilled.safetensors`, 11,2 GiB; `svdq-int4_r32-ltx-2.5-distilled.safetensors`, 10,6 GiB) |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada del transformer de LTX-2.5 distilled (22B) de Lightricks, orientado a generacion texto-a-video. La cuantizacion emplea SVDQuant a 4 bits con una rama low-rank en bf16 de rango 32 que absorbe los valores atipicos (outliers) de pesos que 4 bits representan mal; en la variante INT4 se aplica ademas una rotacion Hadamard a la entrada. El repositorio contiene solo el transformer cuantizado; el text encoder, los VAEs, el vocoder y el diffusion decoder se cargan del modelo base en bf16.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo etapas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta derivacion es el parcheo directo en Diffusers (`LTX2VideoTransformer3DModel` con `patch_transformer`) y el uso de los kernels del diffusion decoder de nunchaku-lite, que junto con la decodificacion untiled reducen el tiempo de decodificacion de 3,24 s (tiled por defecto) a 1,84 s.

## Capacidades

- Generacion de video a partir de texto (pipeline `text-to-video`) con el pipeline de Diffusers.
- Generacion con audio asociado al clip de video (el audio procede del clip bf16 en las comparativas).
- Inferencia en 8 pasos destilados (modelo distilled), con resolucion de ejemplo 768x512 y 121 frames.
- Carga en Diffusers mediante `LTX2VideoTransformer3DModel` y una llamada a `patch_transformer`.
- Variante nativa para el codigo de Lightricks (ltx-core / ltx-pipelines) en el repositorio `rootonchair/nunchaku-lite-ltx-2.5-distilled-native`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues; el modelo es exclusivamente generativo de video.

## Casos de uso

- Generacion de clips de video en produccion con presupuesto de VRAM ajustado: la variante INT4 (10,6 GiB) reduce el pico de VRAM a 52,1 GB en A100 80GB frente a 76,8 GB del bf16, lo que permite ejecutar el pipeline completo en una sola GPU de 80 GB con margen.
- Prototipado rapido en GPUs Blackwell (RTX 50xx): la variante NVFP4 alcanza 8,0 s por clip (121 frames, 768x512, 8 pasos) frente a 10,9 s del bf16, adecuada para iteracion de prompts y ajuste de seeds.
- Integracion en pipelines de Diffusers: al cargarse con `patch_transformer` en `LTX2VideoTransformer3DModel`, se integra en flujos de Python existentes sin depender de ComfyUI.
- Generacion de video con audio para contenidos cortos: el pipeline produce video y audio (audio heredado del clip bf16 en las comparativas), util para demos y piezas de redes sociales.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye comparativas PSNR/SSIM frente a bf16 e INT8 de Lightricks, lo que sirve como referencia para decidir el formato segun la GPU disponible.
- Despliegue en entornos con GPUs no Blackwell: la variante INT4 es la unica opcion mas rapida que bf16 en A100 (15,3 s por clip frente a 18,5 s), lo que la hace adecuada para servidores con A100/H100.
- Reduccion de coste de almacenamiento y distribucion: ficheros de 10,6-11,2 GiB frente a 17,4-20,0 GiB de los checkpoints oficiales, relevante para cachear modelos en clusters.

## Benchmarks y rendimiento

Datos de la model card (6 prompts con personas, 768x512, 121 frames, 8 pasos destilados, mismo decoder tiled por defecto; PSNR y SSIM frente al video bf16 con la misma GPU y seed):

Blackwell (RTX 50xx):

| Transformer | Tamano | Tiempo por paso | s/clip | VRAM pico | PSNR vs bf16 | SSIM |
|---|---|---|---|---|---|---|
| bf16 | 39,1 GiB | 870 ms | 10,9 | 76,8 GB | - | - |
| NVFP4 r32 (este repo) | 11,2 GiB | 475 ms | 8,0 | 52,6 GB | 21,12 dB | 0,722 |
| Lightricks INT8 | 20,0 GiB | 658 ms | 9,2 | 57,7 GB | 26,09 dB | 0,864 |
| Lightricks NVFP4 | 17,4 GiB | 786 ms | 10,2 | 55,2 GB | 18,86 dB | 0,671 |

Otras GPUs (A100 80GB):

| Transformer | Tamano | s/clip | VRAM pico | PSNR vs bf16 | SSIM |
|---|---|---|---|---|---|
| bf16 | 39,1 GiB | 18,5 | 76,8 GB | - | - |
| INT4 r32 + rotacion (este repo) | 10,6 GiB | 15,3 | 52,1 GB | 17,15 dB | 0,659 |
| Lightricks INT8 | 20,0 GiB | 20,7 | 57,7 GB | 21,67 dB | 0,792 |

Notas de rendimiento de la model card: en Blackwell el paso NVFP4 es 1,83x mas rapido que bf16, 1,39x mas rapido que el INT8 de Lightricks y 1,65x mas rapido que el NVFP4 de Lightricks. Con los kernels del diffusion decoder de nunchaku-lite y decodificacion untiled, un clip NVFP4 completo tarda 6,2 s (55,2 GB pico) y uno bf16 9,4 s en Blackwell, con PSNR a unos 0,2 dB de los valores tiled. Mediciones con torch 2.11 (CUDA 12.8) y transformers 5.17, noviembre de 2026.

## Requisitos de hardware

- VRAM pico del pipeline completo: 52,6 GB (NVFP4 en Blackwell), 52,1 GB (INT4 en A100 80GB), 76,8 GB (bf16).
- GPUs recomendadas: RTX 50xx (Blackwell) para la variante NVFP4; A100 80GB, H100 u otras CUDA para la variante INT4. Los ficheros NVFP4 (tanto los de este repo como los de Lightricks) solo se ejecutan en Blackwell.
- No cabe en GPU de consumo con menos de 50 GB de VRAM; no se documenta una variante para GPUs consumer de 24 GB.
- Opciones de despliegue: Diffusers con nunchaku-lite (carga con `LTX2VideoTransformer3DModel` y `patch_transformer`); el repositorio nativo permite usar ltx-core / ltx-pipelines; los checkpoints oficiales de Lightricks estan en formato ComfyUI.
- Latencia y throughput: 8,0 s por clip en Blackwell con NVFP4 (6,2 s con decodificacion untiled); 15,3 s por clip en A100 80GB con INT4. Tiempo por paso del transformer: 475 ms (NVFP4) y 658 ms (INT8 de Lightricks) en Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PSNR vs bf16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (NVFP4 r32) | 22B (transformer cuantizado) | no disponible | 21,12 dB en Blackwell; 17,15 dB en A100 (INT4) | ltx-2.x-community-license-agreement | Hugging Face, Diffusers (nunchaku-lite) |
| Lightricks INT8 LTX-2.5 | 22B | no disponible | 26,09 dB en Blackwell; 21,67 dB en A100 | ltx-2.x-community-license-agreement | ComfyUI (checkpoint oficial) |
| Lightricks NVFP4 LTX-2.5 | 22B | no disponible | 18,86 dB en Blackwell | ltx-2.x-community-license-agreement | ComfyUI (checkpoint oficial) |
| LTX-2.5 bf16 (base) | 22B | no disponible | referencia | ltx-2.x-community-license-agreement | Hugging Face (Lightricks/LTX-2.5) |

## Limitaciones y advertencias

- Fidelidad inferior a bf16: PSNR de 21,12 dB (NVFP4) y 17,15 dB (INT4) frente a 26,09 dB y 21,67 dB del INT8 oficial; si la cercania al bf16 es prioritaria, el INT8 de Lightricks es mejor opcion.
- Restricciones de licencia: se rige por la LTX-2.x Community License, incluyendo la Seccion 4 y el Anexo A con la Acceptable Use Policy; las empresas con ingresos anuales de 10 millones de dolares o mas necesitan una licencia de pago de Lightricks (licensing@ltx.io) salvo para uso no comercial.
- Solo se distribuye el transformer; el text encoder, los VAEs, el vocoder y el diffusion decoder deben obtenerse del modelo base en bf16.
- Los ficheros NVFP4 solo funcionan en GPUs Blackwell; en otras CUDA hay que usar la variante INT4.
- No se documentan sesgos, riesgos de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base en la informacion disponible.
- Las comparativas de calidad se basan en PSNR y SSIM frente a bf16, que miden diferencia numerica y no necesariamente calidad perceptual; la model card incluye videos de comparacion para evaluacion visual.
- El rendimiento medido puede variar segun versiones de torch, CUDA, transformers y kernels de ComfyUI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rootonchair/nunchaku-lite-ltx-2.5-distilled
- Variante nativa para ltx-core / ltx-pipelines: https://huggingface.co/rootonchair/nunchaku-lite-ltx-2.5-distilled-native
- Repositorio nunchaku-lite: https://github.com/rootonchair/nunchaku-lite
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Acceptable Use Policy de Lightricks: https://static.lightricks.com/legal/ltx-acceptable-use-policy.pdf
- Videos de comparacion: https://huggingface.co/rootonchair/nunchaku-lite-ltx-2.5-distilled/resolve/main/samples/compare_woman_speaking.mp4, https://huggingface.co/rootonchair/nunchaku-lite-ltx-2.5-distilled/resolve/main/samples/compare_street_dancer.mp4, https://huggingface.co/rootonchair/nunchaku-lite-ltx-2.5-distilled/resolve/main/samples/compare_wild_horses.mp4, https://huggingface.co/rootonchair/nunchaku-lite-ltx-2.5-distilled/resolve/main/samples/golden_retriever_fp4.mp4, https://huggingface.co/rootonchair/nunchaku-lite-ltx-2.5-distilled/resolve/main/samples/golden_retriever_int4.mp4
