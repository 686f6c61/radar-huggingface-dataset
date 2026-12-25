# Thachkimrosi/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal de aproximadamente 29,6 mil millones de parámetros desarrollado por Meta Superintelligence Labs, con fecha de lanzamiento en diciembre de 2026. Se trata de un transformer denso acompañado de un encoder de percepción dedicado (ViT-G/14 de unos 1,8B de parámetros) que habilita la entrada de imagen y vídeo junto a texto, con salida exclusivamente textual. La arquitectura se define como un transformer causal denso con atención por patrones locales y globales alternados, ventana deslizante de 2048 tokens y ratio GQA de 16:1.

El modelo está orientado a flujos de trabajo agénticos y generación de código, con una apuesta explícita por el despliegue local eficiente. Respecto a la versión 1.0 mantiene el mismo tamaño pero mejora las capacidades de agente y código, reduce la longitud de las trazas de razonamiento y las secuencias de llamadas a herramientas, y amplía la ventana de contexto hasta más de 1 millón de tokens. Incluye además dos esquemas de cuantización (NVFP4 e INT4) obtenidos mediante destilación con conciencia de cuantización, junto con drafters DFlash-2 para decodificación especulativa.

Su relevancia actual radica en la combinación de contexto de 1M+ tokens, multimodalidad nativa, licencia Apache 2.0 y un motor de inferencia propio (muse-inference) pensado para ejecutar el modelo en hardware de consumo con aceleración INT8 o NVFP4, lo que lo posiciona como una alternativa abierta para agentes de código ejecutados localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el encoder de visión de ~1,8B); 29.776.626.688 según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos), NVFP4 (QAD), INT4w/INT8a (QAD); encoder de percepción en PTQ mixto NVFP4+MXFP8 o INT4+INT8; drafters DFlash-2 en W4A16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes cuantizadas también en GGUF (Q4_1 / Q8_0 en el encoder) |

Detalles adicionales de arquitectura del modelo de lenguaje: dimensión oculta 6656, 52 capas, patrón de atención [Local, Local, Local, Global] repetido, ventana deslizante 2048, atención con gating, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968, codificación posicional RoPE (θ = 500.000) aplicada solo en capas locales. Vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y máximo de 4.096 tokens visuales por imagen.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con un encoder de percepción ViT-G/14 de 50 capas, ancho 1536 y tamaño de parche 14, que consume imágenes y vídeo. La atención alterna tres capas locales con una global, siendo las locales de ventana deslizante de 2048 tokens y con RoPE solo en ellas; las capas globales y la mayor parte de parámetros se mantienen en alta precisión en los esquemas cuantizados. El corte de conocimiento declarado es el 2026-02-28.

Los datos de entrenamiento proceden de contenido multimodal de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. No se detallan en la información disponible el número de tokens totales, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Las innovaciones destacadas incluyen entrenamiento extendido en contexto para alcanzar 1M+ tokens, destilación con conciencia de cuantización para generar las variantes NVFP4 e INT4, decodificación especulativa mediante drafters DFlash-2 de ~2,8B y 5 capas entrenados con QAT en W4A16, y un motor de inferencia propio basado en PyTorch, ExecuTorch y Helion.

## Capacidades

- Generación de texto y razonamiento en tareas complejas, con trazas de razonamiento más cortas que la generación anterior.
- Generación y edición de código, incluido código en repositorios de varios ficheros.
- Ejecución de tareas agénticas multi-paso, con secuencias de llamadas a herramientas más concisas.
- Soporte de tool calling / function calling, según indica el motor de inferencia.
- Comprensión de imagen y vídeo como entrada (hasta 4.096 tokens visuales por imagen) con salida textual.
- Manejo de contexto extendido de 1M+ tokens para flujos de larga duración.
- Decodificación especulativa integrada para acelerar la inferencia local.
- Capacidad multilingüe no especificada (idiomas soportados no disponibles).

## Casos de uso

- Asistente de código local en el editor: el modelo puede mantener sesiones de trabajo con repositorios grandes gracias a la ventana de 1M+ tokens y ejecutar tool calling para leer y escribir ficheros.
- Agentes de automatización de tareas de desarrollo: integrado en pipelines de CI/CD mediante function calling para ejecutar pruebas, abrir ramas o generar parches en varios pasos.
- Análisis de documentos extensos con imágenes: facturas, informes o manuales con gráficos, aprovechando la entrada multimodal y el contexto largo.
- Revisión de vídeo y capturas para soporte técnico: el encoder de percepción permite entregar frames o clips junto a la consulta textual y obtener diagnóstico escrito.
- Despliegue en portátiles con Apple M5+ o en CPUs con INT8: las variantes INT4w/INT8a y el motor muse-inference habilitan servir el modelo sin GPU dedicada.
- Atención al cliente multi-turno: conversaciones largas con historial extenso y base de conocimiento anexada en la ventana de contexto.
- Procesamiento documental en lote en entornos con NVIDIA Blackwell: la variante NVFP4 reduce el consumo de memoria y aprovecha los Tensor Cores NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica cuantitativa comunicada por el autor es la pérdida de precisión media de las variantes cuantizadas frente al modelo BF16: 1,3% para NVFP4 y 2,0% para INT4.

| Metrica | NVFP4 | INT4 |
|---|---|---|
| Pérdida media de precisión frente a BF16 | 1,3% | 2,0% |
| Consumo de memoria | Similar entre ambas | Similar entre ambas |

## Requisitos de hardware

- VRAM estimada en BF16: el repositorio completo ocupa 59,6 GB, por lo que se requiere al menos ~60 GB para cargar el modelo en precisión completa (o descarga por etapas y offload).
- VRAM en cuantizado: no se publican cifras exactas, pero el autor indica que NVFP4 e INT4 tienen un consumo de memoria similar y sensiblemente inferior al BF16 al almacenar pesos lineales, embeddings y lm_head en 4 bits.
- GPU recomendadas: NVIDIA Blackwell con Tensor Cores NVFP4 para la variante NVFP4; GPUs NVIDIA pre-Blackwell, AMD/Intel y CPUs con operaciones INT8 nativas para la variante INT4w/INT8a.
- Hardware de consumo: Apple M5+ con Neural Accelerators (aceleración INT8) y CPUs; el modelo está explícitamente diseñado para despliegue local.
- Opciones de despliegue: muse-inference (servidor HTTP local, soporta tool calling y multi-sesiones), librería transformers, y GGUF para el encoder de percepción. El autor advierte de que el soporte nativo aún no está en motores upstream.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables en la documentación disponible.

| Modelo | Parametros | Contexto | Modalidad | Licencia |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B | 1M+ | texto, imagen, vídeo de entrada | Apache 2.0 |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los sesgos conocidos no están documentados en la información disponible; al entrenarse con datos de fuentes públicas y de terceros, se esperan sesgos propios de esos corpus.
- Riesgo de alucinación no cuantificado; el modo de razonamiento extendido y las tareas agénticas pueden amplificar errores si no se supervisan las llamadas a herramientas.
- Idiomas soportados no especificados, por lo que no se puede garantizar la calidad multilingüe.
- La fecha de corte de conocimiento es 2026-02-28; el modelo carece de información posterior.
- Requisitos de despliegue: el soporte nativo aún no está en motores upstream (vLLM, llama.cpp u otros) según la propia guía de inicio, y se depende de muse-inference o transformers.
- La variante cuantizada introduce una pérdida de precisión del 1,3% (NVFP4) o 2,0% (INT4) frente a BF16; en aplicaciones sensibles conviene validar el impacto.
- El encoder de percepción usa un esquema mixto cuantizado en PTQ, con posibles degradaciones en tareas visuales finas.
- No se especifican términos de uso adicionales más allá de Apache 2.0, pero al incluir datos de productos de Meta y proveedores terceros conviene revisar las condiciones aplicables a los datos.

## Enlaces

- Hugging Face: https://huggingface.co/Thachkimrosi/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Repositorio muse-inference: https://github.com/meta-models/muse-inference
- Paper del encoder de percepción (arxiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper de cuantización KV sin escala global (arxiv:2609.19969): https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog de NVIDIA sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
