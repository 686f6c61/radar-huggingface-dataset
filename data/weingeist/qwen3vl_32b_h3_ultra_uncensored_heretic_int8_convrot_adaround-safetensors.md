# weingeist/qwen3vl_32b_h3_ultra_uncensored_heretic_int8_convrot_adaround.safetensors

## Resumen

`weingeist/qwen3vl_32b_h3_ultra_uncensored_heretic_int8_convrot_adaround.safetensors` es un codificador de texto (text encoder) cuantizado en INT8 para el modelo de generacion MiniMax H3, empaquetado en un unico archivo `.safetensors` listo para ComfyUI y SwarmUI. Deriva de la familia Qwen3-VL de 32B, en su variante abliterada y "ultra uncensored" publicada por `llmfan46`, y fue convertido a INT8 con rotacion Hadamard (ConvRot) y optimizacion AdaRound sobre las capas lineales cuantizadas.

El modelo resuelve un problema concreto de despliegue: ofrecer un codificador de texto de 32B con calidad cercana al bfloat16 original pero con un peso que cabe en 28,1 GB, lo que permite ejecutar flujos de MiniMax H3 en entornos de consumo con GPU de 32 GB o superiores. La cuantizacion preserva `model.embed_tokens.weight` y `model.layers.0` en bfloat16 sin cuantizar para reducir la perdida de calidad en la entrada.

Es relevante ahora porque MiniMax H3 exige un text encoder de gran tamano para coherencia espacial y consistencia anatomica en generacion 3D, y esta version declara mejoras explicitas en esos aspectos frente a builds INT8 anteriores. El repositorio tiene 854 descargas y 0 likes en el momento de la consulta, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3-VL (vision-lenguaje), cuantizado a INT8 |
| Parametros totales | No disponible (modelo base Qwen3-VL-32B; el tamano del repo es de 28,1 GB) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 con ConvRot (rotacion Hadamard, group size 256), escalado por fila (`--scaling_mode row`) y optimizacion AdaRound; embeddings y primera capa en bfloat16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo unico con metadatos `comfy_quant`) |
| Libreria | minimax-h3 |
| Tamano del repositorio | 28,1 GB |
| Modelo base | llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic; ethanfel/Qwen3-VL-32B-Ultra-Heretic-H3-ComfyUI-INT8-ConvRot |
| Relacion con el base | Cuantizado |
| Descargas / likes | 854 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-32B-Instruct, un transformer multimodal de la familia Qwen3-VL que procesa conjuntamente texto e imagen. Sobre ese modelo base se aplico una ablacion ("abliteration") en la variante Ultra-Heretic de `llmfan46`, que elimina o atenua mecanismos de rechazo en las respuestas, y posteriormente una adaptacion a las necesidades de MiniMax H3 por parte de `ethanfel`.

La cuantizacion se realizo con la herramienta `convert_to_quant` v1.4.2 o superior, partiendo de los pesos bfloat16 sin cuantizar de H3. Cada capa lineal cuantizada se optimizo con AdaRound y rotacion Hadamard (`--convrot --convrot-group-size 256`), una tecnica que reduce el impacto del redondeo en pesos INT8 y mejora, segun el autor, la coherencia espacial 3D, la consistencia anatomica y las texturas finas. Ademas, se mantuvieron en bfloat16 `model.embed_tokens.weight` y las capas de `model.layers.0` mediante la opcion `--qwen_vlm`, con el objetivo de proteger la entrada frente a errores de cuantizacion. El resultado se exporta con metadatos `comfy_quant` y `--save-quant-metadata`.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se empleo RLHF o DPO en la variante abliterada.

## Capacidades

- Generacion y procesamiento de texto con un transformer de 32B parametros.
- Codificacion de texto como componente de MiniMax H3 para generacion visual y 3D en ComfyUI y SwarmUI.
- Procesamiento multimodal texto-imagen heredado de Qwen3-VL (segun la especificacion del modelo base; no se detallan tareas concretas).
- Inferencia orientada a flujos de generacion con LoRA Turbo opcionales.
- Modo abliterado/uncensored: el modelo rechaza menos instrucciones que el modelo original, segun la etiqueta del autor.
- Integracion directa como `text_encoder` en ComfyUI o `clip` en SwarmUI.
- Compatibilidad con muestreo recomendado de 20 pasos con `res_multistep` + `sgm_uniform`.
- Compatibilidad con post-procesado especifico: Face-refine (max_face_height 110, blend 0,7) y RelayVSR X2 (detalle 0,5-0,6).

No se declara soporte explicito de tool calling, function calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Generacion 3D con MiniMax H3 en ComfyUI: el archivo se coloca en `ComfyUI/models/text_encoders` y se selecciona como text encoder; su cuantizacion INT8 con AdaRound esta orientada a mantener coherencia anatomica y de superficie en las mallas generadas.
- Flujos de generacion en SwarmUI: el safetensors se instala en `SwarmUI/Models/clip` y se usa igual que cualquier otro clip del flujo, ofreciendo un codificador de 32B en 28,1 GB.
- Generacion rapida con LoRA Turbo: el autor indica compatibilidad con los flujos estandar de Turbo LoRA, lo que permite iterar en menos pasos antes de pasar a la generacion final de 20 pasos.
- Prototipado en entornos con una sola GPU de 32 GB: al reducir el peso a 28,1 GB en INT8, es viable cargar el codificador en GPUs de consumo de gama alta (por ejemplo, RTX 5090 de 32 GB o similar) sin necesidad de bfloat16 completo.
- Refinado de resultados 3D: combinando este codificador con Face-refine y RelayVSR X2 se obtienen mejoras de nitidez facial y detalle de textura, segun la configuracion recomendada por el autor.
- Investigacion sobre cuantizacion: el modelo es un caso reproducido de cuantizacion INT8 con ConvRot y AdaRound; la orden `ctq` documentada permite replicar o variar el proceso sobre otros modelos de la familia Qwen3-VL.
- Experimentacion con modelos abliterados: permite estudiar el comportamiento de un modelo de 32B sin mecanismos de rechazo en tareas generativas, con la advertencia de uso responsable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas numericas de MMLU, HumanEval, GSM8K ni evaluaciones de calidad visual o 3D; solo afirma cualitativamente mejoras de coherencia espacial, consistencia anatomica y texturas finas frente a builds INT8 anteriores.

## Requisitos de hardware

- Peso del archivo: 28,1 GB en safetensors, por lo que se necesita al menos una GPU con 28-32 GB de VRAM para cargarlo en INT8, mas memoria adicional para activaciones y contexto.
- GPU recomendadas: A100 40/80 GB, H100, RTX 5090 (32 GB) o superiores; el modelo no cabe en GPUs de 24 GB como la RTX 4090 sin tecnicas adicionales no documentadas.
- GPU de consumo: puede ejecutarse en tarjetas de 32 GB como la RTX 5090; no se recomienda en RTX 4090/3090 de 24 GB segun el tamano del peso.
- Opciones de despliegue: ComfyUI (carpeta `models/text_encoders`), SwarmUI (carpeta `Models/clip`); el formato safetensors con metadatos `comfy_quant` esta orientado a estos entornos, no a llama.cpp ni GGUF.
- La cuantizacion se genero con la opcion `--low-memory` de `convert_to_quant`, lo que sugiere que el proceso de conversion puede hacerse con memoria reducida, aunque no se especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Orientacion |
|---|---|---|---|---|---|
| weingeist/qwen3vl_32b_h3_ultra_uncensored_heretic_int8_convrot_adaround | Base Qwen3-VL-32B (no detallado) | No disponible | safetensors INT8, 28,1 GB | Apache 2.0 | Text encoder para MiniMax H3 en ComfyUI/SwarmUI |
| Qwen/Qwen3-VL-32B-Instruct | 32B | No disponible | safetensors bf16 | Apache 2.0 (segun repositorio base) | Modelo multimodal generalista sin abliterar |
| llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic | 32B | No disponible | safetensors | No detallada | Version abliterada/uncensored del anterior |
| ethanfel/Qwen3-VL-32B-Ultra-Heretic-H3-ComfyUI-INT8-ConvRot | 32B | No disponible | safetensors INT8 | No detallada | Build INT8 para H3, sin AdaRound completo ni capas protegidas |

Diferencias principales: esta version anade optimizacion AdaRound completa, capas de entrada en bfloat16 sin cuantizar y metadatos `comfy_quant` frente al build INT8 de `ethanfel`. No se dispone de datos cuantitativos de rendimiento para comparar de forma objetiva.

## Limitaciones y advertencias

- Al ser un modelo abliterado y "ultra uncensored", elimina deliberadamente mecanismos de rechazo; puede producir contenido inapropiado o sin filtros de seguridad, y el operador debe asumir la responsabilidad de su uso.
- Riesgo de alucinacion propio de los modelos de 32B y de las cuantizaciones INT8; no hay evaluaciones publicadas que cuantifiquen el impacto de la cuantizacion en esta build.
- La informacion del repositorio es escasa en cuanto a idiomas, contexto y parametros exactos; no se garantiza el soporte multilingue ni la longitud maxima de secuencia.
- La cuantizacion depende de la herramienta `convert_to_quant` y de los metadatos `comfy_quant`; el archivo esta pensado para ComfyUI y SwarmUI, no para su carga directa en vLLM, llama.cpp o TGI.
- El tamano de 28,1 GB impide su uso en GPUs de consumo de 24 GB sin tecnicas adicionales no documentadas.
- El modelo esta etiquetado para MiniMax H3; usarlo con otros pipelines puede requerir adaptaciones no descritas.
- La licencia declarada es Apache 2.0, pero las variantes abliteradas de terceros (llmfan46, ethanfel) no detallan sus propias condiciones; conviene verificar las licencias de los modelos base en cadena antes de uso comercial.
- 0 likes y solo 854 descargas en el momento de la consulta indican un modelo poco validado por la comunidad.

## Enlaces

- Repositorio del modelo: https://huggingface.co/weingeist/qwen3vl_32b_h3_ultra_uncensored_heretic_int8_convrot_adaround.safetensors
- Modelo base Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct/tree/main
- Abliteracion Ultra-Heretic 32B: https://huggingface.co/llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic
- Fuente BF16 de H3: https://huggingface.co/ethanfel/Qwen3-VL-32B-Ultra-Heretic-H3-ComfyUI-INT8-ConvRot/blob/main/qwen3vl_32b_h3_ultra_uncensored_heretic_bf16.safetensors
- Herramienta de cuantizacion convert_to_quant: https://github.com/silveroxides/convert_to_quant
