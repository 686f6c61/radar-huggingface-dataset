# SLM-Records/AxiomicLabs__GPT-S-1.4M

## Resumen

GPT-S-1.4M es un modelo de lenguaje base de primera generacion dentro de la familia GPT-S de AxiomicLabs, publicado en el Hub bajo el identificador `SLM-Records/AxiomicLabs__GPT-S-1.4M`. Con apenas 1.426.176 parametros, esta disenado como una implementacion de referencia de la arquitectura T-X3, una variante propia de transformer decoder-only que incorpora Exclusive Grouped-query Attention (XGQA), RoPE, RMSNorm y SwiGLU.

El modelo se ha entrenado desde cero con 6.000 millones de tokens de texto ingles, combinando corpus educativos y web de alta calidad como FineWeb-Edu, Cosmopedia v2 (via smollm-corpus), FineWeb-HQ y dos slices de Ultra-FineWeb. Utiliza un tokenizador propio de 4.096 entradas y una ventana de contexto de 384 tokens.

Su relevancia es fundamentalmente experimental y didactica: sirve para validar arquitecturas y tokenizadores personalizados a escala minima, estudiar el comportamiento de modelos sub-2M en tareas de scoring multiple-choice y comparar recetas de entrenamiento (WSD, AdamW, bfloat16) con muy bajo coste computacional. No esta orientado a uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (T-X3) con Exclusive Grouped-query Attention (XGQA), RoPE y SwiGLU |
| Parametros totales | 1.426.176 (1,4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el entrenamiento uso bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

Configuracion detallada: `vocab_size=4096`, `hidden_size=128`, `num_layers=5`, `num_heads=4`, `num_kv_heads=2`, `head_dim=32`, `intermediate=341`, `block_size=384`, `rope_theta=2500`. Embeddings con pesos atados (weight tying).

## Arquitectura y entrenamiento

El modelo sigue un diseno decoder-only puro con 5 capas, 4 cabezas de consulta y 2 cabezas KV por capa (XGQA, una variante propia de grouped-query attention), dimension de cabeza 32 y dimension oculta 128. El bloque feed-forward usa SwiGLU con dimension intermedia 341. La codificacion posicional es RoPE con theta 2.500, la normalizacion es RMSNorm y la capa de embeddings esta atada a la proyeccion de salida. El codigo de la arquitectura es personalizado, por lo que el Hub requiere cargar con `trust_remote_code=True`.

El entrenamiento se realizo desde cero durante 6.000 millones de tokens en ingles, con esta mezcla: FineWeb-Edu (15%), Cosmopedia v2 de smollm-corpus (30%), FineWeb-HQ (20%), Ultra-FineWeb QA L3 en ingles (20%) y Ultra-FineWeb multi-style L3 en ingles (15%). Se optimizo con AdamW (betas 0,9/0,95), weight decay 0,01, learning rate pico 3,5e-3, schedule warmup-stable-decay con 2.000 pasos de warmup y arranque de la decaida al 80% del run, batch total de 294.912 tokens (microbatch 256 x 384 x 3 pasos de acumulacion), recorte de gradiente 1,0 y autocast en bfloat16. No se documenta RLHF ni DPO; es un modelo base sin ajuste de instrucciones.

## Capacidades

- Generacion de texto en ingles como modelo base autoregresivo (continuacion de prompts, no chat).
- Evaluacion zero-shot de tareas multiple-choice por scoring de log-probabilidades (asi se reportan los benchmarks).
- Captura de patrones morfosintacticos basicos y estilo educativo/web en secuencias cortas de hasta 384 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo "think" ni etiquetas think, ni de capacidades de vision o audio.

## Casos de uso

- Investigacion educativa sobre arquitecturas transformer minimas: validar el diseno T-X3 (XGQA, RoPE, SwiGLU) y el tokenizador de 4K entradas antes de escalar a modelos mayores, con coste de entrenamiento minimo.
- Comparativa de tokenizadores personalizados: medir como afecta un vocabulario de 4.096 piezas a la compresion y a la calidad en corpus ingleses educativos, usando el modelo como banco de pruebas controlado.
- Prototipado de pipelines de evaluacion zero-shot: ejercitar frameworks de scoring multiple-choice (HellaSwag, ARC, PIQA) con un modelo de 1,4M antes de ejecutarlos sobre checkpoints mayores.
- Estudio de recetas de entrenamiento (WSD, AdamW con betas 0,9/0,95, bfloat16, batch 294.912 tokens) en runs de bajo presupuesto para analizar estabilidad y perdida.
- Demostraciones de inferencia en CPU y en dispositivos de muy baja capacidad: el checkpoint cabe holgadamente en memoria de cualquier Raspberry Pi o portatil, util para talleres y docencia.
- Generacion de continuaciones cortas de texto educativo en dominios de estilo textbook (maximo 384 tokens) para analizar cualitativamente el efecto de la mezcla de corpus de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor (zero-shot multiple-choice scoring; precision normalizada cuando esta disponible):

| Benchmark | GPT-S-1.4M |
|---|---:|
| HellaSwag | 26,89% |
| ARC-Easy | 31,57% |
| ARC-Challenge | 21,93% |
| ARC Average | 26,75% |
| PIQA | 55,17% |
| ArithMark 2 | 25,16% |

El autor referencia el Open SLM Leaderboard para comparaciones adicionales, pero no se han incluido en la informacion disponible resultados de otros modelos en esta ficha. No se han publicado datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 3 MB para 1,426M parametros; en float32, unos 5,7 MB. La cache KV con contexto 384 y 5 capas x 2 cabezas KV x 32 dimension es tambien despreciable (decenas de KB).
- GPU recomendadas: cualquier GPU, incluidas iGPU; el modelo es usable en CPU sin ninguna penalizacion relevante.
- Cabe en consumer GPU y en microcontroladores de gama alta; tambien ejecuta en CPU (por ejemplo, un portatil o un Raspberry Pi).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via oficial documentada. La arquitectura es personalizada, por lo que vLLM, llama.cpp, Ollama o TGI no son compatibles salvo porting manual; la cuantizacion no esta documentada.
- Latencia y throughput: no disponibles publicados. Por el tamano (1,4M), se espera una generacion de milisegundos por token en CPU moderna, aunque no hay medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---:|---|---|---|
| GPT-S-1.4M | 1,4M | 384 | Apache 2.0 | en | Modelo base, arquitectura T-X3/XGQA propia, benchmarks zero-shot publicados |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion de benchmarks o fichas comparables de otros modelos de este rango (sub-2M) para una comparativa cuantitativa. El autor recomienda consultar el Open SLM Leaderboard para alternativas.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no seguira ordenes ni mantendra conversaciones en formato chat.
- Capacidad factual muy limitada por el tamano (1,4M de parametros) y alto riesgo de alucinacion en cualquier pregunta factual.
- Ventana de contexto de solo 384 tokens: inadecuado para documentos largos, historial de conversacion o razonamiento multi-paso.
- Solo entrenado en ingles; cualquier produccion en otro idioma tendra un rendimiento muy pobre.
- Los benchmarks muestran resultados cercanos al azar en tareas de razonamiento (ARC-Challenge 21,93%) y aritmetica (ArithMark 2 25,16%); no es apto para aplicaciones que requieran precision.
- La arquitectura es personalizada (`custom_code`), por lo que la carga requiere `trust_remote_code=True` y existe una dependencia del codigo del autor; auditar antes de usarlo en entornos cerrados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no tiene calidad suficiente para aplicaciones comerciales reales.
- El repositorio tiene un tamano de 0,0 GB reportado y 0 descargas/0 likes en el Hub: no hay comunidad ni mantenimiento documentado.
- No se documentan sesgos especificos, aunque al entrenarse sobre web en ingles heredara los sesgos del corpus (FineWeb, Cosmopedia, Ultra-FineWeb).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/AxiomicLabs__GPT-S-1.4M
- Modelo original del autor (referenciado en la model card): https://huggingface.co/AxiomicLabs/GPT-S-1.4M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
