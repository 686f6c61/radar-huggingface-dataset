# Squeal-Studio/drakon_58m-base

## Resumen

drakon_58m-base es un modelo de lenguaje compacto de aproximadamente 58 millones de parametros, entrenado desde cero por Squeal-Studio. Se trata de un modelo base (solo preentrenamiento) orientado a investigación y experimentación, con el ruso como idioma principal y una cuota menor de inglés (alrededor del 10% de los tokens de entrenamiento). Su interes principal no reside en el rendimiento bruto, sino en la arquitectura que propone: Drakon, un diseno hibrido que combina convoluciones causales depthwise, capas MinGRU y atencion causal completa con RoPE, intercalando un bloque de atencion cada tres bloques.

El modelo emplea 18 capas con un hidden size de 576, 9 cabezas de atencion y un tokenizador BPE propio de 24.064 entradas. Solo 6 de las 18 capas son de atencion; las 12 restantes son ConvMinGRU, lo que reduce el coste cuadratico tipico de los transformers puros y lo hace adecuado para estudiar alternativas recurrentes-convolucionales en regimen de contexto corto (2.048 tokens).

Es relevante ahora porque representa un ejemplo reproducible de entrenamiento from-scratch a pequena escala con decisiones de arquitectura poco convencionales, publicado bajo licencia Apache 2.0 y con pesos en safetensors. No obstante, al ser un modelo base de 58M de parametros, sus capacidades practicas son limitadas y no debe confundirse con un modelo instruction-tuned: segun la model card, la version SFT esta en progreso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drakon: Depthwise Causal Conv + MinGRU + Causal Attention con RoPE (hibrida) |
| Parametros totales | 57.783.744 (~58M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ruso (principal), ingles (~10% de los tokens de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 24.064 (BPE propio) |
| Hidden size | 576 |
| Numero de capas | 18 (6 de atencion, 12 ConvMinGRU) |
| Cabezas de atencion | 9 |
| Patron de bloques | [ConvMinGRU, ConvMinGRU, Attention] x 6 |
| Kernel de convolucion | 4 |
| FFN ratio | 2.0 |
| Normalizacion | RMSNorm (pre-norm) |
| Posicional | RoPE |
| Dropout | 0.0 |
| Max position embeddings | 2.048 |

## Arquitectura y entrenamiento

La arquitectura Drakon es un transformer hibrido en el que la mayoria de las capas sustituyen la atencion por mecanismos recurrentes y convolucionales. Concretamente, el modelo aplica el patron [ConvMinGRU, ConvMinGRU, Attention] repetido seis veces: dos bloques ConvMinGRU seguidos de uno de atencion causal completa con RoPE. Esto da 12 capas ConvMinGRU y 6 capas de atencion sobre un total de 18. Las ConvMinGRU combinan una convolucion causal depthwise (kernel de 4) con un MinGRU, un RNN minimalista basado en GRU que permite computo paralelo durante el entrenamiento. La normalizacion es RMSNorm en configuracion pre-norm y el FFN tiene un ratio de 2.0, mas estrecho que el 4 habitual en transformers clasicos.

El entrenamiento se realizo desde cero con unos 10.100 millones de tokens en 2 epocas (5.060 millones de tokens unicos, 6,32 millones de documentos, 19.170 millones de caracteres). El dataset combina fineweb2_ru (33,54%), Wikipedia (27,93%), fineweb_edu_en (10,15%), taiga_proza (9,53%), habr (9,47%), ru_news (7,95%) y opensubtitles (1,44%). El preprocesado incluye normalizacion Unicode NFKC, filtrado por ratio de cirilico, filtrado de repeticiones degeneradas y de ratios de digitos/puntuacion, chunking a nivel de parrafo en cultura, agrupacion de enunciados cortos y deduplicacion exacta (SHA-256) y aproximada (MinHash/LSH). Se entreno en fp16 con autocast y GradScaler, batch efectivo de 128 secuencias en 2 GPUs, learning rate 8e-4 con warmup lineal de 500 pasos y decaimiento coseno hasta 8e-5, weight decay 0.1 y 38.643 pasos totales. No se documenta RLHF ni DPO: es exclusivamente preentrenamiento. La model card menciona una funcion opcional `fast_generate` con CUDA Graphs para decodificacion greedy rapida en CUDA.

## Capacidades

- Generacion de texto autoregresiva en ruso e ingles, en modo continuacion de prompt (modelo base, no sigue instrucciones).
- Modelado de lenguaje y calculo de perplejidad para investigacion.
- Razonamiento y codigo: capacidades muy limitadas por el tamano; no se documentan resultados especificos.
- Tool calling / function calling: no soportado de forma nativa.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: fundamentalmente ruso, con ingles secundario; otros idiomas no estan cubiertos por el entrenamiento.
- Capacidades especiales: no dispone de modo thinking, vision ni audio.
- Decodificacion greedy acelerada opcional mediante `fast_generate` con CUDA Graphs.

## Casos de uso

- Investigacion de arquitecturas hibridas: sirve para comparar el rendimiento de un esquema ConvMinGRU + atencion intercalada frente a transformers puros del mismo tamano en tareas de modelado de lenguaje.
- Experimentos de eficiencia computacional: al tener solo 6 capas de atencion sobre 18, es util para medir coste y latencia en contextos de 2.048 tokens frente a arquitecturas densas de atencion.
- Generacion de texto en ruso a pequena escala: continuacion de prompts y generacion de parrafos cortos en dominios cercanos a los datos de entrenamiento (noticias, Wikipedia, prosa, foros tecnicos).
- Base para fine-tuning academico: punto de partida barato para SFT o adaptaciones LoRA en tareas concretas de ruso, dado su bajo coste de entrenamiento.
- Reproducibilidad y docencia: ejemplo completo de pipeline de preentrenamiento from-scratch (filtrado, deduplicacion, curriculum de datos) documentado paso a paso.
- Prototipado de tokenizadores BPE para ruso: el vocabulario propio de 24.064 entradas puede reutilizarse o estudiarse en proyectos de NLP en ruso.
- Evaluacion de decodificacion con CUDA Graphs: la funcion `fast_generate` permite medir ganancias de throughput en inferencia greedy sobre GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta perdida de validacion y perplejidad a lo largo del entrenamiento:

| Paso | Eval loss | Perplejidad |
|---|---|---|
| 5.000 | 3,1258 | 22,8 |
| 10.000 | 2,9911 | 19,9 |
| 15.000 | 2,9234 | 18,6 |
| 20.000 | 2,8751 | 17,7 |
| 25.000 | 2,8332 | 17,0 |
| 30.000 | 2,7974 | 16,4 |
| 38.500 | 2,7779 | 16,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa unos 0,2 GB en fp16 (57,8M de parametros), por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; para entrenamiento o fine-tuning, una RTX 3090/4090 o A100/H100 es mas que suficiente dado el tamano.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650 4 GB en adelante), e incluso en CPU para inferencia a baja velocidad.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere codigo custom del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La model card menciona `fast_generate` con CUDA Graphs para decodificacion greedy en CUDA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la informacion proporcionada. A modo orientativo por categoria y tamano, podria situarse frente a modelos pequenos de la familia GPT-2 small (124M), TinyLlama (1,1B) o modelos rusos pequenos, pero no se aportan metricas que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| drakon_58m-base | ~58M | 2.048 | Apache 2.0 | Hibrido ConvMinGRU + atencion, ruso principal |
| GPT-2 small | 124M | 1.024 | MIT | Transformer puro, ingles |
| Modelos rusos pequenos | no disponible | no disponible | no disponible | Sin datos comparables en la informacion disponible |

## Limitaciones y advertencias

- Modelo base sin instruction tuning: no sigue instrucciones ni mantiene formato de chat; la version SFT esta en progreso segun la model card.
- Tamano muy reducido (58M): el rendimiento en tareas complejas de razonamiento, codigo o matematicas sera limitado, como advierte el propio autor.
- Riesgo elevado de alucinacion y de generar texto incoherente o repetitivo, especialmente fuera de los dominios de entrenamiento.
- Cobertura idiomatica restringida: ruso principal e ingles secundario; el resto de idiomas no estan soportados de forma fiable.
- Ventana de contexto corta (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Sesgos desconocidos: no se documenta analisis de sesgos; los datos provienen de web, Wikipedia, noticias y foros, con los sesgos inherentes a esas fuentes.
- Requiere `trust_remote_code=True` por el codigo custom de la arquitectura, lo que implica ejecutar codigo del autor; conviene revisarlo antes de usarlo en produccion.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no esta pensado para produccion y su calidad no lo hace recomendable para ello sin fine-tuning especifico.

## Enlaces

- Hugging Face: https://huggingface.co/Squeal-Studio/drakon_58m-base
- README del repositorio: https://huggingface.co/Squeal-Studio/drakon_58m-base/raw/main/README.md
- Curva de entrenamiento: https://huggingface.co/Squeal-Studio/drakon_58m-base/blob/main/training_loss.png
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
