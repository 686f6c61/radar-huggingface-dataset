# Xylolabs/Qwen4-35B-A3B-Strata

## Resumen

Qwen4-35B-A3B-Strata es una cuantizacion en formato `.strata` v1.2 del modelo multimodal Qwen4-35B-A3B de Qwen (Alibaba), publicada por Xylolabs. El modelo base es un transformer causal con encoder de vision, arquitectura MoE con 35B parametros totales y 3B activos, disenado por Qwen para inferencia eficiente en contextos largos de hasta 1.000.000 de tokens. Xylolabs ofrece tres niveles de compresion (Compact, Balanced y Ultra) que reducen el peso del modelo a 11,49 GB, 22,63 GB y 28,08 GB respectivamente, acompanados de sidecars n-gram PLE (Q4 y Q8_0), un drafter MTP y una torre de vision en BF16.

El paquete esta pensado para despliegues locales y self-hosted donde el peso en disco y la VRAM son la restriccion principal. Requiere el runtime `strata-q4-lite` (v0.1.74 o superior) y no es compatible con las rutas habituales de inferencia (vLLM, llama.cpp, Ollama) sin conversion previa. Se publica bajo licencia Apache-2.0, lo que permite uso comercial y modificacion.

Su relevancia radica en que demuestra una estrategia de cuantizacion mixta (S8_K/S6_K en el tronco, slabs por expertos enrutados, BF16 para normas y routers) con metricas de fidelidad medidas frente a BF16 (KL divergence media de 0,043 en Balanced y 0,033 en Ultra), lo que permite cuantificar la perdida de calidad antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE con encoder de vision; atencion hibrida (linear + sparse attention) |
| Parametros totales | 35B (3B activos) + 20B de n-gram embedding + 2B MTP |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens nativo (modelo base) |
| Tipos de cuantizacion | Strata v1.2 en tres niveles: Compact (11,49 GB), Balanced (22,63 GB), Ultra (28,08 GB); sidecars PLE-Q4 (11,52 GB) y PLE-Q8_0 (21,76 GB); drafter MTP 0,36 GB; torre de vision BF16 0,89 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.strata` v1.2 (propietario), GGUF para sidecars PLE, BF16 para vision y MTP |
| Dimension oculta | 2048 |
| Capas | 40 |
| Token embedding | 248.320 (padded) |
| N-gram embedding | 10.000.000 (bigramas/trigramas en capa 2) |
| Tamano del repo | 96,7 GB |
| Parametros de pesos (metadatos Hub) | 20.480.395.008 |

## Arquitectura y entrenamiento

Qwen4-35B-A3B se construye sobre la arquitectura Qwen4, que combina atencion lineal y atencion dispersa (sparse attention) para reducir el coste de cache KV y acelerar la inferencia en secuencias largas, alcanzando una ventana nativa de 1.000.000 de tokens. Incorpora n-gram embeddings (10M de bigramas y trigramas en la capa 2) que mejoran la calidad sin anadir computo ni memoria en el acelerador. El modelo es un MoE con 35B parametros totales y 3B activos, mas 20B de embeddings n-gram y 2B de un modulo MTP (multi-token prediction) que actua como drafter para decodificacion especulativa. El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO.

La cuantizacion Strata de Xylolabs aplica una estrategia mixta: el tronco usa pesos densos S8_K/S6_K con normas, routers y `conv1d` en BF16/FP32; los expertos enrutados se cuantizan con slabs de bits mixtos; el modulo MTP usa expertos S4_K con tronco BF16; y la torre de vision permanece en BF16. El nivel Compact queda por debajo de 4,5 bpw y esta orientado a entornos con memoria limitada. Los sidecars PLE (n-gram) se ofrecen en Q4 (11,52 GB) y Q8_0 (21,76 GB) para equilibrios distintos entre RAM de host y fidelidad.

## Capacidades

- Generacion de texto y razonamiento en un modelo multimodal image-text-to-text (entrada de imagenes y texto).
- Razonamiento multi-paso y modo de pensamiento con niveles de esfuerzo (segun la model card del modelo base).
- Capacidades agenticas de horizonte largo: la model card de Qwen4 destaca tareas sostenidas de knowledge work y uso de herramientas.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling (heredado del modelo base; la model card de Qwen4 menciona herramientas integradas en el servicio gestionado).
- Capacidades multilingues: no se detallan los idiomas soportados.
- Decodificacion especulativa mediante el drafter MTP incluido en el paquete.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso en el modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a la ventana nativa de 1.000.000 tokens del modelo base, manteniendo el historial completo sin truncar.
- Analisis de documentos e imagenes: al ser image-text-to-text con torre de vision en BF16, permite extraer informacion de capturas, diagramas y documentos escaneados junto con texto.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion de errores en tareas de varios pasos.
- Despliegue local en estaciones de trabajo: el nivel Compact (11,49 GB) cabe en GPUs consumer de 12-16 GB de VRAM, permitiendo asistentes de codigo o chat privados sin conexion a la nube.
- Agentes de horizonte largo: tareas de knowledge work que requieren mantener estado durante muchas interacciones, aprovechando la eficiencia de cache KV de la atencion hibrida.
- Desarrollo frontend y de videojuegos asistido: la model card de Qwen4 menciona mejoras en entregables visuales y creativos con herramientas profesionales.
- Servicio de inferencia con alto rendimiento: el nivel Balanced (22,63 GB, 24 GB de VRAM) ofrece una fidelidad cercana a BF16 (KL media de 0,043) adecuada para entornos de produccion con una sola GPU de 24 GB.
- Evaluacion de fidelidad de cuantizacion: los datos de KL y top-1 agreement permiten a equipos de investigacion comparar niveles antes de elegir un despliegue.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad frente a BF16 medidas en `strata-q4-lite` con `--kv fp16` y `PLE-Q8_0.gguf` sobre WikiText-2, chat y texto held-out:

| Nivel | Fichero | Tamano | VRAM | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---|---:|---|---:|---|---|---|
| Compact | `Qwen4-35B-A3B-Compact.strata` | 11,49 GB | 12-16 GB | 0,337735 | 0,417236 / 75,97% | 0,238948 / 79,05% | 0,357021 / 72,57% |
| Balanced | `Qwen4-35B-A3B-Balanced.strata` | 22,63 GB | 24 GB | 0,042947 | 0,052017 / 90,62% | 0,025514 / 92,81% | 0,051308 / 88,93% |
| Ultra | `Qwen4-35B-A3B-Ultra.strata` | 28,08 GB | 32 GB+ | 0,032505 | 0,037684 / 91,87% | 0,018979 / 93,70% | 0,040851 / 90,22% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12-16 GB con Compact, 24 GB con Balanced, 32 GB o mas con Ultra (segun la model card).
- RAM de host: 16-32 GB para el sidecar PLE-Q4; 32 GB o mas para PLE-Q8_0.
- GPU recomendadas: no se especifican modelos concretos; por los requisitos de VRAM, encajan GPUs de 16 GB (RTX 4080/4090, A4000) para Compact, de 24 GB (RTX 4090, A5000, L4) para Balanced, y de 32 GB o mas (A100 40GB, H100, RTX 5090) para Ultra.
- Cabe en GPU consumer: si, con el nivel Compact en GPUs de 12-16 GB y con Balanced en RTX 4090 de 24 GB.
- Opciones de despliegue: requiere `strata-q4-lite` (v0.1.74 o superior) con el comando `strata-q4-lite --model ... --ple-gguf ... --mtp ... --serve`. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero el formato `.strata` no lo es sin conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata (Compact/Balanced/Ultra) | 35B (3B activos) + 20B n-gram | 1.000.000 tokens | `.strata` v1.2 + GGUF sidecars | Apache-2.0 | Hugging Face (Xylolabs) |
| Qwen4-35B-A3B (base) | 35B (3B activos) + 20B n-gram | 1.000.000 tokens | Transformers (BF16), compatible con vLLM/SGLang | Apache-2.0 | Hugging Face (Qwen) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Servicio Qwen Cloud / blog Qwen |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El formato `.strata` v1.2 es propietario y requiere el runtime `strata-q4-lite`; no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversion.
- El nivel Compact esta por debajo de 4,5 bpw y muestra una perdida notable de fidelidad (KL media de 0,338 y top-1 agreement de 72,57% en held-out), por lo que no es recomendable para tareas sensibles a la precision.
- Los sidecars PLE-Q4 y PLE-Q8_0 consumen 16-32 GB o 32 GB o mas de RAM de host respectivamente, lo que puede limitar despliegues en maquinas con poca memoria.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento multilingue sin evaluacion previa.
- El paquete incluye la model card del modelo base Qwen4-35B-A3B con referencias a un servicio gestionado Qwen Cloud; las capacidades agenticas y de tool calling descritas corresponden al modelo base y pueden verse afectadas por la cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B, tambien Apache-2.0 segun la informacion disponible.
- El repositorio ocupa 96,7 GB, aunque solo se descargan los ficheros del nivel elegido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Strata
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio del runtime tensix-bfp-gptq (assets de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime Strata: https://huggingface.co/Niko1221/Strata
