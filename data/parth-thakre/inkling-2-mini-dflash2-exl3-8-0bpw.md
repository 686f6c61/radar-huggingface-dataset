# parth-thakre/Inkling-2-Mini-DFlash2-EXL3-8.0bpw

## Resumen

Inkling-2-Mini-DFlash2-EXL3-8.0bpw es una cuantización EXL3 de 8.0 bits por peso del modelo borrador (draft model) DFlash2 de inco.ai, diseñado para acelerar la inferencia de `thinkingmachines/Inkling-2-Mini` mediante decodificación especulativa. No es un modelo autónomo: propone tokens que el modelo objetivo verifica, de modo que la salida final sigue siendo la de Inkling 2 Mini. La cuantización la publica Parth Thakre dentro del proyecto `exl3-rdna4-recipes`, orientado a servir modelos EXL3 en GPUs AMD RDNA4.

El modelo base, `incoai/Inkling-2-Mini-DFlash2` (revisión `4f9088e`), es un drafter de la familia DFlash2 desarrollado por inco.ai y z-lab, con 300.323.072 parámetros en formato bf16. Esta versión EXL3 reduce el peso de 0,99 GB a 0,60 GB manteniendo los dos codebooks del selector en bf16 (206 MB sin cuantizar). La licencia se mantiene Apache-2.0.

Su relevancia es práctica: en una RX 9070 XT de 16 GB con TabbyAPI e Inkling 2 Mini EXL3 3.6 bpw, este drafter alcanza 82,7 tok/s en una petición y 165,9 tok/s combinados con tres peticiones simultáneas, frente a 64,1 y 121,9 tok/s del cabezal MTP integrado de Inkling. Requiere, eso sí, un ExLlamaV3 parcheado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa (DFlash2) sobre target Inkling 2 Mini; pesos cuantizados con EXL3 |
| Parametros totales | 300.323.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; hereda la ventana del modelo objetivo (la receta sirve Inkling 2 Mini con 128k) |
| Tipos de cuantizacion | EXL3 8.0 bpw (lossy); codebooks del selector y kernels de convolución en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería exllamav3); `model.safetensors` de 600.668.857 bytes |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa de la familia DFlash2. Sus "taps" cuentan las ejecuciones de las capas en bucle de Inkling y terminan en la normalización final, siguiendo la convención del cabezal MTP integrado de Inkling 2 Mini. Los tokens de anclaje y máscara necesitan la normalización de embeddings de Inkling, y el selector aplica el softcap después de la corrección (`selector_softcap_mode: after_correction`). Estas tres particularidades son las que provocan que el ExLlamaV3 upstream (v1.6.9 y `dev` a fecha 2026-12-03) rechace el drafter con el error "DFlash2 target_layer_ids contains a layer outside the target model".

La cuantización se generó con el convertidor de ExLlamaV3 (build b053208, versión 1.6.9, con los parches de la receta) mediante el comando `python convert.py -i Inkling-2-Mini-DFlash2-bf16 -o Inkling-2-Mini-DFlash2-EXL3-8.0bpw -w work -b 8.0 --out_scales always -cb mul1 -d 0`. Una segunda conversión con el mismo comando produjo exactamente los mismos bytes (SHA-256 `226c38a308ab1d5c9d57372e90dfb762b2195c087238873a346136f9b0c3e38d`). No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa: propone tokens que Inkling 2 Mini verifica en lote.
- Generación de borradores multi-token: configuración probada con 7 tokens de borrador en una petición y 4 por petición con tres simultáneas.
- Compatibilidad con decodificación en lote: `draft_max_rows: 16` limita las filas verificadas por paso de decodificación entre todas las peticiones.
- Soporte de caché de borrador cuantizada (`draft_cache_mode: Q4` en la configuración de TabbyAPI).
- Integración con ExLlamaV3 y TabbyAPI (probado con ExLlamaV3 b053208 + 16 parches y TabbyAPI `4d49d47`).
- No genera salida propia: la calidad y el contenido final dependen siempre del modelo objetivo.
- Capacidades multilingües, de razonamiento, código o tool calling: no disponibles en el drafter (las hereda el modelo objetivo, no este).

## Casos de uso

- Aceleración de asistentes de código en local: servir Inkling 2 Mini con este drafter en TabbyAPI sobre una RX 9070 XT permite generar código a 82,7 tok/s en una petición, adecuado para autocompletado interactivo en el editor.
- Servicio multiusuario en una sola GPU de consumo: con tres peticiones simultáneas el sistema alcanza 165,9 tok/s combinados, lo que permite atender a varios desarrolladores desde una única tarjeta de 16 GB.
- Despliegue en hardware AMD RDNA4: la receta `exl3-rdna4-recipes` está pensada para este drafter y el ExLlamaV3 parcheado, cubriendo un nicho con poco soporte habitual.
- Reducción de latencia en prompts largos: la receta documenta un prompt de 124k tokens que aún recupera código oculto al final, útil para tareas de análisis de repositorios extensos.
- Prototipado de pipelines de decodificación especulativa: sirve como referencia para medir el impacto de distintos niveles de cuantización del drafter (4.0, 6.0 y 8.0 bpw) sobre el throughput.
- Evaluación comparativa de drafters: permite contrastar el drafter DFlash2 frente al cabezal MTP integrado de Inkling (82,7 frente a 64,1 tok/s en una petición) en un mismo entorno.
- Inferencia con temperatura de muestreo: en una ejecución muestreada a temperatura 0,6 el drafter decodificó a 79 y 88 tok/s en una petición y 137 tok/s combinados con tres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí hay mediciones de velocidad en una RX 9070 XT con TabbyAPI e Inkling 2 Mini EXL3 3.6 bpw con caché de 4 bits, sobre seis prompts de código de 1.000 tokens generados de forma greedy:

| Drafter | Una peticion (tok/s) | Tres a la vez, combinado (tok/s) | VRAM del servidor cargado |
|---|---|---|---|
| Cabezal MTP integrado de Inkling, 2 tokens | 64,1 | 121,9 | 14.549 MiB |
| DFlash2 EXL3 4.0 bpw | 74,5 | 151,4 | 14.731 MiB |
| DFlash2 EXL3 6.0 bpw | 78,5 | 164,3 | 14.859 MiB |
| DFlash2 EXL3 8.0 bpw (este repo) | 82,7 | 165,9 | 14.881 MiB |

Las filas DFlash2 usan 7 tokens de borrador y `draft_max_rows: 16`. En una ejecución muestreada a temperatura 0,6 sobre la primera versión del parche, esta cuantización decodificó a 79 y 88 tok/s en una petición y 137 tok/s combinados con tres, frente a 63,4, 65,0 y 113,7 del cabezal MTP.

## Requisitos de hardware

- VRAM del drafter: el servidor completo con Inkling 2 Mini EXL3 3.6 bpw y este drafter ocupa 14.881 MiB una vez cargado, con picos de 16.181 MiB durante un prompt de 92k tokens.
- GPU probada: AMD RX 9070 XT de 16 GB (RDNA4), que debe estar dedicada al servidor; con 1.000 MiB ocupados por otro proceso el drafter ya no carga a 128k ni con una petición.
- Alternativa en menos VRAM: a 64k con una petición, o a 128k con una petición usando el cabezal MTP integrado de Inkling (unos 330 MiB menos).
- GPU recomendadas: RX 9070 XT para la receta publicada; otras GPU con soporte EXL3 no han sido probadas con esta configuración.
- Opciones de despliegue: ExLlamaV3 (build b053208 con los 16 parches de la receta) y TabbyAPI `4d49d47`. No compatible con el ExLlamaV3 upstream sin parchear.
- Throughput: 82,7 tok/s en una petición y 165,9 tok/s combinados con tres, según la tabla anterior.
- Configuración de TabbyAPI: sección `draft_model` de nivel superior con `draft_mode: model`, `draft_cache_mode: Q4`, `draft_num_tokens: 7` y `draft_max_rows: 16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (1 peticion / 3 combinadas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-DFlash2-EXL3-8.0bpw (este) | 300,3 M | hereda del target | 82,7 / 165,9 tok/s | Apache-2.0 | Hugging Face, requiere ExLlamaV3 parcheado |
| DFlash2 EXL3 6.0 bpw | no disponible | hereda del target | 78,5 / 164,3 tok/s | Apache-2.0 | Hugging Face |
| DFlash2 EXL3 4.0 bpw | no disponible | hereda del target | 74,5 / 151,4 tok/s | Apache-2.0 | Hugging Face |
| Cabezal MTP integrado de Inkling 2 Mini | no disponible | hereda del target | 64,1 / 121,9 tok/s | según Inkling 2 Mini | integrado en el modelo objetivo |

## Limitaciones y advertencias

- No funciona de forma autónoma: solo propone tokens y necesita siempre a Inkling 2 Mini como verificador.
- Requiere un ExLlamaV3 parcheado (parche `0016` o commit `19bc3580` del fork de Parth); el upstream v1.6.9 y `dev` lo rechazan. Sin la normalización de embeddings el drafter no acepta ningún token.
- La cuantización a 8.0 bpw es lossy; los codebooks del selector y los kernels de convolución se mantienen en bf16.
- Solo se ha probado con la receta de ExLlamaV3 (b053208 + 16 parches) y TabbyAPI `4d49d47`; otras cuantizaciones de Inkling 2 Mini "deberían funcionar" pero no se han probado y requieren distinta VRAM.
- El rendimiento depende fuertemente del hardware: las cifras corresponden a una RX 9070 XT con la tarjeta dedicada al servidor.
- Las ejecuciones greedy eliminan el ruido de muestreo, pero cada drafter lleva a Inkling a textos ligeramente distintos, por lo que diferencias de pocos tok/s entre filas no son concluyentes.
- No hay datos publicados sobre sesgos, tasa de alucinación ni cobertura de idiomas del drafter.
- El parche de SGLang de inco.ai no está incluido, ya que ExLlamaV3 no lo utiliza.
- El repositorio no registra descargas ni likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parth-thakre/Inkling-2-Mini-DFlash2-EXL3-8.0bpw
- Modelo base: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización EXL3 3.6 bpw de turboderp: https://huggingface.co/turboderp/Inkling-2-Mini-exl3
- Repositorio de la receta: https://github.com/parth-thakre/exl3-rdna4-recipes
- Parche 0016: https://github.com/parth-thakre/exl3-rdna4-recipes/blob/main/patches/features/0016-DFlash2-run-on-looped-targets-Inkling-2-Mini-and-hon.patch
- Commit del fork de ExLlamaV3: https://github.com/parth-thakre/exllamav3/commit/19bc3580c26cbe837c1c097fcd39c5210bd39463
- Mediciones completas: https://github.com/parth-thakre/exl3-rdna4-recipes/blob/main/notes/measurements.md#inkling-2-mini-2026-12-03
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Blog de DFlash2: https://inco.ai/blog/dflash2/
- Código de DFlash: https://github.com/z-lab/dflash
