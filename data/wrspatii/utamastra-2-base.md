# wrspatii/utamastra-2-base

## Resumen

Utamastra-2.0-Base es un modelo de lenguaje causal de tipo decoder-only con 124.278.528 parametros, desarrollado por el usuario wrspatii y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo entrenado desde cero (from-scratch) sobre un corpus bilingue en ingles e indonesio que incluye ademas matematicas y codigo Python, lo que lo convierte en una propuesta poco habitual: un modelo pequeno, de autor individual, con arquitectura propia y entrenamiento completo registrado.

La arquitectura, denominada Kanasra-Ha v4 (clase `KanasraHaModel`), es un transformer causal clasico con 14 capas, dimension oculta de 768, 12 cabezas de atencion, SwiGLU con dimension intermedia de 2048, RMSNorm y RoPE, al que se anade un mecanismo propietario llamado HaShift25Function que desplaza el 25% de las dimensiones ocultas a lo largo del eje de secuencia. El contexto maximo es de 1024 tokens y el vocabulario de 32.768 entradas mediante un tokenizador BPE propio.

Su relevancia es mas experimental que competitiva: sirve como referencia reproducible de entrenamiento completo (datos, hiperparametros, hardware y curva de validacion documentados) y como base para fine-tuning en tareas bilingues ingles-indonesio. No es un modelo instructivo ni conversacional: es un checkpoint de pretraining puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kanasra-Ha v4 (`KanasraHaModel`), transformer causal decoder-only con HaShift25Function |
| Parametros totales | 124.278.528 (~124,28 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (~474,09 MB); repo total de 8,5 GB |

Especificaciones adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Capas (`n_layers`) | 14 |
| Dimension oculta (`d_model`) | 768 |
| Cabezas de atencion (`n_heads`) | 12 |
| Ratio de desplazamiento (`shift_ratio`) | 0,25 (HaShift25Function) |
| FFN | SwiGLU, `ffn_dim` = 2048 |
| Normalizacion | RMSNorm, `eps` = 1e-6 |
| Embeddings posicionales | RoPE, `theta` = 10000,0 |
| Tamano de vocabulario | 32.768 |
| Tokenizador | BPE propio (`utamastra2_bpe_32k.json` / `tokenizer.json`) |
| Weight tying | Activado (`lm_head.weight` y `tok_emb.weight` compartidos) |
| Precision | float16 con AMP (mixed precision) |
| Libreria | PyTorch, con `custom_code` |

## Arquitectura y entrenamiento

El modelo sigue el esquema de transformer causal estandar (atencion por producto escalar escalado con `F.scaled_dot_product_attention(is_causal=True)`, RoPE para posiciones, RMSNorm y SwiGLU en la FFN) pero incorpora una innovacion propia: HaShift25Function, que desplaza el 25% de las dimensiones del estado oculto a lo largo del eje de secuencia. El autor no documenta en la informacion disponible el fundamento teorico ni los resultados ablativos de este mecanismo, por lo que debe considerarse una modificacion experimental sin validacion publicada frente a un transformer convencional.

El entrenamiento se realizo desde cero sobre aproximadamente 1.879.668.225 tokens (unos 1,88 mil millones) procedentes del dataset `wrspatii/lila-1B`, almacenado en shards binarios `uint16` empaquetados y divididos 99,5% entrenamiento / 0,5% validacion por shard. La composicion del corpus es: `en_edu.bin` con 800 M de tokens (42% de peso de muestreo), `math.bin` con 500 M (26%), `edu_books.bin` con 300 M (16%), `id_wiki.bin` con 250.701.445 (14%) y `python_edu.bin` con 28.966.780 (2%). No se documenta el uso de RLHF, DPO ni ninguna fase de ajuste por preferencias: es exclusivamente un modelo de pretraining.

La optimizacion empleo Fused AdamW con betas (0,9, 0,95), weight decay 0,1, gradient clipping 1,0, batch micro de 4 secuencias por GPU y acumulacion de gradientes de 8 pasos, lo que da 65.536 tokens efectivos por paso (4 x 8 x 2 GPU x 1024). El pico de learning rate fue 5e-4 con minimo de 5e-5, warmup de 600 pasos y decaimiento coseno sobre un plan de 28.600 pasos. El checkpoint publicado corresponde al paso 13.500, es decir, unos 884,7 M de tokens vistos, aproximadamente el 47% del plan previsto. El hardware fueron 2 GPU NVIDIA Tesla T4 de 14,56 GB cada una, con DDP mediante `torchrun --nproc_per_node=2`, a una velocidad media de unos 22.044 tokens por segundo.

## Capacidades

- Modelado de lenguaje causal autoregresivo en ingles e indonesio.
- Generacion de texto libre con decodificacion configurable (el autor reporta muestras con temperature=0,7, top_p=0,9, repetition_penalty=1,1 y max_new_tokens=90).
- Capacidad esperable en matematicas y codigo Python, dado el peso del corpus (26% matematicas, 2% Python), aunque sin evaluaciones especificas publicadas.
- No dispone de modo de razonamiento explicito ni etiquetas think: es un modelo base, no un modelo razonador.
- No documenta soporte de tool calling ni function calling.
- No documenta soporte para agentes ni razonamiento multi-paso.
- No es un modelo multimodal: sin vision ni audio.
- No es un modelo instructivo: no ha recibido ajuste por instrucciones, por lo que no cabe esperar comportamiento de asistente sin fine-tuning adicional.

## Casos de uso

- Fine-tuning para generacion de texto en indonesio: el modelo parte de un corpus con 250,7 M de tokens en `id_wiki.bin`, por lo que es una base razonable para ajustar tareas de redaccion o resumen en indonesio con datos propios, algo poco cubierto por modelos pequenos de codigo abierto.
- Generacion de codigo Python tras ajuste supervisado: el 2% del corpus es Python educativo, suficiente para que el modelo adquiera sintaxis y estructuras basicas, y sirve como punto de partida para fine-tuning en completado de codigo dentro de un editor.
- Investigacion reproducible sobre arquitecturas: al documentarse hiperparametros, hardware, curva de validacion paso a paso y composicion del dataset, el modelo es util como caso de estudio para comparar HaShift25Function frente a un transformer estandar con el mismo presupuesto de computo.
- Prototipado de modelos de lenguaje en hardware modesto: con 124 M de parametros y pesos en float16 de unos 474 MB, permite ejecutar inferencia en una unica GPU de consumo o incluso en CPU para pruebas de concepto.
- Generacion de texto en entornos con requisitos de licencia permisiva: Apache 2.0 permite uso comercial sin restricciones de atribucion mas alla del aviso de licencia, lo que lo hace apto para productos derivados.
- Experimentos academicos de escalado de datos: la curva de validacion registrada cada 500 pasos permite estudiar la relacion entre tokens vistos y perplejidad (de 183,10 en el paso 500 a 17,79 en el paso 13.500) sin tener que entrenar desde cero.
- Base para modelos de dominio matematico: el 26% del corpus son datos de matematicas, por lo que tras ajuste supervisado puede servir para tareas de resolucion de problemas numericos sencillos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta perdida de validacion y perplejidad durante el pretraining:

| Checkpoint | Tokens vistos | Validation loss | Perplejidad |
|---|---:|---:|---:|
| Step 500 | 32,8 M | 5,2100 | 183,10 |
| Step 1.000 | 65,5 M | 4,3698 | 79,03 |
| Step 2.000 | 131,1 M | 3,6970 | 40,33 |
| Step 3.000 | 196,6 M | 3,4558 | 31,69 |
| Step 4.000 | 262,1 M | 3,4663 | 32,02 |
| Step 5.000 | 327,7 M | 3,3917 | 29,72 |
| Step 6.000 | 393,2 M | 3,2148 | 24,90 |
| Step 7.000 | 458,8 M | 3,1904 | 24,30 |
| Step 8.000 | 524,3 M | 3,1592 | 23,55 |
| Step 9.000 | 589,8 M | 3,0151 | 20,39 |
| Step 10.000 | 655,4 M | 3,0731 | 21,61 |
| Step 11.000 | 720,9 M | 2,8878 | 17,95 |
| Step 12.000 | 786,4 M | 3,0568 | 21,26 |
| Step 13.000 | 852,0 M | 2,9287 | 18,70 |
| Final (Step 13.500) | 884,7 M | 2,8784 | 17,79 |

El propio autor advierte que estas metricas reflejan rendimiento de modelado de lenguaje durante el pretraining y no deben interpretarse como evidencia de capacidad de seguir instrucciones ni de mantener conversaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en float16 para los pesos (474,09 MB), mas la memoria de activaciones y la cache KV, que con 1024 tokens de contexto y 14 capas es reducida. En la practica, menos de 1 GB en float16 y del orden de 0,3 GB si se convierte a int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento se realizo con 2x NVIDIA Tesla T4 de 14,56 GB, lo que indica que el modelo cabe holgadamente en GPU de centro de datos modestas (T4, L4, A10) y en GPU de consumo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con memoria compartida; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al estar en PyTorch con `custom_code`, requiere cargar el codigo remoto del repositorio (`trust_remote_code=True`) en `transformers`. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama exigirian conversion previa. vLLM y TGI no estan verificados con esta arquitectura propietaria.
- Latencia y throughput estimados: no disponibles. El autor solo reporta velocidad de entrenamiento (unos 22.044 tokens por segundo con 2x T4 en DDP), no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---:|---:|---|---|---|
| Utamastra-2.0-Base | 124,28 M | 1024 | en, id | Apache 2.0 | Arquitectura propietaria Kanasra-Ha v4, pretraining puro |
| GPT-2 (124M) | 124 M | 1024 | en | MIT | Referencia clasica de mismo tamano, solo ingles, ampliamente soportado |
| GPT-Neo (125M) | 125 M | 2048 | en | MIT | Contexto mayor, ecosistema de despliegue maduro |
| Pythia-160M | 162 M | 2048 | en | Apache 2.0 | Suite con checkpoints intermedios y evaluacion publicada |

La comparativa es aproximada: no se dispone de evaluaciones estandar de Utamastra-2.0-Base frente a estos modelos, por lo que la comparacion se limita a parametros, contexto, idiomas y licencia. Su ventaja diferencial es el soporte bilingue ingles-indonesio y la documentacion exhaustiva del entrenamiento; su desventaja es un contexto de 1024 tokens, inferior al de GPT-Neo y Pythia, y la ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a ordenes ni mantiene rol de asistente; cualquier uso conversacional requiere fine-tuning previo.
- Checkpoint incompleto: el modelo publicado corresponde al paso 13.500 de un plan de 28.600 pasos, con unos 884,7 M de tokens vistos frente a los 1,88 mil millones disponibles. La curva de perplejidad aun no ha convergido.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos, RAG con muchos fragmentos o conversaciones extensas.
- Cobertura de idiomas restringida a ingles e indonesio; el rendimiento en castellano no esta documentado y previsiblemente sera pobre.
- Riesgo de alucinacion alto por tamano y por el estado temprano del entrenamiento; no debe usarse en produccion para tareas factuales sin verificacion.
- Sesgos desconocidos: el autor no publica analisis de sesgos ni de toxicidad, y el corpus incluye datos educativos y de Wikipedia sin filtrado documentado.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero exige incluir el aviso de licencia y el texto de atribucion; al ser `custom_code`, conviene revisar el codigo del repositorio antes de desplegarlo en produccion.
- Dependencia de codigo remoto: la carga exige `trust_remote_code=True`, lo que implica ejecutar codigo del autor en el entorno local.
- Arquitectura experimental sin validacion externa: HaShift25Function no cuenta con ablaciones publicadas que demuestren ventaja frente a un transformer convencional.
- Repositorio de 8,5 GB para un modelo de 474 MB: el peso del repo indica artefactos adicionales (checkpoints, shards del dataset o ficheros de entrenamiento) que conviene inspeccionar antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrspatii/utamastra-2-base
- Dataset de entrenamiento: https://huggingface.co/datasets/wrspatii/lila-1B
- Tokenizador y pesos: incluidos en el repositorio del modelo (`tokenizer.json`, `utamastra2_bpe_32k.json`, ficheros `.safetensors`)
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
