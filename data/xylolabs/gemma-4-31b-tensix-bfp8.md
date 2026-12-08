# Xylolabs/gemma-4-31B-Tensix-BFP8

## Resumen

Gemma-4-31B-Tensix-BFP8 es una version cuantizada del modelo multimodal google/gemma-4-31B, preparada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). La cuantizacion emplea formatos de coma flotante por bloques (BFP, block floating point), concretamente bfloat8_b para atencion y MLP y bf16 para el resto de modulos, con el objetivo de reducir el peso del modelo y adaptarlo al formato nativo de tiles de los NPU Tensix.

El modelo base es un transformer multimodal de tipo image-text-to-text con 32.682.375.020 parametros, orientado a generacion de texto, razonamiento y comprension de imagenes. Esta ficha se centra en la variante BFP8, que ocupa 33,938 GB empaquetada y presenta una divergencia media de KL de 0,00154 frente a BF16, medida sobre 8.184 posiciones de texto en ingles y coreano.

La relevancia de esta publicacion radica en que demuestra un flujo de cuantizacion reproducible para hardware Tenstorrent, con scripts de empaquetado y verificacion incluidos, y en que mantiene la licencia Apache 2.0 del modelo base, lo que facilita su uso comercial. No obstante, se trata de un modelo preentrenado sin plantilla de chat, por lo que requiere adaptacion para tareas conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 32.682.375.020 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP, resto bf16); variante BFP4 (bfloat4_b en MLP, bfloat8_b en atencion, resto bf16) |
| Idiomas soportados | no disponible en la model card; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e indice de safetensors); scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-31B es un transformer multimodal de la familia Gemma 4, descrito en el informe tecnico arXiv:2607.02770. La variante publicada por Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento con formatos de coma flotante por bloques (BFP) sobre los pesos originales. En concreto, la carpeta bfp8/ cuantiza a bfloat8_b las capas de atencion y MLP, manteniendo el resto en bf16; la carpeta bfp4/ aplica bfloat4_b al MLP y bfloat8_b a la atencion.

La innovacion tecnica principal es la adaptacion al formato de tiles de los NPU Tensix mediante ttnn, con conversion explicita a TILE_LAYOUT y verificacion de ida y vuelta (round-trip) entre torch y ttnn. El repositorio incluye scripts para empaquetar matrices y verificar la rejilla de cuantizacion, ademas de un fichero quant4.json que describe el formato asignado a cada capa. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto autoregresiva: el modelo es de tipo pretrained y continua texto; no incluye plantilla de chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de descripcion y comprension visual.
- Razonamiento y conocimiento general heredados del modelo base Gemma 4.
- Capacidades multilingues: la evaluacion de cuantizacion cubre ingles y coreano; el conjunto completo de idiomas no esta documentado en la model card.
- Ejecucion en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Compatibilidad con transformers para inferencia en GPU convencional usando la carpeta bfp8/.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada (el modelo es pretrained y sin plantilla de chat).

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el modelo esta empaquetado para ejecutarse en NPU Wormhole y Blackhole, lo que permite desplegar un modelo de 32.000 millones de parametros en hardware de bajo consumo energetico con el formato nativo de tiles.
- Investigacion en cuantizacion BFP: los scripts pack_tensix.py y verify_grid.py permiten reproducir y validar el proceso de cuantizacion, util para estudiar el impacto de bfloat8_b y bfloat4_b en la calidad.
- Generacion de texto en ingles y coreano: la evaluacion KL sobre WikiText-2 y Wikipedia coreana sugiere un comportamiento razonable en ambos idiomas, adecuado para tareas de continuacion de texto.
- Prototipado multimodal: al ser image-text-to-text, sirve para experimentos de descripcion de imagenes y respuesta a preguntas visuales, siempre que se anada la plantilla adecuada.
- Base para fine-tuning: al ser un modelo pretrained con licencia Apache 2.0, puede servir como punto de partida para ajuste supervisado en dominios concretos.
- Evaluacion comparativa de hardware: permite medir latencia y throughput de un modelo de 32B en Tensix frente a GPU, gracias a la disponibilidad de las dos variantes (BFP4 y BFP8) con distinto tamano y fidelidad.
- Despliegue en entornos con restricciones de memoria: la variante BFP4 (23,534 GB) reduce el peso frente a BFP8 (33,938 GB), lo que facilita su ajuste en memoria DRAM limitada.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de fidelidad de cuantizacion (divergencia KL media frente a BF16), no benchmarks de tareas estandar como MMLU o HumanEval.

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 23,534 | 0,02813 |
| Xylolabs BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 33,938 | 0,00154 |

La KL se calcula sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana), con un limite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante BFP8 ocupa 33,938 GB empaquetada y la BFP4 23,534 GB; en GPU convencional con transformers se carga en bfloat16, por lo que el requisito real de memoria es mayor que el tamano empaquetado.
- GPU recomendadas: para la variante BFP8 en bf16 se necesita al menos una GPU con 64 GB o mas (A100 80 GB, H100 80 GB); la BFP4 puede ajustarse en GPUs de 40-48 GB segun el esquema de carga.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16 ni en las variantes empaquetadas sin offloading o cuantizacion adicional.
- Hardware objetivo: NPU Tenstorrent Tensix Wormhole y Blackhole, mediante ttnn y tt-metal.
- Opciones de despliegue: transformers (device_map="auto"), ttnn/tt-metal para Tensix; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-Tensix-BFP8 | 32,68 B | no disponible | BFP8 / BFP4 para Tensix | Apache 2.0 | Hugging Face |
| google/gemma-4-31B (base) | 32,68 B | no disponible | bf16 original | Apache 2.0 | Hugging Face |
| Otras variantes GGUF/AWQ del mismo base | 32,68 B | no disponible | Q4_K_M, AWQ, etc. | Apache 2.0 | no disponible en la informacion |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada en la model card; no se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo pretrained sin plantilla de chat: no esta ajustado para dialogo ni para seguir instrucciones; requiere fine-tuning o prompting especifico.
- La cuantizacion BFP8 introduce una divergencia de KL media de 0,00154 frente a BF16; la BFP4 eleva esa divergencia a 0,02813, lo que puede degradar la calidad en tareas sensibles.
- La evaluacion de fidelidad solo cubre ingles y coreano; el comportamiento en otros idiomas no esta verificado.
- No se documentan sesgos conocidos ni tasas de alucinacion del modelo base en la informacion disponible.
- El soporte esta orientado a hardware Tenstorrent; en GPU convencional se carga en bf16, lo que exige mucha memoria y no aprovecha la cuantizacion BFP.
- Aunque la licencia es Apache 2.0, conviene revisar el NOTICE y la licencia del modelo base para confirmar obligaciones de atribucion.
- El repositorio tiene un tamano de 124 GB y muy pocas descargas (144) y likes (0), lo que indica poca validacion comunitaria.
- No se dispone de informacion sobre tool calling, agentes o modo thinking; no deben asumirse estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks del autor: BENCHMARKS.md en el repositorio de Hugging Face
