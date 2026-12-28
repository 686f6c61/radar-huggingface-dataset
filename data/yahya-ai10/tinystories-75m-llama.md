# yahya-ai10/tinystories-75m-llama

## Resumen

`tinystories-75m-llama` es un modelo de lenguaje causal de 74.998.272 parámetros, de arquitectura estilo Llama y entrenado desde inicialización aleatoria sobre el corpus en inglés TinyStories. Lo publica el usuario `yahya-ai10` (autor identificado en la model card como Yahya Majrashi) como trabajo de un curso sobre planificación de leyes de escala (*scaling laws*). Su propósito no es actuar como asistente general, sino generar historias infantiles breves y simples en inglés.

La relevancia del modelo es educativa y metodológica: documenta de forma explícita las decisiones de diseño derivadas de la regla C ≈ 6ND y D = 20N (planificando 75M de parámetros y 1.500M de tokens), el presupuesto real de cómputo (solo 38,86M de tokens procesados, un 2,6 % del objetivo 20N) y las pérdidas obtenidas en validación y test. Es un caso práctico de un entrenamiento *compute-starved* con arquitectura moderna (RoPE, RMSNorm, SwiGLU, GQA y embeddings atados) en una única GPU Tesla T4.

El modelo pertenece a una familia de cinco pasos (pretraining, SFT, reward model, RLHF y DPO) publicada por el mismo autor con el sufijo `ar-en`. El contexto entrenado es de 512 tokens, la licencia es Apache 2.0 y los pesos están disponibles en safetensors a través de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (causal LM) |
| Parametros totales | 74.998.272 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (entrenado con bloques de 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/fp32 safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

Datos arquitectónicos adicionales de la model card: 24 capas, `hidden_size` de 512, 8 cabezas de consulta con dimensión 64, 4 cabezas KV (GQA), tamaño intermedio SwiGLU de 1408, vocabulario de 8192 tokens (byte-level BPE entrenado solo con el split de entrenamiento), posiciones RoPE, RMSNorm, sin sesgos (*no biases*) y embeddings de entrada/salida atados.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con las convenciones propias de Llama: RoPE para codificación posicional, RMSNorm en lugar de LayerNorm, activación SwiGLU con anchura intermedia de 1408 (≈ 8/3 × 512, equivalente en coste a un FFN clásico de 4×) y GQA con 4 cabezas KV para 8 cabezas de consulta, lo que reduce a la mitad las proyecciones K/V y el coste de la KV-cache. Los embeddings de entrada y salida están atados, lo que libera 4,2M de parámetros para dedicarlos a profundidad. La configuración se justifica de forma analítica (no empírica): no se ejecutaron ablaciones de profundidad/anchura.

El entrenamiento parte de inicialización aleatoria sobre el split de entrenamiento de `roneneldan/TinyStories` (licencia CDLA-Sharing-1.0, inglés). El preprocesado aplica normalización de espacios y deduplicación exacta por SHA-256, conservando 600.000 historias únicas; los splits se hacen por historia completa (semilla 42): 540.000 de entrenamiento (113.610.772 tokens), 30.000 de validación (6.324.950 tokens) y 30.000 de test (6.331.738 tokens). Cada historia recibe `<eos>`, se concatenan por split y se cortan en bloques no solapados de 512 tokens. El tokenizer se ajustó solo con 200.000 historias de entrenamiento.

El ajuste usó AdamW (betas 0,9/0,95), `weight_decay` 0,1, `gradient clipping` 1,0, `learning rate` pico de 0,0006 con 11 pasos de calentamiento lineal y decaimiento coseno a cero, tamaño de lote efectivo de 65.536 tokens por actualización (16 × 8 de acumulación) y precisión mixta bf16 con pesos maestros en FP32. Se completaron 593 actualizaciones del optimizador en 2,82 h de entrenamiento puro sobre una Tesla T4. La diferencia entre el objetivo de 1.500M de tokens (20N) y los 38.862.848 tokens efectivamente procesados (0,34 pasadas sobre los datos únicos) hace que el modelo esté claramente infraentrenado respecto a la estimación óptima de cómputo: el presupuesto lo limitó el tiempo de GPU (3.872 tokens/s medidos; el plan completo habría requerido unas 108 h).

## Capacidades

- Generación de texto en inglés: continúa una petición y escribe historias infantiles cortas y simples, coherentes a nivel local.
- Modelado de lenguaje causal: entradas y salidas son tokens; ha sido entrenado con objetivo de *next-token prediction*.
- Repetición y cierre de historias: genera finales o continuaciones a partir de una frase inicial en contexto infantil.
- Vocabulario reducido y ejecutable en CPU: el tokenizer de 8192 tokens y sus 75M de parámetros permiten inferencia rápida en hardware modesto.
- No dispone de entrenamiento específico para `tool calling`, agentes, razonamiento multi-paso, matemáticas, código, visión o audio; la model card indica explícitamente que es un modelo educativo pequeño y no un asistente general.
- Sin capacidades multilingües: solo inglés.
- Sin modo de razonamiento ni etiquetas think en la model card.
- La familia dispone de variantes posteriores con SFT, reward model, RLHF y DPO, pero el modelo descrito aquí es la etapa de preentrenamiento.

## Casos de uso

- Docencia sobre leyes de escala: el modelo sirve como caso de estudio real para explicar N = sqrt(C/120), D = 20N y el impacto de un presupuesto de cómputo reducido, con cifras concretas de tokens, FLOPs y pérdida.
- Generación de historias infantiles: dado un `prompt` como "Once upon a time...", produce continuaciones sencillas en inglés útiles como material de lectura sintético o para pruebas de sistemas de cuentos.
- Benchmark de infraestructura y pipelines de entrenamiento: sus 75M de parámetros y 512 tokens de contexto lo hacen útil para validar scripts de entrenamiento en GPU de gama baja (T4, RTX 3060) midiendo tokens/s y estabilidad de precisión mixta.
- Pruebas de cuantización e inferencia en CPU: por tamaño y vocabulario pequeño, permite evaluar herramientas como `llama.cpp`, `Ollama` o `transformers` en entornos sin GPU y comparar perplejidad con precios asequibles.
- Filtro o base para experimentos de generación controlada: es adecuado para investigar repetición, temperatura, `top-k` y `top-p` en modelos pequeños, ya que la model card muestra ejemplos claros de repetición con decodificación codiciosa.
- Prototipos de texto corto en inglés: si se necesita un modelo mínimo para pruebas de integración de `text-generation-inference` o de endpoints compatibles (los tags del repo incluyen `text-generation-inference` y `endpoints_compatible`), este modelo permite validar la cadena completa de despliegue sin coste de GPU grande.

## Benchmarks y rendimiento

No hay resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card publica pérdida de entropía cruzada y perplejidad en los conjuntos completos de validación y test:

| Split | Loss (nats/token) | Perplexity |
|---|---|---|
| Validación (completo) | 2,7590 | 15,78 |
| Test (completo) | 2,7623 | 15,84 |
| Subconjunto del modelo sin entrenar | 9,112 | no disponible |

La perplejidad corresponde al tokenizer propio de 8192 tokens y no es comparable con modelos que usan otros vocabularios. La advertencia de la model card indica que la loss de entrenamiento bajó de ~9,12 a ~2,77 y la de validación fija de ~9,13 a ~2,74, sin signos claros de sobreajuste durante esta ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan ~150 MB (75M × 2 bytes); con estado KV de 4 cabezas KV caben en el rango de 200-400 MB incluyendo overhead. En CPU es viable con pocos cientos de MB de RAM.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM; el autor entrenó en una Tesla T4. Modelos como RTX 3060/4060, RTX 4090, A100 o H100 son sobrados.
- GPU de consumo: sí cabe en GPU de consumo, incluidas integradas modestas, en cuantizaciones estándar de `llama.cpp` (Q8/Q6/Q4 se pueden generar a partir de los safetensors si el formato se soporta, aunque no se documentan cuantizaciones oficiales).
- Opciones de despliegue: `transformers` (librería declarada en la model card), `text-generation-inference` (etiqueta presente en el repo) y endpoints compatibles; `llama.cpp`, `Ollama` o `vLLM` caben por tamaño pero no se documenta conversión ni configuración en la información disponible.
- Latencia y throughput: el autor reporta 3.872 tokens/s durante el entrenamiento en una Tesla T4; no se publican valores de latencia o throughput de inferencia. El contexto máximo de 512 tokens limita las sesiones largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yahya-ai10/tinystories-75m-llama` | 74.998.272 | 512 | Pretraining from scratch, ~38,9M tokens; perplejidad test 15,84 | Apache 2.0 | Safetensors + familia SFT/RM/RLHF/DPO del mismo autor |
| `tinystories-75m-sft-ar-en` (mismo autor) | 75M (no confirmado en la información disponible) | no disponible | SFT sobre el modelo anterior | no disponible en esta ficha | Disponible en Hugging Face (enlace en la model card) |
| `roneneldan/TinyStories` (referencia de datos) | no disponible | no disponible | Dataset de historias, no modelo | CDLA-Sharing-1.0 | Hugging Face Datasets |

No se dispone en la información proporcionada de resultados comparativos frente a otros modelos de 75M-125M parámetros (por ejemplo, GPT-2 small o SmolLM-135M), por lo que la comparativa cuantitativa queda limitada a los datos del propio modelo y a sus variantes de la familia.

## Limitaciones y advertencias

- Modelo educativo: la model card indica explícitamente que no es un asistente de propósito general, por lo que no debe usarse para tareas de producción fuera de generación de cuentos infantiles.
- Infraentrenamiento: solo se procesaron 38,86M de tokens frente a los 1.500M que estima el objetivo 20N (2,6 %), con lo que la calidad está muy por debajo de lo que permitiría la arquitectura.
- Repetición: la decodificación codiciosa produce bucles ("I will help you..." repetido), según los ejemplos publicados; la decodificación muestreada (T=0,8, top-k=50, top-p=0,95) mitiga parcialmente el problema.
- Coherencia limitada: dado el corpus y el alcance, las historias y el vocabulario son simples; no debe esperarse conocimiento factual, razonamiento complejo ni código.
- Sin entrenamiento de instrucciones: al ser la etapa de preentrenamiento, no responde de forma fiable a instrucciones ni sigue formatos de conversación.
- Idioma único: solo inglés (`en`).
- Alucinaciones: al ser un LM pequeño sobre historias sintéticas, no debe usarse como fuente de información factual.
- Sesgos: no hay análisis de sesgos publicado en la model card; el estimador es limitado al dominio de TinyStories.
- Licencia: Apache 2.0 permite uso comercial del modelo; el dataset CDLA-Sharing-1.0 y las condiciones de atribución deben revisarse si se redistribuyen datos o derivados.
- Yawn del tokenizer: la perplejidad de ~15,8 no es comparable con la de modelos que usan vocabularios de 32k o mayores.

## Enlaces

- Hugging Face: https://huggingface.co/yahya-ai10/tinystories-75m-llama
- Variante SFT: https://huggingface.co/yahya-ai10/tinystories-75m-sft-ar-en
- Variante reward model: https://huggingface.co/yahya-ai10/tinystories-75m-reward-ar-en
- Variante RLHF: https://huggingface.co/yahya-ai10/tinystories-75m-rlhf-ar-en
- Variante DPO: https://huggingface.co/yahya-ai10/tinystories-75m-dpo-ar-en
- Dataset: https://huggingface.co/datasets/roneneldan/TinyStories
