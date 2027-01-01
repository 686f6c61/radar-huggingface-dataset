# SLM-Records/DedeProGames__DynamicMind-MoE

## Resumen

DynamicMind-MoE es un modelo de lenguaje de tipo decoder-only con arquitectura de mezcla de expertos (MoE) dispersa, desarrollado por SLM-Records (upcycling de DedeProGames/DynamicMind-Mini). Cuenta con 30,2 millones de parametros totales pero solo activa 8,9 millones por token, lo que mantiene un coste de inferencia equivalente al de un modelo denso pequeno mientras triplica la capacidad total de parametros.

El modelo se inicializo mediante sparse upcycling del modelo denso DynamicMind-Mini, reemplazando cada MLP por un experto compartido (siempre activo) mas 14 expertos enrutados por capa, de los que el router selecciona los dos principales. Se entreno sobre una mezcla de FineWeb-Edu, SmolLM-Corpus y FineMath, con un tokenizador BPE byte-level de 8.192 tokens con tokenizacion consciente de digitos, y una ventana de contexto de 1.024 tokens.

Resulta relevante por ser un experimento de referencia sobre como la sparse MoE con upcycling de un modelo denso de ~9M parametros aumenta el rendimiento (consigue metricas superiores al modelo base denso, con ganancia de +44 Elo en el benchmark BananaMind Base Bench 1.1) sin incrementar el coste de inferencia. Es un caso practico de under 10M parametros activos, adecuado para investigacion en eficiencia y despliegue en hardware muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE Llama-style decoder |
| Parametros totales | 30.150.912 |
| Parametros activos | 8.917.248 (2 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16/float16; repo 0,1 GB, no se detalla cuantizacion) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura: 9 capas, hidden size 256, 14 expertos enrutados y 1 compartido por capa, expert intermediate size 256, 8 cabezas de atencion, 2 cabezas KV, vocabulario de 8.192 tokens, embeddings atados (input/output), codigo custom que requiere `trust_remote_code=True`.

## Arquitectura y entrenamiento

DynamicMind-MoE es un decoder Llama-style con 9 bloques en los que el MLP denso se sustituye por una mezcla de expertos: un experto compartido siempre activo mas 14 expertos enrutados, de los cuales el router selecciona el top-2 por token. El ruteo es por token y por capa (los 9 routers son independientes). El equilibrio de carga usa un sesgo auxiliar libre de perdida (estilo DeepSeek-V3): un sesgo por experto guia la seleccion hacia expertos infrautilizados mientras los pesos de combinacion provienen de un softmax sin sesgo, de modo que el equilibrado no interfiere en el gradiente.

La inicializacion es sparse upcycling del modelo denso DynamicMind-Mini: embeddings, atencion y normalizacion se transfirieron 1:1, y el MLP denso (intermediate size 768) se dividio en tres segmentos de 256 (aprovechando que `down_proj` suma sobre el eje intermedio), sembrando cada experto con un segmento mas ruido pequeno para romper la simetria del router. El entrenamiento consumio 10.008.133.632 tokens en 8.484 pasos de optimizador (secuencia 1.024, 1.179.648 tokens por paso), con AdamW (betas 0,9/0,95), weight decay 0,1, clipping de gradiente 1,0, learning rate pico 1e-4 con decaimiento coseno tras 200 pasos de warmup y semilla 1337. Se realizo en una RTX 3060 de 12 GB durante 39,5 horas. Mezcla de datos: FineWeb-Edu `sample-10BT` 50,0 %, Cosmopedia-v2 27,8 %, FineMath-4plus 22,2 %. No se documenta RLHF ni DPO: es un modelo base.

Tokenizer: mismo tokenizador digit-aware BPE byte-level de 8.192 tokens que DynamicMind-Mini, con los digitos 1-9 (IDs 9-17) y 0 (ID 18) como tokens separados para evitar que los numeros se colapsen en tokens grandes.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin instruccion).
- Razonamiento logico y conocimiento del mundo a escala muy reducida.
- Sentido comun y finalizacion de lenguaje.
- Seguimiento de contexto dentro de ventanas de 1.024 tokens.
- Tareas cuantitativas basicas y completado de codigo (rendimiento bajo, segun el benchmark).
- No dispone de tool calling, function calling, modo agente ni multi-step reasoning documentados.
- No soporta vision ni audio.
- Capacidad multilingue: solo ingles.
- Ruteo MoE por token y por capa con equilibrio de carga sin perdida auxiliar.

## Casos de uso

- Investigacion en sparse MoE y upcycling: reproduce la conversion de un modelo denso (~9M activos) a una MoE de 30,2M con 8,9M activos, manteniendo el coste de inferencia, como base para estudiar enrutado y equilibrado de expertos.
- Despliegue en CPU/GPU de gama baja: con 8,9M parametros activos y 0,1 GB de checkpoint en bfloat16, cabe en cualquier portatil o incluso en entornos embebidos para prototipado de generacion de texto.
- Finalizacion de prompts y autocompletado en ingles: el modelo obtiene su mejor categoria en language completion (38/50, Elo 1.115), por lo que puede usarse como linea base de autocompletado de frases cortas.
- Estudio de tokenizacion digit-aware: permite evaluar si mantener los digitos como tokens separados mejora tareas numericas en modelos de este tamano.
- Benchmark y comparacion de metodologias: utilizado con BananaMind Base Bench 1.1 para comparar MoE sparse frente a modelo denso de mismo coste activo.
- Fine-tuning ligero como base de investigacion: al ser un modelo base con licencia Apache 2.0, sirve para experimentos de SFT/adaptacion en dominios concretos de ingles con ventanas cortas de 1.024 tokens.

## Benchmarks y rendimiento

Resultados autoinformados con el script oficial BananaMind Base Bench 1.1, todos medidos con el mismo runner, dtype (bfloat16) y GPU.

| Modelo | Parametros totales | Parametros activos | Overall Elo |
|---|---:|---:|---:|
| BananaMind-2-Medium | 55,9M | 55,9M | 1.037 |
| GPT-2 | 124M | 124M | 990 |
| BananaMind-2-Nano | 12,1M | 12,1M | 915 |
| **DynamicMind-MoE** | **30,2M** | **8,9M** | **912** |
| Pythia-14m-deduped | 14M | 14M | 909 |
| BananaMind-2-MoE | 26,1M | no disponible | 903 |
| DynamicMind-Mini | 8,9M | 8,9M | 868 |

Desglose detallado de DynamicMind-MoE:

| Categoria | Aprobados | Elo |
|---|---:|---:|
| Overall | 137 / 350 | 912 |
| Language completion | 38 / 50 | 1.115 |
| Logical reasoning | 17 / 50 | 970 |
| World knowledge | 25 / 50 | 951 |
| Commonsense | 23 / 50 | 923 |
| Context tracking | 15 / 50 | 843 |
| Quantitative | 11 / 50 | 822 |
| Code completion | 8 / 50 | 793 |

Frente al denso DynamicMind-Mini, la MoE gana +44 Elo global con el mismo coste de inferencia y mejora en seis de siete categorias; la excepcion es quantitative (822 frente a 837), pese a que FineMath represento el 22 % del corpus. El autor advierte que las puntuaciones son autoevaluadas y que las comparaciones entre tokenizadores distintos (por ejemplo frente al vocabulario de 50k de GPT-2) arrastran un efecto residual del tokenizador.

## Requisitos de hardware

- VRAM para inferencia: con 30,2M parametros totales en bfloat16 (2 bytes) el checkpoint ocupa ~60 MB, por debajo de 1 GB de VRAM junto con activaciones y KV cache; en float32 ~120 MB. No hay datos publicados de cuantizacion (GGUF, int8, int4).
- GPU objetivo: el entrenamiento se realizo en una unica RTX 3060 de 12 GB en 39,5 horas; para inferencia cabe en cualquier GPU consumer, incluida integrada y entornos con muy poca VRAM.
- Cabe sin problema en GPU consumer (RTX 3060, RTX 4090, RTX 20xx y anteriores) y en CPU para prototipado.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (es la unica ruta documentada por el autor). No se documentan conversiones a vLLM, llama.cpp, Ollama ni TGI, y al usar codigo custom requeriria portar la arquitectura MoE para esos frameworks.
- Latencia y throughput: no disponibles como cifras publicadas. El coste por token es equivalente al del denso DynamicMind-Mini (8,9M parametros activos), con 1.024 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Overall Elo (BananaMind Base Bench 1.1) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| DynamicMind-MoE | 30,2M | 8,9M | 1.024 | 912 | apache-2.0 | Hugging Face |
| DynamicMind-Mini | 8,9M | 8,9M | no disponible | 868 | no disponible | Hugging Face |
| BananaMind-2-Nano | 12,1M | 12,1M | no disponible | 915 | no disponible | Hugging Face |
| BananaMind-2-MoE | 26,1M | no disponible | no disponible | 903 | no disponible | Hugging Face |
| Pythia-14m-deduped | 14M | 14M | no disponible | 909 | no disponible | Hugging Face |
| GPT-2 | 124M | 124M | 1.024 | 990 | no disponible | Hugging Face |

La comparativa muestra que DynamicMind-MoE, con 8,9M parametros activos, queda cerca de BananaMind-2-Nano y Pythia-14m-deduped y por encima de BananaMind-2-MoE y de su modelo denso de origen, con una fraccion del coste de inferencia de modelos densos mayores como GPT-2.

## Limitaciones y advertencias

- Es un modelo base, no afinado para instrucciones ni dialogo; no responde a formatos de chat ni soporta tool calling.
- Ventana de contexto muy corta (1.024 tokens), lo que limita tareas que requieran memoria larga, resumen de documentos extensos o agentes.
- Solo ingles; no se evalua ni garantiza rendimiento en otros idiomas.
- Con 8,9M parametros activos, la calidad global es limitada (137/350 aciertos en el benchmark de referencia) y las categorias de codigo (Elo 793) y cuantitativa (822) son debiles.
- Riesgo de alucinacion elevado por el reducido tamano y el conocimiento del mundo limitado.
- Las puntuaciones de benchmark son autoinformadas y pueden variar segun la revision del benchmark, la version de Transformers, el dtype, el hardware y los ajustes de generacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo custom del autor; revisar el codigo antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion y sin restricciones relevantes de redistribucion.
- No se documentan conversiones a formatos GGUF ni cuantizaciones, ni datos de latencia o throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/DedeProGames__DynamicMind-MoE
- Modelo base denso original: https://huggingface.co/DedeProGames/DynamicMind-Mini
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Benchmark BananaMind Base Bench 1.1: https://huggingface.co/datasets/BananaMind/BananaMind-Base-Bench-1.1
