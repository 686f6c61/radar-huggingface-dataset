# ulmentflam/gpt2-124m-fineweb-fp8-mojo

## Resumen

GPT-2 124M fine-tuned desde cero sobre FineWeb es un artefacto de entrenamiento publicado por el usuario ulmentflam. Se trata de un modelo GPT-2 de 124,4 millones de parámetros (12 capas, 12 cabezas de atención, 768 canales) inicializado aleatoriamente, sin warm-start desde los pesos originales de GPT-2, y entrenado durante una época sobre la muestra clásica de 10.000 millones de tokens del dataset FineWeb. El entrenamiento se realizó con llm.mojo, un port en Mojo/MAX del proyecto llm.c de Andrej Karpathy, en precisión fp8 (e4m3) para las GEMM lineales por bloque.

El modelo no pretende ser un estado del arte: el propio autor lo describe como una referencia de reproducibilidad y un artefacto de una ejecución de entrenamiento concreta. A esta escala y con este presupuesto de datos, GPT-2 genera texto localmente coherente pero con capacidad limitada. Su interés radica en documentar un pipeline completo de entrenamiento en Mojo con fp8 y en servir como banco de pruebas para herramientas de inferencia compatibles con el formato de llm.c/llm.mojo.

La relevancia actual es principalmente metodológica: demuestra un flujo de entrenamiento reproducible con precisión fp8 y escalado diferido, e incluye una corrección documentada de un bug silencioso en el kernel de gradientes de sesgo. El repositorio tiene 20 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (12 capas, 12 cabezas, 768 canales) |
| Parametros totales | 124.439.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (arquitectura GPT-2 estándar, 1024 tokens por configuración típica, no confirmado en la model card) |
| Tipos de cuantizacion | Entrenamiento en fp8 (e4m3) para GEMM lineales; pesos exportados en safetensors (precisión de exportación no detallada) |
| Idiomas soportados | en |
| Licencia | mitnc-1.0 (MIT + NO CLAUDE) |
| Formato de pesos | safetensors (`model.safetensors`), checkpoint binario llm.mojo/llm.c (`model_22345.bin`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 estándar: transformer decoder-only con 12 capas, 12 cabezas de atención y dimensión de modelo de 768. Se entrenó desde inicialización aleatoria, sin partir de los pesos oficiales de GPT-2, durante una época sobre la muestra `sample-10BT` de FineWeb clásico con tokenizador BPE de GPT-2. El entrenamiento comprendió 22.345 pasos con un batch de 458.752 tokens por paso, tasa de aprendizaje cosenoidal con pico de 6e-4, 700 pasos de warmup, decaimiento hasta 0 y weight decay de 0,1. La paralelización fue de tipo data parallel ZeRO-1 sobre 7 GPU RTX PRO 6000 Blackwell Max-Q.

La innovación técnica destacable es el uso de fp8 (e4m3) en todas las GEMM lineales por bloque, con escalado diferido basado en un historial de amax de 16 pasos, manteniendo los parámetros en bf16 y el optimizador en fp32. Además, la model card documenta la corrección de un defecto previo: un overrun de buffer scratch en el kernel fusionado de gradientes de sesgo provocaba que varios tensores de sesgo no recibieran gradiente en ningún paso; el export ahora rechaza publicar checkpoints cuyos sesgos de matmul sean todos cero. El throughput reportado es de aproximadamente 551.020 tokens por segundo (830,7 ms por paso, mediana de los últimos 500 pasos).

## Capacidades

- Generación de texto autoregresiva en inglés con calidad localmente coherente, limitada por el tamaño y el presupuesto de datos.
- Razonamiento y conocimiento factual muy limitados, propios de un modelo de 124M entrenado con 10B de tokens.
- Generación de código y matemáticas: capacidad muy reducida y no documentada en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés según los metadatos.
- Capacidades especiales (visión, audio, modo thinking): no disponible.
- Carga mediante `transformers` como `GPT2LMHeadModel` y mediante `infer_gpt2.mojo` desde `.bin`, `.safetensors` o directamente desde el Hub con `--hf`.

## Casos de uso

- Reproducibilidad de entrenamiento: sirve como referencia verificable de una ejecución completa en llm.mojo con fp8, permitiendo a investigadores reproducir el pipeline con los comandos documentados en la model card.
- Validación de kernels y herramientas de entrenamiento: al ser un modelo pequeño con checkpoint binario y safetensors, es útil para comprobar que kernels de gradientes y exportaciones producen resultados correctos (por ejemplo, detectando sesgos que permanecen a cero).
- Pruebas de integración de inferencia: se puede cargar con `transformers` como `GPT2LMHeadModel` y con TGI (tag `text-generation-inference`), lo que facilita validar pipelines de despliegue con un modelo de bajo coste.
- Benchmarking de cuantización y precisión: su tamaño de 124M y su entrenamiento en fp8 lo convierten en un banco de pruebas para comparar latencia y pérdida de calidad entre formatos de exportación.
- Educación y demostraciones: permite ilustrar el ciclo completo de entrenamiento desde cero (tokenización, data loading, optimización, evaluación) sin requerir grandes recursos de cómputo.
- Evaluación comparativa de frameworks Mojo/MAX frente a implementaciones CUDA: el código llm.mojo permite medir rendimiento del port frente a llm.c original en condiciones controladas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Final validation loss | 3.2983 |
| Final train loss | 3.3290 |
| HellaSwag (acc_norm) | 3000/10042 = 29,87 % (IC 95 % de Wilson [29,0 %, 30,8 %]) |
| Throughput de entrenamiento | ~551.020 tok/s (830,7 ms/paso, mediana de los últimos 500 pasos) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por el tamaño de 124M parámetros y el repositorio de 1,0 GB, es esperable que quepa en GPU consumer, pero no se documentan cifras concretas.
- GPU recomendadas: no disponible para inferencia; para entrenamiento se emplearon 7 RTX PRO 6000 Blackwell Max-Q con ZeRO-1.
- Cabe en GPU consumer: no confirmado explícitamente, aunque el tamaño del modelo es compatible con GPUs de gama media por su reducido número de parámetros.
- Opciones de despliegue: `transformers` (`GPT2LMHeadModel`), text-generation-inference (tag `text-generation-inference`), `infer_gpt2.mojo` con soporte para `--hf`, y presumiblemente llama.cpp/Ollama si se convierte a GGUF (no documentado en la model card).
- Latencia y throughput estimados: no disponible para inferencia; solo se reporta throughput de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-124m-fineweb-fp8-mojo | 124,4 M | no disponible | HellaSwag 29,87 % | mitnc-1.0 (MIT + NO CLAUDE) | Hugging Face, 20 descargas |
| GPT-2 124M oficial (OpenAI) | 124 M | 1024 tokens | HellaSwag ~30-31 % (referencia habitual) | MIT | Ampliamente disponible |
| Modelos GPT-2 de 124M reentrenados en FineWeb (no disponibles en la búsqueda) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la información proporcionada para establecer comparaciones cuantitativas rigurosas con alternativas. La única referencia interna es el propio resultado de HellaSwag del modelo.

## Limitaciones y advertencias

- Capacidad limitada: el autor advierte explícitamente que, a esta escala y presupuesto de datos, GPT-2 produce texto localmente coherente pero no altamente capaz; no debe usarse para tareas que requieran razonamiento complejo o conocimiento factual fiable.
- Riesgo de alucinación: alto en proporción a su tamaño y presupuesto de entrenamiento; no hay documentación de mitigaciones como RLHF o DPO.
- Idioma: solo inglés; no hay soporte documentado para castellano ni otros idiomas.
- Contexto: no se documenta la longitud de contexto efectiva; la arquitectura GPT-2 estándar limita a 1024 tokens en configuraciones habituales, pero no se confirma en la model card.
- Licencia: MITNC-1.0 es una licencia source-available con permisos estilo MIT pero con una exclusión explícita de Anthropic; los usuarios independientes conservan la elección de herramientas según la sección 2(c). No es una licencia permisiva estándar y requiere revisión legal para uso comercial.
- Materiales de terceros: FineWeb y los ficheros del tokenizador conservan sus términos originales y requisitos de atribución; la licencia del modelo no los relicencia.
- Historial de entrenamiento: la versión anterior del checkpoint tenía un bug en el kernel de gradientes de sesgo (sesgos sin actualizar); esos pesos siguen accesibles en el historial de commits del repositorio, por lo que hay que asegurarse de usar la revisión corregida.
- Advertencia de uso en producción: el modelo está pensado como artefacto de reproducibilidad, no como modelo de producción.

## Enlaces

- Hugging Face: https://huggingface.co/ulmentflam/gpt2-124m-fineweb-fp8-mojo
- Repositorio llm.mojo: https://github.com/ulmentflam/llm.mojo
- Documentación del bug de sesgos: https://github.com/ulmentflam/llm.mojo/blob/main/docs/ai/dbias_scratch_overrun_silent_zero_bug.md
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- llm.c de Andrej Karpathy: https://github.com/karpathy/llm.c
