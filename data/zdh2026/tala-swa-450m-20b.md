# zdh2026/TALA-SWA-450M-20B

## Resumen
TALA+SWA-450M-20B es un modelo de lenguaje base desarrollado por el usuario zdh2026 (equipo de investigacion vinculado a arXiv:2611.39694, "Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents"). Se trata de un transformer con bucle ("looped") de 18 capas fisicas ejecutadas cuatro veces, con 468.279.008 parametros unicos, derivado de la arquitectura TALA (Shared Token Latents) combinada con atencion de ventana deslizante (SWA). Resuelve el cuello de botella de memoria de la KV cache en transformers con bucle: en lugar de almacenar la KV de todas las recursiones, reutiliza el historial completo de la primera recursion y una ventana local de 64 tokens en las recursiones posteriores bajo un softmax causal conjunto.

El checkpoint corresponde al decaimiento WSD final tras 38.147 pasos y 20.000.014.336 posiciones procesadas sobre FineWeb-Edu, con vocabulario GPT-2 de 50.257 tokens y contexto de 4.096 tokens. Es relevante ahora porque demuestra que un modelo de ~468M de parametros con inferencia en bucle puede alcanzar 51,91% en CS9 (media de nueve tareas zero-shot) y 78,01% en NIAH6 (retrieval a 4K) con un coste de entrenamiento de 218,705 EFLOPs, ofreciendo una alternativa eficiente en memoria para despliegue en contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped), 18 capas fisicas, 4 recursiones, TALA + atencion de ventana deslizante (SWA) |
| Parametros totales | 468.279.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre FineWeb-Edu, mayoritariamente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 1.873.144.088 bytes) |

## Arquitectura y entrenamiento
El modelo es un transformer de tipo "looped" que ejecuta 18 capas fisicas cuatro veces. La innovacion principal es TALA (Shared Token Latents): a partir de la representacion inicial de cada token se deriva un "Base" (ancho 1.088), y en cada ejecucion de capa se calcula un "Stage" compacto (ancho 272) a partir del estado oculto actual. La atencion combina el historial completo de la primera recursion con una ventana local de 64 tokens en cada recursion posterior, todo bajo un softmax causal conjunto. Esto reduce drasticamente el almacenamiento de KV cache en contexto largo respecto a un transformer con bucle naive. El modelo tiene 32 dimensiones posicionales y usa atencion causal empaquetada con reinicio de posiciones.

El entrenamiento se realizo sobre FineWeb-Edu durante 20.000.014.336 posiciones procesadas (38.147 pasos con decaimiento WSD final), lo que supone un regimen de preentrenamiento relativamente modesto (218,705 EFLOPs). No se menciona RLHF, DPO ni ajuste por instrucciones; es un modelo base puro para completado de siguiente token. El vocabulario es el de GPT-2 (50.257 tokens, EOT ID 50.256) codificado con tiktoken.

## Capacidades
- Generacion de texto autoregresiva (completado de siguiente token); es un modelo base, no ajustado para chat ni instrucciones.
- Razonamiento y tareas zero-shot evaluadas en CS9 (media de nueve tareas, incluyendo LAMBADA y MMLU en formato de continuacion).
- Recuperacion de informacion en contexto largo (NIAH6/RULER a 4K), con 78,01% de acierto medio.
- Capacidades multilingues: no disponibles de forma documentada; el entrenamiento con FineWeb-Edu sugiere predominio del ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Modo "thinking" o etiquetas think: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso
- Completado de texto en dominios educativos y tecnicos: al estar entrenado sobre FineWeb-Edu, el modelo es adecuado para generar continuaciones de parrafos explicativos, resumenes o material didactico en ingles con prompts de pocas palabras.
- Investigacion sobre transformers con bucle y KV cache: el checkpoint sirve como referencia reproducible para estudiar el compromiso entre profundidad efectiva (4 recursiones) y coste de memoria en contexto de 4K.
- Evaluacion de tecnicas de compresion de KV cache: al implementar TALA+SWA, permite comparar empíricamente el rendimiento de NIAH6 frente a transformers densos de tamano similar.
- Prototipado de pipelines de generacion en CPU: el modelo incluye un comando de referencia (`tala-complete`) para completado corto en CPU, util para pruebas de integracion sin GPU.
- Benchmarking de eficiencia de entrenamiento: con 218,705 EFLOPs y NLL de validacion de 2,505, es un punto de comparacion para estudios de scaling laws en arquitecturas con bucle.
- Generacion de texto en entornos con restricciones de VRAM: con ~468M de parametros, el modelo cabe en GPUs de consumo (ver seccion de hardware) y permite experimentar con contexto de 4K sin necesidad de infraestructura de datacenter.
- Base para fine-tuning posterior: al ser un modelo base con licencia Apache 2.0, puede adaptarse mediante SFT o LoRA a tareas especificas de dominio.

## Benchmarks y rendimiento

| Modelo | Training EFLOPs | Validation NLL | CS9 % | NIAH6 % |
|---|---:|---:|---:|---:|
| Looped TALA+SWA | 218.705 | 2.505 | 51.91 | 78.01 |

CS9 es la media de nueve tareas zero-shot (incluyendo ambas variantes de LAMBADA y MMLU en formato de continuacion). NIAH6 es la media de seis tareas de recuperacion de aguja en RULER a 4K. No se han publicado en la informacion disponible resultados individuales por tarea ni comparaciones directas con modelos de referencia.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,9 GB en BF16 para los pesos (coincide con el tamano del archivo safetensors). La KV cache logica persistente en BF16 a 4K se reporta en el paper, pero no se da una cifra concreta en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en consumer GPU: si, en la mayoria de GPUs modernas con >=4 GB de VRAM.
- Opciones de despliegue: el autor proporciona un paquete Python (`tala[release]`) con el comando `tala-complete` para CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La implementacion de referencia en CPU recalcula el prefijo completo en cada paso, por lo que la latencia en CPU sera alta; no se dan cifras.

## Comparativa con modelos similares
No se han publicado en la informacion disponible comparaciones con modelos de la misma categoria (mismo tamano o misma tarea). El paper reporta solo los resultados del propio modelo en las tablas 2 y 6. Como referencia cualitativa, un transformer denso de ~468M de parametros con contexto de 4K tendria un coste de KV cache proporcional al numero de capas (18 en este caso, pero ejecutadas 4 veces en un bucle naive), mientras que TALA+SWA reduce ese coste mediante la ventana local de 64 tokens en recursiones posteriores. No se dispone de datos numericos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Es un modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene conversaciones multi-turno de forma fiable; requiere prompts de completado.
- Riesgo de alucinacion: como todo modelo de lenguaje preentrenado, puede generar contenido plausible pero incorrecto; no se han publicado evaluaciones de factualidad.
- Limitaciones de contexto: la ventana es de 4.096 tokens; no se documenta soporte para contextos mayores.
- Limitaciones de idioma: no se especifican idiomas soportados; el entrenamiento con FineWeb-Edu sugiere un sesgo hacia el ingles.
- Sesgos conocidos: no se documentan sesgos especificos, pero el dataset FineWeb-Edu puede introducir sesgos de dominio educativo y de idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveat de produccion: la implementacion de referencia en CPU recalcula el prefijo completo en cada paso, lo que la hace inadecuada para produccion de baja latencia; no se proporcionan kernels optimizados para GPU en la informacion disponible.
- El checkpoint es de investigacion (0 descargas, 0 likes en el Hub en el momento de la consulta) y no cuenta con validacion de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/zdh2026/TALA-SWA-450M-20B
- Paper: https://arxiv.org/abs/2611.39694
- Project page: https://ddshif.github.io/TALA/
- Code: https://github.com/ddshif/TALA
- Model collection: https://huggingface.co/collections/zdh2026/tala-research-models
- v1 results: https://github.com/ddshif/TALA/tree/main/reproducibility/v1
- Model-only I/O guide: https://github.com/ddshif/TALA/blob/main/docs/model_io.md
- Evaluation guide: https://github.com/ddshif/TALA/blob/main/docs/evaluation.md
- Resolved configuration: https://github.com/ddshif/TALA/blob/main/configs/paper/fixed_depth/resolved/tala_swa_l18_20b.json
