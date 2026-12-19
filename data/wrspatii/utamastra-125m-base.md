# wrspatii/utamastra-125m-base

## Resumen

Utamastra-125M-Base es un modelo de lenguaje causal de 125,86 millones de parámetros (151.023.360 parámetros según los metadatos del Hub) entrenado desde cero en inglés por el usuario wrspatii. Emplea una arquitectura propia denominada MH-GQDA (Multi-Head Grouped-Query Differential Attention), que combina Differential Attention con Grouped-Query Attention (GQA) para reducir el ruido en los mapas de atención manteniendo la eficiencia de memoria característica de GQA.

El modelo se entrenó con aproximadamente 1.260 millones de tokens procedentes de fineweb-edu (75%) y smollm-corpus/cosmopedia-v2 (25%), con una ventana de contexto de 1.024 tokens y un tokenizador BPE propio de 32.768 entradas. Se publica como checkpoint base (sin ajuste por instrucciones) bajo licencia Apache 2.0, en formato safetensors y bfloat16.

Su relevancia radica en ser un experimento reproducible de arquitectura de atención alternativa a escala pequeña, entrenado íntegramente en una única NVIDIA RTX 4090, lo que lo convierte en un caso de estudio útil para investigadores interesados en variantes de atención diferencial y en el entrenamiento desde cero de modelos de 100-150M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MH-GQDA (Multi-Head Grouped-Query Differential Attention), clase `UtamastraForCausalLM`; FFN SwiGLU, RMSNorm (eps=1e-6), RoPE (theta=10000.0) |
| Parametros totales | 125.857.536 (~125,86M); 151.023.360 segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`.safetensors`), precision bfloat16, con weight tying entre `embed_tokens` y `lm_head` |

Otros datos de la model card: vocabulario de 32.768 tokens con tokenizador BPE propio; tamano del repositorio en el Hub de 21,8 GB; biblioteca PyTorch con `custom_code`.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso cuya innovacion principal es la atencion MH-GQDA: los pesos de atencion se calculan como la diferencia entre dos mapas softmax obtenidos de forma independiente, una variante de Differential Attention que se combina con GQA. Segun el autor, este mecanismo reduce el ruido de atencion conservando las ventajas de eficiencia de memoria de GQA. El bloque usa SwiGLU en la red feed-forward, RMSNorm con epsilon 1e-6, embeddings posicionales rotatorios (RoPE) con theta 10000.0 y weight tying entre la matriz de embeddings y la cabeza de lenguaje.

El preentrenamiento se realizo sobre aproximadamente 1.260 millones de tokens almacenados en shards binarios `uint16` empaquetados, con la siguiente mezcla: 75% de `HuggingFaceFW/fineweb-edu` (configuracion `sample-10BT`) y 25% de `HuggingFaceTB/smollm-corpus` (configuracion `cosmopedia-v2`). La optimizacion uso Fused AdamW con betas (0,9; 0,95), weight decay 0,1, gradient clipping 1,0, batch de 456 secuencias por paso (466.944 tokens por paso) y 2.700 pasos totales. El schedule de learning rate fue de tipo coseno: pico de 6e-4, minimo de 6e-5, 150 pasos de warmup, 2.100 pasos de fase estable y 450 pasos de decaimiento coseno. El entrenamiento se llevo a cabo en una unica NVIDIA RTX 4090 de 24 GB con PyTorch, `torch.compile` y FlashAttention. No se documenta RLHF, DPO ni ningun tipo de ajuste posterior al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin ajuste por instrucciones).
- Modelado de lenguaje y continuacion de texto; la model card indica explicitamente que las metricas de validacion no deben interpretarse como evidencia de capacidad de seguir instrucciones, conversar o resolver tareas generales.
- Razonamiento, codigo, matematicas y capacidades multilingues: no documentadas ni evaluadas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio o modo de pensamiento (etiquetas think): no disponible.
- Ventana de contexto corta (1.024 tokens), adecuada solo para continuaciones breves o tareas de evaluacion de perplexidad.

## Casos de uso

- Investigacion en arquitecturas de atencion: el modelo sirve como banco de pruebas para comparar MH-GQDA frente a atencion estandar o GQA pura en tareas de modelado de lenguaje, dado que el autor publica la curva completa de perdida y perplexidad por checkpoint.
- Fine-tuning educativo y experimental: con 125,86M de parametros y licencia Apache 2.0, es viable ajustarlo en una GPU de consumo (por ejemplo, una RTX 4090) para estudiar tecnicas de SFT, LoRA o DPO sobre un modelo entrenado desde cero.
- Generacion de texto en ingles para prototipos: continuacion de frases y parrafos cortos en aplicaciones de demostracion, siempre que no se requiera seguir instrucciones ni contexto largo.
- Evaluacion de tokenizadores BPE propios: al incluir un tokenizador BPE de 32.768 entradas entrenado por el autor, permite analizar el impacto del vocabulario en perplexidad y eficiencia de compresion.
- Reproduccion de pipelines de preentrenamiento de bajo presupuesto: la configuracion documentada (1.260M tokens, 2.700 pasos, una RTX 4090, `torch.compile` y FlashAttention) sirve como referencia para replicar entrenamientos de modelos de ~100M.
- Analisis de escalado y curvas de aprendizaje: la tabla de validacion por checkpoint (de 46,7M a 1,26B tokens, con perplexidad de 784,48 a 25,03) permite estudiar la dinamica de convergencia de la arquitectura.
- Base para destilacion o comparacion academica: puede actuar como estudiante o linea base en experimentos de destilacion desde modelos mayores hacia arquitecturas con atencion diferencial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta perdida de validacion y perplexidad por checkpoint durante el preentrenamiento:

| Checkpoint | Tokens vistos | Validation loss | Perplexity |
|---|---:|---:|---:|
| Step 100 | 46,7M | 6,6650 | 784,48 |
| Step 500 | 233,5M | 4,2536 | 70,36 |
| Step 1.000 | 467,0M | 3,8297 | 46,05 |
| Step 1.500 | 700,4M | 3,4875 | 32,71 |
| Step 2.000 | 933,9M | 3,3585 | 28,75 |
| Step 2.500 | 1,17B | 3,2398 | 25,53 |
| Final (Step 2.700) | 1,26B | 3,2200 | 25,03 |

El autor advierte que estos valores corresponden a los checkpoints registrados durante el entrenamiento y que los resultados de evaluacion pueden variar segun el dataset y la configuracion empleados.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,3 GB para los pesos (125,86M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- En cuantizacion a 8 bits o 4 bits (si se generan variantes, no publicadas): el peso del modelo quedaria por debajo de 150 MB y 70 MB respectivamente, aunque estas cuantizaciones no estan documentadas por el autor.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; el propio entrenamiento se realizo en una NVIDIA RTX 4090 de 24 GB, por lo que la inferencia es trivial en esa tarjeta. Tambien es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en CPU para pruebas lentas.
- Opciones de despliegue: al usar `custom_code` con la arquitectura `UtamastraForCausalLM`, es necesario cargar el codigo remoto con `trust_remote_code=True` en PyTorch/Transformers. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; su integracion requeriria portar la arquitectura MH-GQDA a esos motores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 125,86M de parametros y contexto de 1.024 tokens, se espera una latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia estructural, el modelo es comparable en escala a otros modelos base de ~125M de parametros entrenados desde cero en ingles, pero no se dispone de datos de rendimiento de esos modelos en esta ficha para establecer una comparacion cuantitativa. Los unicos datos propios son la perplexidad final de 25,03 sobre su conjunto de validacion, que no es directamente comparable con otros modelos sin conocer el dataset de evaluacion.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Utamastra-125M-Base | 125,86M | 1.024 tokens | Apache 2.0 | Hugging Face (safetensors, custom_code) |
| Alternativas de ~125M | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no esta entrenado para seguir ordenes, mantener conversaciones ni ejecutar tareas de forma fiable; la model card lo advierte explicitamente.
- Ventana de contexto muy corta (1.024 tokens), lo que limita su uso en tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Solo ingles: no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion y de generar texto incoherente, especialmente en dominios fuera del corpus de entrenamiento (fineweb-edu y cosmopedia-v2).
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre fineweb-edu y cosmopedia-v2, hereda los sesgos de esos corpus, pero no hay analisis publicado.
- Entrenamiento con solo 1.260 millones de tokens, muy por debajo de lo habitual en modelos de su escala (que suelen superar ampliamente el regimen de Chinchilla de ~20 tokens por parametro), por lo que su calidad de modelado sera inferior a la de modelos de tamano similar entrenados con mas datos.
- Requiere `trust_remote_code=True` para cargar la arquitectura personalizada, lo que implica ejecutar codigo del autor en el entorno de inferencia; conviene revisar el codigo antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantias ni soporte del autor.
- No se documentan variantes cuantizadas ni soporte en motores de inferencia populares (llama.cpp, vLLM, Ollama), lo que complica el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrspatii/utamastra-125m-base
- Dataset propio del autor: https://huggingface.co/datasets/wrspatii/utamastra-125M-dataset
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
