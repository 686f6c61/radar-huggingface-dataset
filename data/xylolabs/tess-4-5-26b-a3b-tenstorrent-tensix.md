# Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix

## Resumen

Tess-4.5-26B-A3B-Tenstorrent-Tensix es una cuantizacion del modelo migtissera/Tess-4.5-26B-A3B, un fine-tune de thinkingmachines/Inkling-2-Mini, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer con mezcla de expertos (MoE) de 26B parametros totales y 3B parametros activos por token, disenado para generacion de texto.

El problema que resuelve esta version concreta es la falta de pesos compatibles con el formato de coma flotante por bloques (block-floating-point) que utilizan las NPU Tensix, concretamente los formatos bfloat4_b y bfloat8_b. Para ello, Xylolabs aplica un pipeline de cuantizacion GPTQ adaptado a estos formatos (repositorio tensix-bfp-gptq), generando pesos que se cargan directamente en DRAM del dispositivo mediante la libreria ttnn.

La relevancia de esta publicacion es doble: por un lado, permite ejecutar un modelo MoE de 26B en hardware de inferencia de Tenstorrent con un empaquetado de 20,04 GB (frente a los 52,2 GB del repositorio completo), y por otro, ofrece una metrica de degradacion objetiva (KL medio de 0,0102 frente a los pesos F32 de referencia y una tasa de coincidencia top-1 del 95,56 % sobre WikiText-2). La licencia es Apache 2.0, aunque con la restriccion adicional de la politica de uso aceptable del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); modelo base derivado de thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (gate/up de expertos enrutados), bfloat8_b (down de expertos, proyecciones de atencion y LM head), bf16 (embeddings, normas, convoluciones y pesos del router), fp32 (sesgos del router y consultas de bucle) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, sujeta ademas a la Model Acceptable Use Policy de Thinking Machines Lab |
| Formato de pesos | safetensors con valores bf16 almacenados sobre rejilla block-floating-point Tensix (bfloat4_b / bfloat8_b), indexados en export.json; requiere ttnn para su carga |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con 26B parametros totales y aproximadamente 3B activos por token, segun la nomenclatura A3B. Es un fine-tune de thinkingmachines/Inkling-2-Mini realizado por migtissera. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

La innovacion tecnica de esta version es el pipeline de cuantizacion para Tensix. Los pesos se almacenan como valores bf16 sobre la rejilla block-floating-point nativa de la NPU, de modo que al cargarlos con ttnn.as_tensor con dtype bfloat4_b o bfloat8_b se obtiene una representacion identica bit a bit a la almacenada (la model card incluye una comprobacion con torch.equal). La asignacion de precision es selectiva: las proyecciones gate/up de los expertos enrutados usan bfloat4_b (mayor compresion), mientras que las proyecciones down, la atencion y el LM head usan bfloat8_b para preservar calidad. Los elementos sensibles (embeddings, normas, router) se mantienen en bf16 o fp32. El empaquetado resultante ocupa 20,041 GB y presenta un KL medio de 0,0102 frente a los pesos F32 desquantizados, medido sobre tres fragmentos de 512 tokens de WikiText-2 (posiciones 256-510). Como referencia, la cuantizacion Q4_K_M de llama.cpp, recuantizada desde los pesos nativos, presenta un KL de 0,0120, ligeramente peor que la version Tensix.

## Capacidades

- Generacion de texto autoregresiva, pipeline text-generation.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, aunque la model card no las detalla explicitamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta poblado.
- Capacidad especial: inferencia nativa en NPU Tensix (Wormhole, Blackhole) mediante tt-metal, ttnn y tt-forge.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar los pesos del directorio bfp4/ directamente en DRAM de una NPU Wormhole o Blackhole con ttnn, aprovechando los formatos bfloat4_b y bfloat8_b nativos para reducir el ancho de banda de memoria frente a bf16.
- Servicio de generacion de texto en entornos con NPU dedicada: usar el modelo como backend de un endpoint de completado donde el coste energetico y la ocupacion de memoria importan mas que la precision absoluta, dado el KL de 0,0102.
- Evaluacion de pipelines de cuantizacion: emplear los pesos como referencia para validar herramientas de cuantizacion block-floating-point comparando la salida con los pesos F32 desquantizados sobre WikiText-2.
- Investigacion en eficiencia de MoE: estudiar el efecto de asignar bfloat4_b solo a gate/up y bfloat8_b al resto, midiendo la degradacion en tareas concretas con la metrica de coincidencia top-1 del 95,56 %.
- Prototipado en laboratorio con tt-forge: integrar el modelo en flujos de compilacion de grafos de Tenstorrent para experimentar con decodificacion y batching sobre silicio Tensix.
- Comparativa de formatos: contrastar la calidad de la version Tensix (KL 0,0102) con la Q4_K_M de llama.cpp (KL 0,0120) para decidir el formato de despliegue en funcion del hardware disponible.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio frente a F32 (WikiText-2, 512 tokens, posiciones 256-510) | 0,0102 |
| Coincidencia top-1 frente a F32 | 95,56 % |
| KL de referencia Q4_K_M (llama.cpp, recuantizado) | 0,0120 |
| Tamano empaquetado bfp4/ | 20,041 GB |
| Tamano empaquetado Q4_K_M | 15,73 GB |
| Tamano pesos nativos NVFP4/MXFP8 | 19,59 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: el directorio bfp4/ ocupa 20,041 GB empaquetados; la carga en dispositivo requiere al menos esa capacidad en DRAM de la NPU, mas el espacio de trabajo para activaciones y KV cache.
- GPU/NPU recomendadas: NPU Tenstorrent Wormhole o Blackhole con soporte de tt-metal y ttnn. No esta pensado para GPU convencionales en este formato.
- GPU de consumo: no aplica; los pesos estan en rejilla block-floating-point Tensix y no se cargan en CUDA sin conversion previa. Para GPU convencionales habria que usar el modelo base o la version Q4_K_M.
- Opciones de despliegue: ttnn (carga directa con ttnn.as_tensor), tt-metal y tt-forge como stack de Tenstorrent. Para llama.cpp existe la variante Q4_K_M del modelo base, pero no es este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix | 26B totales / 3B activos | no disponible | safetensors BFP4/BFP8 para Tensix | Apache 2.0 + politica de uso de Thinking Machines | Hugging Face, 0 descargas |
| migtissera/Tess-4.5-26B-A3B (base) | 26B totales / 3B activos | no disponible | NVFP4 (capas 0-19) y MXFP8 (capas 20-23) | Apache 2.0 | Hugging Face |
| Q4_K_M recuantizado del base | 26B totales / 3B activos | no disponible | GGUF Q4_K_M | Apache 2.0 | Derivado del base |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la model card no ofrece datos de rendimiento en tareas que permitan contrastar con otras familias.

## Limitaciones y advertencias

- Los pesos estan en formato block-floating-point Tensix y solo son utilizables en hardware Tenstorrent; no se pueden cargar en GPU NVIDIA o AMD sin conversion.
- La cuantizacion introduce degradacion medible: KL de 0,0102 y coincidencia top-1 del 95,56 % frente a F32, lo que implica que aproximadamente 1 de cada 22 tokens predichos difiere del modelo de referencia.
- La licencia Apache 2.0 se ve restringida por la Model Acceptable Use Policy de Thinking Machines Lab, aplicable a cualquier uso derivado de Inkling-2-Mini; es necesario revisarla antes de un despliegue comercial.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento en dominios especificos; no se puede evaluar el riesgo de alucinacion mas alla de lo inherente al modelo base.
- El repositorio tiene 0 descargas y 1 like, lo que indica ausencia de validacion comunitaria; conviene tratar los pesos como no auditados por terceros.
- La model card no documenta tool calling, agentes ni modo de razonamiento extendido; no se debe asumir su disponibilidad sin verificar contra el modelo base.
- El repositorio completo ocupa 52,2 GB, aunque la descarga parcial con --include "bfp4/*" reduce el consumo a unos 20 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Politica de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia del modelo: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
