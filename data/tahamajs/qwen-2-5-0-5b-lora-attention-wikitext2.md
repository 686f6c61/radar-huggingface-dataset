# tahamajs/qwen-2.5-0.5b-lora-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-lora-attention-wikitext2` es un checkpoint experimental publicado por el usuario tahamajs dentro del proyecto NeuralOps Attention Surgery Zoo. Se trata de un derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atencion del decodificador (topologia hibrida 3:1) por el operador `LoRAAttention` de la libreria NeuralOps, seguido de una destilacion de conocimiento en dos etapas sobre WikiText-2. El modelo tiene 535.364.224 parametros segun los metadatos del Hub y un tamano de repositorio de 1,3 GB.

El interes del modelo no reside en su calidad final, sino en que sirve como banco de pruebas reproducible para estudiar el efecto de sustituir atencion softmax GQA por operadores LoRA en modelos causales compactos, y para documentar el coste de recuperacion mediante destilacion de representaciones ocultas. El autor reporta una perplexity post-destilacion de 207,14 en la particion de validacion de WikiText-2, frente a 15,38 del profesor original y 126.790,99 inmediatamente despues de la cirugia, lo que ilustra la magnitud del dano inicial y de la recuperacion parcial.

Es relevante ahora porque la comunidad de investigacion en atencion subcuadratica necesita referencias empiricas abiertas y auditables sobre que ocurre al reemplazar capas de atencion en modelos pequenos, y este repositorio ofrece pesos, receta de destilacion y telemetria en un formato reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen2.5-0.5B con 18/24 capas sustituidas por `LoRAAttention` (hibrido 3:1) |
| Parametros totales | 535.364.224 (segun metadatos del Hub); la model card cita 494M para el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; evaluado a longitud de secuencia 512 |
| Tipos de cuantizacion | No disponible (pesos en FP16 completo, 1021,18 MB, mas adaptador) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) + adaptador |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer causal con 24 capas, dimension oculta D=896, 14 cabezas de consulta y 2 cabezas KV (GQA), dimension de cabeza 64 y RoPE con theta 1.000.000. Sobre esa base, NeuralOps aplica una cirugia determinista `hybrid_3_1`: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] se envuelven en `QwenAttentionAdapter` con el operador `LoRAAttention`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atencion softmax GQA original como anclas de recuperacion contextual. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador `LoRAAttention` es deliberadamente un wrapper PEFT, no un compresor: su tasa de compresion es aproximadamente 1,0 y no comprime capas.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con cacheado offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 115 pasos) congela embeddings, MLPs y `lm_head`, y entrena solo modulos de atencion y layer norms con AdamW (lr 2.0e-4, weight decay 0.01, clipping de gradiente 1.0), pesos maestros en FP32 con AMP FP16 y una perdida de alineacion de estados ocultos MSE mas 0,25 por (1 - coseno). La etapa 2 (70% del presupuesto, 263 pasos) realiza destilacion end-to-end de representaciones con el termino coseno elevado a 0,50. La despacho de kernels es de tres niveles: CUDA, Triton y PyTorch.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Soporte de Grouped-Query Attention y Rotary Position Embedding heredados de Qwen2.5.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma declarada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta vision, audio ni otras modalidades.
- Capacidad principal: servir como artefacto de investigacion para evaluar operadores de atencion alternativos.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint permite comparar directamente la perplexity de WikiText-2 entre el profesor Qwen2.5-0.5B (15,38) y el estudiante hibrido (207,14) para medir el coste de sustituir atencion softmax por LoRA en capas concretas.
- Reproduccion de experimentos de cirugia de atencion: al publicarse la topologia exacta de capas transplantadas y anclas, un investigador puede replicar la sustitucion 3:1 y verificar la telemetria de destilacion en su propio hardware.
- Estudio de protocolos de destilacion: la receta de dos etapas con cacheado offline de representaciones del profesor permite evaluar tecnicas de alineacion de estados ocultos sin requerir VRAM adicional para el profesor.
- Banco de pruebas de kernels: el despacho CUDA/Triton/PyTorch del operador `LoRAAttention` sirve para validar implementaciones de kernels en modelos de 0,5B con GQA y RoPE.
- Analisis de recuperacion tras dano quirurgico: la diferencia entre 126.790,99 de perplexity zero-shot y 207,14 tras destilacion cuantifica cuanto puede recuperarse con 378 pasos de entrenamiento y un presupuesto de datos limitado a WikiText-2.
- Docencia y formacion: como ejemplo didactico de como se modifica un transformer capa a capa y que metricas usar para evaluar el resultado.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card, medidos en la particion de validacion de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, batch_size 8 y grad_accum 4 sobre una RTX 3090 de 24 GB.

| Metrica | Valor | Notas |
|---|---|---|
| Perplexity del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplexity zero-shot del estudiante (pre-KD) | 126.790,99 | Inmediatamente tras transplantar 18/24 capas |
| Perplexity post-KD del estudiante | 207,14 | Tras destilacion en dos etapas |
| Delta absoluto de perplexity | -126.583,85 | Cambio logrado por destilacion |
| Reduccion relativa de perplexity | 99,84% | Recuperacion desde el pico post-cirugia |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos (1021,18 MB) mas el adaptador y las activaciones; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: el autor uso una NVIDIA GeForce RTX 3090 de 24 GB para la destilacion; para inferencia basta una GPU consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: la libreria declarada es `neuralops`, por lo que la carga requiere esa dependencia para resolver el operador `LoRAAttention`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-lora-attention-wikitext2` | 535.364.224 | No disponible (evaluado a 512) | 207,14 (post-KD) | MIT | Hugging Face, libreria neuralops |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | No disponible en esta ficha | 15,38 | Apache 2.0 (modelo base Qwen2.5) | Hugging Face |
| Otros derivados de Qwen2.5-0.5B | No disponible | No disponible | No disponible | Variable | No disponible |

La comparacion relevante es con el propio profesor: el estudiante hibrido multiplica por mas de 13 la perplexity del original, lo que indica que la sustitucion de 18/24 capas por `LoRAAttention` no preserva la calidad de lenguaje del modelo base con el presupuesto de destilacion empleado.

## Limitaciones y advertencias

- La perplexity post-KD de 207,14 es muy superior a la del profesor (15,38); el modelo no es adecuado para generacion de texto en produccion.
- La perplexity zero-shot de 126.790,99 muestra que la cirugia destruye practicamente la capacidad del modelo antes de la destilacion.
- El modelo solo esta etiquetado en ingles; no hay evidencia de capacidades multilingues.
- La model card no documenta evaluaciones en tareas distintas de la modelizacion de lenguaje causal sobre WikiText-2 (sin MMLU, HumanEval, GSM8K ni similares).
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse en integraciones.
- La licencia MIT del checkpoint no exime de revisar la licencia del modelo base Qwen2.5-0.5B para usos comerciales.
- El despliegue depende de la libreria `neuralops` para resolver el operador `LoRAAttention`; no hay conversiones publicadas a GGUF ni integracion con servidores de inferencia estandar.
- El operador `LoRAAttention` no comprime: la tasa de compresion es aproximadamente 1,0, por lo que no debe esperarse ahorro de memoria o de computo frente a la atencion original.
- Riesgo de alucinacion: no evaluado en la informacion disponible, pero esperable dado el nivel de perplexity.
- El autor declara los resultados como no verificados (`verified: false`) en el model-index.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-lora-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador `LoRAAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/lora_attention.py
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
