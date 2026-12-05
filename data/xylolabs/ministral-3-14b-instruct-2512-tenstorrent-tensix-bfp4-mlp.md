# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP es una exportación cuantizada del modelo Mistral Ministral-3-14B-Instruct-2512-BF16, preparada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo conserva la torre de texto del original (la torre de visión y su proyector se eliminan deliberadamente) y aplica cuantización en bloque de coma flotante (block floating point, BFP) sobre las capas MLP, mientras mantiene la atención en bfloat8_b y el resto de tensores en bf16.

La relevancia de esta ficha reside en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: permite llevar un modelo instructivo de 13.500 millones de parámetros a hardware NPU de Tenstorrent con una degradación de calidad medida y acotada. El autor reporta una divergencia KL media frente al BF16 original de 0,01849 para la variante BFP4, frente a 0,01473 de la referencia Q4_K_M de llama.cpp, y de 0,00046 para la variante BFP8. El repositorio empaquetado ocupa 51,4 GB e incluye tanto los pesos como los scripts de empaquetado y verificación.

La licencia es Apache 2.0, heredada del modelo base, con la restricción adicional del card original sobre no infringir derechos de terceros. El modelo soporta once idiomas y está pensado para generación de texto en producción sobre infraestructura Tenstorrent, no para entrenamiento ni ajuste fino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral Ministral-3-14B-Instruct-2512), cuantizado para Tensix |
| Parámetros totales | 13.506.073.600 (13,5 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16); BFP8 (atención y MLP bfloat8_b, resto bf16); referencia Q4_K_M en llama.cpp |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado Tensix con índice `model.safetensors.index.json` y metadatos `quant4.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Mistral Ministral-3-14B-Instruct-2512: un transformer decoder-only de aproximadamente 13,5 mil millones de parámetros, afinado para instrucciones y con plantilla de chat. Esta exportación no reentrena ni modifica la arquitectura; aplica cuantización post-entrenamiento con el toolkit `tensix-bfp-gptq` de Xylolabs, que convierte los pesos a formatos de coma flotante en bloque (`bfloat4_b` y `bfloat8_b`) compatibles con las NPU Tensix. La torre de visión y su proyector se eliminan, por lo que el artefacto es estrictamente de texto.

La cuantización es selectiva por módulo: en la variante BFP4, las capas MLP (`ff1_3`, `ff2`) usan bfloat4_b mientras que la atención (`wqkv`, `wo`) y la caché KV usan bfloat8_b, con el resto de tensores en bf16. La variante BFP8 eleva atención y MLP a bfloat8_b. El autor valida la degradación mediante divergencia KL sobre 12.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni las etapas de RLHF/DPO del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto instructivo multilingüe en once idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredados del modelo base Ministral-3-14B-Instruct.
- Ejecución sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- Compatibilidad con el stack tt-transformers (requiere tt-metal v0.81.1 y `--use_hf_rope`).
- Carga estándar en `transformers` con `AutoModelForCausalLM` y `dtype="bfloat16"`.
- Soporte de tool calling, function calling, agentes y visión: no disponible en esta exportación (la torre de visión se elimina; el resto no se documenta en la información proporcionada).

## Casos de uso

- Despliegue de inferencia de texto en clústeres con NPU Tenstorrent Wormhole o Blackhole: el formato BFP4 reduce el peso empaquetado a 10,576 GB, lo que permite cargar el modelo en DRAM del acelerador con menor huella que el BF16 (27,01 GB) y ejecutar generación de texto en producción.
- Asistentes conversacionales multilingües: al conservar los once idiomas del modelo base, sirve para atención al cliente en inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe con una sola instancia.
- Evaluación de calidad de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten verificar el round-trip de los pesos empaquetados y medir la divergencia KL frente a BF16, útil para validar pipelines de cuantización antes de producción.
- Generación de texto por lotes en pipelines de datos: la variante BFP8 (15,609 GB, KL media 0,00046) es adecuada cuando se prioriza fidelidad sobre compresión.
- Investigación en hardware alternativo: permite comparar el rendimiento de un modelo Mistral de 13,5 B sobre Tensix frente a GPU, usando la misma plantilla de chat y tokenizador.
- Integración en aplicaciones de chat con `transformers`: la carga estándar con `device_map="auto"` facilita prototipado rápido antes de portar a tt-metal.
- Despliegue con caché KV en bfloat8_b: la configuración de precisión documentada (`kv_cache: bfp8`) reduce el consumo de memoria en decodificación para contextos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de fidelidad de cuantización:

| Variante | Formato | Tamaño empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| text-bfp4 | MLP bfloat4_b; atención bfloat8_b; resto bf16 | 10,576 | 0,01849 |
| text-bfp8 | Atención y MLP bfloat8_b; resto bf16 | 15,609 | 0,00046 |
| BF16 (base) | — | 27,01 | 0 |
| Q4_K_M (llama.cpp) | — | 8,239 | 0,01473 |

La KL se calcula sobre 12.104 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de 1,5 veces la KL media de Q4_K_M. No se proporcionan datos de latencia ni throughput.

## Requisitos de hardware

- VRAM/DRAM estimada: 10,576 GB para BFP4 y 15,609 GB para BFP8 en formato empaquetado; 27,01 GB para BF16. El repositorio completo ocupa 51,4 GB.
- Aceleradores objetivo: NPU Tenstorrent Tensix Wormhole y Blackhole, con tt-metal v0.81.1.
- GPU consumer: no se documenta soporte; la carga en `transformers` con `device_map="auto"` requiere memoria suficiente para los tensores en bf16 (aproximadamente 27 GB), lo que excede la mayoría de GPU consumer de 24 GB salvo con cuantización adicional.
- Opciones de despliegue: tt-metal/ttnn, tt-transformers (demo `simple_text_demo.py`), y `transformers` estándar para carga en CPU/GPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BFP4 Tensix) | 13,5 B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 210 descargas |
| Ministral-3-14B-Instruct-2512-BF16 (base) | 13,5 B | no disponible | BF16 | Apache 2.0 | Hugging Face (Mistral) |
| Q4_K_M (llama.cpp) | 13,5 B | no disponible | Q4_K_M (8,239 GB) | Apache 2.0 | llama.cpp |

La comparativa se limita al modelo base y a la referencia de cuantización Q4_K_M citada por el autor; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de cuantización, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base Mistral, no documentados en esta ficha.
- La torre de visión y su proyector se eliminan, por lo que no admite entradas de imagen.
- La variante BFP4 introduce una divergencia KL media de 0,01849 frente a BF16, superior a la de Q4_K_M (0,01473); puede degradar tareas sensibles a precisión.
- La validación de KL se limita a inglés y coreano; no hay garantía de fidelidad equivalente en los otros nueve idiomas.
- La licencia Apache 2.0 incluye la restricción del card original: no usar el modelo de forma que infrinja derechos de terceros, incluidos derechos de propiedad intelectual.
- El despliegue en Tensix requiere tt-metal v0.81.1 y `--use_hf_rope`; versiones distintas pueden no ser compatibles.
- No se documentan latencia, throughput ni resultados de benchmarks de tareas; la evaluación en producción debe realizarse por cuenta del usuario.
- El repositorio pesa 51,4 GB e incluye varias variantes; es necesario descargar selectivamente la carpeta deseada con `--include`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Código del toolkit: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Licencia: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix/blob/main/LICENSE
