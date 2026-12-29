# Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-6bit es la cuantizacion en 6 bits para MLX del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026. La cuantizacion la firma Xylolabs (con codigo compartido con Jiyong Youn / hletrd) y esta pensada para ejecutar el modelo en Apple Silicon mediante la libreria `mlx-vlm`, lo que permite inferencia local de un modelo de casi 30.000 millones de parametros en equipos con memoria unificada a partir de 36 GB.

Muse Glimmer 1.5 es un transformer causal denso con un codificador de percepcion dedicado (~1,8B parametros, ViT-G/14) que admite entrada de texto, imagen y video, con salida solo de texto. La version 1.5 mejora respecto a 1.0 en capacidades agenticas y de programacion, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, y amplia el contexto hasta mas de 1 millon de tokens. Ademas incorpora destilacion con conciencia de cuantizacion y decodificacion especulativa para acelerar la inferencia local.

El checkpoint cuantizado pesa 26,5 GB (frente a los 33,4 GB de la variante de 8 bits y los 19,5 GB de la de 4 bits) y conserva todos los pesos del codificador visual, adaptador y proyeccion en BF16 (809 tensores). La licencia upstream es Apache-2.0, lo que facilita el uso comercial, y el repositorio acumula 450 descargas y 7 likes desde su publicacion el 19 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion ViT-G/14 (50 capas, ancho 1536, patch 14) |
| Parametros totales | ~29,6B (incluyendo codificador visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens (ventana deslizante local de 2048 en capas locales) |
| Tipos de cuantizacion | 6 bits MLX (group size 64, escalas BF16); pesos de vision en BF16; existen variantes 3, 4 y 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (checkpoint cuantizado: Copyright 2026 Jiyong Youn y Xylolabs Inc.) |
| Formato de pesos | safetensors (MLX), tamano de repo 26,5 GB |
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido; GQA 32 cabeceras Q / 2 KV; head dim 128; gated attention |
| FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + video; salida: texto |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Muse Glimmer 1.0: un transformer causal denso de 52 capas con atencion alterna (tres capas locales de ventana 2048 por cada capa global), atencion con compuerta, GQA con ratio 16:1 y RoPE unicamente en las capas locales. Se acopla a un codificador de percepcion ViT-G/14 de ~1,8B parametros que procesa imagenes y video con hasta 4.096 tokens visuales por imagen. No emplea mezcla de expertos, por lo que los ~29,6B parametros se activan en cada paso de inferencia.

Los datos de entrenamiento combinan contenido multimodal de fuentes publicas, datos de terceros e informacion propia de productos de Meta, curados y enriquecidos. La model card no detalla el numero exacto de tokens ni el proceso de refinamiento (RLHF, DPO u otros), por lo que esa informacion debe considerarse no disponible. Las innovaciones destacadas de la version 1.5 son el entrenamiento con contexto extendido (1M+), la destilacion con conciencia de cuantizacion para reducir la perdida de precision al comprimir pesos y la decodificacion especulativa para acelerar la inferencia local. La cuantizacion a 6 bits usa group size de 64 con escalas BF16 y deja intactos los 809 pesos del codificador visual, del adaptador y de la proyeccion.

## Capacidades

- Generacion de texto en modo conversacional con contexto de hasta mas de 1M de tokens.
- Comprension de imagenes (entrada image-text-to-text) y de video, con salida exclusivamente textual.
- Razonamiento: la model card indica trazas de razonamiento mas cortas que en la version 1.0.
- Programacion y tareas agenticas de multiples pasos.
- Uso de herramientas: la version 1.5 produce secuencias de llamadas a herramientas mas concisas, aunque no se detalla el formato exacto de function calling.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Aceleracion con decodificacion especulativa en hardware compatible.
- Inferencia local optimizada para Apple Silicon mediante MLX.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede ejecutarse con `mlx-vlm` en un Mac con 36 GB o mas de memoria unificada y mantener conversaciones largas sobre un repositorio gracias al contexto de 1M+ tokens, lo que permite revisar ficheros completos y multiples iteraciones de correccion sin perder el hilo.
- Agentes de automatizacion de escritorio o navegador: al soportar flujos agenticos de multiples pasos y secuencias de tool calling mas concisas, un agente puede encadenar acciones sobre aplicaciones locales con menor consumo de tokens de razonamiento, algo importante cuando la inferencia corre en hardware de consumo.
- Analisis de documentacion tecnica con imagenes: la entrada multimodal permite procesar capturas de pantalla, diagramas de arquitectura o paginas escaneadas junto con texto; con hasta 4.096 tokens visuales por imagen y contexto de 1M+ tokens se pueden analizar documentos extensos en una sola pasada.
- Extraccion de informacion de video: el codificador visual admite video, de modo que el modelo puede resumir o responder preguntas sobre clips cortos de presentaciones, grabaciones de pantalla o reuniones, generando solo texto como salida.
- Revision de codigo asistida en pipelines: el modelo puede integrarse como paso de revision en un flujo de desarrollo local que envia diffs y contexto del repositorio y devuelve comentarios estructurados; la licencia Apache-2.0 permite su uso comercial sin restricciones adicionales relevantes.
- Prototipado de asistentes de soporte tecnico en local: equipos que no pueden enviar datos a la nube pueden desplegar este checkpoint en Apple Silicon para conversaciones multi-turno con clientes, apoyandose en la cuantizacion de 6 bits para reducir memoria a costa de una perdida muy baja (KL medio 0,004168 frente a BF16).
- Busqueda y preguntas sobre bases documentales propias: con un contexto superior al millon de tokens, el modelo puede recibir grandes volumentes de texto de referencia y responder consultas con citas internas, siempre que se valide la salida contra alucinaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye una tabla de fidelidad de cuantizacion medida en NVIDIA GB10 frente a BF16 sobre WikiText-2, chat y texto reservado (chunks de 512 tokens):

| Cuantizacion | Pesos (GB) | KL medio | Top-1 medio | Notas |
|---|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11% | por debajo de 4,5 bpw; para entornos con poca memoria |
| Xylolabs MLX 4-bit | 19,514 | 0,036091 | 93,13% |  |
| Xylolabs MLX 6-bit | 26,478 | 0,004168 | 97,79% | este checkpoint |
| Xylolabs MLX 8-bit | 33,441 | 0,001223 | 98,26% | evaluado en FP16 para igualar sus escalas FP16 |

## Requisitos de hardware

- Memoria unificada recomendada: Apple Silicon con 36 GB o mas, segun la propia model card; el checkpoint pesa 26,5 GB, por lo que hay margen para el contexto y los activos de inferencia.
- GPU recomendadas: Apple Silicon de gama alta (M-series con 36 GB o mas de memoria unificada). La medicion de fidelidad de cuantizacion se realizo en NVIDIA GB10 frente a BF16, pero el checkpoint es nativo de MLX y no hay indicacion de soporte para CUDA.
- GPU de consumo: cabe en Macs con 36 GB o mas de memoria unificada; no hay datos sobre ejecucion en GPUs NVIDIA o AMD de consumo con este formato MLX.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (instalacion via `pip install -U mlx-vlm mlx-lm`), con el comando `python -m mlx_vlm.generate`. No se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI para este formato.
- Alternativas de memoria: las variantes 4-bit (19,5 GB) y 3-bit (16,0 GB) del mismo autor permiten ejecutar el modelo en equipos con menos memoria, con perdidas de fidelidad progresivas segun la tabla anterior.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque la model card menciona decodificacion especulativa y destilacion con conciencia de cuantizacion como mecanismos de aceleracion en hardware compatible.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks publicados para Muse Glimmer 1.5 en la informacion proporcionada, por lo que la comparacion se limita a variantes del mismo modelo:

| Variante | Parametros | Cuantizacion | Peso (GB) | Contexto | Licencia | Fidelidad (top-1 vs BF16) |
|---|---|---|---:|---|---|---:|
| Muse-Glimmer-1.5-30B-MLX-3bit | ~29,6B | 3 bits | 16,033 | 1M+ | Apache-2.0 | 87,11% |
| Muse-Glimmer-1.5-30B-MLX-4bit | ~29,6B | 4 bits | 19,514 | 1M+ | Apache-2.0 | 93,13% |
| Muse-Glimmer-1.5-30B-MLX-6bit (este) | ~29,6B | 6 bits | 26,478 | 1M+ | Apache-2.0 | 97,79% |
| Muse-Glimmer-1.5-30B-MLX-8bit | ~29,6B | 8 bits | 33,441 | 1M+ | Apache-2.0 | 98,26% |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~29,6B | BF16 | no disponible | 1M+ | Apache-2.0 | referencia |

No se conocen modelos comparables de otros fabricantes con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- La model card no documenta los idiomas soportados ni sesgos conocidos; deben evaluarse por parte del usuario antes de desplegar en produccion.
- Como todo LLM, el modelo puede alucinar contenido, especialmente en tareas de razonamiento largo o con imagenes ambiguas; no se han publicado tasas de alucinacion.
- La cuantizacion a 6 bits supone una perdida medible aunque pequena (KL medio 0,004168, top-1 97,79% frente a BF16); si la aplicacion es sensible a pequenas variaciones, la variante de 8 bits (top-1 98,26%) es mas fiel a costa de 33,4 GB.
- El checkpoint esta en formato MLX y la model card recomienda hardware Apple Silicon; no hay garantia de ejecucion en GPUs CUDA ni soporte nativo en los motores de inferencia habituales hasta que se anuncie el soporte oficial de Muse Glimmer 1.5.
- La propia model card advierte de que hasta que el soporte nativo llegue a los motores upstream existe una guia de inicio temporal (GETTING_STARTED.md) en el repositorio del modelo base.
- Aunque la licencia upstream es Apache-2.0, el repositorio recomienda revisar LICENSE y USAGE_POLICY.md, donde pueden existir condiciones adicionales para el uso comercial de los checkpoints cuantizados.
- El contexto de 1M+ tokens no implica que toda la ventana se aproveche de forma uniforme: las capas locales trabajan con ventana deslizante de 2048 y el rendimiento puede degradarse en consultas que requieran recuperar informacion muy antigua.
- El numero de tokens visuales por imagen esta limitado a 4.096, por lo que imagenes densas o video requieren estrategias de recorte o muestreo.
- El proyecto muestra un volumen bajo de adopcion (450 descargas, 7 likes en el momento de la consulta); el uso en produccion debe ir acompanado de validacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Variante 3-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper adicional referenciado en los tags: https://arxiv.org/abs/2609.19969
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Archivos de evaluacion incluidos en el repo: BENCHMARKS.md y accuracy-by-size.csv (referenciados en la model card, no se dispone de URL directa)
