# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8

## Resumen

Gemma 4 E4B es un modelo multimodal any-to-any desarrollado por el equipo Gemma de Google, publicado en 2026 y documentado en el informe tecnico arXiv:2607.02770. La variante aqui descrita, Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8, es una cuantizacion del modelo base google/gemma-4-E4B realizada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole), empleando formatos de coma flotante por bloques (block-floating-point) propios del hardware.

El modelo cuenta con 8.667.245.130 parametros totales segun los pesos en safetensors, aunque la nomenclatura "E4B" del modelo base sugiere una variante eficiente con aproximadamente 4.000 millones de parametros activos, si bien este dato no se confirma en la informacion disponible. El repositorio ocupa 25,3 GB e incluye dos carpetas de cuantizacion: BFP8 (11,337 GB empaquetados, KL medio de 0,00186 frente a BF16) y BFP4 (9,365 GB, KL medio de 0,05101).

Su relevancia actual radica en que demuestra la viabilidad de ejecutar un modelo multimodal de esta escala en NPUs de Tenstorrent mediante cuantizacion BFP nativa del hardware Tensix, con perdida de fidelidad medida y verificable (KL sobre 8.176 posiciones de texto en ingles y coreano). La licencia Apache 2.0 y la disponibilidad de scripts de empaquetado y verificacion lo convierten en una pieza practica para despliegues sobre silicio no-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (detalles no disponibles); cuantizacion block-floating-point para Tensix |
| Parametros totales | 8.667.245.130 |
| Parametros activos | no disponible (la nomenclatura E4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP, resto bf16); BFP4 (bfloat4_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible (evaluacion KL sobre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e indice de shards); empaquetado posterior a formato Tensix via pack_tensix.py |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base google/gemma-4-E4B mas alla de su caracter multimodal (pipeline any-to-any). Esta variante concreta no reentrena el modelo: aplica una cuantizacion de tipo block-floating-point (BFP) sobre las capas de atencion y MLP, manteniendo el resto de pesos en bf16. Los formatos bfloat8_b y bfloat4_b son nativos del hardware Tensix de Tenstorrent y se integran mediante las librerias tt-metal, ttnn y tt-forge.

El proceso de cuantizacion sigue un esquema GPTQ (el repositorio de codigo se denomina tensix-bfp-gptq) y se valida midiendo la divergencia KL respecto a BF16 sobre 8.176 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), con un limite de KL medio de 1,5 veces la referencia Q4_K_M. Los resultados reportados son 0,00186 para BFP8 y 0,05101 para BFP4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y continuacion de secuencias (el modelo publicado es la variante preentrenada, sin plantilla de chat).
- Procesamiento multimodal any-to-any segun la etiqueta de pipeline del modelo base (entradas y salidas de mas de una modalidad; detalles concretos no disponibles).
- Capacidades multilingues: la evaluacion de fidelidad cubre ingles y coreano, aunque no se documenta la lista completa de idiomas.
- Ejecucion nativa sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-forge.
- Soporte de empaquetado y verificacion de matrices en dispositivo con los scripts pack_tensix.py y verify_grid.py, incluyendo round-trip opcional con `--device`.
- No se documenta soporte explicito de tool calling, function calling ni modos de agente en la informacion disponible.

## Casos de uso

- Inferencia sobre aceleradores Tenstorrent: desplegar el modelo en Wormhole o Blackhole usando la carpeta bfp8 para obtener la menor perdida de fidelidad (KL 0,00186) en entornos donde no se dispone de GPU NVIDIA.
- Investigacion en cuantizacion BFP: utilizar las dos carpetas (bfp4 y bfp8) como referencia reproducible para estudiar el impacto del block-floating-point en la calidad de un modelo multimodal de ~8,7B parametros.
- Prototipado multimodal en laboratorio: emplear la variante bfp8 con transformers y device_map="auto" para experimentar con el modelo base antes de portar la inferencia al silicio Tensix.
- Validacion de pipelines de empaquetado: ejecutar pack_tensix.py y verify_grid.py como parte de la integracion continua para comprobar que las matrices empaquetadas coinciden bit a bit tras el round-trip.
- Continuacion de texto y generacion libre: al ser un modelo preentrenado sin plantilla de chat, encaja en tareas de completado, generacion de documentacion tecnica o sintesis de texto donde no se requiere dialogo estructurado.
- Evaluacion comparativa de fidelidad: usar el protocolo KL sobre WikiText-2 y Wikipedia en coreano para contrastar la degradacion de BFP4 frente a BFP8 y frente a referencias como Q4_K_M.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 9,365 | 11,337 |
| KL medio frente a BF16 (8.176 posiciones, ingles y coreano) | 0,05101 | 0,00186 |
| Limite de referencia | 1,5x KL de Q4_K_M | 1,5x KL de Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a BENCHMARKS.md para la comparacion completa, pero su contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM/DRAM estimada: 11,337 GB para la carpeta BFP8 y 9,365 GB para BFP4 (tamanos empaquetados); el repositorio completo ocupa 25,3 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole, a traves de tt-metal, ttnn y tt-forge.
- GPU consumer: no se documenta soporte especifico; la model card usa transformers con dtype bfloat16 y device_map="auto", lo que requiere memoria suficiente para los pesos en bf16 (superior a los tamanos empaquetados).
- Opciones de despliegue: transformers (referencia), ttnn.open_device con ttnn.as_tensor y TILE_LAYOUT sobre Tensix, y scripts pack_tensix.py y verify_grid.py del propio repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8 | 8.667.245.130 | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B (base) | ~4B activos (segun nomenclatura, sin confirmar) | no disponible | bf16 original | Apache 2.0 (segun la model card de esta variante) | Hugging Face |
| Referencia Q4_K_M citada por el autor | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento en tareas con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo publicado es la variante preentrenada: no incluye plantilla de chat y no esta ajustado para dialogo, por lo que su uso conversacional directo producira resultados pobres.
- La cuantizacion BFP4 introduce una perdida de fidelidad notablemente mayor que BFP8 (KL 0,05101 frente a 0,00186); para produccion se recomienda BFP8 salvo que el ahorro de memoria sea critico.
- La evaluacion de fidelidad se limita a 8.176 posiciones de texto en ingles y coreano; el comportamiento en otros idiomas o en modalidades no textuales no esta verificado.
- El modelo esta optimizado para hardware Tenstorrent Tensix; su ejecucion en GPU o CPU mediante transformers no garantiza el mismo rendimiento ni aprovecha los formatos BFP nativos.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE para conocer los cambios introducidos por Xylolabs respecto al modelo base.
- Los detalles de arquitectura, contexto e idiomas del modelo base no se incluyen en la informacion proporcionada; conviene consultar la model card de google/gemma-4-E4B antes de un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper: https://arxiv.org/abs/2607.02770
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix/blob/main/LICENSE
- Benchmarks: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
