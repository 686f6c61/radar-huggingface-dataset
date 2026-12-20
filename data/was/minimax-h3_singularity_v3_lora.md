# WAS/Minimax-h3_Singularity_v3_lora

## Resumen

WAS/Minimax-h3_Singularity_v3_lora es un conjunto de adaptadores LoRA (Low-Rank Adaptation) publicados por el usuario WAS que trasladan el ajuste fino de Singularity V3, un derivado de MiniMax H3 desarrollado por AIGC-Singularity y el equipo de Dataify, a los transformadores base de MiniMax H3 ya existentes. El objetivo es evitar distribuir un segundo checkpoint completo de 21 GB: en su lugar se ofrecen ficheros LoRA de entre 24 MB y 620 MB que parchean únicamente las capas lineales de los bloques y el refinador de prompt.

El modelo pertenece a la categoría de generación de vídeo a partir de imagen y referencia (pipeline image-to-video / reference-to-video) y está pensado para ejecutarse dentro de ComfyUI con los transformadores int8 de Comfy-Org. La propuesta técnica es interesante porque separa el cambio de pesos en dos componentes: la sustitución de bloques 25 a 49 por los de fl2va, que no es de rango bajo y por tanto no puede capturarse con un LoRA, y el ajuste fino real de Singularity V3 sobre bloques 0 a 39 y el refinador, que sí se aproxima mediante descomposición SVD con reducción de ruido.

El repositorio tiene un tamaño total de 1,6 GB, 35 descargas y 3 likes en el momento de la consulta, y se distribuye bajo la MiniMax H3 Community License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformador de difusión MiniMax H3 (bloques lineales y refinador de prompt) |
| Parametros totales | No disponible (adaptadores de rango 16, 32 y 64; tamaño de fichero entre 24 MB y 620 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 para los LoRA; los transformadores base se usan en int8 (Comfy-Org) |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (nombres de clave de ComfyUI: `diffusion_model.<layer>.lora_A.weight`, `lora_B.weight`, `alpha`) |

## Arquitectura y entrenamiento

Los adaptadores se construyen a partir de la diferencia entre los pesos dequantizados de Singularity V3 y su base (Ref2VA para bloques 0 a 24 y refinador, fl2va para bloques 25 a 39), ambos en la base ConvRot en la que se almacenan los ficheros int8. Cada fila se divide por la mayor de las escalas int8 de los dos ficheros para uniformizar el ruido de redondeo, se estima el nivel de ruido comparando la mediana de los valores singulares con la ley de Marchenko-Pastur y se aplica el shrinkage óptimo de Gavish-Donoho a los valores singulares por encima del borde de ruido, con un tope de rango 64. La matriz down se rota de vuelta a la base de pesos.

Existen dos familias de ficheros. La primera (`b0-24`, `refiner`, `b25-39-fl2va`) aplica el procedimiento anterior con eliminación de ruido; la segunda (`r16`, `r32`, `r64`) trunca la misma diferencia a un rango fijo sin eliminar ruido, tomando los bloques 25 a 49 contra fl2va. El autor advierte explícitamente de que el intercambio de fl2va en los bloques 25 a 49 no es de rango bajo: un rango 1024 conserva menos de la mitad de la diferencia entre Ref2VA y fl2va en esos bloques, por lo que ningún LoRA puede transportarlo. En consecuencia, Ref2VA con estos LoRA es Ref2VA con el entrenamiento de Singularity V3, no Singularity V3 completo. Los bloques 40 a 49 equivalen a los de fl2va salvo el redondeo int8.

## Capacidades

- Generación de vídeo a partir de imagen y de referencias (reference-to-video) sobre el transformador MiniMax H3.
- Aplicación del estilo visual, encuadre y color de Singularity V3 sobre transformadores H3 existentes.
- Parcheo selectivo de bloques 0 a 24, bloques 25 a 39 y refinador de prompt, lo que permite combinar componentes según el transformador base disponible.
- Compatibilidad con ComfyUI mediante el nodo Load LoRA (model only), usando los nombres de clave nativos de MiniMax H3.
- Rangos ajustables (16, 32 y 64) para equilibrar fidelidad y tamaño de fichero.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Estilización de vídeo en ComfyUI: cargar `b0-24` y `refiner` juntos sobre un transformador Ref2VA para reproducir el encuadre y la paleta de Singularity V3 sin descargar un checkpoint adicional de 21 GB.
- Despliegue con huella de disco reducida: usar `r16` (155 MB) como sustituto único de `b0-24` + `refiner` cuando el espacio o el ancho de banda de distribución son limitados, aceptando la pérdida de fidelidad medida en PSNR.
- Mezclas Ref2VA + fl2va: aplicar `b25-39-fl2va` sobre transformadores cuyos bloques 25 a 49 provienen de fl2va, para incorporar el ajuste aprendido contra esos pesos.
- Ajuste del refinador de prompt: cargar solo `refiner` (24 MB) sobre cualquier variante de H3 para transferir el comportamiento de refinado de Singularity V3, ya que el autor indica que el refinador concentra la mayor parte del encuadre y color.
- Experimentación con intensidad de LoRA: aplicar `b0-24` a fuerza 0,5 frente a 1,0 para interpolar entre el aspecto de Ref2VA y el de Singularity V3, con los valores de PSNR publicados como referencia.
- Integración en pipelines de generación de vídeo con cuantización int8: los LoRA están probados sobre los transformadores int8 de Comfy-Org, lo que permite mantener el pipeline en int8 sin conversiones adicionales.
- Evaluación comparativa de adaptadores: los vídeos de comparación con semillas 42 y 43 permiten contrastar estos LoRA frente a los de sandpies (`SingularityV3_b0_24_NoTR_denoised_r64`) en las mismas condiciones.

## Benchmarks y rendimiento

El autor publica una comparación de PSNR frente a Singularity V3 (1344x768, 124 fotogramas, 8 pasos de euler con el LoRA turbo Ref2V de lightx2v, un prompt de dos referencias, semillas 42 y 43, media de las dos semillas):

| Modelo | PSNR a Singularity V3 (media de 2 semillas) |
|---|---:|
| Ref2VA + `r16` | 13,0 dB |
| Ref2VA + `b0-24` + `refiner` | 13,0 dB |
| Ref2VA + `b0-24` a 1,0 | 12,4 dB |
| Ref2VA + `b0-24` a 0,5 | 12,3 dB |
| Ref2VA + sandpies `b0_24` a 0,5 | 12,3 dB |

El propio autor advierte de que el PSNR mide la cercanía del render a los planos de Singularity V3, no su calidad. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no disponible de forma directa; depende del transformador MiniMax H3 base sobre el que se apliquen los LoRA, no del adaptador en sí (los ficheros LoRA ocupan entre 24 MB y 620 MB en disco).
- GPU recomendadas: no disponible. El autor solo indica que están probados sobre los transformadores int8 de Comfy-Org.
- Cabe en GPU de consumo: no disponible; el requisito real lo marca el checkpoint H3 base, no el LoRA.
- Opciones de despliegue: ComfyUI con el nodo Load LoRA (model only), sobre transformadores MiniMax H3 en int8 de Comfy-Org. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WAS/Minimax-h3_Singularity_v3_lora (`r16`) | LoRA rango 16 | 155 MB | Ref2VA | MiniMax H3 Community License | Hugging Face |
| WAS/Minimax-h3_Singularity_v3_lora (`b0-24` + `refiner`) | LoRA por bloques con eliminación de ruido | 289 MB + 24 MB | Ref2VA | MiniMax H3 Community License | Hugging Face |
| sandpies `SingularityV3_b0_24_NoTR_denoised_r64` | LoRA rango 64 | No disponible | Ref2VA | No disponible | Hugging Face (sandpies/Minimax-H3-Experimental-LoRAs) |
| DataifyResearch/Minimax-h3_Singularity_V3 | Checkpoint completo derivado | ~21 GB (según el autor) | MiniMax H3 | MiniMax H3 Community License | Hugging Face |

En la comparación publicada, `r16` y `b0-24` + `refiner` empatan a 13,0 dB de PSNR frente a Singularity V3, por encima de `b0-24` a 1,0 (12,4 dB), `b0-24` a 0,5 (12,3 dB) y el LoRA de sandpies a 0,5 (12,3 dB). No hay datos de parámetros totales, contexto ni rendimiento comparativo más allá del PSNR.

## Limitaciones y advertencias

- Los LoRA no reproducen Singularity V3 completo: el intercambio de bloques 25 a 49 por fl2va no es de rango bajo y ningún LoRA lo captura. Ref2VA con estos adaptadores es Ref2VA con el entrenamiento de Singularity V3, no el checkpoint completo.
- `b0-24` sin `refiner` cambia poco el resultado; el refinador concentra la mayor parte del encuadre y el color.
- `b25-39-fl2va` está pensado para transformadores cuyos bloques 25 a 49 provienen de fl2va (fl2va o una mezcla Ref2VA + fl2va); aplicado sobre Ref2VA introduce un cambio aprendido contra otros pesos.
- Los LoRA parchean solo las capas lineales de los bloques y el refinador de prompt; no modifican capas de modulación ni normas.
- El PSNR publicado mide proximidad a los planos de Singularity V3, no calidad de vídeo; el autor recomienda revisar los vídeos de comparación.
- Licencia: MiniMax H3 Community License Agreement, con restricciones territoriales y de uso, y Acceptable Use Policy. Es obligatorio revisar `LICENSE` antes de cualquier uso comercial o redistribución.
- No hay información sobre sesgos, riesgo de alucinación visual, idiomas soportados ni límites de contexto, al no tratarse de un modelo de lenguaje.
- El repositorio tiene muy pocas descargas (35) y likes (3), por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WAS/Minimax-h3_Singularity_v3_lora
- Modelo base Singularity V3: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Transformadores MiniMax H3 de Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- LoRA experimentales de sandpies: https://huggingface.co/sandpies/Minimax-H3-Experimental-LoRAs
- Vídeo de comparación, semilla 42: `comparison/singularity_v3_lora_v2_s42.mp4` (relativo al repositorio)
- Vídeo de comparación, semilla 43: `comparison/singularity_v3_lora_v2_s43.mp4` (relativo al repositorio)
