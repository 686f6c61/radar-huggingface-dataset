# SLM-Records/AxiomicLabs__GPT-X-125M

## Resumen

GPT-X-125M es un modelo de lenguaje de 125 millones de parametros entrenado desde cero por Axiomic Labs y distribuido en el Hub a traves de la cuenta SLM-Records. Se trata de un transformer causal de estilo Llama que sustituye los componentes clasicos de GPT-2 (posicionales aprendidas, LayerNorm, MLP clasico) por alternativas modernas: RoPE, RMSNorm, SwiGLU y Grouped Query Attention con relacion 3:1. La arquitectura es profunda y estrecha (27 capas con 576 dimensiones ocultas) y el modelo fue entrenado con 15.000 millones de tokens de FineWeb-Edu.

Su relevancia radica en la eficiencia de datos: con solo 15B tokens de entrenamiento supera a GPT-3 125M en HellaSwag (36,57% frente a 33,70%) y se situa en la liga de modelos mucho mas costosos como MobileLLM-125M (1T tokens) o SmolLM-135M (600B tokens) en la media de seis benchmarks. Es un ejemplo de como una arquitectura bien disenada y un dataset curado y educativo pueden compensar ordenes de magnitud de computo en el regimen de 100-150 millones de parametros.

El modelo tiene una ventana de contexto de 1.024 tokens, esta entrenado unicamente en ingles y se publica bajo licencia Apache 2.0 con pesos en safetensors, lo que lo hace adecuado para experimentacion, prototipado y despliegue en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de estilo Llama (RoPE, RMSNorm, SwiGLU, GQA, QK-Norm, z-loss) |
| Parametros totales | 124.561.728 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (`block_size = 1.024`, `rope_theta = 10.000`) |
| Tipos de cuantizacion | No disponible (no se documentan variantes cuantizadas oficiales) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

Configuracion detallada de la arquitectura:

| Parametro | Valor |
|---|---|
| `vocab_size` | 50.304 (BPE de GPT-2, ampliado con padding) |
| `n_layer` | 27 |
| `n_head` | 9 (cabezas de query) |
| `n_kv_heads` | 3 (cabezas key-value, GQA 3:1) |
| `n_embd` | 576 |
| `head_dim` | 64 |
| `intermediate` | 1.536 (SwiGLU, ratio 2,67x) |
| Tying de pesos | Si (LM head atada a las embeddings) |

## Arquitectura y entrenamiento

GPT-X-125M reemplaza cada componente principal de GPT-2 por alternativas modernas validadas a escala por Llama 3, Mistral y Gemma 2. La codificacion posicional usa RoPE (sin parametros adicionales), la normalizacion es RMSNorm aplicado con upcast a float32, y el feed-forward es un MLP con compuerta SwiGLU de tres matrices y ratio de expansion 2,67x. La atencion emplea Grouped Query Attention con 9 cabezas de query y 3 de key-value, ademas de QK-Norm (una RMSNorm por cabeza aplicada antes de RoPE) para estabilizar los logits de atencion. Todas las capas son bias-free, las embeddings se escalan por sqrt(d_model) y estan atadas a la matriz de salida, y se anade una perdida auxiliar z-loss con coeficiente 1e-4 sobre la magnitud de los logits. El modelo es deliberadamente profundo y estrecho: 27 capas con solo 576 dimensiones ocultas.

En cuanto a los datos, se entrenaron sobre una muestra de FineWeb-Edu (subconjunto educational de 100BT) con un total de 15.000 millones de tokens, procesados en 30.500 pasos de 524.288 tokens cada uno, con el tokenizer BPE de GPT-2 de tiktoken (50.257 tokens ampliados a 50.304). La optimizacion emplea AdamW (betas 0,9/0,95, weight decay 0,1), con una tasa de aprendizaje maxima de 6e-4 y minima de 6e-5 siguiendo un schedule WSD: 1.000 pasos de warmup, fase estable y decaimiento lineal durante el 20% final. No se documentan fases de RLHF, DPO ni instrucciones de ajuste fino (el modelo se presenta como base, no como chat).

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de 1.024 tokens.
- Razonamiento basico de sentido comun, evaluado en HellaSwag, ARC y PIQA en modo zero-shot.
- Razonamiento estructurado y aritmetico de dificultad variable, medido con los benchmarks procedurales LogicMark y ArithMark de Axiomic Labs.
- Resolucion de coreferencia y eleccion entre alternativas linguisticas (Winogrande).
- Uso como modelo base para ajuste fino posterior en tareas especificas.
- No se documenta soporte de tool calling, function calling, modo agente, multimodalidad ni modos de razonamiento explicito.

## Casos de uso

- Prototipado de pipelines de generacion de texto: su peso de 0,5 GB permite cargarlo en entornos sin GPU para iterar rapidamente sobre prompts y tokenizacion antes de escalar a modelos mayores.
- Evaluacion comparativa de arquitecturas: sirve como linea base moderna y reproducible frente a GPT-2 124M, Pythia-160M u OPT-125M en tareas de modelado de lenguaje en ingles.
- Ajuste fino academico: como base de bajo coste para experimentos de fine-tuning con el stack de Hugging Face/transformers, por ejemplo clasificacion de texto o adaptacion de dominio (nota: rendimiento final muy condicionado por el tamano).
- Generacion de completaciones de texto en ingles en aplicaciones con restricciones de presupuesto (autocompletado de parrafos cortos, generacion de descripciones o resumenes de una o dos frases).
- Inferencia en el edge y dispositivos personales: al tener 124,5M de parametros y un checkpoint de 0,5 GB, cabe en CPU, Raspberry Pi o moviles con quantizacion, permitiendo demos offline.
- Investigacion en eficiencia de datos: el propio autor lo presenta como evidencia de que 15B tokens bien seleccionados (FineWeb-Edu) pueden igualar o superar modelos entrenados con 100x mas tokens; util para estudios de scaling laws en el regimen de 100M-150M.

## Benchmarks y rendimiento

Los resultados publicados se evaluaron con un harness interno modelado sobre EleutherAI/lm-eval-harness, siempre en modo zero-shot. LogicMark y ArithMark son benchmarks procedurales de Axiomic Labs para razonamiento estructurado y aritmetico.

| Modelo | HellaSwag | ARC (media) | PIQA | LogicMark | Winogrande | ArithMark | Media | Tokens de entrenamiento |
|---|---|---|---|---|---|---|---|---|
| SmolLM2-135M | 43,22% | 44,62% | 67,52% | 48,78% | 48,46% | 33,26% | 47,64% | 2T |
| GPT-X2-125M (Axiomic Labs) | 40,55% | 39,90% | 66,97% | 49,12% | 49,01% | 34,78% | 46,72% | 75B |
| SmolLM-135M | 42,70% | 43,17% | 67,19% | 43,89% | 50,43% | 32,34% | 46,62% | 600B |
| MobileLLM-R1-140M-base | 33,91% | 37,47% | 62,79% | 45,04% | 50,28% | 46,94% | 46,07% | 4,2T |
| GPT-X-125M (Axiomic Labs) | 36,57% | 38,84% | 65,72% | 43,83% | 50,83% | 30,52% | 44,39% | 15B |
| MobileLLM-125M | 38,90% | 35,50% | 65,30% | 42,04% | 53,10% | 31,16% | 44,33% | 1T |
| GPT-3 (125M) | 33,70% | 35,10% | 64,60% | n/a | 52,00% | n/a | n/a | 300B |
| GPT-2 Medium (355M) | 39,40% | 34,80% | 66,30% | 44,90% | 50,40% | 34,80% | 43,94% | ~10B |
| GPT-2 (124M) | 31,49% | 31,40% | 63,28% | 44,52% | 48,54% | 32,80% | 42,01% | ~10B |
| Pythia-160M | 30,46% | 29,95% | 57,94% | 40,87% | 49,41% | 28,06% | 39,45% | ~225B |
| OPT-125M | 31,39% | 31,53% | 62,02% | 43,81% | 49,96% | 27,48% | 41,03% | 180B |
| GPT-Neo-125M | 30,55% | 31,43% | 61,75% | 45,40% | 49,09% | 29,98% | 41,37% | 300B |

Observacion clave del autor: GPT-X-125M supera a GPT-3 125M en HellaSwag (36,57% frente a 33,70%) con 20 veces menos tokens de entrenamiento.

## Requisitos de hardware

- VRAM para inferencia en FP32: aproximadamente 0,5 GB de pesos (124,5M parametros x 4 bytes) mas el cache KV, muy reducido gracias a GQA (3 cabezas KV) y la ventana de 1.024 tokens.
- VRAM en BF16/FP16: aproximadamente 0,25-0,3 GB de pesos; con cuantizacion de 8 bits baja de 0,15 GB y en 4 bits alrededor de 0,08-0,1 GB (valores estimados a partir del numero de parametros, no publicados por el autor).
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de VRAM; recomendadas RTX 3050/4060, RTX 3090/4090, A100 u H100 si se busca throughput maximo o evaluacion en lote (las GPU de datacenter son sobredimensionadas para un modelo de 125M).
- Cabe holgadamente en GPU consumer de gama baja y entrada, ademas de CPU (x86 o ARM), Raspberry Pi 4/5 y moviles con runtime compatible con GGUF.
- Opciones de despliegue: transformers (via `trust_remote_code=True`, requisito obligatorio por la arquitectura personalizada `gptx`); tambien es viable exportar a GGUF para llama.cpp u Ollama, y a vLLM/TGI si se convierte el codigo custom al formato admitido. No se publican variantes oficiales en GGUF ni integraciones con Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, con un modelo de 124,5M parametros se espera un rendimiento muy alto en GPU (cientos o miles de tokens por segundo por batch) y de decenas de tokens por segundo en CPU, pero estos valores no estan medidos oficialmente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media (6 benchmarks) | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GPT-X-125M | 124,5M | 1.024 | 44,39% | 15B | Apache 2.0 | Hub de HF (pesos safetensors, codigo custom) |
| SmolLM2-135M | 135M | no disponible en la tabla | 47,64% | 2T | Apache 2.0 | Hub de HF (muy difundido) |
| MobileLLM-125M | 125M | no disponible en la tabla | 44,33% | 1T | Licencia de Meta (uso comercial con condiciones) | Hub de HF |
| GPT-2 124M | 124M | 1.024 | 42,01% | ~10B | MIT | Muy extendido (transformers) |
| OPT-125M | 125M | 2.048 | 41,03% | 180B | Apache 2.0 | Muy extendido (transformers) |

Posicionamiento: GPT-X-125M iguala en media a MobileLLM-125M con 67 veces menos tokens de entrenamiento y supera claramente a GPT-2 124M, OPT-125M, GPT-Neo-125M y Pythia-160M. Frente a SmolLM2-135M pierde 3,25 puntos de media, pero el modelo competidor usa 133 veces mas tokens; el propio autor presenta la eficiencia de datos como la principal virtud del modelo. Su hermano GPT-X2-125M (75B tokens) mejora la media hasta 46,72%.

## Limitaciones y advertencias

- Es un modelo base sin instrucciones: no seguira ordenes, no tiene modo chat ni alineacion (sin RLHF/DPO/instruction tuning), por lo que puede producir texto incoherente o repetitivo en prompts conversacionales.
- Ventana de contexto muy corta (1.024 tokens): inadecuado para documentos largos, RAG extenso o conversaciones multi-turno largas.
- Solo ingles: no hay evaluacion ni entrenamiento documentado en castellano u otros idiomas; el rendimiento fuera del ingles se degradara.
- Riesgo de alucinacion alto por tamano y ausencia de alineacion; no debe usarse como fuente de hechos.
- Sesgos presentes en FineWeb-Edu (texto web educativo filtrado): sesgos de dominio, genero, cultura y estilo de escritura web, no auditados por el autor.
- Requiere `trust_remote_code=True` por su arquitectura personalizada `gptx`, lo que implica ejecutar codigo Python del autor al cargar el modelo; conviene revisar el codigo antes de desplegarlo en produccion.
- Popularidad practicamente nula (0 descargas y 0 likes en el momento del registro) y repo con un unico commit, por lo que la comunidad y el soporte son inexistentes.
- La URL de ejemplo en la model card apunta a `Datdanboi25/GPT-X-125M`, no al repositorio `SLM-Records/AxiomicLabs__GPT-X-125M`; el identificador puede haber cambiado de cuenta y hay que verificar la ruta correcta antes de usarlo en codigo.
- La model card marca `new_version: AxiomicLabs/GPT-X2-125M`, un modelo sucesor entrenado con 75B tokens y mejor media (46,72%); para nuevos desarrollos puede ser preferible ese checkpoint.
- Licencia Apache 2.0 permisiva para uso comercial, pero al ser un modelo base la responsabilidad del contenido generado es del desplegador; no hay garantias ni red team publicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SLM-Records/AxiomicLabs__GPT-X-125M
- Dataset de entrenamiento (FineWeb-Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Benchmark LogicMark (Axiomic Labs): https://huggingface.co/datasets/AxiomicLabs/LogicMark
- Benchmark ArithMark (Axiomic Labs): https://huggingface.co/datasets/AxiomicLabs/ArithMark
- Version sucesora declarada en la model card: AxiomicLabs/GPT-X2-125M (sin URL completa en la informacion proporcionada)
- Harness de evaluacion de referencia: EleutherAI/lm-eval-harness (mencionado en la model card, sin enlace directo)
