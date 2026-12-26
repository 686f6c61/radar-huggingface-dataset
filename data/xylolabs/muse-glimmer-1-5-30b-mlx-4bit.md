# Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen
Muse-Glimmer-1.5-30B-MLX-4bit es una cuantizacion a 4 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por Xylolabs con la libreria MLX para ejecucion en Apple Silicon. El modelo base es un transformer causal denso de aproximadamente 29.6B parametros (incluido un codificador de percepcion ViT-G/14 de unos 1.8B), con una ventana de contexto de mas de 1M de tokens y capacidad nativa para entrada de texto, imagen y video.

La version cuantizada emplea cuantizacion MLX de 4 bits con group size 64 y escalas BF16, manteniendo los 809 pesos del codificador visual, adaptador y proyeccion en BF16 para preservar la calidad perceptiva. Segun la model card, el checkpoint ocupa 19.514 GB y obtiene una divergencia KL media de 0.036091 y una concordancia top-1 del 93.13% frente al modelo BF16, lo que lo hace util para despliegue local en equipos con memoria unificada limitada.

Su relevancia actual radica en combinar capacidades agenticas, de codigo y multimodales con un formato optimizado para hardware de consumo Apple, reduciendo la barrera de entrada para ejecutar un modelo de 30B sin GPU dedicada. La licencia Apache-2.0 del modelo base facilita su adopcion en entornos comerciales y de investigacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion ViT-G/14 |
| Parametros totales | ~29.6B (incluye codificador visual de ~1.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 4 bits MLX, group size 64, escalas BF16; pesos de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

Especificaciones adicionales del modelo base:
| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido |
| Ventana deslizante | 2048 |
| Atencion condicionada (gated) | Si |
| Cabezas de atencion (Q/KV) | 32 / 2 (GQA 16:1) |
| Dimension por cabeza | 128 |
| Tipo de FFN | SwiGLU |
| Dimension intermedia FFN | 19,968 |
| Codificacion posicional | RoPE (theta = 500,000), solo en capas locales |
| Codificador visual | ViT-G/14, 50 capas, ancho 1536, patch size 14 |
| Vocabulario | 202,048 (200,000 BPE + 2,048 special) |
| Tokens visuales max por imagen | 4,096 |
| Modalidades | Entrada: texto + imagen + video; salida: texto |
| Tamano del repo cuantizado | 19.5 GB |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura de transformer causal denso con atencion hibrida local-global: cada bloque de cuatro capas alterna tres capas de atencion local con ventana deslizante de 2048 tokens y una capa de atencion global. Este diseno reduce el coste computacional de la atencion en contextos largos —de mas de 1M de tokens— sin sacrificar el alcance global de la informacion. Incluye atencion condicionada, GQA con ratio 16:1 (32 cabezas de consulta y 2 de clave-valor) y FFN SwiGLU con dimension intermedia de 19,968.

La percepcion multimodal se delega en un codificador ViT-G/14 de 50 capas que procesa imagenes y video, con un maximo de 4,096 tokens visuales por imagen. La cuantizacion MLX de 4 bits actua unicamente sobre el transformer de lenguaje, mientras que el codificador visual, el adaptador y la proyeccion permanecen en BF16. Segun la model card, el entrenamiento del modelo base se realizo con datos multimodales de fuentes publicas y de terceros, aunque no se detalla el numero total de tokens ni la composicion exacta del dataset. El modelo incorpora destilacion con conocimiento de cuantizacion y decodificacion especulativa para acelerar la inferencia local, y el entrenamiento extendido de contexto permite manejar secuencias de mas de 1M de tokens.

## Capacidades
- Generacion de texto y razonamiento de multiples pasos con trazas de pensamiento mas concisas que la version 1.0, segun la model card.
- Codigo y tareas agenticas: el modelo esta optimizado para completar tareas complejas de programacion y flujos agenticos.
- Capacidad multimodal: entradas de texto, imagen y video; salida exclusivamente de texto.
- Uso de herramientas: la model card menciona uso de herramientas (tool use) con secuencias de llamadas mas concisas.
- Razonamiento de contexto largo gracias a la ventana de mas de 1M de tokens y al entrenamiento extendido de contexto.
- Inferencia local acelerada mediante destilacion con conocimiento de cuantizacion y decodificacion especulativa.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Agente de programacion autonomo: el modelo puede resolver tareas de codigo de gran envergadura con trazas de razonamiento y secuencias de llamadas a herramientas reducidas, lo que disminuye el coste computacional y acelera los ciclos de iteracion en repositorios locales.
- Asistente de desarrollo en Apple Silicon: su cuantizacion MLX permite ejecutar el modelo en Macs con 24 GB o mas de memoria unificada, integrandolo en editores y entornos de desarrollo sin dependencia de la nube.
- Analisis de imagenes y video en local: el codificador ViT-G/14 y su ventana de contexto permiten procesar documentos visuales, capturas de pantalla o fotogramas de video junto con instrucciones de texto.
- Gestion de conversaciones de contexto largo: con mas de 1M de tokens, puede mantener conversaciones multi-turno o procesar documentos extensos y mantener coherencia entre secciones.
- Automatizacion de tareas agenticas con herramientas: el soporte de tool use permite encadenar llamadas a APIs y acciones externas en flujos multi-paso.
- Investigacion en inferencia local de modelos de 30B: la disponibilidad de checkpoints de 3, 4, 6 y 8 bits con metricas de divergencia KL frente a BF16 facilita estudiar el compromiso entre tamano y calidad.

## Benchmarks y rendimiento
La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos cuantitativos disponibles comparan los checkpoints cuantizados con el modelo BF16 en WikiText-2, chat y texto reservado (fragmentos de 512 tokens, medidos en NVIDIA GB10):

| Build | Pesos (GB) | KL media | Top-1 medio | Verificacion de 7 prompts |
|---|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 16.033 | 0.124522 | 87.11% | 7/7 |
| Xylolabs MLX 4-bit (este repo) | 19.514 | 0.036091 | 93.13% | 7/7 |
| Xylolabs MLX 6-bit | 26.478 | 0.004168 | 97.79% | 7/7 |
| Xylolabs MLX 8-bit | 33.441 | 0.001223 | 98.26% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- Memoria unificada recomendada: 24 GB o mas en Apple Silicon, segun la model card. El checkpoint de 4 bits ocupa 19.514 GB en disco.
- GPU recomendadas: Apple Silicon con 24 GB o mas de memoria unificada. La medicion de precisión se realizo en NVIDIA GB10, pero el formato MLX esta pensado para Apple Silicon.
- Version de 3 bits: 16.033 GB de pesos, para configuraciones con memoria mas limitada (por debajo de 4.5 bpw).
- Version de 6 bits: 26.478 GB; version de 8 bits: 33.441 GB, que requieren equipos con mas memoria unificada.
- Opciones de despliegue: mlx-vlm y mlx-lm (libreria mlx). No se mencionan vLLM, llama.cpp ni Ollama para este checkpoint.
- Latencia y throughput: no disponibles. La model card indica aceleracion mediante decodificacion especulativa, pero no aporta cifras.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-4bit (este) | ~29.6B | 1M+ | 4 bits MLX (19.5 GB) | Apache-2.0 | Hugging Face, Xylolabs |
| Muse-Glimmer-1.5-30B BF16 (base) | ~29.6B | 1M+ | BF16 | Apache-2.0 | Hugging Face, meta-models |
| Xylolabs MLX 3-bit (mismo modelo) | ~29.6B | 1M+ | 3 bits MLX (16.0 GB) | Apache-2.0 | Hugging Face, Xylolabs |
| Xylolabs MLX 6-bit (mismo modelo) | ~29.6B | 1M+ | 6 bits MLX (26.5 GB) | Apache-2.0 | Hugging Face, Xylolabs |
| Xylolabs MLX 8-bit (mismo modelo) | ~29.6B | 1M+ | 8 bits MLX (33.4 GB) | Apache-2.0 | Hugging Face, Xylolabs |

La model card referencia comparaciones contra otras construcciones publicas MLX en BENCHMARKS.md, pero no se detallan en la informacion disponible. No se han identificado modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento con datos publicos y de terceros puede introducir sesgos no documentados.
- Riesgo de alucinacion: no cuantificado; como todo modelo de lenguaje generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento complejo o con contexto muy extenso.
- Limitaciones de idioma: los idiomas soportados no se detallan en la informacion disponible, por lo que no se puede garantizar calidad multilingue.
- Restricciones de licencia: los pesos originales son Apache-2.0, pero el repositorio incluye un archivo USAGE_POLICY.md que debe revisarse antes de uso comercial. Los derechos de los checkpoints cuantizados pertenecen a Jiyong Youn (hletrd) y Xylolabs Inc.
- Dependencia de MLX: el checkpoint esta en formato MLX y requiere mlx-vlm/mlx-lm; no es directamente compatible con motores basados en CUDA o llama.cpp.
- Soporte de motores: la model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream aun no esta disponible y remite a una guia de inicio temporal.
- La cuantizacion de 4 bits introduce una perdida de precision medible (KL media 0.036091 y top-1 del 93.13% frente a BF16); para tareas sensibles a la precision puede ser preferible 6 u 8 bits.
- El codificador visual permanece en BF16, por lo que el consumo de memoria asociado a vision no se reduce con la cuantizacion.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Guia Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-mlx-4bit/
- Checkpoint 3 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit
- Checkpoint 6 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Checkpoint 8 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper adicional (arxiv:2609.19969): https://arxiv.org/abs/2609.19969
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
