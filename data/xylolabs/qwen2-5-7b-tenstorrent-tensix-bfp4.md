# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo base Qwen/Qwen2.5-7B (7.615.616.512 parámetros) realizada por Xylolabs y optimizada específicamente para su ejecución en aceleradores NPU Tensix de Tenstorrent. No se trata de un modelo nuevo ni de un ajuste fino: es el mismo transformer decoder de Qwen2.5-7B, pero con los pesos del MLP y de la atención reformateados en block floating point (bfloat4_b y bfloat8_b) para que las matrices puedan empaquetarse directamente en la memoria de los núcleos Tensix mediante las librerías tt-metal y ttnn.

La relevancia de esta ficha es doble. Por un lado, sirve como ejemplo de cuantización hardware-aware: el autor no persigue solo reducir bits, sino que el formato resultante sea empaquetable y verificable en un backend concreto (Tensix), con scripts de comprobación incluidos. Por otro, documenta el coste de calidad de cada formato mediante la divergencia KL frente a BF16, lo que permite decidir entre BFP4, BFP8 y Q4_K_M con datos objetivos.

El modelo se distribuye bajo licencia Apache 2.0, con repositorio de 28,3 GB que contiene varias carpetas de formatos (bfp4, bfp8) y 188 descargas. Es importante subrayar que se trata del modelo preentrenado, no del instruct: continúa texto y no sigue instrucciones, aunque el tokenizador conserva la plantilla de chat del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Qwen2.5), cuantizado en block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); tambien carpeta bfp8 completa |
| Idiomas soportados | en (segun metadatos); el modelo base es multilingue, pero la ficha solo declara ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado Tensix), con scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B: un transformer decoder denso con atención de múltiples cabezas, RoPE y normalización RMSNorm, entrenado por el equipo Qwen (Alibaba). Esta versión no introduce cambios estructurales; lo que cambia es la representación numérica de los pesos. Xylolabs aplica block floating point con GPTQ como método de cuantización (repo tensix-bfp-gptq), de modo que cada bloque de pesos comparte un exponente y almacena mantisas de 4 u 8 bits. En la carpeta bfp4, el MLP usa bfloat4_b, la atención usa bfloat8_b y el resto de tensores permanece en bf16; en bfp8, atención y MLP usan bfloat8_b.

El autor reporta la divergencia KL frente a BF16 sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,05152 para bfp4, 0,00133 para bfp8 y 0,03655 para Q4_K_M de llama.cpp. Estos valores permiten cuantificar la pérdida de fidelidad de cada formato. No se documentan en la información disponible los detalles del dataset de entrenamiento original de Qwen2.5-7B (número de tokens, composición, RLHF/DPO), por lo que no se recogen aquí.

La innovación técnica destacable es el empaquetado nativo para Tensix: los scripts incluidos permiten volcar una matriz a ttnn con el dtype adecuado, verificar la ida y vuelta (round-trip) y comprobar la rejilla de empaquetado, con soporte opcional de dispositivo mediante `--device`. Para tt-transformers se requiere tt-metal v0.81.1 y el flag `--use_hf_rope`.

## Capacidades

- Generación de texto autoregresiva: al ser el modelo preentrenado, continúa texto; no está ajustado para seguir instrucciones.
- Razonamiento y conocimiento general heredados de Qwen2.5-7B, en la medida en que la cuantización BFP4/BFP8 los preserve (la KL reportada cuantifica esa pérdida).
- Generación de código y matemáticas: capacidades del modelo base, no verificadas de forma independiente en esta ficha.
- Soporte de tool calling / function calling: no disponible en esta versión (el modelo base instruct lo soporta, pero aquí se distribuye el preentrenado).
- Soporte de agentes y razonamiento multi-paso: no disponible para esta variante preentrenada.
- Capacidades multilingües: el modelo base es multilingüe, pero los metadatos de esta ficha solo declaran inglés; la evaluación KL incluye coreano.
- Capacidad especial: ejecución en NPU Tensix con formatos block floating point empaquetados y verificables.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp4 o bfp8 en una NPU Tensix mediante ttnn para servir generación de texto con bajo consumo y sin GPU convencional; es el caso de uso principal y el único para el que el autor ofrece instrucciones completas.
- Investigación en cuantización hardware-aware: usar los scripts pack_tensix.py y verify_grid.py para estudiar cómo se comporta el empaquetado block floating point en matrices reales y validar la ida y vuelta de pesos.
- Evaluación de compromiso calidad/tamaño: comparar las KL reportadas (bfp4 0,05152; bfp8 0,00133; Q4_K_M 0,03655) para elegir el formato adecuado a un presupuesto de memoria y a un umbral de fidelidad.
- Generación de texto en lote sobre corpus: al ser un modelo de continuación, encaja en tareas de completado, resumen extractivo o generación de borradores sobre texto en inglés, siempre con revisión humana.
- Baseline para comparativas de cuantización: servir como referencia de un modelo 7B cuantizado en BFP frente a GGUF/llama.cpp u otros formatos en estudios de degradación.
- Prototipado en entornos con restricciones de memoria: la carpeta bfp4 empaquetada ocupa 6,262 GB frente a 15,23 GB en BF16, lo que facilita alojar el modelo en nodos con memoria limitada cuando se dispone de backend Tensix.
- Docencia y reproducción: el par de scripts y la verificación de rejilla permiten reproducir el pipeline de cuantización en un curso o laboratorio.

## Benchmarks y rendimiento

La información proporcionada no incluye resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El autor solo publica métricas de fidelidad de cuantización:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) | 6,262 | 0,05152 |
| bfp8 (atencion y MLP bfloat8_b, resto bf16) | 9,114 | 0,00133 |
| BF16 (Qwen/Qwen2.5-7B) | 15,23 | 0 |
| Q4_K_M (llama.cpp) | 4,683 | 0,03655 |

La KL se calcula sobre 8.184 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria: la carpeta bfp4 empaquetada ocupa 6,262 GB y bfp8 9,114 GB; el modelo BF16 de referencia ocupa 15,23 GB. La memoria efectiva en Tensix depende del número de núcleos y de la configuración de DRAM del dispositivo, no disponible en la ficha.
- GPU recomendadas: el modelo está pensado para NPU Tensix de Tenstorrent; no se documentan requisitos para GPU convencionales. La carga con transformers y `device_map="auto"` en bf16 requeriría del orden de 15 GB o más de memoria, pero no es el camino recomendado por el autor.
- Consumer GPU: no disponible; no se indica compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: ttnn / tt-metal (v0.81.1) y tt-transformers con `--use_hf_rope`; también carga estándar con transformers para inspección, aunque sin garantías de rendimiento.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4 | 7,62 B | no disponible | safetensors Tensix (bfp4/bfp8) | Apache 2.0 | Hugging Face, 188 descargas |
| Qwen/Qwen2.5-7B (base) | 7,62 B | no disponible en esta ficha | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7,62 B | no disponible en esta ficha | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-7B Q4_K_M (llama.cpp) | 7,62 B | no disponible | GGUF 4 bits | Apache 2.0 | ampliamente distribuido |

La comparación relevante es de fidelidad: bfp4 (KL 0,05152) queda por encima de Q4_K_M (0,03655) en divergencia, mientras que bfp8 (0,00133) es claramente más fiel a costa de mayor tamaño. La ventaja diferencial de esta variante no es la calidad, sino la ejecución nativa en Tensix.

## Limitaciones y advertencias

- No es un modelo instruct: no sigue instrucciones ni mantiene diálogos de forma fiable; solo continúa texto. La plantilla de chat del tokenizador no implica capacidad conversacional.
- La cuantización BFP4 introduce una divergencia KL de 0,05152, superior a la de Q4_K_M; puede degradar tareas sensibles a la precisión numérica.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los del modelo base Qwen2.5-7B.
- Riesgo de alucinación: propio de un modelo preentrenado de 7B; sin ajuste instruct ni verificación factual.
- Limitaciones de idioma: los metadatos solo declaran inglés, aunque la evaluación KL incluye coreano; el rendimiento en otros idiomas no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben conservar los avisos de licencia y el NOTICE con los cambios; los scripts pack_tensix.py y verify_grid.py son de Xylolabs bajo la misma licencia.
- Dependencia de hardware: el despliegue previsto exige Tensix, tt-metal v0.81.1 y `--use_hf_rope`; fuera de ese entorno el rendimiento no está garantizado.
- El repositorio es grande (28,3 GB) porque agrupa varios formatos; conviene descargar solo la carpeta necesaria con `--include`.
- Fechas de creación y actualización del repositorio (noviembre y diciembre de 2026) son posteriores a la fecha habitual de referencia; conviene verificar la vigencia de las versiones de tt-metal indicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
