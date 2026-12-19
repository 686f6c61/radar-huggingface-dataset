# williamoverton/waltzer-40m-base

## Resumen

Waltzer v1 40M base es un modelo de lenguaje causal de 40.385.536 parámetros entrenado desde cero por williamoverton sobre una única GPU GeForce RTX 2080. Se trata de un experimento de arquitectura "looped": el núcleo compartido del transformer se ejecuta dos veces por cada pasada forward, de modo que el modelo tiene 12 bloques distintos pero 20 aplicaciones de bloque por token. El objetivo declarado del autor es medir hasta dónde puede llegar un modelo pequeño reutilizando capas, no competir con modelos de frontera.

Es un modelo base: predice el siguiente token a partir de un prefijo de texto, sin ajuste por instrucciones, sin modo de razonamiento y sin soporte de tool calling. Su ventana de contexto es de 800 tokens, el vocabulario es un BPE a nivel de byte de 8.192 IDs y el entrenamiento se hizo exclusivamente con datos en inglés. La relevancia práctica es doble: por un lado sirve como referencia reproducible de entrenamiento de bajo coste (el código está publicado en GitHub); por otro, su licencia CC0-1.0 permite reutilizarlo sin restricciones, incluido uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con núcleo compartido ejecutado dos veces (looped); convolución depthwise causal con compuerta y atención causal completa |
| Parametros totales | 40.385.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 800 tokens |
| Tipos de cuantizacion | No disponible (el repo publica pesos FP32 en safetensors; el ejemplo de generación usa FP16 autocast) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors (FP32), con exportación ONNX y código PyTorch propio; no usa Transformers |

Detalles adicionales de arquitectura recogidos en la model card:

| Parametro | Valor |
|---|---|
| Ancho oculto | 512 |
| Atención | 8 cabezas de ancho 64, con compuertas de cabeza por token aprendidas |
| Convolución | Depthwise causal con compuerta, ancho 7 |
| Feed-forward | SwiGLU, ancho intermedio 1.024; producto con compuerta limitado a ±2.048 |
| Embeddings posicionales | Posiciones absolutas aprendidas |
| Tokenizer | BPE a nivel de byte, 8.192 IDs (12 reservados), fin de documento = 8191 |
| Pesos de salida | No atados a los embeddings de entrada |
| Bloques | 12 bloques distintos, 20 aplicaciones de bloque por forward |

## Arquitectura y entrenamiento

El modelo se organiza en tres tramos. Las pilas de entrada y salida ejecutan cada una un bloque de convolución seguido de un bloque de atención causal completa. Entre ambas, el núcleo compartido ejecuta la secuencia `Conv → Local-64 → Conv → Global → Conv → Local-128 → Conv → Global` dos veces; las ventanas locales incluyen el token actual. Antes de la segunda pasada, el modelo suma la entrada original del núcleo al estado más reciente y aplica LayerNorm. Cada bloque normaliza las entradas del mixer y del feed-forward y actualiza con RMSNorm. El resultado son 12 bloques distintos pero 20 aplicaciones por token, lo que reduce el número de parámetros únicos a costa de más cómputo por paso.

El preentrenamiento se hizo con predicción del siguiente token sobre texto empaquetado, AdamW fusionado, precisión mixta FP16 y un batch de seis secuencias de 800 tokens. El learning rate calentó durante 4 millones de tokens nominales hasta 3e-4, decayó a 3e-5 en el token 200 millones y se mantuvo ahí. Las fuentes finales (participación por actualización del optimizador, no proporción global del run) fueron: Wikipedia en inglés 15,0 %, FineWeb `sample-10BT` 28,7 %, FineWeb-Edu 15,0 %, arXiv Papers 16,5 %, YouTube Commons 14,6 %, SwallowMath 6,1 %, Stack Exchange Q&A 3,6 % y PrimeIntellect Verifiable Math Problems 0,5 %. FineWeb y FineWeb-Edu no se deduplicaron entre sí. El contador de tokens del entrenamiento cuenta 4.800 objetivos por actualización completada y no mide tokens únicos ni resta los objetivos enmascarados por el filtrado de citas de Wikipedia. No se menciona RLHF ni DPO: es un modelo puramente base.

## Capacidades

- Generación de texto autoregresiva en inglés a partir de un prefijo, con parada en fin de documento o al alcanzar 800 tokens entre prefijo y continuación.
- Modelado de lenguaje de dominio general con mezcla de web, enciclopedia, Q&A técnico, artículos científicos, transcripciones y matemáticas.
- Capacidad matemática limitada pero presente en el entrenamiento (6,6 % combinado entre SwallowMath y problemas verificables).
- No está ajustado por instrucciones: no sigue órdenes ni formatos de chat.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso explícito.
- Sin capacidades de visión, audio ni modo de pensamiento.
- Multilingüe: no disponible; solo inglés.

## Casos de uso

- Completado de texto en herramientas de escritura: dado un prefijo en inglés, el modelo continúa con muestreo estocástico (semilla configurable con `--seed`), adecuado para autocompletar párrafos cortos dentro de los 800 tokens de contexto.
- Prototipado e investigación de arquitecturas looped: al publicarse el código de entrenamiento y la definición exacta de bloques, sirve como banco de pruebas reproducible para estudiar reutilización de capas en modelos pequeños.
- Educación y docencia de entrenamiento de LLM: el run completo cabe en una RTX 2080, lo que permite reproducir el pipeline (tokenizer, empaquetado, AdamW fusionado, validación ponderada por fuente) en un entorno de laboratorio.
- Generación de datos sintéticos de bajo coste: puede producir continuaciones de texto para aumentar corpus en tareas de clasificación o para preentrenar modelos mayores, con la ventaja de la licencia CC0-1.0.
- Evaluación de cuantización y despliegue en edge: con 40 M de parámetros y pesos FP32 de unos 0,2 GB en repo, es un candidato para medir latencia y throughput en CPU, ONNX Runtime o GPUs de gama baja.
- Filtrado y puntuación de texto por perplejidad: el modelo puede usarse para calcular la probabilidad de secuencias en inglés y descartar o priorizar documentos en pipelines de curación de datos.
- Baseline en experimentos de scaling laws: al estar entrenado con una mezcla documentada y un contador de tokens explícito, sirve como punto de referencia para comparar recetas de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe una validación interna de pérdida de siguiente token con ventanas fijas reservadas (60 ventanas por fuente, ponderadas por la participación de muestreo) y advierte de que los cortes en la gráfica marcan cambios en la mezcla de validación, por lo que las pérdidas a ambos lados no son directamente comparables. La última validación registrada fue en la actualización 1.369.700, pero el dato numérico de pérdida no aparece en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,16 GB en FP32 para los pesos (40,4 M × 4 bytes) más el estado de atención y el vocabulario; en FP16 autocast, alrededor de 0,08 GB de pesos. Cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: el autor entrenó en una GeForce RTX 2080; para inferencia sirven GTX 1650, RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad. En Turing el autor recomienda un fork fijado de FlashAttention.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con soporte CUDA y también en CPU.
- Opciones de despliegue: el ejemplo oficial usa PyTorch 2.15 con CUDA y FP16 autocast mediante `generate.py`, sin Transformers; el repo incluye exportación ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles como cifra publicada. El script imprime en la última línea de stderr los tokens generados por segundo, incluyendo el streaming de texto pero excluyendo la carga del modelo y la tokenización del prefijo. El generador procesa el prefijo completo en cada paso y calcula logits de vocabulario solo para la última posición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Waltzer v1 40M base | 40,4 M | 800 | Inglés | CC0-1.0 | Núcleo looped, 12 bloques / 20 aplicaciones, entrenado en RTX 2080 |
| GPT-2 small | 124 M | 1.024 | Inglés | MIT | Transformer estándar, ampliamente soportado en Transformers |
| Pythia-70M | 70 M | 2.048 | Inglés | Apache 2.0 | Suite reproducible de EleutherAI con checkpoints intermedios |
| SmolLM-135M | 135 M | 2.048 | Inglés | Apache 2.0 | Entrenado con receta moderna y más tokens |

La comparación se limita a parámetros, contexto, licencia y disponibilidad porque no hay benchmarks publicados para Waltzer. Frente a GPT-2 small y Pythia-70M, Waltzer es más pequeño en parámetros únicos pero ejecuta más aplicaciones de bloque por token; su contexto de 800 tokens es inferior al de los tres alternativos. Su ventaja diferencial es la licencia CC0-1.0, más permisiva que MIT o Apache 2.0 en cuanto a atribución, y la publicación del código de entrenamiento.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a preguntas ni sigue formatos de chat; solo completa texto.
- Ventana de contexto muy corta (800 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Entrenado solo en inglés; el rendimiento en otros idiomas no está soportado ni evaluado.
- Riesgo alto de alucinación y de continuaciones incoherentes por el tamaño reducido y la ausencia de RLHF.
- Sesgos heredados de las fuentes: Wikipedia, FineWeb, YouTube Commons y arXiv no están filtrados por sesgo; no se documenta ningún proceso de mitigación.
- Mezcla de datos solapada: FineWeb y FineWeb-Edu no se deduplicaron entre sí, lo que puede sobrerrepresentar contenido educativo.
- El contador de tokens no mide tokens únicos ni resta objetivos enmascarados por el filtrado de citas de Wikipedia, por lo que las cifras de entrenamiento son nominales.
- La validación cambió de mezcla a lo largo del run, de modo que las pérdidas registradas no son comparables entre tramos.
- Licencia CC0-1.0: sin restricciones de uso comercial, pero también sin garantías ni cláusula de responsabilidad del autor.
- Dependencias de entorno muy específicas: Python 3.14, PyTorch 2.15 (`cu132`) y un fork de FlashAttention para Turing; no hay integración con Transformers, vLLM ni llama.cpp.
- El checkpoint público es el guardado al apagar el entrenamiento, no necesariamente el mejor según validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/williamoverton/waltzer-40m-base
- Código y documentación del proyecto: https://github.com/williamoverton/models-from-scratch
- Fork de FlashAttention para Turing: https://github.com/williamoverton/flash-attention-2080ti/tree/3b3e89957f702999a8d1759c36be9136066c1d59
- Dataset FineWeb `sample-10BT`: https://huggingface.co/datasets/HuggingFaceFW/fineweb/viewer/sample-10BT
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9
- Dataset arXiv Papers (Common Pile): https://huggingface.co/datasets/common-pile/arxiv_papers/tree/963fe980c55b353980653f1a27c1dc0c8a2d7058
- Dataset YouTube Commons (Common Pile): https://huggingface.co/datasets/common-pile/youtube/tree/1c521ef383cf87402cb9a7b999d3032d8107c972
- Dataset Stack Exchange Q&A: https://huggingface.co/datasets/flax-sentence-embeddings/stackexchange_title_best_voted_answer_jsonl/tree/88957a0e825f49aeb2a7bfd828cb46b79010b286
- Dataset SwallowMath: https://huggingface.co/datasets/tokyotech-llm/swallow-math/tree/014870710de3c5c70e75a61f7c4946185799f958
- Dataset PrimeIntellect Verifiable Math Problems: https://huggingface.co/datasets/PrimeIntellect/verifiable-math-problems/tree/2ad7c92aaa5efa5a4a8c74e43d57b432529f339b
