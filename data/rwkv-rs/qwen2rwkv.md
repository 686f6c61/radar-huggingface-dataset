# rwkv-rs/qwen2rwkv

## Resumen

Qwen2RWKV es una familia de checkpoints convertidos a partir de los modelos Qwen3.5 (2B denso, 27B denso y 35B-A3B MoE), publicada por el proyecto rwkv-rs. La conversion sustituye una de cada cuatro capas de atencion completa GQA por una capa TimeMix hibrida que combina una ventana deslizante acotada (Bounded-SWA con W=1024 y 4 tokens sink) con un mecanismo RWKV-7 de campo lejano, lo que convierte al modelo en un hibrido de atencion lineal con coste O(n) en computo y O(1) en memoria de estado durante la generacion.

El objetivo es doble: por un lado, reducir el coste de inferencia en contextos largos manteniendo practicamente intacta la calidad del modelo original; por otro, demostrar un pipeline de conversion automatica (any2rwkv) que no requiere reentrenamiento ni adaptadores LoRA. Las capas Gated DeltaNet nativas, los bloques MLP y MoE, las RMSNorm, los embeddings y el `lm_head` se conservan bit a bit, de modo que la mayor parte del conocimiento del modelo base permanece inalterada.

La relevancia actual estriba en que ofrece una via de migracion de transformers densos y MoE hacia arquitecturas hibridas de estado constante sin degradar de forma apreciable los benchmarks: la caida maxima observada es de 4,04 puntos porcentuales en el peor caso (MATH-500 del 27B) y la media macro se mueve entre +0,71 y -1,05 puntos. El repositorio ocupa 129,2 GB e incluye las tres variantes, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Qwen3.5 con capas GQA sustituidas por Bounded-SWA (W=1024, Sink=4) + RWKV-7 TimeMix, AGQA Pre-RoPE rank=64 |
| Parametros totales | 1.914.732.448 (variante 2B segun safetensors); variantes 27B y 35B-A3B en subcarpetas |
| Parametros activos | No disponible de forma explicita; la variante 35B-A3B es MoE (A3B sugiere ~3B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3.5, no declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura parte de los modelos Qwen3.5, que combinan capas Gated DeltaNet (atencion lineal con estado recurrente) con capas de atencion completa GQA en una proporcion de 3 a 1. La conversion reemplaza precisamente esas capas GQA (1 de cada 4) por una capa TimeMix hibrida que suma una ventana deslizante acotada de 1024 tokens con 4 tokens sink y un mecanismo RWKV-7 de campo lejano. Ademas, se incorpora AGQA original de AWS con Pre-RoPE, rango 64, activacion SiLU e inicializacion a cero de la matriz W2. Todo lo demas (capas GDN, MLPs, bloques Sparse MoE Cmix, RMSNorm, embeddings y `lm_head`) permanece congelado bit a bit, sin adaptadores LoRA.

El proceso de conversion, realizado con rwkv-rs/any2rwkv (commit 1dc8bb1), se ejecuta sobre 8 GPU PRO 6000 y emplea un numero reducido de pasos de ajuste para alinear las nuevas capas: 200+200 pasos para el 2B (13 min 11 s), 50+35 pasos para el 27B (37 min 50 s) y 100+100 pasos para el 35B-A3B (30 min 28 s). Los valores de divergencia KL frente al modelo original son 0,0633 (2B), 0,1991 (27B) y 0,1101 (35B-A3B) sobre 4096 tokens, y el Recall@1024 es 1,00 en las tres variantes, lo que indica que la ventana acotada recupera correctamente el contexto reciente. No se documenta el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset, ya que la conversion no reentrena.

## Capacidades

- Generacion de texto y razonamiento en modo no-thinking (los benchmarks se evaluan con `enable_thinking=False`).
- Razonamiento matematico y resolucion de problemas tipo GSM8K y MATH-500, con rendimiento proximo al modelo base.
- Generacion de codigo (HumanEval, MBPP), con mejora notable en el 2B convertido (+6,10 pp en HumanEval).
- Inferencia con coste O(n) en computo y O(1) en memoria de estado, adecuada para secuencias largas.
- Recuperacion de contexto reciente garantizada por la ventana Bounded-SWA (Recall@1024 = 1,00).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque heredado potencialmente del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion proporcionada.
- Capacidades multilingues: no declaradas; dependen del modelo base Qwen3.5.
- Modo thinking: la model card menciona `enable_thinking=False` en la evaluacion, lo que sugiere que el modelo base dispone de modo thinking, aunque la conversion se valida solo en modo no-thinking.

## Casos de uso

- Procesamiento de documentos largos con memoria acotada: la naturaleza O(1) en estado permite procesar flujos de texto extensos sin que el coste de atencion crezca con la longitud, manteniendo recall perfecto sobre los ultimos 1024 tokens.
- Generacion de codigo en produccion: la variante 2B convertida mejora HumanEval de 46,95% a 53,05%, lo que la hace atractiva para autocompletado y generacion de funciones en entornos con recursos limitados.
- Razonamiento matematico asistido: el 27B convertido mantiene GSM8K en 86,35% y MATH-500 en 85,40%, util para tutoria o resolucion de problemas paso a paso con coste de inferencia menor.
- Despliegue en GPU de consumo: la variante 2B (1.914 millones de parametros) cabe en tarjetas consumer con cuantizacion, aunque no se documentan formatos GGUF; requeriria conversion adicional.
- Servicio de chat multi-turno con contexto moderado: la ventana Bounded-SWA de 1024 tokens con 4 sinks garantiza coherencia conversacional reciente con coste de memoria constante.
- Evaluacion e investigacion en arquitecturas hibridas: sirve como referencia para estudiar el impacto de sustituir atencion completa por RWKV-7 en modelos densos y MoE, con metricas de divergencia KL y benchmarks publicados.
- Sustitucion de modelos Qwen3.5 en pipelines existentes: al conservar embeddings, `lm_head` y la mayor parte de los pesos, la migracion requiere solo cargar la clase `Qwen35RWKVForCausalLM` y aplicar precision mixta.

## Benchmarks y rendimiento

Resultados de `lm-eval 0.4.13` sobre 28.557 preguntas, comparando modelo original y convertido.

Variante 2B (densa):

| Benchmark | Preguntas | Original | Convertido | Delta (pp) |
|---|---:|---:|---:|---:|
| MMLU | 14.042 | 59,33% | 59,23% | -0,10 |
| MMLU-Pro | 12.032 | 31,30% | 31,23% | -0,07 |
| GSM8K | 1.319 | 68,69% | 68,61% | -0,08 |
| MATH-500 | 500 | 60,20% | 58,00% | -2,20 |
| HumanEval | 164 | 46,95% | 53,05% | +6,10 |
| MBPP | 500 | 42,80% | 43,40% | +0,60 |
| Media macro | 28.557 | 51,54% | 52,25% | +0,71 |

Variante 27B (densa):

| Benchmark | Preguntas | Original | Convertido | Delta (pp) |
|---|---:|---:|---:|---:|
| MMLU | 14.042 | 84,43% | 84,60% | +0,17 |
| MMLU-Pro | 12.032 | 65,95% | 66,01% | +0,06 |
| GSM8K | 1.319 | 85,97% | 86,35% | +0,38 |
| MATH-500 | 500 | 89,00% | 85,40% | -3,60 |
| HumanEval | 164 | 97,56% | 96,34% | -1,22 |
| MBPP | 500 | 82,40% | 81,80% | -0,60 |
| Media macro | 28.557 | 84,22% | 83,42% | -0,80 |

Variante 35B-A3B (MoE):

| Benchmark | Preguntas | Original | Convertido | Delta (pp) |
|---|---:|---:|---:|---:|
| MMLU | 14.042 | 82,82% | 82,72% | -0,10 |
| MMLU-Pro | 12.032 | 62,09% | 61,87% | -0,22 |
| GSM8K | 1.319 | 85,67% | 85,29% | -0,38 |
| MATH-500 | 500 | 89,20% | 86,60% | -2,60 |
| HumanEval | 164 | 92,68% | 92,07% | -0,61 |
| MBPP | 500 | 80,40% | 78,00% | -2,40 |
| Media macro | 28.557 | 82,14% | 81,09% | -1,05 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, la variante 2B tiene 1.914 millones de parametros, lo que en FP16 supone unos 3,8 GB de pesos; el 27B y el 35B-A3B requieren mucha mas memoria y no se documentan cifras.
- GPU recomendadas: la conversion se realizo sobre 8 GPU PRO 6000; para inferencia no se especifican modelos concretos.
- GPU de consumo: el 2B podria caber en tarjetas consumer con cuantizacion, pero no se documentan formatos GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: la model card solo documenta carga via `transformers` con `Qwen35RWKVForCausalLM`, `apply_mixed_precision` y `device_map="auto"`, usando el paquete `any2rwkv` con `transformers-rwkv` y FlashRWKV2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2RWKV (2B) | 1.914 M | No disponible | Apache 2.0 | Hugging Face (rwkv-rs) | Hibrido RWKV-7, O(1) estado |
| Qwen3.5-2B original | ~2B | No disponible | Apache 2.0 | Hugging Face (Qwen) | Transformer denso, atencion GQA |
| Qwen3.5-27B original | ~27B | No disponible | Apache 2.0 | Hugging Face (Qwen) | Transformer denso |
| Qwen3.5-35B-A3B original | ~35B (MoE) | No disponible | Apache 2.0 | Hugging Face (Qwen) | MoE con ~3B activos |

La comparativa directa con otros modelos hibridos RWKV-7 o con alternativas de atencion lineal no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion no reentrena: la calidad depende enteramente del modelo base Qwen3.5 y de los pocos pasos de ajuste de las capas nuevas.
- Caida de rendimiento en matematicas: MATH-500 baja entre 2,20 y 3,60 pp en las tres variantes, y MBPP cae hasta 2,40 pp en el MoE.
- Divergencia KL no nula (0,0633 a 0,1991) indica que la distribucion de salida no es identica a la del original.
- El modo thinking no se valida en los benchmarks (se evalua con `enable_thinking=False`); su comportamiento en modo thinking es incierto.
- Idiomas soportados no declarados; el rendimiento multilingue no esta verificado.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan del modelo base.
- El repositorio ocupa 129,2 GB y solo registra 27 descargas, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/rwkv-rs/qwen2rwkv
- Repositorio any2rwkv: https://github.com/rwkv-rs/any2rwkv
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Modelo base Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
