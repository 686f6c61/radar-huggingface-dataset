# sri-harini-m/anlp-a2-part1

## Resumen

`sri-harini-m/anlp-a2-part1` es un repositorio de trabajo academico que agrupa cinco checkpoints de transformers decoder-only entrenados desde cero para traduccion automatica vietnamita-ingles y japones-ingles sobre el corpus `belumind/en-vi-ja-curated-500k-triplets`. El autor, sri-harini-m, lo publica como parte de una asignatura de procesamiento de lenguaje natural (asignatura ANLP, IIIT Hyderabad), y el objetivo experimental es comparar una linea base MLP densa frente a cuatro variantes de capa feed-forward con mezcla de expertos (MoE).

Cada variante se entreno con 60 millones de tokens y ronda los 31 millones de parametros totales (salvo la variante active-matched, de 43,81M), con entre 21,76M y 31,21M de parametros activos segun el enrutado. Los resultados publicados muestran una perplexity de test entre 5,69 y 6,02 y un BLEU global entre 34,00 y 34,96, con mejor rendimiento en el par vietnamita-ingles (39,21-40,18) que en japones-ingles (28,67-29,64).

Es relevante ahora como material didactico reproducible de MoE a pequena escala: permite estudiar el compromiso entre parametros totales, parametros activos y calidad de traduccion sin necesidad de infraestructura de gran escala, y todos los checkpoints son descargables en formato PyTorch (`final.pt` y `best.pt`). No es un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capa feed-forward densa o MoE (4 expertos, top-1, top-2 o 1 compartido + 3 top-1) |
| Parametros totales | 31,20M (dense), 31,22M (MoE 4e top-1, 4e top-2, shared 1+3), 43,81M (MoE 4e top-2 active-matched) |
| Parametros activos | 31,20M (dense), 21,76M (4e top-1), 24,91M (4e top-2 y shared 1+3), 31,21M (active-matched) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita-ingles y japones-ingles (traduccion) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final.pt` y `best.pt` por carpeta de variante) |

## Arquitectura y entrenamiento

Los cinco modelos son transformers decoder-only entrenados desde cero con 60 millones de tokens cada uno sobre el corpus `belumind/en-vi-ja-curated-500k-triplets`. La linea base (`dense/`) emplea una capa MLP feed-forward convencional; las cuatro variantes MoE sustituyen esa capa por un bloque de expertos con distintas estrategias de enrutado: 4 expertos con top-1 (`moe_4e_top1/`), 4 expertos con top-2 (`moe_4e_top2/`), 1 experto compartido mas 3 con top-1 (`moe_shared_1p3/`) y una variante top-2 con parametros activos igualados a la linea base (`moe_4e_top2_active_matched/`, 43,81M totales y 31,21M activos).

El diseno experimental busca aislar el efecto del enrutado disperso frente a la capacidad total: las variantes 1 a 4 mantienen ~31,2M de parametros totales con distinto numero de parametros activos, mientras que la variante 5 iguala los parametros activos de la dense (31,21M) a costa de aumentar los totales a 43,81M. No se dispone de informacion sobre la composicion exacta del dataset, la tokenizacion, el numero de capas o cabezas, ni sobre si se aplico RLHF o DPO. Los registros de entrenamiento estan publicados en un proyecto de WandB.

## Capacidades

- Traduccion automatica vietnamita a ingles y japones a ingles.
- Generacion de texto autorregresiva en un transformer decoder-only.
- Enrutado disperso de expertos en la capa feed-forward (variantes MoE), con top-1, top-2 y experto compartido.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- No dispone de modo thinking ni de capacidades de vision o audio.
- Capacidad multilingue limitada a los pares de traduccion entrenados (vi-en y ja-en).

## Casos de uso

- Investigacion academica sobre MoE: comparar directamente el efecto de top-1, top-2 y experto compartido frente a una MLP densa con el mismo presupuesto de parametros totales, usando los cinco checkpoints publicados.
- Docencia y asignaturas de NLP: reproducir un experimento completo de traduccion neuronal desde cero con 60M de tokens y evaluar perplexity y BLEU sin requerir GPUs de gran memoria.
- Estudio de eficiencia computacional: analizar el compromiso entre parametros activos (21,76M-31,21M) y calidad (BLEU 34,00-34,96) para validar estrategias de enrutado en modelos pequenos.
- Prototipado de traduccion vi-en y ja-en en entornos de bajos recursos: los checkpoints de ~31M de parametros caben en cualquier GPU consumer y permiten inferencia local rapida para pruebas de concepto.
- Analisis de sesgo linguistico por par de idiomas: el repositorio reporta BLEU desglosado por vietnamita (39,21-40,18) y japones (28,67-29,64), lo que permite estudiar la brecha de rendimiento entre ambos pares.
- Reproducibilidad de experimentos: los ficheros `final.pt` y `best.pt` de cada variante permiten comparar el modelo al final del entrenamiento frente al de menor perdida de validacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (perplexity de test y BLEU sobre el conjunto de evaluacion):

| Variante | Parametros totales | Parametros activos | Test PPL | BLEU | BLEU vi | BLEU ja |
|---|---|---|---|---|---|---|
| Dense MLP | 31,20M | 31,20M | 5,86 | 34,67 | 39,93 | 29,30 |
| MoE 4e top-1 | 31,22M | 21,76M | 6,02 | 34,00 | 39,21 | 28,67 |
| MoE 4e top-2 | 31,22M | 24,91M | 5,90 | 34,46 | 39,73 | 29,08 |
| MoE 1 shared + 3 top-1 | 31,22M | 24,91M | 5,98 | 34,35 | 39,58 | 29,01 |
| MoE 4e top-2 (active-matched) | 43,81M | 31,21M | 5,69 | 34,96 | 40,18 | 29,64 |

No se han publicado comparaciones con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints de ~31M de parametros ocupan del orden de 125 MB en fp32 (4 bytes por parametro) y ~63 MB en fp16; la variante active-matched de 43,81M ocupa ~175 MB en fp32. El repositorio completo pesa 1,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien es viable la inferencia en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: carga directa con PyTorch mediante `torch.load` y `huggingface_hub.hf_hub_download`, usando las clases `TransformerConfig` y `DecoderOnlyTransformer` del repositorio de codigo de la asignatura (`src.models`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada. Como referencia interna, la comparativa entre las cinco variantes del propio repositorio se recoge en la tabla de benchmarks.

## Limitaciones y advertencias

- Modelo academico de asignatura: no esta pensado para uso en produccion ni ha pasado evaluaciones de seguridad o robustez.
- Licencia no disponible: no se especifican terminos de uso, por lo que no se puede asumir permiso para uso comercial.
- Entrenado con solo 60M de tokens por variante, lo que limita la cobertura linguistica y la calidad frente a modelos de traduccion de mayor escala.
- Rendimiento notablemente inferior en japones-ingles (BLEU 28,67-29,64) que en vietnamita-ingles (BLEU 39,21-40,18).
- No se documenta la longitud de contexto soportada, la tokenizacion ni la composicion del dataset de entrenamiento.
- Riesgo de alucinacion y de traducciones incorrectas en dominios fuera de la distribucion del corpus `belumind/en-vi-ja-curated-500k-triplets`.
- La carga de los checkpoints depende de clases externas (`src.models`) del repositorio de codigo de la asignatura, no incluidas en el repositorio de Hugging Face.
- Sin informacion sobre sesgos conocidos ni sobre procesos de alineacion (RLHF/DPO).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sri-harini-m/anlp-a2-part1
- Carpeta de la variante densa: https://huggingface.co/sri-harini-m/anlp-a2-part1/tree/main/dense
- Carpeta MoE 4e top-1: https://huggingface.co/sri-harini-m/anlp-a2-part1/tree/main/moe_4e_top1
- Carpeta MoE 4e top-2: https://huggingface.co/sri-harini-m/anlp-a2-part1/tree/main/moe_4e_top2
- Carpeta MoE shared 1+3: https://huggingface.co/sri-harini-m/anlp-a2-part1/tree/main/moe_shared_1p3
- Carpeta MoE 4e top-2 active-matched: https://huggingface.co/sri-harini-m/anlp-a2-part1/tree/main/moe_4e_top2_active_matched
- Registros de entrenamiento en WandB: https://wandb.ai/sriharini-m-iiit-hyderabad/anlp-assignment-2
