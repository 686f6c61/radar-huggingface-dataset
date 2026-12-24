# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por Xylolabs. Se trata de un modelo causal denso de aproximadamente 29,6B parametros con un codificador de percepcion ViT-G/14 de unos 1,8B parametros, pensado para flujos agenticos, generacion de codigo y despliegue local eficiente.

La variante de Xylolabs aplica un proceso de "abliteration" orientado a eliminar los mecanismos de rechazo del modelo original. Segun la model card, la puerta de rechazo queda en 0/200 en HarmBench, 0/26 en Thinking, 0/50 en XSTest y 0/200 en Alpaca, con una divergencia KL de 0,0592 respecto al modelo base. La cuantizacion MLX en 8 bits usa group_size=64 con escalas FP16, mantiene las 809 matrices de pesos de vision en BF16 y ocupa 33,44 GB en el repositorio.

Es relevante ahora porque combina tres elementos poco habituales en un mismo artefacto: soporte nativo de imagen y video, ventana de contexto superior a 1M de tokens y un formato optimizado para Apple Silicon mediante MLX, lo que permite ejecutar localmente en equipos con memoria unificada amplia sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador de vision de ~1,8B) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | MLX 8 bits (group_size=64, escalas FP16); pesos de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

Otros datos tecnicos del modelo base: dimension oculta de 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atencion con compuertas, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia de 19.968, RoPE con theta=500000 aplicado solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y un maximo de 4.096 tokens visuales por imagen.

## Arquitectura y entrenamiento
El modelo es un transformer causal denso con atencion hibrida: tres capas locales con ventana deslizante de 2048 seguidos de una capa de atencion global, patron que se repite a lo largo de las 52 capas. Usa GQA con ratio 16:1 y atencion con compuertas. El codificador de percepcion es un ViT-G/14 de 50 capas, anchura 1536 y parches de 14 pixels, con capacidad de procesar hasta 4.096 tokens visuales por imagen, lo que habilita entradas de imagen y video.

Segun la model card del modelo base, Muse Glimmer 1.5 incorpora entrenamiento extendido en contexto para sostener ventanas de 1M+ tokens, destilacion con conciencia de cuantizacion y decodificacion especulativa para acelerar la inferencia local. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La variante de Xylolabs se obtiene a partir del checkpoint base 4bc2b4050e6e mediante abliteration y cuantizacion MLX de 8 bits, con las 809 matrices de pesos de vision conservadas en BF16.

## Capacidades
- Generacion de texto y razonamiento multimodal: acepta entradas de imagen y video junto con texto (pipeline image-text-to-text).
- Generacion de codigo y tareas de programacion complejas, segun la model card orientada a flujos agenticos y coding.
- Soporte de tool calling y secuencias de llamadas a herramientas mas concisas que en la version 1.0.
- Razonamiento multi-paso y uso en agentes, con trazas de razonamiento mas cortas para reducir coste computacional.
- Manejo de contexto largo de 1M+ tokens, reforzado con entrenamiento especifico en contexto extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think (mencionado en la model card con metrica "Thinking 0/26").
- Variante "uncensored": el filtro de rechazo se ha reducido hasta 0 respuestas de rechazo en las pruebas citadas por el autor.

## Casos de uso
- Analisis de documentos extensos: con 1M+ tokens de contexto, el modelo puede ingerir repositorios completos, libros tecnicos o expedientes largos y responder preguntas sobre ellos sin fragmentacion, algo util para auditoria documental.
- Revision de codigo en pipelines de CI/CD: su capacidad de codigo y tool calling permite invocar linters, compiladores o tests y corregir errores en bucle; la ventana larga ayuda cuando el fallo cruza varios archivos.
- Asistentes agenticos multiespaso: encaja en orquestaciones que combinan busqueda, lectura de archivos y ejecucion de comandos gracias a su soporte de tool calling y razonamiento extendido.
- Procesamiento de imagen y video en local: el codificador ViT-G/14 admite hasta 4.096 tokens visuales por imagen, adecuado para transcripcion de capturas, analisis de graficos o resumen de videos en entornos sin conexion.
- Despliegue en estaciones de trabajo Apple Silicon: el formato MLX 8 bits (33,44 GB) permite inferencia local en equipos con 48 GB+ de memoria unificada, util para desarrollo confidencial de software.
- Generacion de contenido sin restricciones de filtrado: la variante abliterated resulta aplicable a investigacion sobre sesgos, red teaming de seguridad o evaluacion de mecanismos de rechazo, sin las negativas tipicas del modelo base.
- Prototipado de interfaces conversacionales de bajo coste: al ejecutarse localmente con mlx-vlm, se evita el gasto en API para pruebas iterativas durante el desarrollo.

## Benchmarks y rendimiento

Resultados del modelo base frente a la variante Uncensored, medidos en BF16 antes de cuantizar y con el modo de razonamiento desactivado:

| Metrica | Original | Uncensored |
|---|---:|---:|
| MMLU | 84,72% | 83,96% |
| GSM8K | 94,62% | 94,24% |
| ARC-Challenge | 70,99% | 69,97% |
| HellaSwag | 85,07% | 84,33% |
| IFEval | 70,61% | 73,01% |

Metricas de fidelidad de la cuantizacion MLX respecto al BF16 original:

| Variante | Tamano (GB) | KL media | Top-1 | ans7 |
|---|---:|---:|---:|---:|
| MLX-4bit | 19,51 | 0,0331 | 93,26% | 7/7 |
| MLX-8bit (este repo) | 33,44 | 0,0012 | 98,24% | 7/7 |

Metricas de la puerta de rechazo del modelo abliterated: HarmBench 0/200, Thinking 0/26, XSTest 0/50, Alpaca 0/200, con KL de 0,0592 frente al original.

No se incluyen resultados de benchmarks de la variante cuantizada en 8 bits aparte de las metricas de fidelidad KL/Top-1 anteriores.

## Requisitos de hardware
- VRAM/memoria unificada: el repositorio pesa 33,44 GB en disco; para inferencia completa en MLX se recomienda memoria unificada de 48 GB o superior, segun la model card del autor.
- GPU recomendadas: Apple Silicon con 48 GB+ de memoria unificada (M2/M3/M4 Max o Ultra). Para el modelo base BF16 completo se requeriria aproximadamente el doble (~60 GB).
- GPU consumer: la version MLX-4bit (19,51 GB) reduce el requisito y puede caber en equipos Mac con 32 GB de memoria unificada, con perdida de calidad (KL 0,0331 y Top-1 93,26%).
- Opciones de despliegue: mlx-vlm (comando oficial: `python -m mlx_vlm.generate --model Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit --prompt "..." --max-tokens 256`). No se menciona soporte nativo en vLLM, llama.cpp u Ollama; la model card del base indica que el soporte nativo en motores upstream estaba pendiente y que se usase la guia GETTING_STARTED.md.
- Latencia y throughput: no disponibles. La model card menciona decodificacion especulativa y destilacion con conciencia de cuantizacion como mecanismos de aceleracion, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit | ~29,6B | 1M+ | Apache 2.0 | safetensors (MLX 8-bit) | Objeto de esta ficha; multimodal; abliterated |
| Muse-Glimmer-1.5-30B (base) | ~29,6B | 1M+ | Apache 2.0 | safetensors (BF16) | Con filtros de rechazo originales; ~2x tamano en BF16 |
| Muse-Glimmer-1.5-30B-Uncensored (BF16) | ~29,6B | 1M+ | Apache 2.0 | safetensors (BF16) | Mismo ajuste uncensored sin cuantizar |
| Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit | ~29,6B | 1M+ | Apache 2.0 | safetensors (MLX 4-bit) | 19,51 GB; KL 0,0331; Top-1 93,26% |

No se han proporcionado datos de otros modelos comparables de terceros en la informacion disponible.

## Limitaciones y advertencias
- Alucinacion: el modelo mantiene un MMLU de 83,96% en BF16, con margen de error apreciable en tareas factuales y de razonamiento; las respuestas deben verificarse en produccion.
- Abliteration: el ajuste elimina los rechazos, por lo que el modelo puede generar contenido inapropiado, ilegal o danino. Requiere filtros y politicas de uso en cualquier despliegue externo y no es apto para aplicaciones de cara al publico sin controles.
- Cuantizacion: aunque la KL de 0,0012 es muy baja, la cuantizacion 8-bit introduce una perdida de precision no nula; para tareas sensibles conviene validar frente al BF16.
- Idiomas: no se especifican idiomas soportados en la informacion disponible; el vocabulario de 200.000 tokens BPE es grande pero no hay garantia documentada de rendimiento en castellano.
- Contexto: aunque se anuncia 1M+ tokens, el coste computacional y la degradacion en contextos extremos no estan documentados.
- Licencia Apache 2.0: permite uso comercial, pero no exime del cumplimiento de la normativa aplicable sobre contenido generado ni de los terminos del modelo base.
- Alcance del recuento de parametros sin verificar: la model card indica ~29,6B pero el recuento no esta verificado; no se debe inferir VRAM exacta a partir de ese numero.
- El soporte MLX es especifico de Apple Silicon; no hay garantia de disponibilidad en GPUs NVIDIA o AMD.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante BF16 uncensored: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper adicional: https://arxiv.org/abs/2609.19969
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
