# Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo de texto nvidia/Cosmos3-Nano preparada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (arquitectura NPU con unidades Tensix y pila de software tt-metal/ttnn/tt-forge). El repositorio contiene unicamente la torre de texto del modelo base: se excluyen el generador, el codificador de vision, el VAE de video y el tokenizador de audio. El modelo resultante tiene 8.190.735.360 parametros y se distribuye en dos variantes de punto flotante por bloques (block floating point), BFP4 y BFP8, con pesos del resto de capas en bf16.

La relevancia de esta publicacion es doble. Por un lado, demuestra una ruta de cuantizacion (BFP4/BFP8 mediante la herramienta tensix-bfp-gptq) pensada especificamente para el formato nativo de las NPU Tensix, no para GPU convencionales. Por otro, publica una comparacion de divergencia KL frente al modelo en BF16 y frente a una cuantizacion Q4_K_M de llama.cpp, lo que permite evaluar la perdida de fidelidad de forma cuantitativa. La variante BFP4 ocupa 6,397 GB empaquetada con un KL medio de 0,03028, mientras que BFP8 ocupa 9,870 GB con un KL de 0,00078.

El modelo esta pensado para generacion de texto en entornos con hardware Tenstorrent, con soporte de transformers, tt-transformers y tt-forge. La licencia es OpenMDW-1.1, heredada del modelo base, y los scripts de empaquetado y verificacion aportados por Xylolabs estan bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (torre de texto del modelo base Cosmos3-Nano); pesos cuantizados en block floating point para Tensix |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16), BFP8 (bfloat8_b en atencion y MLP, resto bf16); tambien referencia a Q4_K_M de llama.cpp en la comparativa de KL |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | OpenMDW-1.1 (pesos); scripts pack_tensix.py y verify_grid.py bajo Apache-2.0 |
| Formato de pesos | safetensors, con metadatos de cuantizacion (quant4.json, model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo base nvidia/Cosmos3-Nano es un modelo multimodal del que aqui solo se conserva la torre de texto. La model card de esta cuantizacion no detalla la arquitectura interna (numero de capas, dimension oculta, tipo de atencion ni mecanismo de positional encoding), por lo que esos datos deben consultarse en la ficha del modelo original. Lo que si se explicita es que la generacion, el codificador de vision, el VAE de video y el tokenizador de audio han sido eliminados del paquete.

El proceso de cuantizacion es el elemento tecnico diferencial. Se aplica block floating point en las matrices de atencion y MLP (bfloat4_b o bfloat8_b), manteniendo el resto de tensores en bf16. El repositorio incluye herramientas propias (pack_tensix.py, verify_grid.py) que empaquetan las matrices en el formato que espera ttnn y permiten verificar la ida y vuelta de los valores empaquetados. La evaluacion de fidelidad se realiza calculando la divergencia KL media frente al modelo en BF16 sobre 16.272 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. No se aportan datos sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en el formato de chat del modelo base (apply_chat_template).
- Razonamiento y respuesta a preguntas generales, segun las capacidades heredadas de Cosmos3-Nano en su torre de texto.
- Ejecucion en transformers con dtype bfloat16 y device_map automatico.
- Ejecucion nativa en NPU Tenstorrent Tensix mediante ttnn (empaquetado de matrices con ttnn.as_tensor, layouts TILE_LAYOUT y DRAM_MEMORY_CONFIG).
- Soporte de tt-transformers (requiere tt-metal v0.81.1 y la opcion --use_hf_rope) y de tt-forge mediante torch.compile con backend "tt" y torch_xla.
- Capacidades multimodales (vision, video, audio) no disponibles en este paquete: la torre de vision, el VAE y el tokenizador de audio fueron eliminados.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Cobertura multilingue: la evaluacion KL incluye ingles y coreano; el resto de idiomas no se especifica.

## Casos de uso

- Despliegue de generacion de texto sobre hardware Tenstorrent: el paquete esta empaquetado para NPU Tensix con ttnn, de modo que un equipo con aceleradores Tenstorrent puede servir el modelo sin depender de GPU NVIDIA; la variante BFP4 reduce el peso empaquetado a 6,397 GB.
- Sustitucion de un modelo de 8B en produccion con restricciones de memoria: la variante BFP4 ocupa aproximadamente el 39 % del tamano del BF16 (6,397 GB frente a 16,38 GB) con un KL medio de 0,03028, adecuado cuando el presupuesto de memoria del acelerador es el factor limitante.
- Evaluacion de la perdida de fidelidad por cuantizacion: el repositorio publica KL frente a BF16 y frente a Q4_K_M de llama.cpp, lo que permite comparar el impacto de BFP4/BFP8 en un mismo conjunto de 16.272 posiciones antes de adoptar una variante en produccion.
- Prototipado en transformers sobre GPU o CPU: los pesos BFP4/BFP8 se pueden cargar con AutoModelForCausalLM en bfloat16 y device_map="auto", lo que facilita validar prompts y plantillas de chat antes de portar la inferencia a Tensix.
- Canalizaciones de chat multilingue ingles-coreano: la evaluacion de fidelidad cubre ambos idiomas en texto plano y con plantilla de chat, por lo que es una opcion razonable para asistentes en esos idiomas, siempre que se valide el resto de lenguas por separado.
- Verificacion de integridad en pipelines de CI: los scripts pack_tensix.py y verify_grid.py permiten comprobar que las matrices empaquetadas se reconstruyen correctamente (con la opcion --device para la ida y vuelta en el dispositivo), util para validar artefactos de cuantizacion antes de desplegarlos.
- Benchmarking de rendimiento en tt-metal: el repositorio incluye la invocacion de simple_text_demo.py con configuraciones de precision (bfp4 en ff1_3, ff2, wqkv y wo; bfp8 en kv_cache; activaciones mixtas) para medir rendimiento en lote 1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es la divergencia KL media frente al modelo en BF16:

| Variante | Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|---|
| text-bfp4 | Atencion y MLP bfloat4_b; resto bf16 | 6,397 | 0,03028 |
| text-bfp8 | Atencion y MLP bfloat8_b; resto bf16 | 9,870 | 0,00078 |
| BF16 (nvidia/Cosmos3-Nano) | - | 16,38 | 0 |
| Q4_K_M (llama.cpp) | - | 5,028 | 0,03370 |

La medicion cubre 16.272 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con la plantilla de chat. No se aportan datos de latencia ni de throughput.

## Requisitos de hardware

- VRAM o memoria del acelerador estimada: BFP4 empaquetado 6,397 GB; BFP8 empaquetado 9,870 GB; BF16 de referencia 16,38 GB. A estas cifras hay que sumar la memoria de activaciones, cache KV y overhead de la pila de ejecucion.
- Hardware objetivo principal: NPU Tenstorrent Tensix con tt-metal v0.81.1, ttnn y tt-forge (pjrt-plugin-tt 1.4.0).
- GPU: no se especifican modelos recomendados; la carga via transformers con dtype bfloat16 requiere memoria suficiente para los pesos en bf16 (aproximadamente 16 GB solo de pesos), por lo que no cabe en GPU de consumo de 8-12 GB en esa modalidad.
- Despliegue: transformers, tt-transformers, tt-forge con torch.compile (backend "tt") y torch_xla; se menciona Q4_K_M de llama.cpp solo como referencia comparativa de KL, no como formato distribuido en este repositorio.
- Latencia y throughput: no disponibles. El repositorio incluye una invocacion de demo de rendimiento en lote 1 para medirlos en tt-metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4 (este) | 8.190.735.360 | no disponible | BFP4 / BFP8 para Tensix | OpenMDW-1.1 | Hugging Face, 205 descargas |
| nvidia/Cosmos3-Nano (base, BF16) | 8.190.735.360 (torre de texto) | no disponible | BF16 | OpenMDW-1.1 | Hugging Face |
| Q4_K_M de llama.cpp (referencia en la model card) | 8.190.735.360 (torre de texto) | no disponible | Q4_K_M | no disponible en esta ficha | referenciado en la comparativa de KL |

No se dispone de datos de rendimiento en tareas para ninguno de los tres, por lo que la comparacion se limita a tamano, formato y fidelidad KL. No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El paquete solo contiene la torre de texto: no incluye generacion multimodal, vision, video ni audio, aunque el modelo base sea multimodal.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03028 frente a BF16, superior a la de BFP8 (0,00078) y ligeramente inferior a la de Q4_K_M (0,03370); conviene validar la calidad en la tarea concreta antes de adoptar BFP4 en produccion.
- La evaluacion de fidelidad se limita a ingles y coreano; el comportamiento en otros idiomas no esta documentado.
- No se publican resultados de benchmarks de tareas ni datos de latencia y throughput, lo que dificulta estimar el rendimiento real sin medirlo.
- La licencia OpenMDW-1.1 impone las condiciones del modelo base; deben revisarse los terminos del modelo original (nvidia/Cosmos3-Nano) antes de un uso comercial. Los scripts de Xylolabs son Apache-2.0.
- La ejecucion en Tensix depende de versiones concretas de software (tt-metal v0.81.1, pjrt-plugin-tt 1.4.0) y de la opcion --use_hf_rope en tt-transformers; incompatibilidades de version pueden impedir el despliegue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Longitud de contexto no especificada en esta ficha; debe consultarse en la model card de nvidia/Cosmos3-Nano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio del modelo base (revision citada): https://huggingface.co/nvidia/Cosmos3-Nano/tree/cec9d585b8e12e5aae0d6508aea94b1f25a35b46
- Licencia (OpenMDW-1.1): https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/LICENSE
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
