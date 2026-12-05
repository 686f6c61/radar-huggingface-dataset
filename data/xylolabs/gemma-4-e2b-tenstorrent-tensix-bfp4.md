# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4

## Resumen

Gemma 4 E2B es el modelo base de Google sobre el que se construye esta distribucion cuantizada. Se trata de un modelo multimodal any-to-any (entrada y salida de texto, imagen y audio segun el pipeline declarado) con 5.525.831.235 parametros totales, derivado de la familia Gemma 4 presentada en el informe tecnico arXiv:2607.02770. El prefijo "E2B" sugiere una variante eficiente de la familia, aunque la model card no detalla la composicion exacta de parametros activos.

Xylolabs publica en este repositorio los pesos de Gemma 4 E2B cuantizados especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole), usando block floating point (BFP) en formatos bfloat4_b y bfloat8_b. La cuantizacion se ha realizado con su herramienta tensix-bfp-gptq y se distribuye en dos carpetas independientes: `bfp4/` (MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16) y `bfp8/` (atencion y MLP en bfloat8_b, resto en bf16).

La relevancia de esta ficha radica en que permite ejecutar un modelo de mas de 5.500 millones de parametros en hardware de inferencia alternativo a GPU (NPU Tensix), con tamanos empaquetados de 6,778 GB (bfp4) y 7,556 GB (bfp8), frente a los 9,29 GB del BF16 original, manteniendo divergencias KL controladas respecto a la referencia Q4_K_M de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any); detalles internos no disponibles en la model card |
| Parametros totales | 5.525.831.235 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP, bfloat8_b en atencion), BFP8 (bfloat8_b en atencion y MLP), BF16 (referencia), Q4_K_M (referencia llama.cpp) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para tt-metal/ttnn); tambien referenciado GGUF Q4_K_M solo como baseline de comparacion |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de identificarlo como `google/gemma-4-E2B` y remitir al informe tecnico Gemma 4 (arXiv:2607.02770). El pipeline declarado es any-to-any, lo que implica capacidad multimodal de entrada y salida, pero no se detallan el numero de capas, la dimension oculta, el mecanismo de atencion ni si emplea mezcla de expertos. Tampoco se especifican los datos de entrenamiento (numero de tokens, composicion del corpus) ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta distribucion es la cuantizacion en block floating point orientada a las NPU Tensix. Cada matriz se empaqueta con un formato declarado en `quant4.json` y se convierte a tensores ttnn con layout TILE y memoria DRAM. La model card documenta una verificacion de round-trip (`verify_grid.py`) que comprueba la igualdad exacta entre los valores empaquetados y los recuperados en torch. La evaluacion de calidad se realiza mediante divergencia KL sobre 8.176 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto autoregresiva; el repositorio contiene el modelo preentrenado, sin plantilla de chat.
- Modalidad any-to-any segun el pipeline declarado (texto, imagen y audio), aunque la model card no detalla tareas concretas.
- Continuacion de texto y modelado de lenguaje.
- Ejecucion en NPU Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- Compatibilidad con transformers para carga en bf16 y ejecucion en GPU/CPU.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la evaluacion KL solo cubre ingles y coreano.
- Modo thinking, vision o audio detallado: no disponible mas alla de la etiqueta any-to-any.

## Casos de uso

- Despliegue en hardware Tensix: el caso principal del repositorio es ejecutar Gemma 4 E2B en NPU Wormhole o Blackhole usando los pesos BFP4 o BFP8, reduciendo el espacio en DRAM frente al BF16 (6,778 GB frente a 9,29 GB).
- Prototipado de inferencia en ttnn: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar el empaquetado de matrices y comprobar la fidelidad numerica antes de integrar el modelo en un pipeline mayor.
- Investigacion en cuantizacion de bajo bit: la carpeta bfp4 permite estudiar el impacto de bfloat4_b en MLP con atencion en bfloat8_b, con una KL media de 0,03708 frente a BF16.
- Evaluacion comparativa de formatos: al incluir bfp4, bfp8 y referencias BF16 y Q4_K_M, sirve para medir el compromiso entre tamano y fidelidad en entornos Tensix.
- Generacion de texto en ingles y coreano: la evaluacion KL cubre ambos idiomas, por lo que es adecuado para tareas de continuacion de texto en esos idiomas.
- Integracion en transformers para pruebas de humo: la model card incluye un ejemplo de carga con `AutoModelForCausalLM` en bfloat16 y `device_map="auto"`, util para validar el modelo antes de portarlo a Tensix.
- Base para fine-tuning o adaptaciones posteriores: al ser un modelo preentrenado con licencia Apache 2.0, puede servir como punto de partida, aunque no se documentan recetas de ajuste.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de divergencia KL respecto a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 | 6,778 | 0,03708 |
| bfp8 | 7,556 | 0,00151 |
| BF16 (referencia) | 9,29 | 0 |
| Q4_K_M (llama.cpp) | 3,428 | 0,10733 |

La KL se mide sobre 8.176 posiciones de ingles (WikiText-2 test) y coreano (Wikipedia en coreano), en texto plano, con un limite de 1,5 veces la KL de Q4_K_M.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,778 GB para bfp4 y 7,556 GB para bfp8 en formato empaquetado; el BF16 de referencia ocupa 9,29 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole, mediante tt-metal y ttnn.
- GPU consumer: no se documenta soporte especifico; la carga en transformers con `dtype="bfloat16"` y `device_map="auto"` requiere memoria suficiente para los pesos en bf16 (aproximadamente 11 GB en bf16 para 5.525 millones de parametros, estimacion a partir del recuento de parametros).
- Opciones de despliegue: tt-metal/ttnn para Tensix; transformers para carga y pruebas; llama.cpp solo como referencia de cuantizacion Q4_K_M, no como formato distribuido en este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4 | 5.525.831.235 | no disponible | safetensors (BFP4/BFP8) | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B (BF16) | 5.525.831.235 | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Q4_K_M de llama.cpp (referencia) | 5.525.831.235 | no disponible | GGUF | Apache 2.0 (modelo base) | Referencia en la model card |

No se dispone de datos de benchmarks de tareas que permitan comparar rendimiento cualitativo con otras alternativas; la unica comparacion publicada es la divergencia KL frente a BF16 y Q4_K_M.

## Limitaciones y advertencias

- Modelo preentrenado sin plantilla de chat: no esta ajustado para instrucciones ni dialogos; su uso directo produce continuaciones de texto.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03708, superior a la de BFP8 (0,00151), lo que puede degradar la calidad en tareas sensibles.
- El formato esta orientado a NPU Tensix; fuera de ese hardware, los pesos deben cargarse en bf16 mediante transformers, perdiendo la ventaja de tamano.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma mas alla de la evaluacion en ingles y coreano.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE y la licencia del modelo base.
- No hay informacion sobre tool calling, agentes, modo thinking ni capacidades multimodales concretas, pese a la etiqueta any-to-any.
- El repositorio tiene 149 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- La fecha de creacion (2026-11-12) y la referencia arXiv:2607.02770 deben verificarse en la fuente original antes de usarlas en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix/blob/main/LICENSE
