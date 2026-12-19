# stelterlab/Muse-Glimmer-1.5-30B-W4A16-AWQ

## Resumen

Muse-Glimmer-1.5-30B-W4A16-AWQ es una cuantizacion experimental en 4 bits (AWQ, pesos INT4 y activaciones de 16 bits) del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. La cuantizacion la ha realizado el usuario stelterlab con `llm-compressor` (version de desarrollo 0.16.1.dev7+g6bb3b356) y se distribuye como checkpoint compatible con `transformers` y con el formato `compressed-tensors`.

El modelo base es un transformer causal denso de aproximadamente 29,6 mil millones de parametros (incluido un codificador de percepcion ViT-G/14 de unos 1,8B) disenado para flujos agenticos y generacion de codigo, con soporte nativo de entradas de texto, imagen y video y una ventana de contexto declarada de mas de 1 millon de tokens. La version cuantizada busca reducir el coste de memoria para despliegue local, manteniendo el pipeline `image-text-to-text`.

Su relevancia radica en que ofrece un modelo de 30B multimodal con contexto muy largo y capacidad de razonamiento y uso de herramientas en un formato de 4 bits servible con vLLM, lo que permite ejecutarlo en GPU de 48 GB (el autor lo ha probado en una NVIDIA L40). Se trata, no obstante, de una cuantizacion experimental publicada "use at own risk", sin descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye ~1,8B del codificador visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens (configuracion de servicio de ejemplo con `--max-model-len 32768`) |
| Tipos de cuantizacion | W4A16 AWQ (INT4 en pesos, activaciones FP16/BF16) mediante `compressed-tensors` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), libreria `transformers` |
| Tamano del repositorio | 22,3 GB |
| Pipeline | `image-text-to-text` |
| Modalidades | Entrada: texto + imagen + video; salida: texto |
| Vocabulario | 202.048 tokens (200.000 BPE + 2.048 especiales) |
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido; ventana deslizante de 2048 |
| Cabezas de atencion (Q/KV) | 32 / 2 (GQA 16:1), dimension de cabeza 128 |
| FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Tokens visuales maximos por imagen | 4.096 |
| Fecha de corte de conocimiento | 2026-02-28 |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con atencion alterna local/global: tres capas locales con ventana deslizante de 2048 tokens seguidas de una capa global, con atencion con compuerta (gated attention), GQA con ratio 16:1 y RoPE aplicado solo en las capas locales. El codificador de percepcion es un ViT-G/14 de 50 capas y anchura 1536 con patch de 14, que aporta hasta 4096 tokens visuales por imagen. El vocabulario es de 202.048 tokens.

Segun la model card, el entrenamiento utiliza datos multimodales de fuentes publicas, de terceros y de productos y servicios de Meta, curados y enriquecidos por proveedores externos y personal de Meta. No se detallan el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. La model card menciona destilacion con conciencia de cuantizacion (QAD) para generar los esquemas cuantizados oficiales NVFP4 e INT4, acompanados de drafters DFlash-2 para decodificacion especulativa y codificadores de percepcion con PTQ de precision mixta. La cuantizacion AWQ de esta ficha es independiente y la ha realizado stelterlab con `llm-compressor`, sin datos publicados sobre su proceso de calibracion.

## Capacidades

- Generacion de texto y razonamiento, con trazas de razonamiento mas concisas segun el autor del modelo base.
- Generacion y edicion de codigo, orientada a tareas de programacion complejas y flujos agenticos.
- Comprension multimodal: entrada de imagen y video, con salida de texto.
- Uso de herramientas y function calling: la configuracion de vLLM de ejemplo habilita `--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer`.
- Razonamiento multi-paso y flujos agenticos de larga duracion, apoyados en el contexto de 1M+ tokens.
- Modo de razonamiento configurable mediante `--reasoning-parser muse_glimmer` en vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa con drafters DFlash-2 en los esquemas cuantizados oficiales del modelo base (no se confirma que este checkpoint AWQ los incluya).

## Casos de uso

- Asistente de programacion en local: el modelo puede resolver tareas de codigo multi-archivo con un contexto de 1M+ tokens, lo que permite cargar repositorios completos y mantener sesiones largas sin truncar. La cuantizacion W4A16 reduce el requisito de memoria a un rango compatible con GPU de 48 GB.
- Agente autonomo con uso de herramientas: la configuracion de vLLM documentada activa el parser de tool calls y la eleccion automatica de herramientas, de modo que el modelo puede encadenar llamadas a APIs y ejecutar planes de varios pasos.
- Analisis de documentos con imagenes: al aceptar entradas de imagen y hasta 4096 tokens visuales por imagen, es adecuado para extraer informacion de capturas, diagramas o paginas escaneadas dentro de un flujo de texto.
- Revision de video o grabaciones de pantalla: la entrada de video permite resumir tutoriales tecnicos o sesiones de depuracion y generar notas estructuradas.
- Atencion al cliente tecnica multi-turno: el contexto extendido y el soporte de herramientas permiten mantener conversaciones largas con historial completo y consultar sistemas internos.
- Procesamiento por lotes en GPU de gama profesional: con vLLM, `--max-num-seqs 8` y cache KV en FP8, el checkpoint puede servir peticiones concurrentes en una L40 o GPU equivalente para tareas de clasificacion, extraccion y resumen.
- Evaluacion e investigacion de cuantizacion: al ser una cuantizacion experimental publicada con su comando de servicio, sirve como referencia para medir la degradacion de AWQ frente al modelo BF16 en tareas agenticas y multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base menciona una perdida media de precision del 1,3 % para el esquema NVFP4 y del 2,0 % para INT4 respecto al modelo de precision completa, pero no aporta tablas de MMLU, HumanEval, GSM8K ni equivalentes, y no hay datos especificos de este checkpoint AWQ.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 22,3 GB en pesos; con cache KV en FP8 y `--gpu-memory-utilization 0.85`, el autor lo ha ejecutado en una NVIDIA L40 de 48 GB. No se dispone de mediciones de VRAM pico exactas.
- GPU recomendadas: NVIDIA L40 (probada por el autor), A100 40/80 GB, H100, L40S y GPUs con al menos 24-32 GB para contextos reducidos.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) solo con contextos cortos y cache KV reducida; no hay confirmacion en la informacion disponible.
- Opciones de despliegue: vLLM v0.34.0 (contenedor oficial) con `--quantization compressed-tensors`, `--kv-cache-dtype fp8`, `--reasoning-parser muse_glimmer`, `--tool-call-parser muse_glimmer`, `--enable-auto-tool-choice`, `--max-model-len 32768`, `--max-num-seqs 8`. El modelo base menciona tambien el motor `muse-inference` (PyTorch, ExecuTorch, Helion) y formatos GGUF para los esquemas oficiales; no se confirma compatibilidad de este checkpoint AWQ con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-W4A16-AWQ (esta ficha) | ~29,6B (dense) | 1M+ | texto, imagen, video | Apache 2.0 | safetensors AWQ / compressed-tensors |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~29,6B (dense) | 1M+ | texto, imagen, video | Apache 2.0 | safetensors BF16 |
| Muse Glimmer 1.5 esquema NVFP4 oficial | ~29,6B (dense) | 1M+ | texto, imagen, video | Apache 2.0 | NVFP4 + drafter DFlash-2 |
| Muse Glimmer 1.5 esquema INT4 oficial | ~29,6B (dense) | 1M+ | texto, imagen, video | Apache 2.0 | INT4w/INT8a + drafter DFlash-2 |

No se dispone de datos de benchmarks ni de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion experimental: el autor la etiqueta explicitamente como experimental y "use at own risk"; no hay evaluaciones publicadas de calidad frente al modelo BF16.
- Riesgo de degradacion por cuantizacion: AWQ 4 bits puede reducir precision en tareas de razonamiento y codigo; la model card del base reporta perdidas de hasta el 2,0 % en sus propios esquemas INT4.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; como todo LLM, puede generar contenido incorrecto, especialmente en contexto muy largo.
- Idiomas: la lista de idiomas soportados no esta disponible, por lo que no se puede garantizar cobertura multilingue.
- Contexto: aunque el modelo declara 1M+ tokens, la configuracion de servicio de ejemplo limita `--max-model-len` a 32768; usar contextos mayores exige ajustar la cache KV y la memoria disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento del modelo base, no detalladas.
- Compatibilidad de motores: la model card advierte de que el soporte nativo de Muse Glimmer 1.5 aun no ha llegado a los motores upstream y remite a una guia temporal de inicio.
- Repositorio sin traccion: 0 descargas y 0 valoraciones en el momento de la consulta; no hay evidencia comunitaria de funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/stelterlab/Muse-Glimmer-1.5-30B-W4A16-AWQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion de cache KV: https://arxiv.org/abs/2609.19969
- Blog sobre QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
