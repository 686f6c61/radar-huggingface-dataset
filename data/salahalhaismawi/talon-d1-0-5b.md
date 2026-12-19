# SalahALHaismawi/Talon-D1-0.5B

## Resumen

Talon-D1-0.5B es un modelo de lenguaje causal decoder-only desarrollado por Salah Al Haismawi y escrito desde cero en PyTorch, sin emplear las clases de modelo de la librería `transformers`. Implementa manualmente RMSNorm, RoPE, Grouped Query Attention, SwiGLU y capas Mixture-of-Experts, y utiliza el tokenizador BPE de GPT-2 con un vocabulario de 50.257 tokens. El repositorio contiene dos brazos de un estudio controlado: uno denso de 480 millones de parametros y otro MoE de 933 millones totales con 480 millones activos por token, ambos con dimension de modelo 1.024, 24 capas y contexto de 2.048 tokens.

El objetivo del proyecto es una comparacion controlada entre un transformer denso y uno MoE con parametros activos emparejados, entrenados una sola vez (semilla 1) durante una epoca sobre el mismo corpus congelado de 20.000 millones de tokens de FineWeb-Edu, con el mismo orden de datos y la misma configuracion de optimizacion. En esa ejecucion el brazo MoE alcanzo menor perdida en validacion que el denso (2,3777 frente a 2,4431 en el checkpoint final, 8.000 secuencias) y fue significativamente mas preciso en cuatro de diez benchmarks zero-shot (HellaSwag, BLiMP, LAMBADA y ARC-Easy).

Es relevante ahora por su enfoque de reproducibilidad: publica codigo, configuraciones, registros por item e historiales de entrenamiento, y documenta de forma explicita las incertidumbres del estudio (una sola semilla por brazo). No es un asistente: son modelos base que continuan texto y no han recibido ajuste por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con RMSNorm pre-norm, RoPE (base 10.000), GQA y SwiGLU; brazo denso y brazo MoE con enrutado top-2 |
| Parametros totales | 480.463.872 (denso) / 933.547.008 (MoE) |
| Parametros activos | 480.463.872 (denso) / 480.562.176 (MoE, +0,02 %) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura: dimension de modelo 1.024, 24 capas, atencion GQA con 16 cabezas de consulta, 8 cabezas clave-valor y dimension de cabeza 64; dimension oculta feedforward 4.096; en el brazo MoE, 12 de 24 capas (las impares) son MoE con 8 expertos de dimension 2.048 y enrutado top-2 sin limite de capacidad ni descarte de tokens; perdida auxiliar Switch con coeficiente 0,01; embeddings no atados, sin dropout y sin sesgos; vocabulario de 50.257 tokens (GPT-2 BPE).

## Arquitectura y entrenamiento

Ambos brazos comparten la pila de atencion y difieren unicamente en el bloque feedforward. El brazo denso usa una capa feedforward SwiGLU de dimension 4.096 en las 24 capas; el brazo MoE sustituye las capas impares por capas de mezcla de expertos con 8 expertos de dimension 2.048 cada uno y enrutado top-2 con logits del router en bfloat16, sin limite de capacidad ni descarte de tokens. La perdida auxiliar de equilibrio de carga es de tipo Switch con coeficiente 0,01. El entrenamiento se realizo con AdamW (betas 0,9 y 0,95, epsilon 1e-8, weight decay 0,1, recorte de gradiente 1,0), calentamiento lineal de 500 pasos hasta 3,0e-4 y decaimiento coseno hasta 3,0e-5, en precision bfloat16 con pesos maestros en float32, con paralelismo de datos distribuido sobre 8 GPU NVIDIA A100-SXM4-40GB en un unico nodo.

El corpus es FineWeb-Edu, tokenizado una vez con el tokenizador GPT-2 en un flujo congelado uint16: 9.765.625 secuencias de entrenamiento de 2.048 tokens, con el 0,5 % final reservado para validacion. Se procesaron 19.999.490.048 tokens en 38.146 pasos de optimizador, una epoca sin repeticion, con 524.288 tokens por paso. El software fue PyTorch 2.7.1, CUDA 12.8 y Flash Attention 2. Ambas ejecuciones se interrumpieron por preemptions de instancias spot y se reanudaron desde checkpoints; el intervalo de checkpoint fue de 1.000 pasos en el denso y 250 en el MoE, la unica diferencia de configuracion no arquitectonica. El repositorio incluye ademas un modelo base y un modelo instruct de enero de 2026, marcados como heredados y no correspondientes a los modelos del articulo.

## Capacidades

- Generacion de texto y continuacion de secuencias en ingles como modelo base (sin ajuste por instrucciones).
- Razonamiento y conocimiento general evaluados en zero-shot sobre diez benchmarks, con ventaja documentada del brazo MoE en HellaSwag, BLiMP, LAMBADA y ARC-Easy.
- Modelado de lenguaje y evaluacion de fluidez gramatical (BLiMP, con 67 sub-tareas).
- Capacidad de comparacion arquitectonica reproducible: los dos brazos permiten aislar el efecto del bloque feedforward MoE frente a denso con parametros activos emparejados.
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No dispone de capacidades de vision ni audio.
- Capacidades multilingues limitadas al ingles, segun la model card.

## Casos de uso

- Investigacion en arquitecturas MoE: comparar el brazo denso y el MoE en condiciones controladas para estudiar el efecto del enrutado top-2 sobre la perdida de validacion y el coste por paso, dado que ambos comparten corpus, orden de datos y optimizacion.
- Reproducibilidad de experimentos de escalado: reutilizar el codigo, las configuraciones y los registros por item de `main-study/supplementary/` para recalcular las cifras publicadas y verificar el metodo de comparacion emparejada.
- Docencia de implementacion desde cero: el modelo sirve como referencia didactica de RMSNorm, RoPE, GQA, SwiGLU y capas MoE escritas directamente en PyTorch sin las clases de `transformers`.
- Evaluacion de tecnicas de enrutamiento: el brazo MoE con 8 expertos, top-2 y perdida auxiliar Switch permite probar variantes de router, precision de logits o politicas de capacidad sin reentrenar desde cero.
- Generacion de texto en ingles como linea base: con 2.048 tokens de contexto y 480 millones de parametros activos, es adecuado como baseline de continuacion de texto en tareas de modelado de lenguaje de dominio general.
- Estudio de coste computacional: los datos de tiempo por paso (3,05 s denso frente a 4,85 s MoE en 8 GPU) permiten analizar el compromiso entre calidad y coste de entrenamiento en infraestructura A100-40GB.
- Analisis de calibracion y evaluacion estadistica: los intervalos bootstrap por bloques y las pruebas por item documentadas sirven como ejemplo practico de evaluacion con incertidumbre en modelos pequenos.

## Benchmarks y rendimiento

Los datos publicados en la model card se centran en perdida y perplexidad de validacion, no en puntuaciones numericas por benchmark.

| Metrica | Denso | MoE | Diferencia |
|---|---|---|---|
| Perdida de validacion en la ultima evaluacion registrada (paso 38.000) | 2,4400 | 2,3755 | 0,0645 nats |
| Perplexidad de validacion | 11,47 | 10,76 | no disponible |
| Perdida de validacion, checkpoint final, 8.000 secuencias (16,4 M tokens) | 2,4431 | 2,3777 | 0,0654 nats, IC 95 % 0,0647 a 0,0660 |
| Perdida de entrenamiento, media de los ultimos 1.000 pasos | 2,4467 | 2,3801 | 0,0666 nats |
| Tiempo mediano por paso en 8 GPU | 3,05 s | 4,85 s | MoE 1,59x mas lento |

Resultados por benchmark: el brazo MoE fue significativamente mas preciso en cuatro de diez benchmarks zero-shot (HellaSwag, BLiMP, LAMBADA y ARC-Easy) y el denso en ninguno. Tres de los cuatro (HellaSwag, LAMBADA y ARC-Easy) se mantienen al probar BLiMP con sus 67 sub-tareas como unidades y aplicar la correccion de Holm sobre las diez tareas. La ganancia en BLiMP es de 0,80 puntos, con intervalo del 95 % de -0,13 a +1,77 puntos sobre sub-tareas (p de permutacion de signos = 0,11). No se publican puntuaciones absolutas por benchmark en la informacion disponible. Todas las perdidas corresponden al termino de modelado de lenguaje y excluyen la perdida auxiliar del MoE; los intervalos son bootstrap por bloques emparejados sobre secuencias de validacion y describen solo el muestreo de datos de evaluacion, sin incertidumbre entre ejecuciones de entrenamiento al haber una sola semilla por brazo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia por tamano, el brazo denso de 480 millones de parametros ocupa aproximadamente 1 GB en float16 y el brazo MoE de 933 millones aproximadamente 1,9 GB en float16, sin contar cache KV ni overhead.
- GPU de entrenamiento documentadas: 8x NVIDIA A100-SXM4-40GB en un nodo (Google Cloud `a2-highgpu-8g`, instancias spot), para ambos brazos.
- GPU consumer: no se documenta compatibilidad ni rendimiento en GPU consumer; por tamano, ambos brazos caben en GPU consumer con cuantizacion o en float16, pero no hay datos publicados al respecto.
- Opciones de despliegue: no disponible. La model card no menciona vLLM, llama.cpp, Ollama ni TGI; el modelo se implementa con codigo propio en PyTorch y pesos en safetensors.
- Latencia y throughput: no disponibles para inferencia. En entrenamiento se documenta un tiempo mediano por paso de 3,05 s (denso) y 4,85 s (MoE) en 8 A100-40GB con 524.288 tokens por paso.
- Contexto: 2.048 tokens, lo que limita el coste de la cache KV en despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Talon-D1-0.5B (denso) | 480 M | 2.048 | Apache 2.0 | Modelo base, estudio controlado |
| Talon-D1-0.5B (MoE) | 933 M totales / 480 M activos | 2.048 | Apache 2.0 | Modelo base, estudio controlado |
| GPT-2 small | 124 M | 1.024 | MIT | Base, tokenizador GPT-2, muy inferior en tamano |
| GPT-2 medium | 355 M | 1.024 | MIT | Base, tokenizador GPT-2, menor contexto |
| GPT-2 large | 774 M | 1.024 | MIT | Base, tokenizador GPT-2, sin MoE |

La comparacion con GPT-2 se ofrece por compartir tokenizador BPE de 50.257 tokens y por ser modelos base de la misma familia de tamano; no se dispone de resultados de benchmarks comparativos directos en la informacion proporcionada. No se han identificado en la informacion disponible otros modelos MoE de 0,5 B activos con estudio controlado comparable.

## Limitaciones y advertencias

- Modelos base sin ajuste por instrucciones: continuan texto y no deben usarse como asistentes conversacionales.
- Una sola semilla por brazo: no puede atribuirse incertidumbre entre ejecuciones de entrenamiento a ninguna diferencia observada; los intervalos publicados describen solo el muestreo de datos de evaluacion.
- La ganancia del MoE en BLiMP no es concluyente: 0,80 puntos con intervalo del 95 % de -0,13 a +1,77 y p = 0,11 sobre sub-tareas.
- El MoE es 1,59x mas lento por paso que el denso en 8 A100-40GB; la comparacion a igual tiempo de reloj no esta controlada porque el brazo MoE se mediria a mitad de su calendario de entrenamiento.
- Contexto limitado a 2.048 tokens, insuficiente para tareas que requieran ventanas largas.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion propio de un modelo base de 480 millones de parametros activos entrenado sobre 20.000 millones de tokens; no hay datos de evaluacion de factualidad.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no se documentan restricciones adicionales.
- Los modelos base e instruct de enero de 2026 en `base/` e `instruct/` son heredados y no corresponden a los modelos del articulo; no deben confundirse con los brazos del estudio principal.
- El articulo asociado esta en preparacion (manuscrito), por lo que las cifras pueden cambiar en la version publicada.

## Enlaces

- Hugging Face: https://huggingface.co/SalahALHaismawi/Talon-D1-0.5B
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
- Articulo asociado: *Token for token: a matched-condition method for comparing dense and Mixture-of-Experts transformers* (manuscrito en preparacion; no se proporciona URL)
- Repositorio de codigo y material suplementario: rutas `main-study/code/` y `main-study/supplementary/` dentro del repositorio de Hugging Face del modelo
