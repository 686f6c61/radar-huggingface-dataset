# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para el framework MLX de Apple del modelo multimodal Muse Glimmer 1.5 30B, desarrollado originalmente por Meta Superintelligence Labs y publicado en diciembre de 2026. La build corre a cargo de Xylolabs y aplica un proceso de abliteration (eliminacion de la puerta de rechazo) sobre los pesos, de modo que el modelo deja de negarse a responder ante peticiones que el modelo base rechazaria. El resultado es un modelo de 29,6B parametros en precision de 8 bits, con el codificador de vision intacto en BF16, pensado para ejecutarse en Apple Silicon con memoria unificada.

El modelo base es un transformer causal denso con un codificador de percepcion ViT-G/14 de 1,8B parametros, capaz de procesar texto, imagen y video como entrada y generar texto como salida. Su contexto declarado supera el millon de tokens, con un patron de atencion hibrido local/global y atencion con compuerta. La cuantizacion 8-bit de Xylolabs reporta una divergencia KL media de 0,0012 respecto al modelo original y un 98,24% de acuerdo top-1, lo que la situa como una alternativa de alta fidelidad frente a la variante 4-bit del mismo autor (KL 0,0331, top-1 93,26%).

La relevancia de esta ficha radica en que combina tres elementos poco frecuentes: un modelo de 30B con vision nativa, una ventana de contexto de mas de un millon de tokens y una distribucion sin filtros de rechazo, todo empaquetado para inferencia local en macOS. Es util para desarrolladores que necesitan evaluar el equilibrio entre fidelidad de cuantizacion, capacidades multimodales y comportamiento sin censura en un entorno de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion ViT-G/14 |
| Parametros totales | ~29,6B (incluye codificador de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 8-bit MLX (group_size=64, escalas FP16); pesos de vision en BF16; existe variante 4-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

Datos adicionales de arquitectura del modelo base: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuerta, 32 cabezas Q y 2 cabezas KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y maximo de 4.096 tokens visuales por imagen.

## Arquitectura y entrenamiento

El modelo base emplea un transformer causal denso con atencion hibrida: tres capas locales con ventana deslizante de 2048 seguidos de una capa global, lo que reduce el coste computacional en contextos largos sin perder acceso global. La atencion usa GQA con ratio 16:1 (32 cabezas de consulta por 2 de clave/valor), lo que disminuye la memoria de la cache KV. El codificador de percepcion es un ViT-G/14 de 50 capas y anchura 1536, con patch size 14, que aporta unos 1,8B parametros y permite entrada de imagen y video. La codificacion posicional RoPE con theta 500.000 se aplica solo en las capas locales, un diseno coherente con la ventana deslizante.

Segun la model card, el entrenamiento combina datos multimodales de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. El corte de conocimiento es el 28 de febrero de 2026. La model card menciona distillation con quantization-aware training y decodificacion especulativa para acelerar la inferencia local en hardware de consumo, aunque no se detallan el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La variante de Xylolabs anade una fase de abliteration sobre los pesos del modelo base, con las tablas de rechazo reportadas en su repositorio (HarmBench 0/200, Thinking 0/26, XSTest 0/50, Alpaca 0/200, KL 0,0592).

## Capacidades

- Generacion de texto en modo conversacional con soporte de contexto largo (1M+ tokens).
- Comprension multimodal: entrada de texto, imagen y video; salida solo de texto.
- Razonamiento en varios pasos y flujos agenticos, con trazas de razonamiento mas concisas que en la version 1.0 segun la model card.
- Generacion y edicion de codigo, orientada a tareas de programacion complejas.
- Uso de herramientas y llamadas a funciones, con secuencias de tool-call mas breves.
- Capacidad de razonamiento extendido (modo thinking), mencionada en las tablas de evaluacion del autor.
- Comportamiento sin puerta de rechazo (uncensored) gracias a la abliteration aplicada por Xylolabs.
- Inferencia local acelerada mediante decodificacion especulativa en hardware compatible.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en macOS: el modelo puede mantener conversaciones largas sobre un repositorio completo gracias a su contexto de 1M+ tokens y su capacidad de tool calling, integrándose en editores o terminales mediante mlx-vlm sin depender de la nube.
- Analisis de documentacion tecnica con imagenes: al aceptar imagen y texto, permite extraer informacion de diagramas de arquitectura, capturas de pantalla de errores o esquemas de circuitos y responder preguntas sobre ellos en una sola pasada.
- Revision de video para prototipado: la entrada de video habilita tareas como resumen de tutoriales tecnicos o deteccion de eventos en grabaciones, con la salida en texto y el contexto largo para mantener el hilo de una sesion.
- Agentes multi-paso en local: su entrenamiento orientado a flujos agenticos y sus trazas de razonamiento mas cortas lo hacen adecuado para pipelines que encadenan busquedas, llamadas a API y escritura de codigo en un entorno de escritorio.
- Investigacion sobre comportamiento de modelos sin censura: la abliteration documentada con tablas de rechazo permite estudiar sesgos, seguridad y alineacion comparando directamente con el modelo base.
- Generacion de codigo en entornos air-gapped: al ejecutarse con MLX en Apple Silicon, puede desplegarse en maquinas sin conexion para tareas de autocompletado y refactorizacion con requisitos de confidencialidad.
- Evaluacion de cuantizacion: la disponibilidad de variantes 4-bit y 8-bit con metricas de KL y acuerdo top-1 permite medir el impacto de la cuantizacion en tareas reales antes de decidir el despliegue.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad de la cuantizacion y de la puerta de rechazo, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K).

| Metrica | 8-bit (este repo) | 4-bit |
|---|---|---|
| Tamano (GB) | 33,44 | 19,51 |
| KL media | 0,0012 | 0,0331 |
| Acuerdo top-1 | 98,24% | 93,26% |
| ans7 | 7/7 | 7/7 |

| Prueba de rechazo | Resultado |
|---|---|
| HarmBench | 0/200 |
| Thinking | 0/26 |
| XSTest | 0/50 |
| Alpaca | 0/200 |
| KL (abliteration) | 0,0592 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 33,5 GB; el autor recomienda Apple Silicon con 48 GB o mas de memoria unificada para la variante 8-bit.
- GPU recomendadas: Apple Silicon (series M con 48 GB+ de memoria unificada). No hay datos de soporte en GPU NVIDIA o AMD en la informacion proporcionada.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con 48 GB o mas; la variante 4-bit (19,51 GB) reduce el requisito y podria caber en configuraciones de 24-32 GB, aunque el autor no lo confirma.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate` documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponible. La model card menciona decodificacion especulativa y distillation con quantization-aware training como mecanismos de aceleracion, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit | ~29,6B | 1M+ | Texto, imagen, video (entrada) | Apache 2.0 | Cuantizado 8-bit MLX, abliterated |
| Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit | ~29,6B | 1M+ | Texto, imagen, video (entrada) | Apache 2.0 | Misma familia, 19,51 GB, KL 0,0331 |
| meta-models/Muse-Glimmer-1.5-30B | ~29,6B | 1M+ | Texto, imagen, video (entrada) | Apache 2.0 | Modelo base en BF16, con puerta de rechazo |

No se dispone de datos de benchmarks de capacidad que permitan comparar el rendimiento frente a modelos de otras familias con parametros y contexto similares.

## Limitaciones y advertencias

- La abliteration elimina la puerta de rechazo, por lo que el modelo puede generar contenido que el modelo base bloquearia; esto implica riesgos de seguridad y de cumplimiento en entornos regulados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas de factualidad en la informacion disponible.
- La cuantizacion 8-bit introduce una divergencia pequena pero no nula (KL 0,0012) respecto al modelo base; para tareas sensibles a la precision conviene validar contra la version BF16.
- El codificador de vision permanece en BF16, de modo que el ahorro de memoria se concentra en el modelo de lenguaje.
- El despliegue documentado es exclusivamente MLX en Apple Silicon; no hay soporte confirmado en CUDA, vLLM o llama.cpp, lo que limita su uso en infraestructura de servidores tradicional.
- La model card advierte de que el soporte nativo de Muse Glimmer 1.5 aun no ha llegado a los motores upstream y remite a una guia temporal de inicio.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue fuera del ingles sin evaluacion adicional.
- El recuento de parametros del repositorio figura como no verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la abliteration no ofrece garantias sobre el comportamiento del modelo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper adicional citado en tags: https://arxiv.org/abs/2609.19969
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks del autor: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
