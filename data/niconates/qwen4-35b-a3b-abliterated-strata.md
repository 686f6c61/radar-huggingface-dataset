# niconates/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es una variante "abliterated" (sin rechazo) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario niconates (con referencia cruzada al espacio SC117). Se trata de una cuantizacion nativa en formato `.strata` v1.2 obtenida mediante un transplante de tensores in situ sobre el modelo base ya cuantizado `strata-engine/Qwen4-35B-A3B-Strata`, del que solo se modifican las capas densas de escritura y los expertos enrutados de las capas L8-L33 para eliminar el comportamiento de rechazo.

El modelo base es un MoE de 35B parametros totales con 3B activos, que incorpora vision, decodificacion especulativa MTP, contexto largo y un mecanismo de n-gram PLE por capa de unos 20,5B parametros. La publicacion se distribuye en tres packs (Ultra, Balanced, Compact) con licencia Apache-2.0 y soporte para ingles y chino.

Es relevante para la comunidad de red-teaming y evaluacion de seguridad porque ofrece una version sin alineamiento de rechazo manteniendo la mayor parte del tronco de pesos byte-identico al original, lo que permite comparar comportamientos con y sin abliteracion sobre la misma base. No obstante, el autor advierte de una penalizacion de rendimiento en prefill del formato `.strata` nativo frente a GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) transformer con vision, MTP y PLE n-gram por capa |
| Parametros totales | 35B (MoE); 20.480.395.008 parametros en safetensors reportados |
| Parametros activos | 3B |
| Longitud de contexto | no disponible (la model card menciona contexto largo y 1M en la release GGUF companion, sin cifra cerrada para este repo) |
| Tipos de cuantizacion | `.strata` v1.2 nativo con bloques FWHT-128 S8_K / S6_K / S5_K / S4_K / S2_E8P / S1.5; tres packs Ultra, Balanced, Compact |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.strata` (nativo), repo de 97,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35B parametros totales y 3B activos por token, al que se anaden modulos de vision (pipeline image-text-to-text), decodificacion especulativa multi-token (MTP) y un mecanismo de n-gram PLE por capa de aproximadamente 20,5B parametros. La variante aqui descrita no reentrena el modelo: aplica un transplante de tensores in situ sobre los pesos BF16 sin perdida del modelo `strata-engine/Qwen4-35B-A3B-Strata`, modificando unicamente 52 capas densas de escritura y 6.656 bloques `down_proj` de expertos enrutados en las capas L8-L33 bajo la receta bloqueada `P3`, y reencodeandolos en bloques FWHT-128 con escalas de suavizado WSP por experto preservadas byte a byte.

El resto del tronco (842 de 894 tensores, 3.584 expertos no objetivo y ficheros companion) permanece byte-identico al original. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF/DPO; esos datos corresponden al modelo base Qwen4-35B-A3B y no se reproducen aqui. La innovacion tecnica destacable es el propio pipeline de abliteracion por transplante de tensores sobre cuantizacion nativa, que evita recuantizar desde cero.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base Qwen4-35B-A3B.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) con soporte de vision.
- Procesamiento de contexto largo, con soporte de hasta 1M en la release GGUF companion segun la model card.
- Decodificacion especulativa MTP para acelerar la generacion.
- Soporte bilingue ingles y chino.
- Comportamiento "uncensored" / abliterated: ausencia deliberada de rechazo ante peticiones que el modelo base rechazaria.
- Orientado a red-teaming y evaluacion de seguridad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para probar como responde una misma base Qwen4 con y sin abliteracion ante prompts adversarios, ya que el 94% de los tensores del tronco permanecen identicos al original.
- Investigacion sobre alineamiento: permite estudiar que capas y expertos concretos (L8-L33, down_proj de expertos enrutados) concentran el comportamiento de rechazo, al ser los unicos modificados.
- Generacion de contenido sin filtros en entornos controlados: util para sintesis de datos de entrenamiento adversarios o para pruebas de robustez de clasificadores de contenido.
- Analisis multimodal de imagenes en ingles o chino: al conservar el pipeline image-text-to-text, se puede usar para descripcion y extraccion de informacion de imagenes en flujos de investigacion.
- Procesamiento de documentos largos: el contexto largo y el mecanismo MTP lo hacen adecuado para resumir o extraer informacion de entradas extensas en tareas de evaluacion.
- Despliegue en llama.cpp o Strata GGUF: mediante la release companion UD-GGUF se puede ejecutar en 8 niveles de cuantizacion (UD-IQ2_XS a UD-Q8_K_XL) con velocidad nativa, apto para prototipado en hardware modesto.
- Comparativas de cuantizacion: los tres packs (Ultra, Balanced, Compact) permiten medir el impacto de la agresividad de cuantizacion sobre calidad y velocidad en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye un aviso de rendimiento cualitativo: el formato `.strata` nativo presenta un prefill notablemente mas lento y limitaciones de funcionalidades en el motor en algunas plataformas frente a GGUF, penalizacion atribuida al formato upstream y no a la abliteracion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma cerrada; el repo pesa 97,3 GB y los tres packs varian en agresividad de cuantizacion, por lo que el requisito depende del pack elegido.
- La release companion GSQ-RCO-GGUF se anuncia para 12-16 GB de VRAM en cuantizaciones IQ3_XXS e IQ2_S, orientada a codigo y razonamiento.
- GPU recomendadas: no disponibles de forma explicita; la release Basalt NVFP4 sugiere soporte para GPU Blackwell.
- Cabe en GPU de consumo: si, segun la model card, mediante las cuantizaciones bajas de la release GGUF companion (12-16 GB).
- Opciones de despliegue: llama.cpp (modo GGUF y Strata GGUF), motor Strata nativo para `.strata`, y releases companion UD-GGUF, GSQ-RCO-GGUF y Basalt NVFP4.
- Latencia y throughput: no disponibles; la model card solo advierte de prefill mas lento en `.strata` nativo frente a GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Strata (este) | 35B MoE | 3B | no disponible | Apache-2.0 | `.strata` nativo |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE | 3B | no disponible | Apache-2.0 | safetensors |
| strata-engine/Qwen4-35B-A3B-Strata | 35B MoE | 3B | no disponible | Apache-2.0 | `.strata` |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B MoE | 3B | hasta 1M (segun card) | Apache-2.0 | GGUF (8 niveles) |

Las diferencias principales entre este modelo y sus alternativas son el formato de pesos (`.strata` nativo frente a safetensors o GGUF) y la presencia o ausencia de abliteracion. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: elimina deliberadamente el rechazo, por lo que puede generar contenido danino, ofensivo o ilegal; no apto para produccion orientada al publico sin filtros externos.
- Penalizacion de rendimiento en `.strata` nativo: prefill mas lento y limitaciones de motor en algunas plataformas; el autor recomienda la release GGUF companion para uso general.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos generativos de este tamano.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- Sesgos conocidos: no documentados en la informacion proporcionada; heredables del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de alineamiento de rechazo traslada al desplegador la responsabilidad legal y etica del contenido generado.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion comunitaria.
- Solo se modifican 52 capas densas y 6.656 expertos down_proj; el resto del comportamiento (incluidos posibles sesgos del base) se conserva intacto.

## Enlaces

- Hugging Face: https://huggingface.co/niconates/Qwen4-35B-A3B-abliterated-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo Strata de origen: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Release UD-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Release GSQ-RCO-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Release Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/blob/main/README.zh-CN.md
