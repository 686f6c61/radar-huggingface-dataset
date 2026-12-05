# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP es una versión cuantizada del modelo microsoft/Phi-4-reasoning, adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix mediante la pila de software tt-metal y ttnn. El modelo base es un transformer denso de 14.660 millones de parámetros, especializado en razonamiento de varios pasos, que genera un bloque de pensamiento antes de emitir su respuesta final. Esta variante no modifica la arquitectura ni el entrenamiento, sino que recomprime los pesos para aprovechar el formato de coma flotante por bloques (block floating point, BFP) que el hardware Tensix procesa de forma nativa.

La cuantización se aplica de forma selectiva: las capas MLP se almacenan en bfloat4_b y las de atención en bfloat8_b, mientras que el resto de tensores permanece en bf16. El resultado es un paquete de 11,034 GB frente a los 29,32 GB del original en BF16, con una divergencia media de KL de 0,015808 medida sobre 14.528 posiciones de texto en inglés y coreano. Esa cifra es ligeramente superior a la de una cuantización Q4_K_M de llama.cpp (0,011492), lo que refleja el compromiso entre compresión y fidelidad en el formato BFP de 4 bits.

La relevancia de esta ficha es doble. Por un lado, documenta una ruta poco habitual de despliegue de modelos de razonamiento fuera de las GPU convencionales, orientada a NPUs Tenstorrent. Por otro, sirve como referencia de cuánto se degrada un modelo de 14B cuando se comprime a 4 bits por bloque, un dato útil para decidir si merece la pena el ahorro de memoria en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: microsoft/Phi-4-reasoning) |
| Parámetros totales | 14.659.507.200 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | bfloat4_b (MLP), bfloat8_b (atención), bf16 (resto); empaquetado BFP para Tensix |
| Idiomas soportados | Inglés (según model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (índice + shards), con scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Phi-4-reasoning de Microsoft: un transformer denso de aproximadamente 14,66 mil millones de parámetros, con atención multi-cabeza estándar y capas feed-forward de tipo MLP. La model card no detalla la composición del dataset de entrenamiento ni el número de tokens, y tampoco especifica si hubo fases de RLHF o DPO; esa información corresponde al modelo base y no se reproduce aquí. Lo que sí es característico del modelo es su comportamiento de razonamiento: genera un bloque de pensamiento (delimitado por etiquetas think) antes de la respuesta, lo que lo hace adecuado para tareas que requieren descomposición explícita de pasos.

La innovación técnica de esta variante es la cuantización BFP orientada al hardware Tensix. En lugar de usar escalas por tensor o por canal, el formato block floating point agrupa valores en bloques que comparten un exponente, lo que encaja con la unidad de cómputo matricial de la NPU. Xylolabs aplica bfloat4_b a las matrices MLP (las de mayor volumen) y bfloat8_b a la atención, dejando el resto en bf16. El repositorio incluye herramientas para empaquetar una matriz en ttnn (ttnn.as_tensor con dtype bfloat4_b/bfloat8_b y layout TILE_LAYOUT) y para verificar el round-trip de los valores empaquetados. No se documenta ningún reentrenamiento ni ajuste fino posterior a la cuantización.

## Capacidades

- Generación de texto con razonamiento explícito: produce un bloque de pensamiento antes de la respuesta final, útil para problemas de varios pasos.
- Razonamiento matemático y lógico de nivel medio-alto, heredado del modelo base Phi-4-reasoning.
- Generación de código y explicación de fragmentos de código.
- Conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Capacidades multilingües limitadas: la model card declara únicamente inglés como idioma soportado.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes, visión ni audio en la información disponible.
- Ejecución en NPU Tenstorrent Tensix mediante ttnn, además de inferencia estándar con transformers.

## Casos de uso

- Razonamiento asistido en entornos con NPU Tenstorrent: el modelo puede desplegarse en hardware Tensix aprovechando el empaquetado BFP4/BFP8, lo que permite ejecutar un modelo de 14B en un acelerador con menos memoria que una GPU equivalente y con la pila tt-metal.
- Generación de explicaciones paso a paso para documentación técnica: el bloque de pensamiento previo a la respuesta sirve para auditar el razonamiento y detectar errores lógicos en cadenas de deducción.
- Asistente de resolución de problemas matemáticos en inglés: adecuado para tutoriales, ejercicios y validación de soluciones, siempre con verificación humana por el riesgo de alucinación.
- Prototipado de pipelines de razonamiento en investigación: permite comparar la calidad del modelo cuantizado frente al BF16 original usando la métrica de KL publicada (0,015808) como referencia.
- Generación y revisión de código en inglés dentro de flujos de desarrollo: el modelo puede producir fragmentos, explicar su funcionamiento y señalar errores, integrándose vía transformers en scripts de automatización.
- Evaluación de la degradación por cuantización: sirve como caso de estudio para medir cuánto afecta bfloat4_b en MLP frente a Q4_K_M, útil para equipos que deciden su estrategia de compresión.
- Despliegue en entornos con restricciones de memoria: los 11,034 GB empaquetados frente a 29,32 GB en BF16 permiten alojar el modelo en dispositivos con DRAM más ajustada, siempre que se use la ruta Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo proporciona la divergencia media de KL frente a BF16, que se recoge en la tabla siguiente.

| Métrica | Valor |
|---|---|
| KL medio a BF16 (bfp4/, 14.528 posiciones EN+KO) | 0,015808 |
| KL medio a BF16 (Q4_K_M de llama.cpp, referencia) | 0,011492 |
| Tamaño empaquetado bfp4/ | 11,034 GB |
| Tamaño BF16 original | 29,32 GB |
| Tamaño Q4_K_M (llama.cpp) | 9,059 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete bfp4/ ocupa 11,034 GB, por lo que se necesita al menos esa cantidad de memoria del dispositivo más overhead de activaciones y contexto.
- GPU recomendadas: no se especifican en la model card; el destino principal es la NPU Tenstorrent Tensix, no GPU convencionales.
- ¿Cabe en GPU de consumo? No hay datos confirmados. El tamaño de 11 GB empaquetado sugiere que podría caber en GPUs con 16 GB o más, pero el formato BFP está pensado para Tensix y no se garantiza su ejecución eficiente en CUDA.
- Opciones de despliegue: transformers con device_map="auto" (ruta de referencia), ttnn sobre tt-metal para Tensix, y scripts pack_tensix.py / verify_grid.py del repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP | 14,66B | No disponible | BFP4/BFP8 para Tensix | MIT | Hugging Face (Xylolabs) |
| microsoft/Phi-4-reasoning (BF16) | 14,66B | No disponible | BF16 | MIT | Hugging Face (Microsoft) |
| Phi-4-reasoning en Q4_K_M (llama.cpp) | 14,66B | No disponible | Q4_K_M | MIT | Derivada de llama.cpp |

La comparativa se limita al mismo modelo base en distintos formatos, porque la información disponible no incluye otros modelos de la misma categoría con datos verificables. El punto de comparación relevante es la fidelidad: el BFP4 de Xylolabs queda en KL 0,015808 frente a 0,011492 de Q4_K_M, con un tamaño intermedio (11,034 GB frente a 9,059 GB).

## Limitaciones y advertencias

- El formato BFP4/BFP8 está diseñado para Tensix; ejecutarlo en GPU convencionales puede no ofrecer ventajas e incluso requerir conversiones costosas.
- La divergencia de KL es superior a la de Q4_K_M, lo que implica una degradación algo mayor en la distribución de salida; conviene validar en la tarea concreta antes de producción.
- El modelo solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado ni medido.
- Riesgo de alucinación inherente a los modelos de razonamiento: el bloque de pensamiento puede contener pasos plausibles pero incorrectos, por lo que se recomienda verificación humana en dominios críticos.
- No se documentan sesgos específicos del modelo base ni evaluaciones de seguridad en esta variante cuantizada.
- No se documenta soporte de tool calling, agentes, visión ni audio; asumir su ausencia salvo verificación empírica.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de cambios (NOTICE) y respetar la licencia Apache-2.0 de los scripts pack_tensix.py y verify_grid.py.
- La longitud de contexto no se especifica en la información disponible; no asumir valores del modelo base sin comprobarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas del repositorio: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
