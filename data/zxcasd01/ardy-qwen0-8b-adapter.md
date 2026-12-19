# zxcAsD01/ARDY-Qwen0.8b-Adapter

## Resumen

ARDY-Qwen0.8b-Adapter es un adaptador ligero de proyección semántica desarrollado por el usuario zxcAsD01. No es un modelo de lenguaje completo, sino un conjunto de pesos que transforma las representaciones internas de un modelo base congelado —Qwen/Qwen3.5-0.8B en su variante Chat/Instruct— en vectores de condicionamiento de 4096 dimensiones compatibles con el espacio de Llama-3-8B LLM2Vec. Su función es alimentar la interfaz de condicionamiento textual del sistema ARDY.

El adaptador extrae las activaciones de ocho capas del backbone (índices 4, 8, 12, 16, 18, 20, 22 y 24, con normalización RMSNorm por capa), las concatena en una secuencia de 8192 dimensiones y las procesa mediante un transformer bidireccional con RoPE y QK-Norm, seguido de un mecanismo de salience pooling, cross-attention con ocho queries y bloques residuales SwiGLU hasta obtener un tensor de salida de 4096 dimensiones por secuencia.

Con 408,62 millones de parámetros en bfloat16 (aproximadamente 779,4 MiB), el adaptador permite reutilizar un backbone de 0,8B para generar embeddings de frase compatibles con un espacio de 8B, reduciendo el coste computacional de la inferencia de condicionamiento. Su licencia Apache 2.0 facilita la integración en proyectos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador de proyección: transformer bidireccional con RoPE + QK-Norm, salience pooling, cross-attention de 8 queries y bloques residuales SwiGLU |
| Parámetros totales | 408,62 M (bfloat16, ~779,4 MiB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone Qwen3.5-0.8B) |
| Tipos de cuantización | No disponible (pesos en bfloat16; salida en bfloat16 o float32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador recibe las secuencias de estados ocultos de ocho capas del backbone Qwen3.5-0.8B (Chat/Instruct, no Base), aplica RMSNorm por capa y concatena las representaciones hasta 8192 dimensiones. Sobre esa entrada ejecuta una proyección 8192→1536 y ocho bloques transformer bidireccionales con RoPE 1D, QK-Norm, 12 cabezas de atención y FFN de 3840 unidades. La máscara de atención (`span_mask`) se aplica únicamente sobre los tokens del texto de entrada, usando la plantilla `<|im_start|>user\n{text}<|im_end|>\n`, lo que excluye los tokens de plantilla del pooling.

Tras el transformer, un mecanismo de salience pooling y una cross-attention de ocho queries condensan la secuencia en una representación de frase. Tres bloques residuales SwiGLU de 2560 unidades y un atajo lineal proyectan finalmente a 4096 dimensiones, el espacio de condicionamiento de Llama-3-8B LLM2Vec. La salida es un tensor `[Batch, 4096]` en bfloat16 o float32. No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Proyección de representaciones de Qwen3.5-0.8B a vectores de frase de 4096 dimensiones compatibles con Llama-3-8B LLM2Vec.
- Generación de embeddings de frase para condicionamiento textual en el sistema ARDY.
- Procesamiento bidireccional de secuencias con máscara de span para excluir tokens de plantilla.
- Extracción multi-capa de estados ocultos (ocho capas del backbone).
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No dispone de tool calling, capacidades de agente ni multilingüismo declarado.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Condicionamiento textual en ARDY: el adaptador transforma prompts de usuario en vectores de 4096 dimensiones que alimentan directamente la interfaz de condicionamiento del sistema ARDY, sustituyendo el uso de un LLM2Vec basado en Llama-3-8B.
- Reducción de coste en pipelines de embeddings: al usar un backbone de 0,8B en lugar de un modelo de 8B, se reduce la huella de memoria y el tiempo de inferencia para generar embeddings de frase compatibles con el espacio de Llama-3-8B LLM2Vec.
- Sistemas de recuperación y búsqueda semántica: los vectores de 4096 dimensiones pueden indexarse en bases vectoriales para búsqueda por similitud, aprovechando la compatibilidad con embeddings preexistentes de LLM2Vec.
- Clasificación y clustering de textos: los embeddings de frase generados sirven como características para tareas de clasificación, agrupamiento o detección de duplicados en corpus de texto.
- Integración en pipelines de generación condicionada: en arquitecturas que requieren un vector de condicionamiento textual (por ejemplo, modelos de difusión o generativos multimodales), el adaptador proporciona la señal textual sin cargar un LLM de 8B.
- Evaluación comparativa de adaptadores: investigadores pueden medir la fidelidad de la proyección frente a LLM2Vec original en tareas de similitud semántica, dado que el espacio de salida es directamente comparable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB para los pesos del adaptador en bfloat16, más la memoria del backbone Qwen3.5-0.8B (no disponible en la información proporcionada) y las activaciones intermedias.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el conjunto adaptador más backbone en bfloat16; se recomienda una GPU con soporte bfloat16 (Ampere o superior, como RTX 3090, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM, siempre que el backbone Qwen3.5-0.8B también quepa.
- Opciones de despliegue: carga directa con `safetensors` y `transformers` según el código de ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARDY-Qwen0.8b-Adapter | 408,62 M | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Llama-3-8B LLM2Vec | No disponible | No disponible | No disponible | No disponible | No disponible |
| Qwen3.5-0.8B (backbone) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas. La comparación relevante es funcional: el adaptador sustituye a un LLM2Vec basado en Llama-3-8B para producir embeddings en el mismo espacio de 4096 dimensiones con un backbone de 0,8B.

## Limitaciones y advertencias

- El adaptador solo funciona con la variante Chat/Instruct de Qwen/Qwen3.5-0.8B; la model card indica explícitamente que no es compatible con la variante Base.
- No es un modelo generativo: no puede producir texto, código ni razonamiento; su única función es proyectar representaciones.
- La salida está acoplada al espacio de Llama-3-8B LLM2Vec; los vectores solo son comparables con embeddings de ese espacio.
- No se han publicado datos sobre sesgos, idiomas soportados ni evaluación de calidad de la proyección.
- No se dispone de información sobre el dataset de entrenamiento ni sobre posibles riesgos de alucinación en la representación semántica.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni condiciones adicionales del autor.
- El repositorio tiene 61 descargas y 0 likes, lo que indica un uso muy limitado y ausencia de validación comunitaria.
- El tamaño del repo es de 1,4 GB, superior a los ~779,4 MiB de pesos en bfloat16, lo que sugiere la presencia de artefactos adicionales no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/zxcAsD01/ARDY-Qwen0.8b-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
