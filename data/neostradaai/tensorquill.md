# NeostradaAI/TensorQuill

## Resumen

TensorQuill es un modelo de lenguaje de tipo GPT decoder-only entrenado desde cero por el usuario NeostradaAI sobre el conjunto de datos TinyStories. Con aproximadamente 29,5 millones de parametros, 8 capas, 8 cabezas de atencion y una dimension oculta de 512, se trata de un experimento educativo de escala muy reducida cuyo objetivo declarado es demostrar el proceso completo de entrenamiento de un LLM: tokenizacion, inicializacion de pesos, bucle de entrenamiento y generacion.

El modelo no es compatible con la libreria `transformers` (`AutoModelForCausalLM` no funciona); requiere el script `train_llm.py` incluido en el repositorio para cargar los pesos y generar texto. Fue entrenado en una unica GPU NVIDIA GeForce RTX 3050 Laptop de 4 GB de VRAM durante 10 000 pasos, con un batch efectivo de 32 768 tokens por paso, lo que supone aproximadamente 328 millones de tokens procesados.

Su relevancia es exclusivamente didactica: sirve como referencia minima de como se construye y entrena un transformer desde cero, y como banco de pruebas para experimentos de tokenizacion y generacion. No esta pensado para uso conversacional, instrucciones ni tareas de produccion. La model card esta redactada en polaco y contiene varios campos sin completar (numero exacto de tokens, val loss, perplexity, tiempo de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 8 capas, 8 cabezas, dimension 512 |
| Parametros totales | ~29,5 M (con tied embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`best.safetensors`) + `tokenizer.json` (BPE propio) |

## Arquitectura y entrenamiento

Transformer decoder-only estilo GPT con 8 capas, 8 cabezas de atencion, dimension de modelo 512, vocabulario de 8192 tokens y dropout de 0,1. El tokenizador es un BPE a nivel de bytes entrenado sobre el mismo fichero de datos (`training_data.txt` del dataset TinyStories). El modelo se entreno desde cero con inicializacion aleatoria (distribucion normal, desviacion 0,02), sin fine-tuning de ningun modelo previo, pese a que los metadatos de Hugging Face lo etiquetan como fine-tune de `roneneldan/TinyStories-33M`.

Hiperparametros principales: optimizador AdamW fused con betas (0,9; 0,95) y eps 1e-8, weight decay 0,1 aplicado solo a matrices de pesos, learning rate pico de 8e-4 con warmup de 500 pasos (5 %) y decaimiento cosinusoidal hasta 8e-5, gradient clipping con norma 1,0, batch efectivo de 32 768 tokens por paso, 10 000 pasos (~328 M de tokens), funcion de perdida cross-entropy, precision mixta bf16 y semilla 1337. El hardware de entrenamiento fue una RTX 3050 Laptop con 4 GB de VRAM. El split de validacion corresponde al ultimo 5 % de los tokens del fichero. No se empleo RLHF ni DPO; es un modelo puramente preentrenado con objetivo de modelado de lenguaje.

## Capacidades

- Generacion de texto: continua texto en ingles a partir de un prompt, limitado a historias cortas y simples del estilo TinyStories.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta modo thinking ni vision ni audio.
- Multilingue: no; solo ingles. En castellano o polaco no genera texto coherente.
- No responde a instrucciones ni preguntas: unicamente completa texto.
- Capacidad de continuacion condicionada a un contexto maximo de 256 tokens.

## Casos de uso

- Docencia sobre entrenamiento de LLM: el repositorio incluye el script de entrenamiento completo, lo que permite a estudiantes reproducir el pipeline (tokenizador, bucle, generacion) en una GPU de gama baja.
- Experimentos de tokenizacion: al incluir un BPE propio de 8192 tokens entrenado sobre TinyStories, sirve para comparar el efecto del vocabulario en la perplexity y en la calidad de generacion.
- Pruebas de generacion de historias sinteticas: puede generar microrelatos infantiles en ingles para prototipos de juguete o demos de UI.
- Benchmark de infraestructura minima: util como carga de trabajo de referencia para medir latencia y throughput en GPUs de 4 GB o incluso en CPU.
- Investigacion sobre alucinacion en modelos pequenos: su tendencia a inventar hechos y repetirse permite estudiar el fenomeno en un entorno controlado y de bajo coste.
- Base para experimentos de destilacion o curriculum learning: al ser un modelo diminuto entrenado sobre datos sinteticos, es un punto de partida comodo para probar variantes de datos o de arquitectura sin grandes recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card deja los campos de val loss y perplexity sin completar, y advierte que la perplexity no seria comparable con la de otros modelos por usar un tokenizador BPE propio de 8192 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (unos 60 MB de pesos) y muy por debajo de 1 GB incluso con overhead de framework.
- GPU recomendadas: cualquier GPU con CUDA, incluida una GTX 1050 o superior; el autor entreno en una RTX 3050 Laptop de 4 GB.
- Cabe holgadamente en cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama por usar una arquitectura propia y un script de carga especifico (`train_llm.py`). El despliegue requiere PyTorch, `tokenizers` y `safetensors`.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano (29,5 M de parametros) se espera generacion en tiempo real en CPU y muy rapida en GPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad transformers | Notas |
|---|---|---|---|---|---|
| TensorQuill | ~29,5 M | 256 | Apache 2.0 | No (script propio) | Entrenado desde cero, solo TinyStories, ingles |
| roneneldan/TinyStories-33M | 33 M | 512 (tipico) | MIT (segun el autor original) | Si | Modelo de referencia del paper TinyStories, entrenado sobre el mismo dataset |
| roneneldan/TinyStories-1M | 1 M | 512 (tipico) | MIT | Si | Variante minima del mismo paper, util para comparar escalado |

La comparacion con los modelos originales del paper de Eldan y Li es la mas directa, ya que comparten dataset y dominio. TensorQuill se distingue por su tokenizador propio de 8192 tokens y por no ser compatible con `transformers`, lo que limita su interoperabilidad frente a las variantes oficiales de TinyStories.

## Limitaciones y advertencias

- Solo entiende y genera ingles; en castellano o polaco produce texto sin sentido.
- Vocabulario y tematica restringidos a historias infantiles simples; fuera de ese dominio pierde coherencia rapidamente.
- No sigue instrucciones ni responde preguntas; solo continua texto.
- Alucina de forma sistematica: hechos, nombres y eventos son inventados, y los textos largos se vuelven incoherentes o repetitivos.
- Contexto de solo 256 tokens: olvida el inicio de historias mas largas.
- Los datos de entrenamiento fueron generados sinteticamente por GPT-3.5 y GPT-4, por lo que hereda sus esquemas, simplificaciones y posibles sesgos.
- La model card esta incompleta en varios campos (tokens de entrenamiento, val loss, perplexity, tiempo de entrenamiento, micro-batch y acumulacion), lo que impide reproducir exactamente el entrenamiento.
- La licencia del codigo y los pesos es Apache 2.0, pero conviene verificar la licencia del dataset TinyStories antes de un uso derivado.
- No apto para produccion: sin soporte en frameworks estandar, sin benchmarks y sin garantias de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeostradaAI/TensorQuill
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
- Modelo base declarado en metadatos: https://huggingface.co/roneneldan/TinyStories-33M
