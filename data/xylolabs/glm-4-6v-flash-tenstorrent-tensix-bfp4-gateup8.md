# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8 es una cuantización del modelo multimodal zai-org/GLM-4.6V-Flash realizada por Xylolabs para su ejecución en las NPU Tensix de Tenstorrent. El modelo base es un vision-language model de aproximadamente 9-10 mil millones de parámetros desarrollado por Z.ai (Zhipu AI), orientado a despliegue local y aplicaciones de baja latencia. Esta versión concreta aplica cuantización de bloque en coma flotante (block floating point, BFP4/BFP8) mediante GPTQ, con un esquema mixto: atención y proyecciones down del MLP en bfloat4_b, proyecciones gate y up del MLP en bfloat8_b, y el resto en bf16.

El interés de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue especializado: permite llevar un VLM de ~10.000 millones de parámetros a hardware Tensix con un tamaño empaquetado de 9,317 GB, frente a los 18,80 GB del BF16 original. La divergencia medida respecto al BF16 es un KL medio de 0,023789 sobre 16.248 posiciones de texto en inglés y coreano, comparable al 0,024092 de la cuantización Q4_K_M de llama.cpp.

La relevancia actual es doble: por un lado, valida que la cuantización BFP4 con GPTQ es viable para modelos multimodales en aceleradores no GPU; por otro, documenta detalles poco habituales de empaquetado (permutación de filas en las cabezas q/k para TT-NN) que son necesarios para reproducir la inferencia. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), derivada de GLM-4.6V-Flash; no se detalla la variante exacta en la informacion disponible |
| Parametros totales | 10.292.777.472 (~10,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP down; BFP8 (bfloat8_b) en MLP gate y up; resto en bf16. Referencia comparativa Q4_K_M (llama.cpp) |
| Idiomas soportados | zh, en (segun metadatos); el calculo de KL incluye texto en ingles y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta `bfp4/`), empaquetables a TT-NN para Tensix |
| Tamano empaquetado | 9,317 GB (bfp4) frente a 18,80 GB en BF16 y 6,157 GB en Q4_K_M |
| Divergencia KL media vs BF16 | 0,023789 (bfp4) frente a 0,024092 (Q4_K_M) |
| Modelo base | zai-org/GLM-4.6V-Flash |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base GLM-4.6V-Flash es un transformer multimodal de la familia GLM-4V, desarrollado por Z.ai (Zhipu AI) y descrito en el articulo "GLM-4.5V and GLM-4.1V-Thinking: Towards Versatile Multimodal Reasoning with Scalable Reinforcement Learning" (arXiv:2507.01006). La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en esta variante concreta; solo se confirma que el pipeline es image-text-to-text y que el modelo acepta entradas de imagen y texto.

La innovacion tecnica de esta ficha no esta en el modelo base sino en el proceso de cuantizacion. Xylolabs aplica GPTQ con cuantizacion de bloque en coma flotante: las matrices de atencion y la proyeccion down del MLP se almacenan en bfloat4_b, mientras que gate y up del MLP usan bfloat8_b, un esquema asimetrico que protege las proyecciones mas sensibles. El resultado se empaqueta para TT-NN mediante los scripts `pack_tensix.py` y `verify_grid.py` (Apache-2.0), que verifican que los valores caen en la rejilla BFP. Un detalle critico documentado es la permutacion de filas de las 80 matrices `self_attn.q_proj` y `self_attn.k_proj`: cada cabeza de 128 filas debe reordenarse de forma que los slots 0-31 tomen las filas pares 0-62, los slots 32-63 tomen las filas 64-95, los slots 64-95 tomen las filas impares 1-63 y los slots 96-127 tomen las filas 96-127. Las herramientas de verificacion reportan estas matrices como fuera de la rejilla antes de la permutacion.

## Capacidades

- Generacion de texto e inferencia image-text-to-text: el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Razonamiento multimodal: al derivar de GLM-4.6V-Flash, hereda las capacidades del modelo base en tareas que combinan vision y lenguaje.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`), segun el ejemplo de la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: chino e ingles declarados oficialmente; el calculo de KL incluye coreano, lo que sugiere cierta cobertura adicional no declarada.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Permite ejecutar un VLM de ~10,3 mil millones de parametros en NPU Tensix con 9,317 GB de pesos, lo que encaja en escenarios de inferencia local sin GPU donde el consumo energetico y la predictibilidad son prioritarios.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, formularios o diagramas, con la ventaja de que el modelo empaquetado cabe en memoria DRAM de un dispositivo Tensix de gama media.
- Asistentes conversacionales en ingles y chino: la plantilla de chat y los idiomas declarados permiten construir interfaces multi-turno para atencion al cliente en esos dos mercados, con latencia baja al ejecutarse en hardware dedicado.
- Prototipado de pipelines multimodales en entornos sin CUDA: util para equipos que desarrollan sobre TT-Metal o TT-Forge y necesitan un modelo de referencia cuantizado para validar sus kernels antes de pasar a produccion.
- Evaluacion comparativa de tecnicas de cuantizacion: el KL medio de 0,023789 frente al 0,024092 de Q4_K_M lo convierte en un punto de referencia util para estudiar el impacto de BFP4/BFP8 mixto en modelos multimodales.
- Investigacion en compresion de modelos: la documentacion del esquema asimetrico (BFP4 en atencion y down, BFP8 en gate/up) y de la permutacion de cabezas q/k sirve como caso de estudio reproducible para quien trabaje en cuantizacion para aceleradores no GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato cuantitativo de calidad es la divergencia KL respecto al BF16:

| Metrica | bfp4 (este modelo) | Q4_K_M (llama.cpp) | BF16 (referencia) |
|---|---|---|---|
| Tamano empaquetado (GB) | 9,317 | 6,157 | 18,80 |
| KL medio vs BF16 | 0,023789 | 0,024092 | 0 |
| Posiciones evaluadas | 16.248 (WikiText-2 test y Wikipedia en coreano, texto plano y con plantilla de chat) | 16.248 | 16.248 |

## Requisitos de hardware

- VRAM/memoria: 9,317 GB de pesos empaquetados en `bfp4/`; el BF16 de referencia ocupa 18,80 GB. La memoria adicional para activaciones y KV cache no se detalla en la informacion disponible.
- Hardware objetivo: NPU Tensix de Tenstorrent (TT-Metal, TT-NN, TT-Forge). No es un artefacto pensado para GPU convencional, aunque el ejemplo de la model card usa `transformers` con `device_map="auto"` y `dtype="bfloat16"`, lo que permite cargarlo en GPU para inspeccion o validacion.
- GPU consumer: no disponible como dato oficial. Por tamano (9,3 GB empaquetado), cabria teoricamente en GPU con 12-16 GB de VRAM, pero la cuantizacion BFP4/BFP8 esta disenada para Tensix y su decodificacion en GPU no esta documentada.
- Opciones de despliegue: TT-NN/TT-Metal sobre Tensix; `transformers` (`AutoModelForImageTextToText`) para carga y validacion; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8 (este) | ~10,3 mil millones | no disponible | BFP4/BFP8 mixto + bf16 | MIT | Hugging Face, 172 descargas |
| zai-org/GLM-4.6V-Flash (base) | ~10,3 mil millones (18,80 GB en BF16) | no disponible | BF16 | MIT | Hugging Face |
| GLM-4.6V-Flash en Q4_K_M (llama.cpp) | ~10,3 mil millones (6,157 GB) | no disponible | Q4_K_M | MIT | Ecosistema llama.cpp |
| GLM-4.6V-Flash-Tenstorrent-Tensix (coleccion Xylolabs) | ~10,3 mil millones | no disponible | BFP4/BFP8 | MIT | Hugging Face (coleccion) |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye datos de rendimiento frente a otros VLM de tamano similar. El dato diferencial es el KL: 0,023789 para BFP4 mixto frente a 0,024092 para Q4_K_M, con un tamano intermedio (9,317 GB frente a 6,157 GB).

## Limitaciones y advertencias

- Artefacto de despliegue, no modelo nuevo: hereda todas las limitaciones, sesgos y riesgos de alucinacion del GLM-4.6V-Flash original, que no se detallan en la informacion disponible.
- Dependencia de hardware: la cuantizacion esta disenada para Tensix; su uso en GPU u otros aceleradores requiere decodificar BFP4/BFP8 y no esta documentado ni validado por el autor.
- Permutacion obligatoria de cabezas q/k: las 80 matrices `self_attn.q_proj` y `self_attn.k_proj` solo caen en la rejilla BFP tras aplicar la permutacion de filas descrita; las herramientas de verificacion las reportan como fuera de rejilla tal como se almacenan. Omitirla produce resultados incorrectos.
- Cobertura de evaluacion limitada: el KL se calculo sobre 16.248 posiciones de ingles y coreano, no sobre tareas multimodales ni sobre chino, pese a que el chino es uno de los idiomas declarados.
- Idiomas: solo zh y en estan declarados oficialmente; el resto no esta garantizado.
- Licencia: MIT, con `NOTICE` que identifica la revision fuente y los cambios. Los scripts `pack_tensix.py` y `verify_grid.py` son Apache-2.0, no MIT.
- Sin benchmarks de tareas: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, por lo que la calidad en produccion debe validarse empiricamente.
- Adopcion muy baja: 172 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion comunitaria.
- Sin afiliacion con Z.ai: la coleccion indica explicitamente que Xylolabs no esta afiliado al autor del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8
- Variante hermana (BFP4): https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix
- Coleccion GLM for Tenstorrent Tensix: https://huggingface.co/collections/Xylolabs/glm-for-tenstorrent-tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Ficha en FriendliAI: https://friendli.ai/models/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8
- Ficha en LM Studio: https://lmstudio.ai/models/glm-4.6v-flash
- Paper del modelo base: arXiv:2507.01006
