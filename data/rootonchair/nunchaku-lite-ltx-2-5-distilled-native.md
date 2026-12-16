# rootonchair/nunchaku-lite-ltx-2.5-distilled-native

## Resumen

`rootonchair/nunchaku-lite-ltx-2.5-distilled-native` es una version cuantizada a 4 bits del transformer de 22.000 millones de parametros de LTX-2.5, el modelo de generacion de video texto-a-video desarrollado por Lightricks. La cuantizacion la firman contribuidores de nunchaku-lite y se distribuye en el formato de ficheros nativo de Lightricks, de modo que sustituye directamente al transformer bf16 oficial dentro de `ltx-core` y `ltx-pipelines` sin cambiar el resto del pipeline.

El modelo resuelve el cuello de botella de memoria y velocidad de la inferencia de video en alta resolucion: reduce el peso del transformer de 36,2 GB de VRAM pico en bf16 a 24,2 GB, y acelera la generacion de 4,46 s a 3,01 s por clip en una RTX PRO 6000 Blackwell (NVFP4) o de 7,32 s a 4,85 s en una L40S (INT4). Se publican dos variantes: NVFP4 para GPU Blackwell y INT4 con rotacion Hadamard para el resto de GPU CUDA.

Es relevante ahora porque permite ejecutar un modelo de video de 22B en GPU de gama profesional con 24 GB de VRAM, algo inviable con los pesos bf16 originales, manteniendo una fidelidad respecto al bf16 de referencia de 18,09 dB PSNR (NVFP4) y 17,87 dB PSNR (INT4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto-a-video (LTX-2.5 distilled, 48 bloques) |
| Parametros totales | 22.000 millones (22B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, GPU Blackwell) e INT4 (4 bits, GPU CUDA Ada/Ampere) con rama low-rank de rango 32 en bf16 y escalas por grupo; INT4 anade rotacion Hadamard en la entrada |
| Idiomas soportados | no disponible |
| Licencia | LTX-2.x Community License Agreement (con restricciones comerciales, ver seccion de limitaciones) |
| Formato de pesos | safetensors (layout nativo de Lightricks, compatible con ltx-core; existe variante Diffusers en otro repo) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion de 22B para generacion de video texto-a-video, en su variante distilled de LTX-2.5. No se ha reentrenado: los pesos derivan de `ltx-2.5-22b-distilled-transformer-bf16.safetensors` de Lightricks y solo se han modificado las capas lineales de los bloques del transformer. En concreto, 1.344 capas lineales se reemplazan por pesos de 4 bits con escalas por grupo (NVFP4 o INT4) mas una rama low-rank de rango 32 mantenida en bf16, siguiendo el esquema SVDQuant. El resto de tensores (1.757) y todos los metadatos son identicos byte a byte al fichero original, salvo la adicion de una entrada `quantization_config`.

La innovacion tecnica principal es la cuantizacion SVDQuant con rama low-rank en bf16 para absorber el error de los valores atipicos, combinada en la variante INT4 con una rotacion Hadamard de la entrada de cada capa cuantizada, declarada en el propio fichero y aplicada automaticamente por nunchaku-lite. Los sesgos de cada capa cuantizada conservan sus valores pero se almacenan en el orden empaquetado de canales de salida del kernel. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO, ya que esa informacion pertenece al modelo base y no se incluye en esta ficha.

## Capacidades

- Generacion de video texto-a-video: produce clips de 121 frames a 768x512 con el pipeline `DistilledPipeline` de dos etapas.
- Generacion de audio asociada: el pipeline usa un VAE de audio (`ltx-2.5-audio-vae-bf16.safetensors`) junto al VAE de video.
- Upscaling espacial latente x2 mediante el upsampler oficial de LTX-2.5.
- Codificacion de texto con el text encoder `gemma4-12b-with-proj-ltx-2.5-bf16.safetensors` del pipeline base.
- Inferencia determinista con semilla fija (`--seed`), util para reproducibilidad de clips.
- Integracion con `ltx-core` y `ltx-pipelines` de Lightricks como `QuantizationPolicy`, y con Diffusers mediante el repo hermano `nunchaku-lite-ltx-2.5-distilled`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision mas alla de la generacion de video.

## Casos de uso

- Generacion de video en GPU de 24 GB: el modelo permite ejecutar un transformer de 22B en tarjetas como RTX PRO 6000, L40S o A100 con 24 GB de VRAM pico, algo imposible con los pesos bf16 (36,2 GB), ideal para estudios con presupuesto de memoria limitado.
- Prototipado rapido de clips cortos: con 3,01 s por clip en Blackwell NVFP4 o 4,85 s en L40S INT4, es adecuado para iterar prompts y semillas en sesiones de exploracion creativa.
- Pipelines de produccion de video a escala: la reduccion de tiempo por clip (de 4,46 s a 3,01 s en Blackwell) y de VRAM permite mayor concurrencia por GPU en granjas de inferencia.
- Sustitucion directa en despliegues existentes de LTX-2.5: al conservar el layout nativo de Lightricks y el resto de componentes intactos, basta cambiar `--transformer-path` y omitir `--quantization`, sin reescribir el pipeline.
- Generacion de video con audio sincronizado: el pipeline completo incluye VAE de audio y de video, apto para clips con banda sonora generada.
- Investigacion sobre cuantizacion de modelos de difusion: los datos de PSNR, SSIM y flicker frente a bf16 y frente al NVFP4 oficial de Lightricks sirven como referencia reproducible para estudiar el impacto de SVDQuant y la rotacion Hadamard en video.
- Despliegue en entornos con GPU Ada o Ampere: la variante INT4 con rotacion Hadamard cubre A100, L40S y otras GPU CUDA no Blackwell, donde NVFP4 no esta soportado.

## Benchmarks y rendimiento

Los datos publicados comparan cada fichero cuantizado contra el clip bf16 de la misma semilla en el mismo pipeline (`DistilledPipeline`, dos etapas, ajustes por defecto, 768x512, 121 frames, 16 prompts). Flicker es la media del laplaciano del cambio entre frames (menor es mas estable).

RTX PRO 6000 Blackwell, fichero NVFP4:

| Transformer | PSNR vs bf16 | SSIM | Flicker | s/clip | VRAM pico |
|---|---|---|---|---|---|
| bf16 (Lightricks) | - | - | 7,52 | 4,46 | 36,2 GB |
| Lightricks NVFP4 (`nvfp4-prequant`) | 18,43 dB | 0,570 | 8,14 | 2,87 | 24,2 GB |
| NVFP4 r32 (este repo) | 18,09 dB | 0,558 | 9,68 | 3,01 | 24,2 GB |

L40S (Ada), fichero INT4 (NVFP4 solo funciona en Blackwell):

| Transformer | PSNR vs bf16 | SSIM | Flicker | s/clip | VRAM pico |
|---|---|---|---|---|---|
| bf16 (Lightricks) | - | - | 7,53 | 7,32 | 36,2 GB |
| INT4 r32 + rotacion (este repo) | 17,87 dB | 0,550 | 9,94 | 4,85 | 24,2 GB |

El autor indica que sus ficheros presentan algo mas de flicker que el NVFP4 de Lightricks; la mayor parte de la diferencia proviene de los ultimos 6 bloques del transformer, que Lightricks mantiene en bf16 y estos ficheros cuantizan (mantenerlos en bf16 cerraria cerca del 70 % de la brecha en una prueba de 10 clips), aunque la diferencia lado a lado es dificil de apreciar.

## Requisitos de hardware

- VRAM pico de inferencia: 24,2 GB con ambos ficheros cuantizados (frente a 36,2 GB en bf16).
- GPU recomendadas: NVFP4 solo en Blackwell (RTX PRO 6000, RTX 50xx); INT4 en el resto de GPU CUDA (A100, L40S, etc.).
- Cabe en GPU consumer de gama alta con 24 GB o mas (RTX 5090 y similares Blackwell para NVFP4); en consumer con menos de 24 GB no hay datos publicados.
- Tamano de los ficheros: 14,9 GiB (NVFP4 r32) y 14,4 GiB (INT4 r32), sobre un repo de 31,5 GB que incluye ambos.
- Despliegue: nunchaku-lite 0.6.0 o superior, junto con `ltx-core` y `ltx-pipelines`; el resto de componentes (text encoder, VAEs, upsampler) son los ficheros oficiales de Lightricks/LTX-2.5. Existe integracion con Diffusers en el repo hermano.
- Latencia: 3,01 s por clip en RTX PRO 6000 Blackwell (NVFP4) y 4,85 s por clip en L40S (INT4), medidos solo sobre el transformer.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | VRAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LTX-2.5 bf16 (Lightricks) | 22B | no disponible | safetensors bf16 | 36,2 GB | LTX-2.x Community License | Hugging Face (Lightricks/LTX-2.5) |
| LTX-2.5 NVFP4 oficial (`nvfp4-prequant`) | 22B | no disponible | safetensors NVFP4 | 24,2 GB | LTX-2.x Community License | Hugging Face (Lightricks/LTX-2.5) |
| Este repo NVFP4 r32 | 22B | no disponible | safetensors NVFP4 + low-rank r32 | 24,2 GB | LTX-2.x Community License | Hugging Face (rootonchair) |
| Este repo INT4 r32 | 22B | no disponible | safetensors INT4 + low-rank r32 + Hadamard | 24,2 GB | LTX-2.x Community License | Hugging Face (rootonchair) |

Frente al NVFP4 oficial, este repo sacrifica algo de fidelidad (18,09 dB frente a 18,43 dB PSNR) y velocidad (3,01 s frente a 2,87 s por clip) a cambio de cubrir GPU no Blackwell mediante la variante INT4 y de mantener todos los bloques cuantizados. No se dispone de comparativas con otros modelos texto-a-video de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: LTX-2.x Community License Agreement (fecha 11 de agosto de 2026, enmendada el 11 de noviembre de 2026), sujeta a la seccion 4 y al apendice A, incluida la Acceptable Use Policy. Las empresas con ingresos anuales de 10 millones de dolares o mas necesitan una licencia de pago de Lightricks (licensing@ltx.io), salvo uso no comercial.
- Mayor flicker que el NVFP4 oficial de Lightricks (9,68 frente a 8,14 en Blackwell; 9,94 en L40S), atribuido sobre todo a cuantizar los ultimos 6 bloques que Lightricks mantiene en bf16.
- Perdida de fidelidad frente a bf16: 18,09 dB PSNR y 0,558 SSIM en NVFP4; 17,87 dB PSNR y 0,550 SSIM en INT4.
- NVFP4 solo funciona en GPU Blackwell; en otras GPU CUDA hay que usar el fichero INT4.
- Requiere nunchaku-lite 0.6.0 o superior y los componentes oficiales de LTX-2.5; no es un paquete autocontenido.
- El repo no incluye ni modifica ningun otro componente de LTX-2.5 (text encoder, VAEs, upsampler).
- El codigo de nunchaku-lite usado para crear y ejecutar los ficheros tiene licencia separada y no forma parte del repo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento fuera de los ajustes de evaluacion publicados (768x512, 121 frames, 16 prompts).

## Enlaces

- Hugging Face: https://huggingface.co/rootonchair/nunchaku-lite-ltx-2.5-distilled-native
- Repo hermano para Diffusers: https://huggingface.co/rootonchair/nunchaku-lite-ltx-2.5-distilled
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Codigo de Lightricks (ltx-core / ltx-pipelines): https://github.com/Lightricks/LTX-2
- nunchaku-lite: https://github.com/rootonchair/nunchaku-lite
- Guia de uso con el codigo de referencia de Lightricks: https://github.com/rootonchair/nunchaku-lite/blob/main/docs/models/ltx2-reference-code.md
- Acceptable Use Policy: https://static.lightricks.com/legal/ltx-acceptable-use-policy.pdf
- Licencia (LICENSE en el repo): https://huggingface.co/rootonchair/nunchaku-lite-ltx-2.5-distilled-native/blob/main/LICENSE
