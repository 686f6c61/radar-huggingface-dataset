# SLM-Records/UniversalComputingResearch__Atom3.4m

## Resumen

Atom 3.4m es un modelo de lenguaje causal de 3,4 millones de parámetros desarrollado por Universal Computing Research y publicado en Hugging Face bajo el identificador `SLM-Records/UniversalComputingResearch__Atom3.4m`. Se trata de un modelo base entrenado desde cero con arquitectura decoder-only de 7 capas, hidden size de 192 y atención con grouped-query attention (3 cabezas de query y 1 de key-value), pensado como banco de pruebas para estudiar arquitecturas compactas, curricula de datos y pipelines de evaluación.

Su contexto es de 512 tokens y utiliza un tokenizador byte-level BPE propio de 4.096 tokens. El modelo se entrenó con aproximadamente 5.000 millones de tokens procedentes de una mezcla con currículo progresivo que combina texto web educativo, material matemático y contenido sintético tipo libro de texto. Su relevancia es metodológica: permite experimentar con configuraciones de entrenamiento y tokenización a coste computacional mínimo, no por su capacidad generativa.

Es un modelo sin instrucción ni alineamiento, con licencia Apache-2.0 y datos de benchmarks publicados con `lm-evaluation-harness` que sitúan su rendimiento en tareas de sentido común por debajo del 56 % de precisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con grouped-query attention, RoPE, RMSNorm y SwiGLU |
| Parámetros totales | 3.412.800 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible (el repo no publica versiones cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, con `custom_code` y tokenizador `GPT2TokenizerFast` |
| Capas | 7 |
| Hidden size | 192 |
| Cabezas de atención | 3 query / 1 key-value, head dimension 64 |
| Tamaño feed-forward | 480 |
| RoPE theta | 5000.0 |
| Vocabulario | 4.096 tokens (BPE byte-level propio) |
| Embeddings | Input y output atados (tied) |
| Tokens de entrenamiento | Aproximadamente 5.000 millones |

## Arquitectura y entrenamiento

Atom es un transformer causal decoder-only de 7 capas con hidden size 192, feed-forward de 480 y embeddings atados entre entrada y salida. La atención emplea grouped-query attention con 3 cabezas de query y una única cabeza de key-value (head dimension 64), codificación posicional mediante RoPE con theta 5000.0, normalización RMSNorm y una red feed-forward SwiGLU (gated SiLU). La implementación de atención es personalizada y combina GQA con XSE (etiqueta `xsa` en los metadatos). El tokenizador es un BPE byte-level entrenado específicamente para este corpus, con tokens de padding, inicio de secuencia, fin de secuencia, desconocido y fin de texto.

El entrenamiento se realizó desde cero sobre unos 5.000 millones de tokens con un currículo progresivo: el texto web general tenía más peso al principio y el material educativo, sintético y matemático ganó peso en fases posteriores. La mezcla aproximada agregada fue: `fineweb-edu` (39 %), `Ultra-FineWeb` en v1.4 inglés (31 %), `finemath-3plus` (12 %), `cosmopedia-v2` de `smollm-corpus` (12 %) y `UltraData-Math-L2-preview` (6 %). No se documenta en la información disponible el uso de RLHF, DPO ni ningún tipo de post-entrenamiento por alineamiento; se trata de un modelo estrictamente base.

## Capacidades

- Generación de texto autoregresiva en inglés con ventana de 512 tokens.
- Modelado de lenguaje y continuación de texto: adecuado para calcular perplejidad y comparar configuraciones de arquitectura.
- Razonamiento básico y sentido común de nivel muy elemental, limitado por su capacidad de 3,4 millones de parámetros.
- Generación de texto matemático elemental, favorecida por el 18 % de datos matemáticos en la mezcla de entrenamiento.
- No soporta tool calling ni function calling: no hay plantilla de chat ni fine-tuning de instrucciones documentado.
- No soporta agentes ni razonamiento multi-paso: es un modelo base sin alineamiento.
- Capacidades multilingües: solo inglés; no se reporta entrenamiento en otros idiomas.
- Capacidades especiales: ninguna documentada (sin modo de razonamiento, visión ni audio).

## Casos de uso

- Experimentos de arquitectura compacta: el modelo sirve como referencia reproducible de 3,4 millones de parámetros para medir el impacto de cambios en GQA, RoPE, RMSNorm o SwiGLU en tareas de modelado de lenguaje.
- Estudio de currículos de datos: al documentar una mezcla por fases con proporciones explícitas, permite comparar el efecto del orden de los datos (web frente a matemático y sintético) con coste de entrenamiento muy bajo.
- Evaluación de tokenizadores: su BPE byte-level propio de 4.096 tokens se puede contrastar con vocabularios más grandes para medir el compromiso entre tamaño de vocabulario, longitud efectiva de contexto y perplejidad.
- Validación de pipelines de evaluación: sirve para probar integraciones con `lm-evaluation-harness` y flujos de evaluación continua en un modelo que se ejecuta en CPU en segundos.
- Inferencia en entornos sin GPU: con 3,4 millones de parámetros y pesos en safetensors, se puede cargar y ejecutar en CPU o en dispositivos embebidos para pruebas de humo de servidores de inferencia (vLLM, TGI o llama.cpp tras conversión).
- Docencia e investigación formativa: útil para ilustrar el ciclo completo de entrenamiento, tokenización y evaluación de un LM desde cero, incluyendo la lectura de métricas como `acc_norm` en ARC, HellaSwag y PIQA.
- Generación de texto de relleno para pruebas de carga: por su tamaño mínimo se puede usar como sustituto en pruebas de latencia y throughput de infraestructura de serving sin consumir presupuesto de GPU.

## Benchmarks y rendimiento

Evaluación con EleutherAI `lm-evaluation-harness`:

| Tarea | Métrica | Resultado |
|---|---|---:|
| ARC-Easy | `acc_norm` | 33,08 % |
| ARC-Challenge | `acc_norm` | 21,76 % |
| HellaSwag | `acc_norm` | 27,65 % |
| PIQA | `acc_norm` | 55,71 % |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estas mismas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (3,4 millones de parámetros a 4 bytes por parámetro, unos 13,6 MB de pesos) más la caché KV, despreciable para 512 tokens de contexto.
- GPU recomendadas: no necesita GPU; funciona en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU moderna con tiempos de generación muy bajos.
- Cabe ampliamente en GPU consumer, incluso en iGPU y en dispositivos con menos de 1 GB de memoria.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `custom_code`); conversión a GGUF para llama.cpp u Ollama; integración en vLLM o TGI para pruebas de serving.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Benchmarks publicados |
|---|---:|---:|---|---|---|
| Atom 3.4m (este modelo) | 3.412.800 | 512 | Apache-2.0 | Inglés | ARC-E, ARC-C, HellaSwag, PIQA |
| Modelos tipo SmolLM (135M+) | Desde 135 millones | 2.048 o superior | Apache-2.0 en algunas variantes | Inglés y multilingüe | Habitualmente sí |
| Otros LMs de investigación sub-10M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables del mismo orden de magnitud (3,4 millones de parámetros); las alternativas prácticas más cercanas son modelos de décimas de miles de millones de parámetros, con contextos más largos y resultados de evaluación superiores.

## Limitaciones y advertencias

- Capacidad muy limitada: 3,4 millones de parámetros producen coherencia baja, recuperación de conocimiento pobre y razonamiento muy restringido; los benchmarks publicados (ARC-Challenge 21,76 %, HellaSwag 27,65 %) confirman un rendimiento bajo.
- Contexto de solo 512 tokens: no apto para documentos largos, conversaciones multi-turno extensas ni tareas de resumen sobre textos grandes.
- Solo inglés: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- No es un modelo instruido: no sigue instrucciones de asistente ni formato de chat; no debe usarse como base de un chatbot sin un post-entrenamiento completo.
- Riesgo de alucinación alto: al ser un modelo base de tamaño mínimo, tenderá a generar texto plausible pero incorrecto; no debe usarse para contenido factual ni decisiones de alto impacto.
- Sesgos y contenido indeseado: puede reproducir sesgos, errores o patrones presentes en los corpus web y sintéticos de entrenamiento. No ha recibido entrenamiento específico de seguridad.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución y sin garantías; conviene revisar también las licencias de los datasets de entrenamiento citados (`fineweb-edu`, `Ultra-FineWeb`, `finemath`, `smollm-corpus`, `UltraData-Math`) si se derivan productos.
- Requiere `trust_remote_code=True` para cargar la implementación de atención personalizada, lo que implica ejecutar código del autor en el entorno de inferencia.
- No apto para producción en tareas de razonamiento, matemáticas complejas, generación de código fiable o atención al cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/UniversalComputingResearch__Atom3.4m
- Dataset `HuggingFaceFW/fineweb-edu`: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset `openbmb/Ultra-FineWeb`: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset `HuggingFaceTB/finemath`: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset `HuggingFaceTB/smollm-corpus`: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset `openbmb/UltraData-Math`: https://huggingface.co/datasets/openbmb/UltraData-Math
- Herramienta de evaluación EleutherAI `lm-evaluation-harness`: https://github.com/EleutherAI/lm-evaluation-harness
