# staccs/Qwen4-35B-A3B-OBLITERATED-Qwencoin

## Resumen

staccs/Qwen4-35B-A3B-OBLITERATED-Qwencoin es un repositorio derivado del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez parte de la familia Qwen4 MoE. El autor, staccs, lo publica como "open bake": un experimento en curso que pretende incorporar circuitos ejecutables (SHA-256, QWork/1, Leanify/1) dentro de los pesos del modelo, no entrenar un modelo nuevo. La model card es explícita: el circuito no está demostrado en los pesos de este commit y, por tanto, el repositorio no lleva el nombre de Qwencoin ni de Leanify.

El checkpoint real son 55.964.637.040 parámetros (unos 55,96 mil millones) en formato safetensors bfloat16, con variantes GGUF Q4_K_M (33,08 GiB) y Q8_0 (55,02 GiB). El pipeline declarado es image-text-to-text y la arquitectura es un transformer de mezcla de expertos (MoE) identificado como `qwen4_moe`, con clase `Qwen4MoeForConditionalGeneration`. La licencia es Apache 2.0.

La relevancia ahora es doble: por un lado, es un ejemplo de modelo "abliterated" (sin censura) con capacidad multimodal y razonamiento; por otro, es un caso instructivo de cómo NO documentar un bake, ya que la propia gate del autor marca como "fail" la fila `forward-reads-circuit` y deja pendientes las pruebas de carga con el loader estándar, identidad base y conformidad de circuitos. Para producción, lo relevante es el modelo base abliterated, no los circuitos prometidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`, clase `Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 55.964.637.040 (~55,96 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); safetensors en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 104,2 GiB en 3 archivos), GGUF (Q4_K_M 33,08 GiB; Q8_0 55,02 GiB) |

## Arquitectura y entrenamiento

La familia es un transformer de mezcla de expertos (`qwen4_moe`) con clase de carga `Qwen4MoeForConditionalGeneration`, pensada para entrada imagen-texto y salida de texto. El nombre comercial "35B-A3B" sugiere ~35 B de parámetros con ~3 B activos por token, pero los safetensors reales suman 55,96 B, una discrepancia que la model card no explica. No se documentan tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO en la información disponible.

El modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED es una variante "abliterated" (eliminación de direcciones de rechazo en el espacio de activaciones) del Qwen4 original. El autor de este repositorio añade un intento de "bake" de circuitos (SHA-256, QWork/1, Leanify/1) mediante tensores adicionales en un archivo `model-qwencoin-circuits.safetensors` sin manifiesto asociado. La gate del propio autor indica que la construcción no ha producido tensores válidos (`forward-reads-circuit: fail`) y que no hay conversión de la familia que haya pasado la verificación. No hay innovaciones técnicas verificadas (decodificación especulativa, atención lineal, etc.) documentadas.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Entrada de imágenes junto con texto (multimodal según el pipeline declarado; sin detalles de resolución o número de imágenes).
- Razonamiento explícito: el tag `reasoning` sugiere modo de pensamiento, aunque la model card no describe formato ni etiquetas think.
- Modelo "uncensored"/abliterated: se espera menor tasa de rechazos, sin garantía de calidad en temas sensibles.
- Soporte de tool calling: la model card menciona sintaxis nativa `qwen_hermes`/`qwen35_xml` con `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`, pero el "tool-slot" figura como trabajo pendiente, no implementado.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades de agente multi-paso: no verificadas.
- Circuitos SHA-256/Leanify: no operativos en este commit (la gate marca `fail`/`pending`).

## Casos de uso

- Chat conversacional sin filtros editoriales: útil para investigación sobre alineación y robustez, donde se necesita medir respuestas del modelo sin capas de rechazo; requiere revisión humana por la falta de garantías de seguridad.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text permite integrar el modelo en pipelines de captioning o VQA, aunque la falta de especificaciones de contexto y resolución limita el dimensionamiento previo.
- Evaluación de técnicas de abliteration: sirve como checkpoint de referencia para comparar contra el Qwen4 original en benchmarks de refusal rate, utilidad y coherencia.
- Prototipado de asistentes con razonamiento: el tag `reasoning` permite probar cadenas de pensamiento en entornos controlados, siempre que se validen las salidas con tests automáticos.
- Despliegue en hardware de gama alta: la variante Q4_K_M (33,08 GiB) cabe en equipos con 36 GB o más (por ejemplo, Strix Halo de 128 GB) mediante llama.cpp con builds HIP, Vulkan o Metal; adecuado para inferencia local en workstations.
- Investigación sobre tool calling en modelos abliterated: la sintaxis `qwen_hermes`/`qwen35_xml` documentada permite experimentar con function calling, aunque el slot no está verificado y hay que añadir validación propia.
- Base para experimentos de "baking" de circuitos: el repositorio es un artefacto de investigación reproducible (commits, gate, work list) útil para estudiar cómo se audita un bake fallido, no para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M 33,08 GiB; Q8_0 55,02 GiB; safetensors bfloat16 104,2 GiB. Añadir margen de 10-20 % para KV cache y overhead.
- GPU recomendadas: H100 80 GB o A100 80 GB para bfloat16; dos A100 40 GB o una H100 80 GB para Q8_0; una RTX 4090 24 GB no es suficiente para ninguna de las variantes documentadas.
- Consumer GPU: no cabe en 24 GB (RTX 4090, 3090). Cabe en equipos con 36 GB o más (por ejemplo, Strix Halo de 128 GB) según la tabla del autor.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal; runtime recomendado >= b12971 con PR #33626), transformers para safetensors. TensorFold (ROCm, MLX, MPS) está en PRs abiertos y no ha generado tokens desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-OBLITERATED-Qwencoin | 55,96 B (MoE) | no disponible | Apache 2.0 | Hugging Face, GGUF y safetensors | Bake de circuitos no verificado; gate en `fail` |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | ~35 B (MoE, segun nombre) | no disponible | no disponible | Hugging Face | Modelo base abliterated; sin circuitos |
| Qwen4-35B-A3B (original) | ~35 B (MoE) | no disponible | no disponible | Hugging Face | Modelo upstream alineado; referencia de calidad |
| Modelos MoE abliterated de tamaño similar | variable | variable | variable | Hugging Face | No disponible una comparación numérica fiable |

## Limitaciones y advertencias

- El propio autor reconoce que el bake no está probado: `forward-reads-circuit` falla y las pruebas de carga estándar, identidad base y conformidad SHA-256/Leanify/Node están pendientes.
- Los circuitos SHA-256, QWork/1 y Leanify/1 no están operativos en este commit; no deben usarse como funcionalidad.
- Discrepancia entre el nombre "35B-A3B" y los 55,96 B reales en safetensors; verificar antes de dimensionar hardware.
- El archivo `model-qwencoin-circuits.safetensors` no tiene manifiesto; su contenido no está validado.
- Modelo abliterated: mayor riesgo de contenido dañino o sesgado y menor fiabilidad en temas sensibles; requiere filtros propios en producción.
- No se declaran idiomas soportados; el rendimiento en castellano no está verificado.
- No hay plantilla de chat upstream ("Chat template: none upstream"), lo que complica la integración con APIs estándar.
- Riesgo de alucinación no cuantificado; sin benchmarks publicados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base abliterated puede arrastrar obligaciones adicionales no documentadas; revisar el repositorio de OBLITERATUS.
- El repositorio se actualiza con frecuencia (creado 2026-12-06, actualizado 2026-12-10); fijar un commit concreto para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-OBLITERATED-Qwencoin
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- PR llama.cpp #33626 (soporte nativo qwen4): no disponible URL directa en la informacion proporcionada
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada
