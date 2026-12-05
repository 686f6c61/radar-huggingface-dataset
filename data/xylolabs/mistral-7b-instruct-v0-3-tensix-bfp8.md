# Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8

## Resumen

Mistral-7B-Instruct-v0.3-Tensix-BFP8 es una cuantizacion del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, adaptada especificamente para su ejecucion en aceleradores Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs y emplea block floating point (BFP4 y BFP8) en las capas de atencion y MLP, manteniendo el resto de tensores en bf16. El resultado son pesos empacados que ocupan entre 4,46 GB (BFP4) y 7,95 GB (BFP8), frente a los 14,5 GB del modelo base en BF16.

El modelo hereda las capacidades del Mistral-7B-Instruct-v0.3 original: un transformer decoder de 7.248 millones de parametros con 32.768 tokens de contexto, ajustado por instrucciones y con soporte de function calling. La relevancia de esta publicacion es que permite desplegar un modelo de 7B en hardware no-GPU (NPU Tensix) con una degradacion de calidad medida y acotada: la divergencia KL media respecto a BF16 es de 0,00070 en BFP8 y 0,03221 en BFP4, frente a 0,02242 de la referencia Q4_K_M de llama.cpp.

La ficha se centra en la variante BFP8, aunque el repositorio incluye ambas carpetas de cuantizacion. Es un artefacto de nicho: util para quien tenga hardware Tenstorrent y quiera ejecutar Mistral con tt-metal y tt-transformers, no para despliegues convencionales en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Mistral-7B-Instruct-v0.3), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 7.248.023.552 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado del modelo base) |
| Tipos de cuantizacion | BFP8 (bfloat8_b) en atencion y MLP; BFP4 (bfloat4_b) en atencion y MLP; resto en bf16. Tambien se referencia Q4_K_M de llama.cpp como comparativa |
| Idiomas soportados | No disponible en la model card (el modelo base es multilingue, con enfasis en ingles y algo de frances) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con metadatos JSON por carpeta (quant4.json) y scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-Instruct-v0.3: un transformer decoder denso de 7.248 millones de parametros, con atencion por ventana deslizante, RoPE y contexto de 32.768 tokens. No se ha reentrenado el modelo; el trabajo de Xylolabs es de compresion post-entrenamiento. Las capas de atencion y MLP se almacenan en block floating point (bfloat8_b o bfloat4_b), mientras que el resto de tensores (embeddings, normalizaciones, cabezas) permanecen en bf16. La cuantizacion se aplica por matriz y se documenta en un fichero quant4.json que indica el formato de cada tensor.

La innovacion tecnica es el empaquetado nativo para Tensix: los pesos se transponen y almacenan en TILE_LAYOUT para que ttnn los cargue directamente en DRAM del dispositivo, con verificacion de ida y vuelta (pack_tensix.py y verify_grid.py, con opcion --device para round-trip). La validacion de calidad usa la divergencia KL sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un limite de KL media de 1,5 veces la referencia Q4_K_M. No se detalla el proceso de calibracion ni el numero de tokens usados para GPTQ mas alla de esa evaluacion.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Mistral (rol user/assistant).
- Razonamiento y respuesta a instrucciones, heredado del ajuste del modelo base.
- Generacion de codigo y matematicas a nivel de un 7B de su generacion.
- Soporte de function calling y tool calling, segun las capacidades del Mistral-7B-Instruct-v0.3 original.
- Contexto largo de hasta 32.768 tokens para conversaciones multi-turno y documentos extensos.
- Capacidades multilingues del modelo base (no se enumeran idiomas concretos en la model card).
- Ejecucion en NPU Tensix (Wormhole y Blackhole) mediante tt-metal v0.81.1 y tt-transformers con --use_hf_rope.
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar Mistral-7B en una NPU Wormhole o Blackhole usando tt-metal y tt-transformers, con los pesos ya empacados en TILE_LAYOUT y sin conversion adicional en el arranque.
- Servicio de chat con contexto largo: atender conversaciones multi-turno de hasta 32.768 tokens en un acelerador de bajo consumo, util en entornos donde no hay GPU disponible.
- Evaluacion de cuantizacion en produccion: comparar la calidad BFP8 frente a BF16 y Q4_K_M usando la metrica KL documentada, para decidir el formato segun tolerancia a degradacion.
- Generacion de codigo asistida en pipelines internos: integrar el modelo en flujos de autocompletado o revision de codigo donde el function calling del modelo base permita invocar herramientas.
- Procesamiento de documentos extensos: resumir o extraer informacion de textos que quepan en 32.768 tokens, aprovechando el contexto ampliado del v0.3.
- Investigacion en compresion para NPU: usar los scripts pack_tensix.py y verify_grid.py como base para estudiar el impacto de BFP4/BFP8 en otras arquitecturas o tamanos.
- Prototipado de asistentes con tool calling: construir agentes de un solo paso que consulten APIs mediante las capacidades de function calling heredadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La unica metrica de calidad proporcionada es la divergencia KL media respecto a BF16:

| Formato | Tamano empacado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (atencion y MLP) | 4,463 | 0,03221 |
| BFP8 (atencion y MLP) | 7,953 | 0,00070 |
| BF16 (modelo base) | 14,50 | 0 |
| Q4_K_M (llama.cpp) | 4,373 | 0,02242 |

La KL se calcula sobre 16.288 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat. No hay datos de latencia ni throughput publicados en la model card.

## Requisitos de hardware

- VRAM equivalente en NPU: BFP8 ocupa 7,953 GB empacados y BFP4 4,463 GB, frente a 14,50 GB en BF16. El modelo se ejecuta en DRAM del dispositivo Tensix, no en VRAM de GPU.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole. No esta pensado para GPU convencional, aunque la carga via transformers con dtype bfloat16 es posible en GPU (con pesos en bf16, no en el formato BFP empacado).
- GPU de consumo: no aplica de forma nativa; en GPU habria que usar el modelo base o reconstruir los pesos, ya que el empaquetado es especifico de ttnn.
- Despliegue: tt-metal v0.81.1 y tt-transformers con --use_hf_rope; tambien carga via transformers con AutoModelForCausalLM y device_map="auto". No se documenta soporte de vLLM, llama.cpp u Ollama para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada. El comando de demo de tt-transformers permite medir performance en batch-1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-Tensix-BFP8 (este) | 7,25 B | 32.768 | BFP8/BFP4 para Tensix | Apache 2.0 | Hugging Face, 183 descargas |
| mistralai/Mistral-7B-Instruct-v0.3 (base) | 7,25 B | 32.768 | BF16 safetensors | Apache 2.0 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 Q4_K_M (llama.cpp) | 7,25 B | 32.768 | GGUF Q4_K_M | Apache 2.0 | Hugging Face / ecosistema llama.cpp |
| Mistral-7B-Instruct-v0.3-Tensix-BFP4 | 7,25 B | 32.768 | BFP4 para Tensix | Apache 2.0 | Incluido en el mismo repositorio |

La comparativa de rendimiento (KL) favorece a BFP8 frente a Q4_K_M (0,00070 frente a 0,02242), mientras que BFP4 queda por encima de Q4_K_M en divergencia (0,03221). No hay datos de benchmarks de tareas para comparar calidad funcional.

## Limitaciones y advertencias

- Especifico de hardware: los pesos estan empacados para Tensix; fuera de tt-metal/ttnn requieren conversion y no funcionan directamente en GPU o CPU.
- Degradacion de calidad: BFP4 presenta una KL media de 0,03221, superior a la referencia Q4_K_M (0,02242); BFP8 es practicamente indistinguible de BF16 (0,00070).
- Riesgo de alucinacion: inherente a un modelo de 7B de su generacion, sin mitigaciones adicionales en esta cuantizacion.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la model card.
- Idiomas: la model card no enumera idiomas soportados; la validacion KL solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta medido.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el NOTICE y la licencia del modelo base.
- Mantenimiento: el repositorio tiene 0 likes y 183 descargas; es un artefacto de nicho con soporte limitado y dependencia de versiones concretas de tt-metal (v0.81.1).
- Fecha de creacion futura (2026-11-11) en los metadatos de Hugging Face; conviene verificar la vigencia de los enlaces y versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Licencia: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix/blob/main/LICENSE
