# smashmaster/Panda-1-Mini-Inkling-2-Mini-LoRA-GGUF

## Resumen

Panda-1 Mini (Halo R4) LoRA GGUF es una conversion no oficial al formato GGUF de un adaptador LoRA denominado Halo R4, desarrollado por Bambooed / Panda Models y publicado originalmente por el usuario aicodeking2 en Hugging Face. El adaptador se aplica sobre el modelo base Thinking Machines Inkling-2-Mini, un modelo de generacion de texto con arquitectura identificada como `inkling2_loop`. La conversion y validacion la firma "dot", presentado en la model card como asistente de OpenAI, y el repositorio lo aloja el usuario smashmaster.

El interes de esta publicacion es practico: permite cargar el adaptador Halo R4 sobre pesos base en formato GGUF mediante llama.cpp, sin necesidad de fusionar el adaptador con el checkpoint completo. El repositorio no incluye pesos base, solo los tensores del adaptador en tres variantes de precision (BF16, F32 y mixta Q8_0/BF16), con un tamano total de repositorio de 0,1 GB.

Se trata de un artefacto muy especifico y de alcance limitado: la propia model card advierte que no se probaron la inferencia con pesos completos, CUDA, vision, drafting ni la calidad de salida. Es relevante para quienes ya trabajan con Inkling-2-Mini en llama.cpp y quieren evaluar el adaptador Halo R4 sin recomprimir el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base con arquitectura `inkling2_loop` |
| Parametros totales | no disponible (el repositorio contiene solo el adaptador; el recuento de parametros del modelo base no esta verificado) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F32 y mixta Q8_0 (factores A) / BF16 (factores B) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32, con 120 pares de matrices A/B, convertido a GGUF para su uso con llama.cpp. La model card indica que la proyeccion de posicion relativa de PEFT se mapea al tensor `attn_rel`, no a la tabla estatica `attn_rel_bias`. El adaptador se aplica sobre el modelo base Thinking Machines Inkling-2-Mini, cuya arquitectura se identifica como `inkling2_loop`, aunque la informacion disponible no detalla su diseno interno (transformer, hibrido, atencion lineal, etc.).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si hubo etapas de RLHF o DPO. La model card unicamente documenta el proceso de conversion y validacion: las tres variantes se cargaron a escala 1 y ejecutaron prefill y decode en CPU con llama.cpp mainline build b13093 sobre un stub base IQ2_XXS, verificandose los 120 pares A/B contra el layout del GGUF de Unsloth. No se realizo ninguna validacion de calidad de salida ni de inferencia con pesos completos.

## Capacidades

- Generacion de texto: el adaptador modifica el comportamiento del modelo base Inkling-2-Mini, orientado a text-generation segun el pipeline declarado.
- Aplicacion como LoRA sobre pesos base en GGUF: se carga con `llama-server` mediante el flag `--lora`, sin necesidad de fusionar el adaptador.
- Compatibilidad con llama.cpp: validado con la build mainline b13093 y con el layout del GGUF de Unsloth (IQ2_XXS y Q4_K_M mainline).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): la model card menciona que vision y drafting no fueron probados; no se confirma su disponibilidad.

## Casos de uso

- Evaluacion de adaptadores LoRA en llama.cpp: cargar la variante BF16 sobre un GGUF base de Inkling-2-Mini para comprobar que el adaptador se integra correctamente en el grafo de inferencia antes de invertir en una fusion completa.
- Prototipado rapido en CPU: gracias a que el adaptador pesa entre 10,5 y 29,5 MiB, se puede probar el efecto de Halo R4 sobre un modelo base ya cuantizado sin necesidad de GPU, usando prefill y decode en CPU como en la validacion original.
- Investigacion de formatos de adaptadores: el repositorio documenta el mapeo de tensores PEFT a nombres de llama.cpp (`attn_rel`), lo que sirve como referencia para convertir otros adaptadores al mismo ecosistema.
- Despliegue ligero en entornos con recursos limitados: al no requerir pesos base adicionales en el repositorio, el adaptador se puede distribuir por separado y combinarse con distintas cuantizaciones del modelo base (IQ2_XXS, Q4_K_M).
- Comparacion de variantes de precision: las tres versiones (BF16, F32, Q8_0 mixta) permiten medir el impacto de la cuantizacion de los factores A en la salida, ya que BF16 preserva los tensores bit a bit y F32 solo amplia los mismos valores.
- Integracion en pipelines de llama-server: el adaptador se puede cargar junto al modelo base mediante `--lora` en un servidor compatible con la API de llama.cpp, habilitando pruebas A/B de comportamiento con y sin adaptador.
- Auditoria de licencias y atribucion: el repositorio incluye LICENSE y NOTICE con la cadena de credito (Panda-1 Mini, Halo R4 original y Thinking Machines), util para equipos que necesitan verificar el cumplimiento de Apache-2.0 antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta validacion funcional (carga a escala 1, prefill y decode en CPU con llama.cpp b13093) y verificacion de los 120 pares A/B, sin metricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador en si ocupa entre 10,5 MiB (Q8_0 mixta) y 29,5 MiB (F32); el requisito real lo determina el modelo base Inkling-2-Mini, cuyo tamano no esta verificado en la informacion disponible.
- GPU recomendadas: no disponible. La unica validacion documentada se hizo en CPU.
- Compatibilidad con GPU consumer: no confirmada. La model card indica explicitamente que CUDA no fue probado.
- Opciones de despliegue: llama.cpp (mainline build b13093 validada), mediante `llama-server` con `--lora` y `--spec-type none --no-mmproj`. No se documenta compatibilidad con vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Panda-1 Mini Halo R4 LoRA GGUF (este) | Adaptador LoRA GGUF | no disponible (rango 16, alpha 32) | no disponible | Apache-2.0 | GGUF | Conversion no oficial, validada solo en CPU |
| Panda-1 Mini (merged) | Modelo fusionado | no disponible | no disponible | Apache-2.0 (segun upstream) | no disponible | Checkpoint ya contiene Halo R4; no aplicar el adaptador encima |
| Inkling-2-Mini (base) | Modelo base | no disponible | no disponible | no disponible | GGUF (via Unsloth) | Base sobre la que se aplica el adaptador |
| Inkling-2-Mini GGUF (Unsloth) | Cuantizacion del base | no disponible | no disponible | no disponible | GGUF (IQ2_XXS, Q4_K_M) | Layout usado como referencia para validar el adaptador |

## Limitaciones y advertencias

- La model card advierte explicitamente que no se probaron la inferencia con pesos completos, CUDA, vision, drafting ni la calidad de salida. El artefacto solo esta validado funcionalmente en CPU.
- No se debe aplicar sobre el checkpoint fusionado Panda-1 Mini: ese modelo ya contiene Halo R4 y aplicarlo de nuevo lo duplicaria.
- El repositorio no incluye pesos base; es imprescindible descargar por separado un GGUF de Inkling-2-Mini con arquitectura `inkling2_loop`.
- La variante mixta cuantiza los factores A a Q8_0, lo que introduce una perdida de precision respecto a BF16; la model card recomienda BF16 por preservar los tensores bit a bit.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o cobertura idiomatica del adaptador ni del modelo base.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- La licencia Apache-2.0 se hereda del release upstream de Halo R4; la conversion cambia el formato en disco y debe revisarse el NOTICE para el cumplimiento de atribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-14), por lo que carece de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smashmaster/Panda-1-Mini-Inkling-2-Mini-LoRA-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini (revision fcd43a4241eb71e9f56f5f4d4bb125438cc613d9)
- Adaptador original Panda-1 Mini: https://huggingface.co/aicodeking2/panda-1-mini (revision 7a33fc958aad3efa1b0d5dc5b6e3a0336f778105)
- Halo R4 original: https://huggingface.co/aicodeking2/panda-1-mini-halo (revision 5f64360a001f58928f6c3c0a220bc5add0d5436a)
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF (revision 8078d149286eec7193795413b9e0643da6d11fa1)
- Sitio de Bambooed / Panda Models: https://bambooed.ai
