# SutanshuRaj/Kulfi-Qwen3.5-2B-64K

## Resumen

Kulfi-Qwen3.5-2B-64K es un ajuste fino (fine-tune) de investigación del modelo base Qwen/Qwen3.5-2B-Base, publicado por SutanshuRaj. El modelo ha sido entrenado sobre documentos largos con una ventana de contexto de 65.536 tokens manteniendo sin cambios su codificación posicional (RoPE). En el estudio asociado se le denomina Q-RoPE-64K y actúa como brazo de control frente a una variante experimental en la que seis capas de atención completa se hicieron independientes de la posición.

El modelo resuelve un problema concreto de evaluación en el ámbito del contexto largo: proporcionar una línea base fiable de RoPE estándar a 64K con la que comparar arquitecturas híbridas de caché KV y capas globales sin posición. No está orientado a conversación ni a uso comercial directo, sino a reproducir y auditar afirmaciones sobre el comportamiento de modelos de contexto largo, en particular la capacidad de copia (copy) y la recuperación de información en documentos extensos.

Con aproximadamente 1.881 millones de parámetros, pesos en safetensors y licencia Apache 2.0, es relevante ahora porque la literatura sobre contexto largo abunda en comparaciones no controladas; este release publica explícitamente el brazo de control, con datos de pérdida en documentos retenidos y métricas de copia hasta 128K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tipo `qwen3_5_text`), con RoPE sin modificar; solo la parte de texto del base |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 65.536 tokens de entrenamiento; comportamiento de copia evaluado hasta 128K |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (la del base Qwen3.5 2B Base) |
| Formato de pesos | safetensors (repo de 3,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B-Base (revisión `b1485b2`) y conserva su arquitectura transformer y su codificación posicional RoPE original. El ajuste fino se realizó durante 2.862 pasos a 65.536 tokens, con learning rate 3e-6, 200 pasos de warmup, optimizador AdamW y atención enmascarada por documento (document-masked attention), de modo que la atención no cruza fronteras entre documentos del batch. Los datos provienen de una mezcla de documentos largos derivada de ProLong usada en el estudio; el autor advierte que los tokens de entrenamiento cercanos a 64K son escasos (solo el 5 % supera los 48K).

No se documenta RLHF, DPO ni ajuste para instrucciones o chat: es un fine-tune de continuación de texto sobre el modelo base. La innovación relevante no está en el propio modelo, sino en su papel metodológico: es el brazo de control RoPE de una comparación exploratoria en la que la variante sin posición copia peor (ratio de copia 0,360 frente a 0,215 a 30K tras el fine-tune a 32K), resultado inverso al observado en Gemma 3. El repo contiene únicamente el modelo de texto, sin las partes de visión o audio del base.

## Capacidades

- Generación de texto autoregresiva en inglés sobre documentos largos (hasta 64K de contexto de entrenamiento).
- Procesamiento de documentos extensos con atención enmascarada por documento durante el entrenamiento, útil para tareas de continuación y modelado de lenguaje en libros y código.
- Capacidad de copia (copy) preservada sin ruptura hasta 128K según el autor (ratio de copia a 128K de 0,0236).
- Recuperación de información evaluada por ranking, no por generación.
- No dispone de modo de razonamiento, tool calling, function calling ni soporte de agentes documentado.
- No es un modelo de chat: no está ajustado para instrucciones ni para diálogo multi-turno.
- Multilingüe: no; solo inglés según la model card y los metadatos.

## Casos de uso

- Evaluación de líneas base en contexto largo: sirve como referencia RoPE estándar a 64K para comparar arquitecturas híbridas de caché KV, capas globales sin posición o variantes de atención lineal en experimentos académicos.
- Reproducción de resultados de investigación: permite replicar la pérdida en documentos retenidos (1,5934) y las métricas de copia del estudio "What Fair Baselines Do to Long-Context Claims".
- Modelado de lenguaje sobre libros y código: su entrenamiento con mezcla ProLong y atención enmascarada por documento lo hace adecuado para calcular perplejidad o continuar texto en corpus largos, no para generar respuestas conversacionales.
- Auditoría de afirmaciones sobre ventanas extendidas: al no modificar RoPE, cualquier mejora atribuida a cambios posicionales puede contrastarse contra este control en el mismo régimen de datos.
- Investigación sobre degradación por posición: útil para estudiar cómo decae la capacidad de recuperación y copia más allá de los 48K, donde la cobertura de entrenamiento es escasa (5 %).
- Prototipado de pipelines de ranking y recuperación: el autor evalúa la recuperación mediante ranking, por lo que el modelo puede emplearse en experimentos de selección de pasajes en documentos largos, siempre con validación propia.
- Base para fine-tunes adicionales de contexto largo: al ser un checkpoint Apache 2.0 con tokenizador incluido, puede servir de punto de partida para ajustes específicos de dominio en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos reportados por el autor son métricas internas del estudio:

| Metrica | Valor |
|---|---|
| Perdida en documentos largos retenidos | 1,5934 |
| Ratio de copia a 128K | 0,0236 (sin ruptura de copia hasta 128K) |
| Ratio de copia a 30K tras fine-tune a 32K (brazo sin posicion) | 0,360 |
| Ratio de copia a 30K tras fine-tune a 32K (este brazo, RoPE) | 0,215 |
| Perdida del otro orden de datos retenido | 1,5936 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,8 GB solo para pesos, más la caché KV; con 64K de contexto la caché KV domina el consumo y puede requerir decenas de GB según el número de capas y cabezas (no disponible el desglose exacto).
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo a 64K; en GPUs consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 pero el contexto completo exigirá cuantización o técnicas de ahorro de memoria.
- Cabe en GPU consumer: sí en cuanto a pesos (1,88B parámetros); el contexto de 64K es el factor limitante.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `dtype=torch.bfloat16` (método documentado por el autor). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni checkpoints GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kulfi-Qwen3.5-2B-64K | ~1,88B | 64K (copia hasta 128K) | Fine-tune de investigacion, control RoPE | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3.5-2B-Base | ~1,88B | no disponible | Modelo base original | Apache 2.0 | Hugging Face |
| Brazo sin posicion del estudio | no disponible | 32K en el fine-tune citado | Capas de atencion completa sin posicion | no disponible (no publicado) | No incluido en este release |
| Gemma 3 (referencia citada) | no disponible | no disponible | Comparacion exploratoria de copia | no disponible en la informacion | No disponible |

## Limitaciones y advertencias

- Es un fine-tune de investigación de un modelo base, no ajustado para chat ni instrucciones; su uso en producción conversacional no está respaldado.
- Solo se publica un orden de datos de los dos conservados en el estudio; la diferencia entre ambos (1,5934 frente a 1,5936) se describe como mayoritariamente ruido.
- La cobertura de entrenamiento cerca de 64K es escasa: solo el 5 % de los tokens supera los 48K, lo que limita el rendimiento en el extremo superior de la ventana.
- Aproximadamente el 3 % de las ventanas retenidas de libros y código aparecen también en el flujo de fine-tuning; el autor indica que eliminarlas no cambió ninguna comparación de pérdida registrada en más de 0,0002.
- La recuperación se puntúa por ranking y no por generación, por lo que las métricas no garantizan calidad de respuestas generadas.
- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3.5 2B Base y entrenarse solo en inglés, hereda los sesgos del base y no cubre otros idiomas.
- Riesgo de alucinación: no evaluado en la información disponible; al no ser un modelo de chat, la generación libre puede derivar en continuaciones plausibles sin grounding.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el archivo NOTICE declara que los pesos fueron modificados mediante fine-tuning; conviene conservar LICENSE y NOTICE en redistribuciones.
- El brazo sin posición con el que se compara no está en este release, lo que limita la reproducibilidad completa de la comparación.
- El repositorio contiene solo el modelo de texto; no incluye las partes de visión o audio del base.

## Enlaces

- Hugging Face: https://huggingface.co/SutanshuRaj/Kulfi-Qwen3.5-2B-64K
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Cita del estudio (preprint en preparación): Raj, Sutanshu Saksena, "What Fair Baselines Do to Long-Context Claims: Position-Free Global Layers in KV-Cache Hybrids", 2026.
- No se han encontrado otros enlaces (papers publicados, blogs, repositorios o demos) en la información disponible.
