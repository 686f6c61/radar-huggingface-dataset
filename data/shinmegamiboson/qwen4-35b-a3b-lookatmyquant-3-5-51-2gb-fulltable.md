# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable es una cuantización extrema del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen, empaquetado por el usuario independiente shinmegamiboson mediante su herramienta LookAtMyQuant. El resultado es un checkpoint que permite ejecutar el modelo completo con un pico de solo 3,5 GB de RAM, manteniendo en disco (flash) 51,2 GB de pesos y tablas dispersas en BF16 de 16 bits sin tocar.

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, e incorpora tablas dispersas de n-gramas (una tabla de n-gramas de capa 1 compartida de 40,96 GB y un embedding de tokens de entrada de 1,02 GB) que se mantienen íntegras en 16 bits. La innovación del empaquetado reside en mantener residentes en memoria las capas densas, la cabeza de salida, los routers conmutables y los 644 expertos enrutados más calientes (2,79 GB de pesos calientes), más una caché LRU de 256 MB de expertos fríos y unos 0,45 GB de caché KV y sobrecarga de ejecución.

Es relevante ahora porque demuestra que un modelo MoE de 35B puede desplegarse en hardware de consumo y dispositivos móviles (Apple Silicon vía MLX, NVIDIA CUDA) con una huella de RAM muy reducida, a costa de leer pesos desde disco flash durante la decodificación. La ficha corresponde a una cuantización de terceros, no al modelo oficial de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con tablas dispersas de n-gramas |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Checkpoint empaquetado con streaming desde disco; pesos calientes en memoria, tablas dispersas en BF16 16 bits; visión en tiers 2.5bpw, 4.0bpw, 5.5bpw y bf16; MTP en 3 bits |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | Checkpoint propietario `qwen4-packed-1-split` para la librería trellis / lookatmyquant (no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos por token. Sobre esa base, el empaquetado LookAtMyQuant divide el checkpoint en dos partes: pesos calientes residentes en RAM (capas densas, cabeza de salida, routers y 644 expertos enrutados más calientes, 2,79 GB) y pesos fríos que se leen desde disco flash bajo demanda (hasta 51,2 GB en el split completo). Las tablas dispersas se conservan íntegras en BF16: un embedding de tokens de entrada de 1,02 GB que se transmite con 0 MB de RAM y una tabla compartida de n-gramas de capa 1 de 40,96 GB alojada en el repositorio ngram-bf16 (54,01 GB totales en disco).

El sistema ofrece tres modos de router (`stock`, `balanced`, `fast`) que intercambian tasa de acierto en RAM/LRU por lectura de flash por token. En modo `stock`, todos los pesos de expertos, routers y tablas dispersas coinciden con el checkpoint LookAtMyQuant-11.8GB-FullTable. El paquete incluye decodificación especulativa nativa mediante Multi-Token Prediction (MTP) de 3 bits (373,6 MB, 3,054 tokens por paso de verificación, greedy sin pérdida y muestreo por temperatura) y capacidades de visión mediante un repositorio separado. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni proceso de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, conversacional).
- Razonamiento matemático de competición: 96,33% en AIME 2025 según la model card.
- Razonamiento científico de posgrado: 86,03% en GPQA Diamond.
- Generación de código: 70,86% en LiveCodeBench v6.
- Conocimiento factual de entidades raras: 25,56% en PopQA y KL factual de cola larga de 0,7426 en held-out.
- Decodificación especulativa nativa mediante MTP (opción `--mtp`).
- Capacidades multimodales de visión mediante `--image`, con tiers de precisión 2.5bpw, 4.0bpw, 5.5bpw y bf16, y modos de memoria `auto`, `offload`, `stream`, `resident` y `cpu`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modelo base es de razonamiento.
- Capacidades multilingües: limitadas a inglés (`en`) según la model card.

## Casos de uso

- Inferencia en Apple Silicon con RAM limitada: usar el modo `stock` con MLX permite ejecutar un MoE de 35B con 3,5 GB de pico de RAM, adecuado para portátiles Mac con memoria unificada moderada que no podrían cargar el modelo completo.
- Despliegue en dispositivos móviles o edge: el modo `fast` con streaming desde flash (78,1 MB de lectura fría por token, 2,5 tokens/s en H100) permite servir generación de texto en hardware con poca memoria y almacenamiento flash amplio.
- Razonamiento matemático asistido: con 96,33% en AIME 2025, el modelo es adecuado para resolver problemas de competición paso a paso con `--max-tokens` amplio, siempre que se acepte la latencia de lectura desde disco.
- Evaluación científica y QA de posgrado: el 86,03% en GPQA Diamond lo hace útil para responder preguntas de nivel doctorado en dominios STEM, con la salvedad de que el conocimiento factual de entidades raras es bajo (25,56% en PopQA).
- Análisis de gráficos e imágenes: con `--image chart.png` y el tier de visión bf16 (893,1 MB) se pueden extraer valores y tendencias de figuras, útil en pipelines de documentación técnica o informes.
- Generación de código en entornos con GPU de consumo: el 70,86% en LiveCodeBench v6 y el soporte CUDA permiten usar el modelo para autocompletado y generación de funciones en estaciones de trabajo con H100 o GPUs con suficiente memoria para los 3,28 GB de VRAM pico.
- Prototipado de investigación sobre cuantización extrema: sirve como banco de pruebas para estudiar el equilibrio entre tasa de acierto de caché LRU, lectura de flash y calidad (KL de pensamiento held-out de 0,0176 en `stock`).

## Benchmarks y rendimiento

Resultados reportados en la model card para el checkpoint (suite `xhigh` de 1.419 completions, modo `stock`):

| Benchmark | Resultado |
|---|---|
| AIME 2025 | 96,33% |
| GPQA Diamond | 86,03% |
| LiveCodeBench v6 | 70,86% |
| PopQA (entidades raras) | 25,56% |
| KL factual de cola larga (held-out) | 0,7426 |
| Suite `xhigh` global | 84,41% |

Rendimiento de los modos de router verificado en NVIDIA H100 CUDA:

| Modo de router | Tasa de acierto RAM+LRU (%) | Lectura fría de flash por token (MB) | KL de pensamiento held-out (nats/tok) | VRAM pico H100 (GB) | Decodificación H100 (tokens/s) |
|---|---:|---:|---:|---:|---:|
| `stock` | 38,9 | 195,4 | 0,0176 | 3,28 | 2,0 |
| `balanced` | 60,5 | 128,0 | 0,0400 | 3,28 | 2,4 |
| `fast` | 76,4 | 78,1 | 0,0470 | 3,28 | 2,5 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,28 GB de VRAM pico asignada en H100 en los tres modos de router; 3,50 GB de pico de RAM (2,79 GB de pesos calientes + 256 MB de caché LRU + ~0,45 GB de caché KV y sobrecarga).
- Almacenamiento: 51,2 GB en disco para el split completo más 54,01 GB totales del repositorio ngram-bf16 (40,96 GB de tabla compartida + 1,02 GB de embedding), descargada una sola vez con 0 MB de memoria extra.
- GPU recomendadas: NVIDIA H100 para los datos verificados; soporte CUDA genérico y Apple Silicon vía MLX. No se especifican otras GPU concretas.
- ¿Cabe en GPU de consumo? Sí, en términos de VRAM (3,28 GB), aunque el rendimiento depende de la velocidad de lectura del almacenamiento flash y no de la GPU.
- Opciones de despliegue: librería `lookatmyquant >= 0.6.2` (con extra `[cuda]` para NVIDIA) y CLI `lamq generate`; MLX en Apple Silicon; MTP requiere `lookatmyquant >= 0.7.0`. No compatible con vLLM, llama.cpp, Ollama ni TGI según el formato propietario.
- Latencia y throughput: 2,0 tokens/s en `stock`, 2,4 en `balanced` y 2,5 en `fast` sobre H100. El modo MTP logra 3,054 tokens por paso de verificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable | 35B | 3B | no disponible | no disponible | propietario lookatmyquant | 3,5 GB pico RAM, streaming desde flash |
| Qwen4-35B-A3B-LookAtMyQuant-11.8GB-FullTable | 35B | 3B | no disponible | no disponible | propietario lookatmyquant | 11,8 GB, referencia de calidad `stock` |
| Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB | 35B | 3B | no disponible | no disponible | propietario lookatmyquant | Descarga compacta de 19,93 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | no disponible | Modelo original sin cuantizar |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Cuantización de terceros: no es un modelo oficial de Qwen; la calidad depende de la herramienta LookAtMyQuant y del modo de router elegido.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones legales del checkpoint ni del modelo base.
- Idiomas: solo inglés (`en`); no hay soporte multilingüe declarado.
- Contexto: la longitud de contexto no está documentada en la información disponible.
- Alucinación: el bajo rendimiento en PopQA (25,56%) y el KL factual de cola larga (0,7426) indican degradación en conocimiento de entidades raras.
- Pérdida de calidad según modo: el modo `fast` aumenta el KL de pensamiento de 0,0176 a 0,0470 nats/tok respecto a `stock`.
- Throughput muy bajo: 2,0-2,5 tokens/s en H100, limitado por la lectura de flash (hasta 195,4 MB por token en `stock`); no apto para aplicaciones interactivas de baja latencia.
- Dependencia de almacenamiento: requiere 51,2 GB en disco más la tabla compartida de 40,96 GB; el rendimiento depende de la velocidad del almacenamiento.
- Formato propietario: no compatible con ecosistemas estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita su integración en producción.
- Visión y MTP son módulos separados con requisitos de versión específicos (`lookatmyquant >= 0.7.0`).
- Riesgo de sesgos: no documentado en la información disponible.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de referencia 11.8 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.8GB-FullTable
- Descarga compacta 17.1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB
- Tabla de n-gramas compartida: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16
- Módulo MTP: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Módulo de visión: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-vision
- Repositorio de la herramienta: https://github.com/ShinMegamiBoson/lookatmyquant
