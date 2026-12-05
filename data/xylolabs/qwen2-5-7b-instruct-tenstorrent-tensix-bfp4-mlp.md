# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura transformer densa del original (7.615.616.512 parametros reales segun safetensors) pero reempaqueta los pesos en formatos de coma flotante por bloques (BFP4 y BFP8) compatibles con el stack tt-metal / ttnn de Tenstorrent, de modo que puedan cargarse directamente en hardware Tensix sin conversion en tiempo de ejecucion.

La motivacion principal es el despliegue eficiente en aceleradores Tenstorrent: el repositorio incluye dos variantes de cuantizacion (bfp4 y bfp8) en carpetas separadas, con tamanos empaquetados de 6,262 GB y 9,114 GB respectivamente, frente a los 15,23 GB del modelo original en BF16. La variante bfp4 aplica bfloat4_b a las capas MLP y bfloat8_b a la atencion, mientras que bfp8 aplica bfloat8_b tanto a atencion como a MLP.

Es relevante ahora porque el ecosistema de inferencia en hardware alternativo (no NVIDIA) esta creciendo, y este tipo de conversiones permite ejecutar un modelo instructivo de 7B en NPU Tensix con perdida de calidad medida (KL medio de 0,0470 para bfp4 y 0,00158 para bfp8 frente a BF16). El modelo hereda las capacidades del Qwen2.5-7B-Instruct original, pero solo declara soporte de ingles en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), con capas MLP y atencion cuantizadas por separado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP, bfloat8_b en atencion, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | Ingles (declarado en model card); el modelo base soporta mas idiomas, no detallados aqui |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetados para tt-metal/ttnn; incluye quant4.json, model.safetensors.index.json y scripts pack_tensix.py / verify_grid.py |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-7B-Instruct: un transformer denso con atencion por cabezas (no MoE), entrenado por el equipo Qwen de Alibaba y descrito en el informe tecnico Qwen2 (arXiv:2407.10671). Xylolabs no entrena el modelo, sino que realiza una cuantizacion post-entrenamiento con formato de coma flotante por bloques (block floating point) adaptado al hardware Tensix. La variante bfp4 asigna bfloat4_b a las proyecciones MLP (por ejemplo, mlp.down_proj) y bfloat8_b a la atencion, dejando el resto de tensores en bf16; la variante bfp8 usa bfloat8_b en atencion y MLP. El repositorio incluye utilidades para empaquetar matrices en ttnn (ttnn.as_tensor con dtype bfloat4_b/bfloat8_b, layout TILE_LAYOUT y DRAM_MEMORY_CONFIG) y verificar el round-trip numerico.

No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base Qwen2.5-7B-Instruct y no se reproducen en esta ficha. La innovacion tecnica destacable es la conversion a formatos BFP nativos de Tensix con verificacion de fidelidad medida en divergencia KL (16.104 posiciones de texto ingles y coreano, WikiText-2 test y Wikipedia en coreano).

## Capacidades

- Generacion de texto instructiva multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento, codigo y matematicas propias del modelo base (no se detallan benchmarks en la informacion disponible).
- Soporte de plantilla de chat via apply_chat_template con roles user/assistant.
- Capacidad de ejecutarse tanto en transformers (con dtype bfloat16 y device_map auto) como en NPU Tensix mediante tt-transformers, tt-metal v0.81.1 y la opcion --use_hf_rope.
- Ejecucion compilada con torch.compile usando backend "tt" y torch_xla con device_type "TT".
- Capacidades multilingues: la model card solo declara ingles; el modelo base soporta mas idiomas pero no se detalla aqui.
- No se mencionan en la informacion proporcionada capacidades de vision, audio, tool calling explicito ni modo thinking.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta empaquetado para cargarse directamente en NPU Tensix con ttnn, lo que permite ejecutar un 7B instructivo en hardware no NVIDIA sin conversion manual de pesos.
- Inferencia de bajo consumo en borde: la variante bfp4 (6,262 GB empaquetados) reduce el peso frente a BF16 (15,23 GB), adecuada para entornos con memoria limitada en dispositivos Tensix.
- Servicio de chat en ingles: al conservar la plantilla de chat de Qwen2.5, puede usarse para asistentes conversacionales en ingles con contexto multi-turno.
- Prototipado en transformers: la carpeta bfp4 puede cargarse con AutoModelForCausalLM en bfloat16 y device_map auto para validar comportamiento antes de pasar a Tensix.
- Verificacion de calidad de cuantizacion: los scripts pack_tensix.py y verify_grid.py permiten comprobar el round-trip numerico de matrices empaquetadas, util en pipelines de validacion de modelos cuantizados.
- Investigacion en formatos BFP: sirve como referencia para estudiar el impacto de bfloat4_b/bfloat8_b en calidad (KL medido) frente a BF16 y Q4_K_M.
- Evaluacion comparativa de hardware: util para medir latencia y throughput de un 7B en Tensix frente a GPU, aunque no se publican cifras de rendimiento en la informacion disponible.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si incluye una medida de fidelidad de cuantizacion:

| Variante | Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|---|
| bfp4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 6,262 | 0,0470 |
| bfp8 | Atencion y MLP bfloat8_b; resto bf16 | 9,114 | 0,00158 |
| BF16 (base) | - | 15,23 | 0 |
| Q4_K_M (llama.cpp) | - | 4,683 | 0,0369 |

La KL se mide sobre 16.104 posiciones de texto ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: la variante bfp4 ocupa 6,262 GB empaquetados y bfp8 9,114 GB; el modelo base BF16 requiere 15,23 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent (tt-metal v0.81.1, ttnn, tt-forge, pjrt-plugin-tt 1.4.0).
- GPU consumer: no se documenta soporte especifico; la carga en transformers con device_map auto es posible pero no es el objetivo del repositorio.
- Despliegue: transformers (bf16), tt-transformers con --use_hf_rope, torch.compile con backend "tt" y torch_xla; scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP | 7,6B | No disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (190 descargas) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | No disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face |
| Q4_K_M (llama.cpp) del mismo base | 7,6B | No disponible | Q4_K_M (4,683 GB) | Apache 2.0 | Hugging Face / llama.cpp |

No se dispone de datos de rendimiento de tareas para comparar; la unica metrica comun es la KL frente a BF16 (0,0470 bfp4, 0,00158 bfp8, 0,0369 Q4_K_M).

## Limitaciones y advertencias

- Solo declara soporte de ingles en la model card; el comportamiento en otros idiomas no esta garantizado.
- La cuantizacion BFP4 introduce una divergencia medible (KL 0,0470), mayor que bfp8 (0,00158) y ligeramente superior a Q4_K_M (0,0369); puede degradar tareas sensibles a precision.
- Requiere hardware y stack especificos (Tensix, tt-metal v0.81.1, ttnn, tt-forge); no es un modelo portable a cualquier runtime sin conversion.
- No se publican benchmarks de tareas ni evaluaciones de sesgos o alucinacion en la informacion disponible.
- Licencia Apache 2.0 heredada del base, con cambios documentados en NOTICE; uso comercial permitido segun la licencia, pero conviene revisar el NOTICE.
- El repositorio tiene un tamano de 28,3 GB por incluir varias carpetas de formato; descargar solo la carpeta necesaria.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion proporcionada; aplican los del modelo base Qwen2.5-7B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio de pesos base (revision citada): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28
