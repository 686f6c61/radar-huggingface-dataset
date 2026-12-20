# tahamajs/qwen-2.5-0.5b-fusion-attn-wikitext2

## Resumen

`qwen-2.5-0.5b-fusion-attn-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs) ha sustituido 18 de las 24 capas de atencion del decoder por el operador `fusion_attn` (`FUSIONATTN`), una atencion hibrida con gating por bloques procedente de la libreria NeuralOps. Las 6 capas restantes conservan la atencion GQA original de Qwen2 como anclas de recuperacion global, configurando una topologia hibrida 3:1. Tras la cirugia, el modelo se sometio a una destilacion de conocimiento en dos etapas sobre WikiText-2 para recuperar la representacion interna del profesor.

El interes de este modelo no es su rendimiento final, sino que documenta de forma transparente el coste de reemplazar atencion softmax completa por atencion subcuadratica en un modelo causal de 0.5B: la perplejidad pasa de 15.38 (profesor) a 176.122,80 tras la cirugia y se recupera parcialmente hasta 6.215,12 tras la destilacion, es decir, un 96,47 % de reduccion relativa pero aun muy lejos del baseline. Es, por tanto, una pieza de investigacion sobre eficiencia de atencion y no un modelo listo para produccion.

El modelo tiene 535.963.552 parametros en pesos (494M en el backbone base), se distribuye en safetensors en FP16 (1022,33 MB) mas un adaptador, y usa licencia MIT. La libreria de carga es `neuralops`, no `transformers`, lo que condiciona su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: 18/24 capas con `fusion_attn` (atencion dispersa con gating por bloques) y 6/24 capas con GQA softmax nativa de Qwen2 |
| Parametros totales | 535.963.552 (metadatos del Hub); backbone base 494M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a secuencia 512; el operador usa atencion densa para N <= 128 y dispersa por bloques para secuencias largas) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | ingles (etiqueta `language: en` en la model card; los metadatos del Hub no listan idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors, FP16 completo (1022,33 MB) mas adaptador |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimension de modelo D=896, 14 cabezas de consulta, 2 cabezas KV, dimension por cabeza d_h=64, RoPE con theta=1.000.000). Sobre esa base se aplica una "cirugia de atencion" determinista con ratio `hybrid_3_1`: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] se envuelven en `QwenAttentionAdapter` y usan `fusion_attn`, mientras que las capas [3, 7, 11, 15, 19, 23] mantienen la atencion GQA softmax preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y una unica `o_proj` sin duplicar. El operador `fusion_attn` tiene dos rutas de ejecucion: atencion densa cuando la secuencia es corta (N <= 128) o en atencion cruzada, y atencion dispersa con gating por bloques cuando la secuencia es larga. El despacho de kernels es de tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consistio en una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de cache offline de representaciones de NeuralOps (0 MB de VRAM del profesor). La etapa 1 (30 % del presupuesto, 136 pasos) congela embeddings, MLPs y `lm_head` y solo entrena modulos de atencion y layer norms, con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0) y una perdida de alineacion por capa de MSE mas 0.25 por (1 - coseno). La etapa 2 (70 % del presupuesto, 323 pasos) hace destilacion de representacion de extremo a extremo con lr=6.0e-5 y un peso de 0.50 en el termino coseno.

## Capacidades

- Generacion de texto autoregresiva causal, heredada del backbone Qwen2.5-0.5B.
- Soporte de atencion causal con Grouped-Query Attention en las capas ancla y manejo de GQA en el adaptador de las capas transplantadas.
- RoPE gestionado por el adaptador (theta=1.000.000).
- Capacidad de operar con atencion densa en secuencias cortas (N <= 128) y dispersa por bloques en secuencias largas.
- Multilingue: limitado al ingles segun la model card; el resto de idiomas del backbone original no estan verificados tras la cirugia.
- Tool calling, function calling, modo thinking, vision y audio: no disponibles; el modelo no documenta ninguna de estas capacidades.
- Uso conversacional: la etiqueta `conversational` aparece en los tags del Hub, pero la model card no documenta plantilla de chat ni evaluacion conversacional.

## Casos de uso

- Investigacion en eficiencia de atencion: sirve como referencia reproducible del coste de sustituir atencion softmax por un operador subcuadratico en un modelo causal pequeno, comparando perplejidad antes y despues de la destilacion.
- Estudio de topologias hibridas: permite analizar el efecto de distintas proporciones de capas dispersas frente a capas ancla GQA (aqui 3:1) sobre la recuperacion de representaciones.
- Experimentos de destilacion de representaciones: el protocolo de dos etapas con cache offline de representaciones es reutilizable en entornos con una sola GPU de 24 GB.
- Evaluacion de la libreria NeuralOps: el checkpoint valida el despacho de kernels CUDA/Triton/PyTorch y el adaptador `QwenAttentionAdapter` sobre un backbone Qwen2 real.
- Linea base negativa en benchmarks de perplejidad: util para contrastar cuanto se degrada un modelo de 0.5B al reemplazar la mayoria de sus capas de atencion sin un reentrenamiento completo.
- Prototipado de atencion dispersa por bloques con gating: el codigo del operador (`neuralops/layers/hybrid/fusion_attn.py`) puede integrarse en otros backbones para pruebas de concepto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, campo `verified: false`), medidos sobre la particion de validacion de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, batch_size=8 y grad_accum=4 en una RTX 3090 de 24 GB.

| Modelo / etapa | Perplejidad WikiText-2 | Notas |
|---|---:|---|
| Profesor `Qwen/Qwen2.5-0.5B` | 15,38 | Referencia GQA softmax causal |
| Estudiante tras cirugia (zero-shot) | 176.122,80 | Inmediatamente despues del transplante de 18/24 capas |
| Estudiante tras destilacion (post-KD) | 6.215,12 | Tras destilacion de representacion en dos etapas |
| Delta absoluto | -169.907,68 | Cambio de perplejidad logrado por la destilacion |
| Reduccion relativa | 96,47 % | Recuperacion respecto al pico post-cirugia |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan 1022,33 MB, por lo que la inferencia cabe holgadamente en GPUs de 4-8 GB junto con la cache KV; no se documentan cuantizaciones que reduzcan mas el consumo.
- GPU recomendadas: el autor uso una NVIDIA GeForce RTX 3090 de 24 GB para la destilacion; para inferencia basta una GPU consumer de gama media.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: la libreria de carga es `neuralops`, no `transformers`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. El operador requiere el despacho CUDA/Triton/PyTorch de NeuralOps.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-fusion-attn-wikitext2` | 535.963.552 | no disponible (evaluado a 512) | 6.215,12 (post-KD, no verificado) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens (segun especificaciones de Qwen2.5) | 15,38 (baseline declarado por el autor) | Apache 2.0 (segun el modelo base) | Hugging Face, `transformers` |
| `Qwen/Qwen2.5-1.5B` | 1.540M | 32.768 tokens | no disponible en esta informacion | Apache 2.0 | Hugging Face, `transformers` |

La comparativa relevante es frente al propio profesor: el estudiante destilado multiplica por mas de 400 la perplejidad del baseline (6.215,12 frente a 15,38), lo que indica que la sustitucion de atencion no se ha recuperado con el presupuesto de destilacion empleado. No se dispone de datos de otros modelos con atencion subcuadratica comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad muy degradada: la perplejidad post-destilacion es 6.215,12 frente a 15,38 del profesor; el modelo no es apto para generacion de texto en produccion.
- La metrica de perplejidad esta marcada como `verified: false` en la model card; son resultados declarados por el autor, no reproducidos de forma independiente.
- Entrenado y evaluado unicamente sobre WikiText-2 en ingles; no hay evidencia de generalizacion a otros dominios ni idiomas.
- Riesgo elevado de alucinacion y de texto incoherente por la degradacion de las representaciones tras la cirugia.
- Dependencia de la libreria `neuralops` y de sus kernels CUDA/Triton; no es compatible directamente con el ecosistema `transformers`, vLLM, llama.cpp ni Ollama.
- Licencia MIT, permisiva para uso comercial, pero la calidad del checkpoint desaconseja cualquier uso productivo.
- No se documentan sesgos especificos, pero al derivar de Qwen2.5-0.5B hereda los sesgos del corpus de preentrenamiento original.
- No hay informacion sobre la plantilla de chat ni sobre el comportamiento conversacional pese a la etiqueta `conversational`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-fusion-attn-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del operador `fusion_attn`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/fusion_attn.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
