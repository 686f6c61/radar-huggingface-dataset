# xv0y5ncu/SmolLM3-3B-trellis-3inst-5bpw

## Resumen

SmolLM3-3B-trellis-3inst-5bpw es un checkpoint cuantizado de SmolLM3-3B, el modelo de lenguaje de 3.000 millones de parametros desarrollado por HuggingFaceTB, generado por el usuario xv0y5ncu mediante la herramienta GLQ (cnygaard/glq) con cuantizacion trellis (TCQ, del tipo QTIP) a 5 bits por peso. La cuantizacion emplea cuantizacion vectorial residual apilada: una etapa primaria con K=4 y una etapa residual con K=1, lo que reduce el peso en disco a 2,29 GB frente a los aproximadamente 6 GB en bf16.

El checkpoint es relevante para la comunidad de inferencia eficiente porque demuestra que la cuantizacion trellis a 5 bpw conserva practicamente la perplejidad del modelo original (9,1402 frente a 9,1220 en bf16 sobre WikiText-2), con una degradacion muy inferior a la de 4 bpw (9,2299). Ademas, sirve como caso practico de integracion de formatos de cuantizacion no estandar en vLLM y transformers mediante plugins, algo cada vez mas habitual en el despliegue de modelos abiertos en GPU de consumo.

El modelo base SmolLM3-3B es un transformer hibrido de razonamiento con modo thinking y modo no-think, entrenado por HuggingFaceTB. Los metadatos del Hub declaran 1.143.544.832 parametros de pesos completos, aunque el modelo base se denomina comercialmente 3B; no se detalla en la informacion disponible la razon de esa discrepancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de razonamiento (modelo base SmolLM3-3B) con pesos cuantizados en formato trellis/TCQ |
| Parametros totales | 1.143.544.832 (metadatos del Hub); el modelo base se denomina SmolLM3-3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona presupuestos de 32k tokens para el modo thinking) |
| Tipos de cuantizacion | Trellis (TCQ) a 5 bits por peso, cuantizacion vectorial residual apilada (K=4 primaria + K=1 residual), variante 3inst |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (libreria trellis, requiere glq >= 0.8.0) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM3-3B de HuggingFaceTB, un transformer de razonamiento hibrido que alterna entre un modo thinking y un modo no-think. La model card de este checkpoint no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, atencion, datos de entrenamiento o uso de RLHF/DPO), por lo que esos datos deben consultarse en la ficha del modelo original.

La innovacion tecnica de este checkpoint reside en el esquema de cuantizacion. GLQ aplica un codebook trellis de estilo QTIP con cuantizacion vectorial residual apilada: una etapa primaria con K=4 y una etapa residual con K=1, seleccionada mediante la variable de entorno GLQ_TRELLIS_VARIANT=3inst en tiempo de cuantizacion. El checkpoint se genero con el comando `glq-quantize --codebook trellis --bpw 5 --nsamples 128`. A 5 bpw, la etapa residual usa K=1, la tasa mas estrecha que soporta el formato, cuyo desempaquetado de bits abarca dos lanes; ese camino se valida con un test de espejo de bits en CPU contra el decodificador en torch puro antes de pasar a CUDA. El checkpoint registra `variant: 3inst` en su configuracion, de modo que el decodificador se autoselecciona.

## Capacidades

- Generacion de texto y razonamiento en dos modos: thinking (generaciones de aproximadamente 14.000-15.000 tokens con presupuesto de 32k) y no-think (aproximadamente 1.800 tokens).
- Razonamiento matematico verificable: la model card documenta una generacion completa de 562 tokens que razona 17 x 23 y responde 391.
- Capacidades del modelo base SmolLM3-3B (codigo, matematicas, multilingue, tool calling) no detalladas en la informacion de este checkpoint; deben consultarse en la ficha del modelo base.
- Soporte de despliegue mediante plugin de vLLM y mediante transformers con `glq.hf_integration`.
- No se documentan capacidades de vision, audio ni agentes en la informacion disponible.

## Casos de uso

- Despliegue en GPU con poca memoria: el checkpoint ocupa 2,29 GB en disco, por lo que puede servirse en GPUs de consumo con 4-6 GB de VRAM libre, algo inviable con el modelo en bf16 (aproximadamente 6 GB de pesos).
- Servicio de razonamiento con vLLM: el plugin de GLQ se registra via `vllm.general_plugins` y permite levantar el modelo con `vllm serve ... --quantization glq`, adecuado para APIs internas de generacion con modo thinking controlado por presupuesto de tokens.
- Evaluacion de tecnicas de cuantizacion: el checkpoint incluye perplejidades comparadas de la escalera completa (bf16, 6, 5 y 4 bpw) sobre WikiText-2, lo que lo convierte en una referencia para validar decodificadores trellis y detectar el fallo silencioso de la etapa residual.
- Prototipado en transformers: la integracion `glq.hf_integration` permite cargar el modelo con `AutoModelForCausalLM.from_pretrained` en bfloat16 sobre CUDA para experimentos de investigacion sin infraestructura de servido.
- Inferencia en entornos con ancho de banda de memoria limitado: segun la model card, la ventaja de velocidad de GLQ proviene de leer menos memoria de pesos, por lo que el beneficio es mayor en GPUs con poco ancho de banda.
- Generacion de razonamiento verificable en tareas aritmeticas: el modo thinking permite cadenas de razonamiento largas, util para tareas de matematicas basicas en las que se necesita trazabilidad del razonamiento.

## Benchmarks y rendimiento

Perplejidad sobre WikiText-2, segun la model card, comparando los escalones de cuantizacion del mismo modelo base:

| Configuracion | PPL |
|---|---|
| bf16 | 9,1220 |
| trellis 6 bpw | 9,1310 |
| trellis 5 bpw (este checkpoint) | 9,1402 |
| trellis 4 bpw | 9,2299 |

Rendimiento de decodificacion: aproximadamente 122 tokens por segundo con batch 1 en una RTX PRO 6000 Blackwell bajo vLLM 0.25.1. La model card advierte que este dato esta acotado a esa tarjeta y que la ventaja de GLQ es mayor en GPUs con menos ancho de banda.

No se han publicado resultados de benchmarks downstream (AIME, MMLU-Pro ni otros) en la informacion disponible. La model card indica explicitamente que la perplejidad solo establece que la decodificacion es correcta, no que la calidad de razonamiento iguale a bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB de pesos (5 bpw) mas memoria para KV cache y activaciones; el modelo base en bf16 rondaria los 6 GB.
- GPU recomendadas: la model card reporta mediciones en RTX PRO 6000 Blackwell (96 GB); por tamano de pesos, el checkpoint cabe en GPUs de consumo con 4-6 GB de VRAM libre, aunque no hay mediciones publicadas en esas tarjetas.
- Cabe en GPU de consumo: si, segun el tamano en disco de 2,29 GB; no se documenta la VRAM exacta minima ni el rendimiento en tarjetas concretas.
- Opciones de despliegue: vLLM (requiere glq >= 0.8.0 con `--quantization glq`) y transformers con `glq.hf_integration`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 122 tok/s a B=1 en RTX PRO 6000 Blackwell con vLLM 0.25.1. La model card senala que la decodificacion de dos etapas cuesta aproximadamente 1,9 veces el kernel de 4 bpw a batch 1, y que el prefill se ve mucho menos afectado porque usa la rama densa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B bf16 (base) | 3B (denominacion comercial; 1.143.544.832 en metadatos de este checkpoint) | No disponible | PPL WikiText-2: 9,1220 | Apache 2.0 | HuggingFaceTB/SmolLM3-3B |
| Este checkpoint (trellis 5 bpw) | Mismo modelo base | No disponible | PPL WikiText-2: 9,1402; ~122 tok/s en RTX PRO 6000 Blackwell | Apache 2.0 | Hub, requiere glq >= 0.8.0 |
| Trellis 4 bpw (mismo modelo base) | Mismo modelo base | No disponible | PPL WikiText-2: 9,2299 | Apache 2.0 | No se proporciona enlace |
| Trellis 6 bpw (mismo modelo base) | Mismo modelo base | No disponible | PPL WikiText-2: 9,1310 | Apache 2.0 | No se proporciona enlace |

No se dispone de datos de otros modelos comparables de 3B en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere glq >= 0.8.0: versiones anteriores decodifican solo la etapa primaria y producen calidad de 4 bpw de forma silenciosa, sin error.
- No hay benchmarks downstream (AIME, MMLU-Pro ni otros); la perplejidad solo valida que la decodificacion es correcta, no la calidad de razonamiento.
- Los dos modos de SmolLM3 difieren en mas de 10 veces la longitud de salida (aproximadamente 14.000-15.000 tokens en thinking frente a aproximadamente 1.800 en no-think); hay que verificar el modo por la longitud generada, no por un flag ni por el prompt renderizado. Un presupuesto de 96 tokens solo devuelve la etiqueta think de apertura.
- La decodificacion de dos etapas cuesta aproximadamente 1,9 veces el kernel de 4 bpw a batch 1; el coste es arquitectonico (el coste de decodificacion trellis es por estado de trellis, no por bit).
- El rendimiento medido (~122 tok/s) esta acotado a una RTX PRO 6000 Blackwell; no hay datos en otras GPUs.
- Idiomas soportados no disponibles en la informacion proporcionada; deben consultarse en la ficha del modelo base.
- Licencia Apache 2.0 heredada del modelo base; no se anaden restricciones adicionales en la informacion disponible.
- Riesgo de alucinacion y sesgos del modelo base no documentados en esta ficha; deben consultarse en la ficha de SmolLM3-3B.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/SmolLM3-3B-trellis-3inst-5bpw
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio GLQ: https://github.com/cnygaard/glq
