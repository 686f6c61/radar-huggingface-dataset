# pacatrooper/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parámetros desarrollado por Meta Superintelligence Labs, con fecha de lanzamiento en diciembre de 2026 y licencia Apache 2.0. Se trata de un modelo multimodal: acepta texto, imagen y vídeo como entrada y genera texto como salida, gracias a un codificador de percepción dedicado (ViT-G/14 de unos 1,8B de parámetros). Está diseñado específicamente para flujos de trabajo agénticos y programación, con énfasis en el despliegue local eficiente.

La arquitectura es un transformer causal denso con atención híbrida `[Local, Local, Local, Global]` repetida, ventana deslizante de 2048 tokens, atención con compuerta (gated attention) y GQA con ratio 16:1 (32 cabezas de consulta y 2 de clave-valor). La longitud de contexto alcanza 1M+ tokens, reforzada con entrenamiento en contexto extendido. Respecto a su predecesor, Muse Glimmer 1.0, mejora en capacidades agénticas y de código, razonamiento y uso de herramientas más concisos, manejo de contexto largo e inferencia local más rápida, sin aumentar el tamaño del modelo.

La relevancia inmediata del modelo radica en que se publica junto con dos esquemas de cuantización destilados con quantization-aware distillation (NVFP4 e INT4), borradores DFlash-2 para decodificación especulativa y un motor de inferencia propio, *muse-inference*, orientado a ejecutar el modelo en hardware de consumo Blackwell y no Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluyendo el codificador de visión); 29.776.626.688 pesos según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos publicados), NVFP4, INT4 con activaciones INT8 (INT4w/INT8a), W4A16, GGUF (`Q4_1` y `Q8_0` en el codificador de percepción) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Bich/FP16 exactos no especificados de forma explícita en la model card) |
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | `[Local, Local, Local, Global]` repetido; ventana deslizante de 2048; gated attention; GQA 16:1 (32 Q / 2 KV); dimension de cabeza 128 |
| Tipo de FFN | SwiGLU; dimension intermedia 19.968 |
| Codificacion posicional | RoPE (θ = 500.000), solo en capas locales |
| Codificador de percepcion | ViT-G/14 de ~1,8B, 50 capas, anchura 1536, tamano de parche 14 |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 tokens especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + video; Salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |
| Tamano del repositorio | 59,6 GB |

## Arquitectura y entrenamiento

El modelo combina un transformer causal denso con un codificador de percepción ViT-G/14 de aproximadamente 1,8 mil millones de parámetros. La atención alterna tres capas locales con una global de forma repetida, con ventana deslizante de 2048 tokens en las locales y RoPE (θ = 500.000) aplicado solo en las locales. El esquema 32/2 de cabezas (ratio GQA 16:1) reduce notablemente la memoria de la caché KV, lo que es clave para su objetivo de despliegue local. La caché KV se divide en 13 capas globales y 39 locales SWA-2048, y en los esquemas cuantizados las capas globales usan NVFP4 o INT4 asimétrico (grupo 32) mientras que las locales permanecen en BF16/FP16.

Los datos de entrenamiento son de origen multimodal, procedentes de datos públicos, datos de terceros e información de productos y servicios de Meta, curados y enriquecidos por proveedores externos y personal de Meta. No se detalla el número total de tokens ni si hubo fases de RLHF o DPO. La model card menciona "extended-context training" para reforzar el manejo de contexto largo. Como innovaciones destacables, el modelo se distribuye con dos esquemas cuantizados (NVFP4 e INT4) entrenados mediante quantization-aware distillation, borradores DFlash-2 (~2,8B, 5 capas, W4A16 entrenado con QAT) para decodificación especulativa y codificadores de percepción en PTQ mixto. La model card indica una pérdida media de precisión de 1,3 % para NVFP4 y 2,0 % para INT4 frente al modelo en precisión completa.

## Capacidades

- Generación de texto y razonamiento multi-paso, con trazas de razonamiento más cortas y secuencias de llamadas a herramientas más concisas según el autor.
- Programación y tareas de código complejas.
- Comprensión multimodal de imagen y vídeo (entrada); salida exclusivamente de texto.
- Soporte de tool calling / function calling.
- Flujos agénticos con contexto largo (más de 1M de tokens).
- Capacidades multilingües: no especificadas en la model card.
- Modo de razonamiento extendido: la model card no detalla etiquetas think ni modo de pensamiento explícito.
- Despliegue local mediante el motor *muse-inference*, con soporte de tool calling y multi-sesión.
- Decodificación especulativa con borradores DFlash-2 para acelerar la inferencia en hardware compatible.

## Casos de uso

- Agentes de programación autónomos: el contexto de 1M+ tokens permite mantener repositorios completos y sesiones largas de edición multi-archivo; la ventana híbrida local/global controla el coste con la longitud.
- Asistentes de edición de código en IDE local: los esquemas INT4/NVFP4 y W4A16 permiten ejecutarlo en hardware de consumo y estaciones de trabajo sin GPU de datos-centro, manteniendo soporte de tool calling para editar archivos y ejecutar tests.
- Automatización de CI/CD con revisión de código: el modelo puede actuar como revisor en pipelines usando tool calling para consultar el diff, ejecutar linters y proponer parches con razonamiento multi-paso.
- Atención al cliente con contexto largo: la ventana de 1M+ tokens permite gestionar conversaciones multi-turno con historial extenso y documentación de referencia adjunta.
- Análisis de documentos e imágenes escaneadas: el codificador ViT-G/14 admite hasta 4.096 tokens visuales por imagen, adecuado para digested de facturas, informes y capturas técnicas en flujos internos.
- Análisis de vídeo para monitorización o resumen de material audiovisual: acepta vídeo como entrada y produce resúmenes o etiquetas de texto, integrable en pipelines locales de procesamiento.
- Servidores locales de inferencia multi-sesión: el motor *muse-inference* expone un servidor HTTP local compatible con aplicaciones existentes, útil para equipos que quieren prototipar sin depender de API externa.
- Investigación en cuantización y decodificación especulativa: la publicación conjunta de esquemas NVFP4/INT4 con borradores DFlash-2 y evaluaciones de pérdida de precisión permite reproducir experimentos de cuantización-aware distillation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida media de precisión de los esquemas cuantizados frente al modelo en BF16: 1,3 % para NVFP4 y 2,0 % para INT4.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 59,6 GB de pesos según el tamaño del repositorio; en la práctica se necesita algo más para la caché KV y activaciones (no se ha publicado una cifra oficial).
- VRAM estimada en NVFP4/INT4: los esquemas cuantizados reducen el peso del modelo respecto a BF16, con consumo de memoria similar entre NVFP4 e INT4 según la model card; no se proporciona cifra exacta.
- GPU con aceleración NVFP4 nativa: NVIDIA Blackwell (Tensor Cores NVFP4). En GPUs sin soporte nativo, los pesos NVFP4 o INT4 pueden servirse en W4A16 con activaciones BF16/FP16.
- GPU con aceleración INT8 nativa: Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, GPUs AMD/Intel y CPUs.
- Cabida en GPU de consumo: no se indica de forma explícita. Por tamaño (29,6B parámetros) el modelo en BF16 no cabe en tarjetas de consumo de 24 GB; en cuantización de 4 bits sería necesario disponer de cifras oficiales, que no se publican en la información disponible.
- Motores de despliegue: *muse-inference* (PyTorch, ExecuTorch, Helion) con servidor HTTP local; la model card advierte de que no hay soporte nativo upstream todavía y enlaza una guía de inicio. Otros motores (vLLM, llama.cpp, Ollama, TGI) no se mencionan como soportados.
- Decodificación especulativa: sí, con borradores DFlash-2 de ~2,8B entrenados con QAT W4A16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única referencia interna es el propio Muse Glimmer 1.0, del que se afirma que la versión 1.5 mejora capacidades agénticas y de código, eficiencia de razonamiento, contexto largo e inferencia local sin aumentar el tamaño.

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B densos | 1M+ | Apache 2.0 | Texto + imagen + video | Nuevo en dic. 2026 |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | No disponible | Predecesor mencionado en la model card |
| Alternativas de 30B | No disponible | No disponible | No disponible | No disponible | No hay información comparativa en la documentación |

## Limitaciones y advertencias

- No se publican benchmarks oficiales; las afirmaciones de mejora frente a 1.0 son cualitativas.
- Sesgos conocidos: no se documentan en la model card.
- Riesgo de alucinación: inherente a un modelo de lenguaje; no hay evaluaciones publicadas de tasas de alucinación.
- Idiomas soportados: no disponibles explícitamente; la model card no ofrece lista de idiomas.
- La model card menciona soporte de imágenes y vídeo como entrada, pero no detalla límites de duración de vídeo, número de fotogramas ni preprocesado.
- El soporte de motores upstream no está disponible todavía; se indica una guía de inicio temporal.
- El archivo publicado es de pesos completos en precisión BF16; los esquemas cuantizados viven en la colección de Muse Glimmer 1.5 y no en este repositorio.
- La licencia es Apache 2.0, lo que permite uso comercial, con las obligaciones habituales de aviso de licencia y atribución.
- Nota: la suma de parámetros del modelo (29,6B con codificador visual) y los metadatos del Hub (29.776.626.688 pesos) son coherentes, pero el tamaño de repositorio (59,6 GB) implica que el despliegue en un único nodo requiere planificación de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/pacatrooper/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio (GETTING_STARTED.md): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor de inferencia muse-inference: https://github.com/meta-models/muse-inference
- arXiv:2504.13181 (codificador de percepción): https://arxiv.org/abs/2504.13181
- arXiv:2609.19969 (cuantización KV): https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Blog de NVIDIA sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
