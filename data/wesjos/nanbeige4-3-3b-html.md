# wesjos/Nanbeige4.3-3B-HTML

## Resumen

Nanbeige4.3-3B-HTML es un ajuste fino supervisado (SFT) del modelo Nanbeige/Nanbeige4.3-3B, publicado por el usuario wesjos en Hugging Face. Su particularidad es que responde con tarjetas HTML estructuradas (un arbol de `<div>` con clases como `.card`, `.callout`, `.stepper` o `.metric-group`) en lugar del Markdown habitual de los modelos conversacionales. El modo de razonamiento (cadena de pensamiento en ingles) esta activado por defecto y se emite antes de la respuesta visible; con `enable_thinking=False` se obtiene una respuesta directa y rapida.

El modelo hereda la arquitectura del base: un transformer con bucle (looped transformer) de 22 capas aplicadas dos veces, 4.170 millones de parametros totales (unos 3.000 millones sin contar los embeddings) y un vocabulario de 166.144 tokens. La ventana de contexto es de 524.288 tokens con RoPE theta de 120.000.000, lo que lo situa en la liga de modelos pequenos con contexto muy largo. El ajuste se hizo con LoRA de rango 64 sobre las proyecciones de atencion y se fusiono en los pesos base.

Es relevante para desarrolladores que quieran generar interfaces o componentes visuales directamente desde un LLM sin postprocesado: el modelo produce HTML renderizable con estilos predefinidos. El entrenamiento se realizo sobre un dataset propio de 2.611 muestras (wesjos/mario-html-sft v3) y solo soporta instrucciones en ingles y chino. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (22 capas x 2 bucles), atencion con 48 cabezas y 8 KV heads (head_dim 128) |
| Parametros totales | 4.169.800.704 (3.000 millones sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524.288 tokens (RoPE theta = 120.000.000) |
| Tipos de cuantizacion | bf16 en el repo principal; GGUF Q4_K_M disponible en repo hermano |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 2 shards, 7.77 GiB); GGUF Q4_K_M (2.4 GiB) en repo aparte |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea un transformer con bucles: las mismas 22 capas se ejecutan dos veces (`num_loops=2`), lo que aumenta la profundidad efectiva sin incrementar el numero de parametros. La atencion usa 48 cabezas de consulta con 8 cabezas KV y dimension de cabeza 128, y el vocabulario es de 166.144 tokens con tokenizador SentencePiece. El ajuste fino se realizo con LoRA de rango 64 y alpha 128 aplicado unicamente a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, con 37,5 millones de parametros entrenables (0,90 % del total), posteriormente fusionados en los pesos bf16. El dataset de SFT contiene 2.611 muestras orientadas a producir tarjetas HTML con estructura fija y cadena de pensamiento en ingles. No se documenta en la informacion disponible el volumen de tokens de preentrenamiento del modelo base ni si hubo fases de RLHF o DPO.

Una innovacion destacable es el formato de salida: el modelo genera un arbol HTML con un vocabulario de clases cerrado (`<div class="ai-view">`, `.card`, `.callout`, `.stepper`, `.metric-group`, `.badge`, `.code-block`) y separa el razonamiento (`<think>`) de la respuesta visible. La plantilla de chat no incluye system prompt por defecto y usa un prefill de etiquetas think al estilo Qwen3. Los parametros de muestreo por defecto son temperature 0.6, top_p 0.95 y top_k 20. El repo incluye una WebUI FastAPI de un solo archivo con streaming SSE y renderizado en vivo de las tarjetas.

## Capacidades

- Generacion de texto conversacional con salida en HTML estructurado en lugar de Markdown.
- Razonamiento en cadena de pensamiento en ingles, emitido en un bloque `` separado antes de la respuesta.
- Modo directo sin razonamiento mediante `enable_thinking=False`, para respuestas rapidas.
- Generacion de componentes visuales: tarjetas, callouts, steppers, grupos de metricas, badges y bloques de codigo.
- Razonamiento matematico basico representado visualmente (descomposicion en pasos y metricas).
- Soporte de conversaciones multi-turno con contexto de hasta 524.288 tokens.
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de interfaces de chat enriquecidas: el modelo produce directamente el HTML de tarjetas y paneles, de modo que un frontend con la hoja de estilos adecuada puede renderizar respuestas visuales sin postprocesado.
- Asistentes tecnicos con desglose visual: para preguntas de calculo o configuracion, el modelo genera un stepper con los pasos y un grupo de metricas con los valores clave, lo que facilita la lectura en documentacion interna.
- Prototipado rapido de dashboards conversacionales: integrado en la WebUI incluida (FastAPI con SSE), permite montar un chat que devuelve tarjetas de estado, badges y bloques de codigo en minutos.
- Educacion y tutoriales: la combinacion de cadena de pensamiento colapsable y tarjeta resumen resulta adecuada para explicar procedimientos paso a paso en ingles o chino.
- Generacion de fragmentos HTML para correos o paginas estaticas: el vocabulario de clases cerrado reduce la variabilidad del marcado y facilita su validacion con un esquema fijo.
- Procesamiento de documentos largos: con 524.288 tokens de contexto, puede resumir o extraer informacion de conversaciones o ficheros extensos y presentar el resultado como tarjeta estructurada.
- Despliegue en entornos con recursos limitados: la version GGUF Q4_K_M (2,4 GiB) permite ejecutarlo con llama.cpp en hardware modesto para tareas de generacion de componentes HTML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de ejecucion de la demo: 4,46 s y 137 tokens/s para una respuesta de 611 tokens con la build Q4_K_M en la WebUI incluida.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 8,4 GB para los pesos mas overhead de activaciones y cache KV; con contexto muy largo la cache KV crece de forma significativa (8 KV heads x head_dim 128 x 22 capas x 2 bucles).
- Cuantizacion Q4_K_M: 2,4 GiB de pesos, ejecutable en GPUs consumer con 4-6 GB de VRAM.
- GPUs recomendadas: A100 o H100 para contexto completo de 524.288 tokens en bf16; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3060/4060 o superiores para la version GGUF.
- Cabe en GPU consumer: si, tanto en bf16 en tarjetas de 12 GB o mas como en GGUF Q4_K_M en tarjetas de 6 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True`, llama.cpp para el GGUF, y la WebUI FastAPI incluida en el repo. No se documenta soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: 137 tokens/s medidos en la demo con Q4_K_M; no hay datos para bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-HTML | 4,17 B (3 B sin embeddings) | 524.288 | HTML estructurado | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (base) | 4,17 B | 524.288 | Texto plano / Markdown | No disponible en la informacion | Hugging Face |
| Qwen3-4B | 4 B (aprox.) | No disponible en la informacion | Markdown | No disponible en la informacion | Hugging Face |

La comparacion con alternativas de la misma categoria es limitada porque la informacion proporcionada no incluye especificaciones detalladas de modelos competidores. El principal diferenciador frente al base es el formato de salida HTML y el modo de razonamiento separado; frente a modelos conversacionales genericos, la ventaja es la estructura cerrada de las tarjetas y la desventaja es la falta de soporte de tool calling y de idiomas distintos del ingles y el chino.

## Limitaciones y advertencias

- Solo soporta instrucciones en ingles y chino; el castellano no esta cubierto por el entrenamiento.
- El dataset de SFT es pequeno (2.611 muestras) y especifico de un dominio visual, por lo que la calidad fuera de ese formato puede degradarse.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- Riesgo de alucinacion propio de un modelo de 3.000 millones de parametros no embeddings, especialmente en matematicas complejas y conocimiento factual.
- Los clientes de texto plano reciben el marcado HTML en bruto; sin la hoja de estilos de las tarjetas el resultado no es legible como texto.
- La carga con transformers >= 5.x requiere reconstruir manualmente el buffer `inv_freq` de RoPE tras `from_pretrained`; de lo contrario el modelo pierde la informacion posicional (el codigo remoto deja el buffer sin inicializar en CUDA).
- El uso de `use_cache=False` aparece recomendado en el ejemplo de la model card, lo que penaliza el rendimiento en generaciones largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Nanbeige4.3-3B-HTML
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Version GGUF: https://huggingface.co/wesjos/Nanbeige4.3-3B-HTML-GGUF
- Adaptador LoRA (ModelScope): https://modelscope.cn/models/wesjos/Nanbeige4.3-3B-Mario-HTML-SFT
- Dataset de SFT: https://huggingface.co/datasets/wesjos/mario-html-sft
