# RedHatAI/Meta-Llama-3-70B-Instruct-quantized.w8a8

## Resumen

Meta-Llama-3-70B-Instruct-quantized.w8a8 es una versión cuantizada a INT8 (pesos y activaciones) del modelo Meta-Llama-3-70B-Instruct, publicada por RedHatAI (originalmente desarrollada por Neural Magic) el 14 de julio de 2024. El modelo base es un transformer denso de tipo decoder-only con 70.553.706.496 parámetros, desarrollado por Meta, orientado a conversación tipo asistente en inglés. Esta variante aplica cuantización W8A8 para reducir a la mitad los requisitos de memoria GPU y el tamaño en disco, y para duplicar aproximadamente el throughput de las multiplicaciones matriciales.

El problema que resuelve es el coste de despliegue del modelo original en BF16: una versión INT8 permite servir los 70B con aproximadamente la mitad de VRAM, manteniendo según la model card una puntuación media de 79,18 en el benchmark OpenLLM (versión 1), idéntica a la del modelo sin cuantizar. Está pensado para uso comercial y de investigación en inglés, con licencia Llama 3.

Es relevante para equipos que quieren desplegar un modelo de 70B en infraestructura propia con vLLM o Transformers sin renunciar a la calidad del original, y que necesitan una ruta de despliegue compatible con endpoints OpenAI. La cuantización se realizó con GPTQ mediante la librería llm-compressor y el formato compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Meta-Llama-3) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 70B soporta 8.192 tokens) |
| Tipos de cuantizacion | INT8 en pesos y activaciones (W8A8); pesos simetricos estaticos per-channel, activaciones simetricas dinamicas per-token; GPTQ |
| Idiomas soportados | en (ingles) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors, compressed-tensors; compatible con transformers y vLLM |

## Arquitectura y entrenamiento

La arquitectura es la del Meta-Llama-3-70B-Instruct original: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador propio de Llama 3. Esta ficha no modifica la arquitectura ni el entrenamiento del modelo base; solo aplica una cuantización post-entrenamiento. Los detalles de composición del dataset de preentrenamiento, número de tokens, RLHF y DPO del modelo base no se incluyen en la información proporcionada y deben consultarse en la model card de meta-llama/Meta-Llama-3-70B-Instruct.

La innovación técnica de esta versión es la cuantización W8A8 con GPTQ. Solo se cuantizan pesos y activaciones de los operadores lineales dentro de los bloques del transformer, dejando fuera el lm_head. Los pesos usan un esquema simétrico estático per-channel con un factor de escala lineal fijo entre INT8 y punto flotante por dimensión de canal de salida; las activaciones usan un esquema simétrico dinámico per-token que calcula el factor de escala en tiempo de ejecución. GPTQ se aplicó con un factor de damping del 10% y 256 secuencias del dataset de calibración LLM_compression_calibration de Neural Magic, con longitud máxima de secuencia de 8.192 tokens. El resultado reduce a la mitad los bits por peso y activación, aproximadamente un 50% la VRAM y el tamaño en disco, y alrededor de 2x el throughput de matmul.

## Capacidades

- Generación de texto conversacional tipo asistente, con plantilla de chat propia de Llama 3 (roles system, user y assistant) y token de terminación `<|eot_id|>`.
- Razonamiento y respuesta a instrucciones heredados del modelo Instruct original.
- Generación de código y matemáticas, en la medida en que lo soporta el modelo base (no hay benchmarks específicos publicados en esta ficha).
- Capacidad multilingüe limitada: la model card declara explícitamente el inglés como único idioma soportado y marca el uso en otros idiomas como fuera de alcance.
- Sin soporte declarado de tool calling, function calling ni agentes multi-paso en la información proporcionada.
- Sin capacidades de visión, audio ni modo thinking declaradas.
- Compatible con endpoints OpenAI a través de vLLM.

## Casos de uso

- Asistente conversacional en inglés para atención al cliente: el modelo gestiona diálogos multi-turno con plantilla de chat y contexto de 8.192 tokens del modelo base, adecuado para hilos de soporte con historial largo.
- Generación de código en pipelines internos: puede integrarse en flujos de revisión o generación de parches en inglés, desplegado con vLLM y servido mediante API compatible con OpenAI.
- Resumen y reescritura de documentación técnica en inglés: la ventana de contexto permite procesar documentos extensos en una sola pasada.
- Extracción de información estructurada de textos en inglés: clasificación, etiquetado y respuestas guiadas por prompts de sistema.
- Despliegue en infraestructura con VRAM limitada: al ocupar aproximadamente la mitad que la versión BF16, permite servir un 70B en 2 GPU en lugar de 4, reduciendo coste por instancia.
- Evaluación comparativa de cuantización: sirve como referencia para medir la degradación de calidad frente al modelo sin cuantizar en tareas concretas antes de adoptar INT8 en producción.
- Backend de chatbots de investigación: uso académico en inglés con licencia Llama 3, siempre que se respeten las restricciones de la licencia.

## Benchmarks y rendimiento

| Benchmark | Este modelo (W8A8) | Meta-Llama-3-70B-Instruct (BF16) |
|---|---|---|
| OpenLLM Leaderboard v1 (media) | 79,18 | 79,18 |

No se han publicado en la información disponible resultados desglosados por tarea (MMLU, HumanEval, GSM8K) para esta versión cuantizada. La model card solo reporta la media agregada de OpenLLM v1.

## Requisitos de hardware

- VRAM estimada para inferencia en INT8: aproximadamente 70 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 2 GPU de 80 GB (por ejemplo, 2x A100 80GB o 2x H100 80GB) con tensor parallelism, como muestra el ejemplo de la model card con `tensor_parallel_size=2`.
- GPU recomendadas: A100 80GB, H100 80GB, H200; el modelo no cabe en una única GPU consumer de 24 GB ni de 48 GB en INT8.
- GPU consumer: no es viable en RTX 4090 (24 GB) ni en RTX A6000 (48 GB) en esta cuantización; requeriría cuantizaciones adicionales (por ejemplo, GGUF de 4 bits) no incluidas en este repositorio.
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors y endpoints OpenAI), Transformers con `device_map="auto"`, y TGI según los tags del repositorio. No se indica soporte de llama.cpp u Ollama para este formato INT8.
- Latencia y throughput: la model card afirma una mejora de aproximadamente 2x en throughput de matmul y una reducción de aproximadamente 50% en VRAM y disco frente a BF16; no se publican cifras absolutas de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/Meta-Llama-3-70B-Instruct-quantized.w8a8 | 70,55B | no disponible (base: 8.192) | INT8 W8A8 | llama3 | Hugging Face |
| meta-llama/Meta-Llama-3-70B-Instruct | 70,55B | 8.192 | BF16 | llama3 | Hugging Face |
| Meta-Llama-3-70B-Instruct cuantizado a 4 bits (variantes de la comunidad) | 70,55B | 8.192 | INT4/GGUF | llama3 | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks desglosados que permitan comparar rendimiento por tarea con alternativas de otros fabricantes. La comparación principal es con el modelo base BF16, del que esta versión conserva la puntuación media de OpenLLM v1 (79,18) con la mitad de memoria.

## Limitaciones y advertencias

- Sesgos: no se documentan en la información disponible; hereda los sesgos del modelo base Llama 3 70B Instruct.
- Riesgo de alucinación: presente como en cualquier LLM; no hay evaluación específica publicada para esta versión cuantizada.
- Idioma: la model card restringe el uso al inglés y marca explícitamente el uso en otros idiomas como fuera de alcance.
- Licencia: Llama 3 Community License; el uso comercial está permitido con condiciones (incluida la cláusula de usuarios mensuales y los requisitos de atribución), y existen restricciones de cumplimiento normativo y comercio.
- Producción: la cuantización INT8 puede degradar tareas específicas aunque la media de OpenLLM se mantenga; conviene validar con un conjunto propio antes de desplegar.
- El repositorio tiene un volumen de descargas bajo (178) y ningún like, lo que reduce la validación comunitaria frente a otras variantes.
- No se declara soporte de tool calling ni de agentes; no asumir esas capacidades sin evaluarlas.
- El formato compressed-tensors requiere versiones recientes de vLLM o Transformers; verificar compatibilidad antes de integrar.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Meta-Llama-3-70B-Instruct-quantized.w8a8
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-70B-Instruct
- Licencia Llama 3: https://llama.meta.com/llama3/license/
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
- Librería llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentación de vLLM: https://docs.vllm.ai/en/latest/
- Dataset de calibración: https://huggingface.co/datasets/neuralmagic/LLM_compression_calibration
- Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
