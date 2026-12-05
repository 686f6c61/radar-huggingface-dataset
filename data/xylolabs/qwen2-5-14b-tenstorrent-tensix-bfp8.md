# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8

## Resumen

Qwen2.5-14B-Tenstorrent-Tensix-BFP8 es una versión cuantizada del modelo Qwen2.5-14B de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura y los pesos del original, pero reorganiza las matrices en formatos de coma flotante por bloques (block floating point) compatibles con el hardware Tensix a través de las librerías tt-metal y ttnn. El repositorio agrupa dos variantes de cuantización (BFP4 y BFP8) en carpetas separadas.

Se trata de un transformer decoder-only de 14.770.033.664 parámetros, con licencia Apache 2.0 y pesos en safetensors. La variante BFP8 ocupa 17,154 GB empaquetada y la BFP4 13,756 GB, frente a los 29,54 GB del BF16 original. Es relevante para quienes despliegan modelos en aceleradores Tenstorrent y necesitan reducir el ancho de banda de memoria sin salir del ecosistema tt-metal.

El modelo base es de tipo pretrained: continúa texto y no está ajustado por instrucciones, aunque conserva la plantilla de chat del tokenizer. La model card solo declara inglés como idioma soportado y no publica resultados de benchmarks de tareas, únicamente métricas de divergencia KL respecto al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b) segun carpeta; BF16 de referencia |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e index de shards) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2.5, con 14.770 millones de parámetros. Xylolabs no reentrena el modelo: parte de los pesos de Qwen/Qwen2.5-14B y aplica una cuantización post-entrenamiento a formatos block floating point propios del hardware Tensix. En la carpeta bfp8, las capas de atención y MLP se almacenan en bfloat8_b y el resto en bf16; en bfp4, las proyecciones gate y up del MLP usan bfloat4_b, atención y down_proj usan bfloat8_b, y el resto queda en bf16.

La model card no detalla el dataset de entrenamiento del modelo base ni procesos de RLHF o DPO, y tampoco describe innovaciones de decodificación. El dato técnico relevante es la métrica de divergencia: la KL media respecto a BF16 es de 0,00178 para BFP8 y 0,08835 para BFP4, medida sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). Como referencia, Q4_K_M de llama.cpp obtiene 0,07985.

## Capacidades

- Generación de texto autoregresiva y continuación de secuencias, al ser un modelo pretrained.
- Razonamiento y conocimiento general heredados del modelo base Qwen2.5-14B.
- Generación de código y matemáticas en la medida en que lo soporte el modelo base.
- Plantilla de chat disponible en el tokenizer, aunque el modelo no está ajustado por instrucciones.
- Capacidades multilingües limitadas según la model card al inglés declarado, pese a que la evaluación KL incluye coreano.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo está empaquetado para cargarse directamente en NPU Tensix mediante ttnn, lo que permite servir generación de texto en hardware no-GPU con los formatos BFP8 o BFP4.
- Investigación en cuantización block floating point: la carpeta bfp4 y bfp8 permiten comparar el impacto de la precisión en la calidad (KL de 0,00178 frente a 0,08835) sobre el mismo modelo base.
- Prototipado de pipelines de continuación de texto: al ser pretrained, encaja en tareas de completado, generación de borradores y experimentos de prompting sin necesidad de ajuste por instrucciones.
- Evaluación de hardware: sirve como carga de trabajo de referencia de 14B parámetros para medir throughput y latencia de la NPU Tensix con distintos formatos.
- Reproducción de verificaciones: los scripts pack_tensix.py y verify_grid.py permiten validar el round-trip de los pesos empaquetados en el dispositivo.
- Docencia y experimentación con formatos de cuantización: el repositorio incluye metadatos por capa (quant4.json) que facilitan estudiar qué proyecciones toleran menor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la informacion disponible. La model card solo aporta métricas de divergencia respecto a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 | 13,756 | 0,08835 |
| bfp8 | 17,154 | 0,00178 |
| BF16 (base) | 29,54 | 0 |
| Q4_K_M (llama.cpp) | 8,988 | 0,07985 |

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el destino es NPU Tensix; en GPU, el BF16 requeriría aproximadamente 29,5 GB y BFP8 unos 17,2 GB empaquetados.
- GPU recomendadas: no disponible para el formato Tensix; el modelo está pensado para NPU Tenstorrent.
- Compatibilidad con GPU de consumo: el formato BFP8/BFP4 no es estándar en GPU; el BF16 del modelo base no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: ttnn y tt-metal sobre Tensix; transformers con dtype bfloat16 para carga en otros dispositivos; el modelo base admite llama.cpp en Q4_K_M según la comparativa de la card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B (base) | 14,77B | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Qwen2.5-14B-Tenstorrent-Tensix-BFP8 | 14,77B | no disponible | BFP8/BFP4 safetensors | Apache 2.0 | Hugging Face |
| Qwen2.5-14B Q4_K_M (llama.cpp) | 14,77B | no disponible | GGUF | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar más allá de la KL frente a BF16.

## Limitaciones y advertencias

- Es un modelo pretrained: no sigue instrucciones ni mantiene conversaciones de forma fiable sin ajuste adicional.
- La model card declara únicamente inglés como idioma soportado.
- La cuantización BFP4 introduce una divergencia notable (KL 0,08835), superior a la de Q4_K_M, por lo que puede degradar la calidad en tareas sensibles.
- El formato BFP8/BFP4 está orientado a hardware Tensix; fuera de ese ecosistema requiere conversión o uso del modelo base.
- No se documentan sesgos específicos ni tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE por los cambios introducidos por Xylolabs.
- No se dispone de información sobre el contexto máximo efectivo en esta variante cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
