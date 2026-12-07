# zyMaViewer/Ouro-1.4B-DFlash2

## Resumen

Ouro-1.4B-DFlash2 es un modelo borrador (draft) de decodificación especulativa entrenado específicamente para acelerar la inferencia del modelo objetivo ByteDance/Ouro-1.4B, un transformer recurrente con capas en bucle. Lo publica el usuario zyMaViewer junto con el proyecto LoopAhead, y su función no es generar texto de forma autónoma, sino proponer tokens candidatos que el modelo objetivo verifica en paralelo. Esto reduce el número de pasos de decodificación necesarios y, por tanto, la latencia de generación.

El borrador consta de cinco capas con tamaño oculto 2048 y 314.156.288 parámetros, y comparte los embeddings de tokens y la cabeza de lenguaje del modelo objetivo, lo que reduce su huella de memoria. Tras un token ancla propone siete tokens en paralelo (bloque de tamaño 8) que el objetivo de profundidad completa verifica. La innovación clave es que el borrador se entrena sobre características extraídas de cinco capas concretas del objetivo recurrente (capas 1, 24, 47, 70 y 93 de las 96 desenrolladas), lo que permite anticipar el comportamiento de un modelo con bucles.

Es relevante ahora porque la decodificación especulativa se ha consolidado como la técnica estándar para reducir latencia en producción, y este checkpoint demuestra cómo aplicar el paradigma a arquitecturas no convencionales como los transformers recurrentes o en bucle. Con licencia Apache 2.0 y pesos en BF16 Safetensors, está pensado para desplegarse con SGLang junto al modelo objetivo, no de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash2 sobre transformer recurrente (looped); 5 capas, hidden size 2048 |
| Parametros totales | 314.156.288 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en entrenamiento y evaluación (límite de contexto del objetivo) |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), 0,628 GB |

## Arquitectura y entrenamiento

El borrador es una red de cinco capas con tamaño oculto 2048 que consume características de cinco capas del objetivo Ouro-1.4B (salidas del decodificador en índices 1, 24, 47, 70 y 93 de las 96 capas desenrolladas, correspondientes a 4 bucles del objetivo). Incluye una convolución con kernel 2 y tamaño de grupo 16, y un selector de candidatos con rango 256 y top-k 16. Comparte los embeddings de tokens y la cabeza de lenguaje con el objetivo, de modo que el bloque de 8 posiciones (un ancla más siete propuestas) se decodifica en paralelo y el objetivo verifica las propuestas con su profundidad completa.

El entrenamiento parte de 20.000 prompts de entrenamiento y 256 prompts de validación disjuntos provenientes de Alpaca, CodeAlpaca y el split de entrenamiento de GSM8K. El objetivo congelado genera continuaciones (temperatura 0, semilla 1234, EOS normal, límites de generación/contexto de 1.024/2.048 tokens) y las respuestas fuente se descartan. SpecForge entrena el borrador durante 16.000 actualizaciones AdamW con batch efectivo 8, learning rate 0,0006, 4% de warmup, clipping de gradiente 1.0 y 512 anclas. La función de pérdida combina pérdida de tokens `lk_lambda`, pérdida del selector (coeficiente 1) y ponderación D-PACE (alpha 0.5). La validación cada 1.000 actualizaciones selecciona el paso 15.000 por máximo `eval/simulated_acc_len`.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa: propone hasta siete tokens por paso tras un ancla, verificados por el objetivo.
- Reducción de pasos de decodificación: MAT (media de tokens por paso de verificación) de 4,19 en la media de tareas evaluadas.
- Compatibilidad con el objetivo recurrente Ouro-1.4B, incluyendo la captura de características de capas intermedias y verificación nativa en SGLang con CUDA Graph.
- No genera texto de forma autónoma: requiere siempre el checkpoint objetivo cargado junto al borrador.
- Soporte limitado a inglés, según la model card.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Servicio de generación de texto de baja latencia: desplegar el objetivo Ouro-1.4B junto con este borrador en SGLang para reducir el tiempo por token en aplicaciones interactivas, aprovechando el speedup medio de 3,20× medido sobre autoregresivo.
- Generación de código asistida: en tareas tipo HumanEval+ el borrador alcanza 3,70× de speedup con MAT 5,15, adecuado para autocompletado en IDE donde la latencia percibida es crítica.
- Razonamiento matemático en producción: con speedups de 2,94× en MATH500 y 2,78× en GSM8K, útil para servicios de resolución de problemas que necesitan respuestas rápidas con el mismo modelo objetivo.
- Evaluación comparativa de decodificación especulativa: sirve como referencia reproducible para medir el impacto de DFlash2 frente a decodificación autoregresiva en arquitecturas recurrentes.
- Investigación en transformers en bucle: permite estudiar cómo se transfieren características entre capas desenrolladas de un modelo recurrente y un borrador superficial.
- Despliegue en hardware de consumo: con 0,628 GB de pesos BF16 del borrador más el objetivo, es viable en GPUs como la RTX 3090 usada en la evaluación, reduciendo el coste de servir el modelo.

## Benchmarks y rendimiento

Evaluación con decodificación greedy en RTX 3090, EOS normal y paradas de tarea, límites de generación/contexto 1.024/2.048. HumanEval+ usa 164 prompts; el resto, 128. La referencia autoregresiva usa cinco prompts en el mismo backend y GPU. El speedup y el MAT se promedian por igual entre tareas; MAT es tokens decodificados dividido por pasos de verificación.

| Benchmark | Speedup sobre AR | MAT |
|---|---:|---:|
| HumanEval+ | 3,70× | 5,15 |
| MBPP+ | 3,05× | 4,28 |
| MATH500 | 2,94× | 3,46 |
| BBH | 3,52× | 4,54 |
| GSM8K | 2,78× | 3,52 |
| **Media** | **3,20×** | **4,19** |

## Requisitos de hardware

- VRAM estimada: el borrador ocupa 0,628 GB en BF16; hay que sumar la del objetivo Ouro-1.4B (no disponible en la información proporcionada).
- GPU recomendadas: RTX 3090 (usada en la evaluación oficial); GPUs profesionales tipo A100 o H100 no se documentan explícitamente pero son compatibles con SGLang.
- Cabe en GPU de consumo: sí, el borrador por sí solo; el conjunto borrador + objetivo depende del tamaño del objetivo.
- Opciones de despliegue: SGLang con el ejemplo `examples/dflash2/serve.py` del repositorio LoopAhead, que registra el objetivo recurrente y el borrador, captura las cinco capas de características y usa verificación nativa con CUDA Graph.
- Latencia y throughput: speedup medio de 3,20× sobre autoregresivo y MAT de 4,19 en la evaluación publicada; no se proporcionan valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-1.4B-DFlash2 | Borrador especulativo DFlash2 | 314 M | 2.048 | Apache 2.0 | Hugging Face |
| ByteDance/Ouro-1.4B | Objetivo recurrente (modelo completo) | No disponible | No disponible | No disponible | Hugging Face |
| Borradores EAGLE/Medusa genéricos | Borradores especulativos | Variable | Depende del objetivo | Variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada; la comparativa se limita a la categoría y disponibilidad.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el checkpoint ByteDance/Ouro-1.4B cargado no puede generar texto.
- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está documentado.
- Ventana de contexto limitada a 2.048 tokens en entrenamiento y evaluación.
- El entrenamiento se basa en 20.000 prompts de Alpaca, CodeAlpaca y GSM8K, por lo que el dominio cubierto es acotado y puede no generalizar a otras tareas.
- Los speedups reportados se midieron en una RTX 3090 con configuración concreta; el rendimiento puede variar en otro hardware o backend.
- Riesgo de alucinación heredado del modelo objetivo, no evaluado de forma independiente para el borrador.
- No se documentan sesgos específicos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zyMaViewer/Ouro-1.4B-DFlash2
- Modelo objetivo: https://huggingface.co/ByteDance/Ouro-1.4B
- Repositorio LoopAhead: https://github.com/whucs21Mzy/loopahead
- Guía de entrenamiento y evaluación DFlash2: https://github.com/whucs21Mzy/loopahead/blob/main/docs/dflash2.md
- Ejemplo de servicio SGLang: https://github.com/whucs21Mzy/loopahead/tree/main/examples/dflash2
- Blog DFlash 2 (Inco AI): https://inco.ai/blog/dflash2/
- Paper: https://arxiv.org/abs/2611.40037
