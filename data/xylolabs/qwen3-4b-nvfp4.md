# Xylolabs/Qwen3-4B-NVFP4

## Resumen

Qwen3-4B-NVFP4 es una version cuantizada en formato NVFP4 del modelo Qwen3-4B de Alibaba Qwen, publicada por Xylolabs. Se trata de una conversión de pesos a 4 bits en punto flotante (NVFP4) con activaciones en 16 bits (esquema W4A16), generada con las herramientas de NVIDIA ModelOpt. El objetivo es reducir el peso en memoria del modelo base (2.822 GB en un único shard) manteniendo una fidelidad alta respecto al original en BF16, lo que facilita su despliegue en GPUs con soporte de FP4, principalmente la familia Blackwell de NVIDIA.

El modelo hereda la arquitectura y capacidades del Qwen3-4B original: un transformer denso de aproximadamente 4.000 millones de parametros con modo de razonamiento (etiquetas think), soporte multilingue, generacion de codigo, matematicas y tool calling. La contribucion de esta ficha es exclusivamente la cuantizacion: no se ha reentrenado ni ajustado el modelo, solo se han comprimido los pesos.

Es relevante ahora porque NVFP4 es un formato nativo de las GPUs Blackwell (B200, H200 con soporte adecuado, RTX 50xx) y permite servir modelos de 4B con una huella de memoria notablemente menor que BF16, con una degradacion medida muy contenida (KL de 0.0375 en WikiText-2 y 92.39% de acuerdo top-1 frente a BF16). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda Qwen3-4B) |
| Parametros totales | Aproximadamente 4.000 millones (modelo base Qwen3-4B; recuento sin verificar en esta ficha) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en FP4, activaciones en 16 bits), generado con ModelOpt |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 2.822 GB), compatible con transformers |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen3-4B original (revision `1cfa9a7208`), no un modelo entrenado desde cero. La arquitectura subyacente es un transformer denso de la familia Qwen3, con embeddings de tokens y cabeza de salida atados (`embed_tokens`/`lm_head` compartidos) y capas de normalizacion mantenidas en BF16 para preservar estabilidad numerica. Los pesos lineales se almacenan en NVFP4 (formato de 4 bits en punto flotante con escala por bloque), mientras que las activaciones se calculan en 16 bits, configuracion clasica W4A16.

La cuantizacion se realizo con NVIDIA ModelOpt y no incluye etapas de RLHF, DPO ni ajuste adicional: es puramente una conversion de precision. El autor publica metricas de fidelidad frente al modelo BF16 medidas en una H200 con `transformers 5.27.0`: divergencia KL de 0.037546 en WikiText-2 con 92.39% de acuerdo top-1, 0.057516 en chat con 92.94% top-1 y 0.031740 en texto reservado con 93.12% top-1. En la comprobacion de respuestas (answer check) obtiene 35/40 frente a 36/40 del BF16, sin regresiones y con 3 empates cercanos.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del Qwen3-4B base.
- Razonamiento explicito mediante etiquetas think (modo thinking del Qwen3 original).
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte de tool calling / function calling (capacidad del modelo base).
- Capacidad para agentes y razonamiento multi-paso (heredada del base).
- Capacidades multilingues (heredadas del base; la lista concreta de idiomas no esta disponible en la informacion proporcionada).
- Inferencia con pesos de 4 bits que reduce la huella de memoria frente a BF16.

## Casos de uso

- Despliegue en GPUs Blackwell con memoria limitada: al ocupar 2.822 GB en pesos, el modelo cabe holgadamente en GPUs de 16-24 GB con soporte FP4, permitiendo servir un modelo de 4B con margen para cache KV y contexto largo.
- Asistente conversacional de bajo coste: para chatbots multi-turno donde el coste por token y la huella de memoria importan mas que la precision absoluta, la degradacion medida (KL ~0.04) es aceptable para la mayoria de tareas conversacionales.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling del base permite integrarlo en flujos de revision o autocompletado, con la ventaja de un footprint reducido para ejecutarse en runners con GPU modestas.
- Prototipado e investigacion: util para experimentar con cuantizacion NVFP4 y comparar fidelidad frente a BF16 en tareas propias, dado que el autor publica scripts y CSV de metricas.
- Razonamiento con modo thinking en entornos con restricciones de VRAM: escenarios donde se necesita cadena de razonamiento pero no hay presupuesto para un modelo BF16 equivalente.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para medir el impacto de W4A16 NVFP4 frente a otras cuantizaciones (GPTQ, AWQ) sobre un mismo modelo base.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a BF16 (no benchmarks de tareas como MMLU o HumanEval). Se reproducen a continuacion:

| Metrica | NVFP4 | BF16 (referencia) |
|---|---:|---:|
| Tamano | 2.822 GB | No disponible |
| WikiText-2 KL | 0.037546 | 0 (referencia) |
| WikiText-2 top-1 | 92.39% | 100% (referencia) |
| Chat KL | 0.057516 | 0 (referencia) |
| Chat top-1 | 92.94% | 100% (referencia) |
| Texto reservado KL | 0.031740 | 0 (referencia) |
| Texto reservado top-1 | 93.12% | 100% (referencia) |
| Answer check | 35/40 | 36/40 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.8-3.5 GB solo para pesos; anadir cache KV segun longitud de contexto y batch.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 50xx) por soporte nativo de FP4; el autor midio en H200 con `transformers` y W4A16.
- Cabe en GPU de consumo: si, en tarjetas con soporte FP4 y al menos 8-12 GB de VRAM; en GPUs sin soporte nativo FP4 el rendimiento puede degradarse o requerir emulacion.
- Opciones de despliegue: `transformers` (verificado por el autor con la version 5.27.0), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM si soporta NVFP4 en la GPU objetivo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-NVFP4 | ~4B | No disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (BF16) | ~4B | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-4B (GPTQ/AWQ) | ~4B | No disponible | 4-bit GPTQ/AWQ | Apache 2.0 | Hugging Face |

La ventaja frente al BF16 es la reduccion de huella (2.822 GB) con una fidelidad medida alta; frente a GPTQ/AWQ, NVFP4 esta optimizado para hardware Blackwell. No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo cuantizado: introduce degradacion respecto a BF16 (KL ~0.03-0.06, top-1 ~92-93%), aceptable para muchas tareas pero no para aplicaciones que exijan maxima fidelidad.
- Dependencia de hardware: NVFP4 requiere GPUs con soporte nativo (Blackwell); en otras GPUs el rendimiento o la compatibilidad pueden verse comprometidos.
- Sesgos y alucinaciones: heredados del Qwen3-4B base; no se han documentado evaluaciones especificas de sesgo para esta cuantizacion.
- Idiomas: la lista concreta de idiomas soportados no esta disponible en la informacion proporcionada; se asume la del modelo base.
- Contexto: la longitud de contexto no se especifica en esta ficha; debe consultarse la model card del Qwen3-4B original.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar NOTICE y LICENSE del repositorio por si hay atribuciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
