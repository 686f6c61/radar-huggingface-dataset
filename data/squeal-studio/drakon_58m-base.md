# Squeal-Studio/drakon_58m-base

## Resumen

drakon_58m-base es un modelo de lenguaje compacto de aproximadamente 58 millones de parametros, entrenado desde cero por Squeal-Studio. Se trata de un modelo base (solo preentrenamiento, sin ajuste por instrucciones) orientado principalmente al idioma ruso, con una cuota menor de ingles (alrededor del 10% de los tokens de entrenamiento). Su interes principal no reside en el rendimiento bruto, sino en la arquitectura: Drakon, un diseno hibrido que combina convolucion causal depthwise, MinGRU y atencion causal completa con RoPE, donde solo uno de cada tres bloques es de atencion.

El modelo emplea 18 capas con un patron de bloques `[ConvMinGRU, ConvMinGRU, Attention] x 6`, lo que resulta en 12 capas MinGRU y 6 capas de atencion. Con un hidden size de 576, 9 cabezas de atencion, vocabulario BPE propio de 24.064 tokens y una longitud de contexto de 2.048 tokens, el modelo esta pensado como plataforma de investigacion para arquitecturas recurrentes-convolucionales eficientes en modelos pequenos.

Es relevante ahora porque ejemplifica la tendencia de modelos hibridos que reducen el coste cuadratico de la atencion sustituyendo la mayoria de capas por mecanismos recurrentes (MinGRU) y convolucionales, manteniendo solo atencion dispersa en la red. La version ajustada por instrucciones (SFT) se publica por separado como drakon_58m-instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drakon hibrida (Depthwise Causal Conv + MinGRU + Causal Attention con RoPE) |
| Parametros totales | 57.783.744 (~58M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | Ruso (principal), ingles (~10% de los tokens de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

La arquitectura Drakon combina tres componentes por bloque: convolucion causal depthwise (kernel de tamano 4), MinGRU (una variante minimalista de GRU recurrente) y atencion causal completa con RoPE. El patron de bloques es `[ConvMinGRU, ConvMinGRU, Attention] x 6`, de modo que solo 6 de las 18 capas son de atencion y 12 son MinGRU. El modelo usa normalizacion RMSNorm en configuracion pre-norm, un FFN con ratio 2.0, dropout 0.0, hidden size de 576 y 9 cabezas de atencion. El tokenizador es un BPE propio con vocabulario de 24.064 tokens.

El entrenamiento se realizo desde cero sobre aproximadamente 6,32 millones de documentos, 19.200 millones de caracteres y 5.060 millones de tokens unicos, con 10.100 millones de tokens totales en 2 epocas. Las fuentes principales son fineweb2_ru (33,54% de tokens), Wikipedia (27,93%), fineweb_edu_en (10,15%), taiga_proza (9,53%), habr (9,47%), ru_news (7,95%) y opensubtitles (1,44%). El preprocesado incluyo normalizacion Unicode NFKC, filtrado por ratio cirilico, filtrado de repeticiones degeneradas, filtrado por ratio de digitos y puntuacion, deduplicacion exacta con SHA-256 y aproximada con MinHash/LSH. Se entreno con secuencias de 2.048 tokens, batch efectivo de 128 secuencias en 2 GPUs, learning rate 8e-4 con warmup lineal de 500 pasos y decaimiento coseno hasta 8e-5, weight decay 0.1, max grad norm 1.0, precision fp16 mixta y 38.643 pasos. La semilla fue 1337. No se menciona RLHF ni DPO; es un modelo puramente de preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ruso (idioma principal) e ingles.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable por si mismo.
- Razonamiento de siguiente token y continuacion de texto; util como punto de partida para fine-tuning.
- Capacidad de generar codigo y contenido tecnico limitada, derivada parcialmente de habr en el dataset.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas a ruso e ingles.
- Incluye un metodo `fast_generate` con CUDA Graph para decodificacion greedy rapida en CUDA.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en arquitecturas hibridas: sirve como banco de pruebas para comparar MinGRU y atencion en modelos pequenos, midiendo perplexity y coste computacional con el patron `[ConvMinGRU, ConvMinGRU, Attention]`.
- Fine-tuning para tareas de generacion en ruso: al ser un modelo base con licencia Apache 2.0, se puede ajustar para clasificacion, resumen o generacion de dominio especifico con presupuesto de computo reducido.
- Prototipado en hardware modesto: con ~58M de parametros y pesos de 0,2 GB, cabe en GPU de consumo y permite iterar rapidamente en experimentos de NLP en ruso.
- Generacion de texto creativo en ruso: continuacion de relatos o prosa a partir de un prompt, aprovechando el corpus de taiga_proza y opensubtitles.
- Educacion e investigacion academica: modelo ligero para ensenar tecnicas de preentrenamiento desde cero, tokenizacion BPE y arquitecturas recurrentes-convolucionales.
- Base para modelos de instrucciones: la version drakon_58m-instruct demuestra el flujo base-a-SFT, y este modelo sirve como referencia del estado previo al ajuste.
- Experimentos de decodificacion eficiente: el metodo `fast_generate` con CUDA Graph permite medir latencia de decodificacion greedy en entornos CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta perdida de evaluacion y perplexity durante el entrenamiento:

| Paso | Eval loss | Perplexity |
|---|---|---|
| 5.000 | 3,1258 | 22,8 |
| 10.000 | 2,9911 | 19,9 |
| 15.000 | 2,9234 | 18,6 |
| 20.000 | 2,8751 | 17,7 |
| 25.000 | 2,8332 | 17,0 |
| 30.000 | 2,7974 | 16,4 |
| 38.500 | 2,7779 | 16,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en fp16 (pesos de ~0,12 GB mas activaciones y cache), facilmente por debajo de 1 GB.
- GPU recomendadas: cualquier GPU moderna; funciona en RTX 3060, RTX 4090, A100, H100. Tambien puede ejecutarse en CPU para pruebas.
- Cabe holgadamente en GPU de consumo, incluidas las de gama baja con 4-6 GB de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por codigo custom); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo ofrece `fast_generate` con CUDA Graph para decodificacion greedy en CUDA, que reduce overhead de lanzamiento de kernels.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drakon_58m-base | ~58M | 2.048 | Hibrida (Conv + MinGRU + Attention) | Apache 2.0 | Hugging Face |
| drakon_28m-base | ~28M | no disponible | Hibrida (misma familia) | Apache 2.0 | Hugging Face |
| drakon_58m-instruct | ~58M | 2.048 (heredado) | Hibrida + SFT | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde de forma fiable a comandos ni preguntas directas; requiere fine-tuning o prompting cuidadoso.
- Riesgo elevado de alucinacion y de generar texto incoherente en contextos fuera de dominio, dado su tamano reducido.
- Ventana de contexto limitada a 2.048 tokens; no admite conversaciones largas ni documentos extensos.
- Cobertura linguistica restringida a ruso e ingles; el rendimiento en otros idiomas sera muy pobre.
- Posibles sesgos derivados de las fuentes de entrenamiento (Wikipedia, noticias rusas, habr, opensubtitles), incluyendo sesgos culturales y de dominio.
- Requiere `trust_remote_code=True` por el codigo custom de la arquitectura, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la calidad del modelo base limita su aplicacion directa en produccion sin ajuste previo.
- No se documentan cuantizaciones oficiales (GGUF, GPTQ, AWQ), lo que limita opciones de despliegue en herramientas como llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Squeal-Studio/drakon_58m-base
- Version instrucciones: https://huggingface.co/Squeal-Studio/drakon_58m-instruct
- Version anterior de la familia: https://huggingface.co/Squeal-Studio/drakon_28m-base
- README del modelo: https://huggingface.co/Squeal-Studio/drakon_58m-base/raw/main/README.md
