# unsloth/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal de 30.000 millones de parámetros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de la evolución de Muse Glimmer 1.0 y está diseñado específicamente para flujos de trabajo agénticos y generación de código, con un énfasis explícito en el despliegue local eficiente. La arquitectura es un transformer causal denso con un codificador de percepción dedicado (~1,8B, ViT-G/14) que le permite aceptar entradas de texto, imagen y vídeo.

El modelo mantiene el tamaño de su predecesor (29,6B parámetros totales, incluido el codificador visual) pero mejora las capacidades agénticas y de código, reduce la longitud de las trazas de razonamiento, amplía el contexto hasta más de 1 millón de tokens y acelera la inferencia local mediante destilación con conciencia de cuantización (QAD) y decodificación especulativa con borradores DFlash-2. Su relevancia actual radica en que ofrece una ventana de contexto extremadamente larga y capacidades multimodales en un tamaño que, con las cuantizaciones NVFP4 e INT4 publicadas, puede ejecutarse en hardware de consumo y en GPUs Blackwell con Tensor Cores nativos NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (29.776.626.688 segun metadatos del Hub, incluye codificador visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos), NVFP4 (W4A16 con escalas FP8), INT4 asimetrico (grupo 256, W4A16), GGUF Q4_1/Q8_0 para el codificador |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 59,6 GB en BF16); GGUF disponible para variantes cuantizadas |

Datos arquitectónicos adicionales: dimensión oculta 6656, 52 capas, patrón de atención [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atención con compuertas (gated attention), 32 cabezas Q y 2 KV (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968, RoPE con θ = 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), máximo de 4.096 tokens visuales por imagen y corte de conocimiento en 2026-02-28.

## Arquitectura y entrenamiento

Muse Glimmer 1.5 emplea un transformer causal denso con un patrón de atención híbrido que alterna tres capas locales (ventana deslizante de 2048) por cada capa global, lo que reduce el coste computacional del contexto largo. La codificación posicional RoPE (θ = 500.000) se aplica únicamente en las capas locales. El codificador de percepción es un ViT-G/14 de ~1,8B parámetros, 50 capas, anchura 1536 y tamaño de parche 14, con un máximo de 4.096 tokens visuales por imagen. El tokenizador es el BPE de Llama 4 con 202.048 tokens.

Los datos de entrenamiento provienen de contenido multimodal de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. No se especifica el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La innovación técnica destacable es la destilación con conciencia de cuantización (QAD) aplicada desde el modelo BF16 para producir dos esquemas cuantizados (NVFP4 e INT4) acompañados de borradores DFlash-2 (~2,8B, 5 capas, QAT W4A16) para decodificación especulativa, lo que acelera la inferencia local. Según la model card, NVFP4 presenta una pérdida media de precisión del 1,3 % frente al modelo completo, mientras que INT4 pierde un 2,0 %.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con trazas de razonamiento más concisas que en la versión 1.0.
- Generación y edición de código, con soporte para tareas de programación complejas y flujos agénticos.
- Comprensión multimodal: entrada de texto, imagen y vídeo; salida exclusivamente de texto.
- Soporte de tool calling / function calling, con secuencias de llamadas más breves y eficientes.
- Soporte de agentes y razonamiento multi-paso con contexto de más de 1M de tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa mediante borradores DFlash-2 para acelerar la inferencia.
- Modo de pensamiento: no se menciona explícitamente en la información disponible.
- Motor de inferencia propio (muse-inference) con servidor HTTP local, soporte de tool calling y multi-sesión.

## Casos de uso

- Asistente de programación en local: el modelo puede integrarse en un IDE o CLI para autocompletar, refactorizar y explicar código, aprovechando su ventana de 1M+ tokens para cargar repositorios completos en contexto y su soporte de tool calling para ejecutar comandos o consultar documentación.
- Agentes autónomos de larga duración: con más de 1M de tokens de contexto y entrenamiento extendido en contexto largo, puede mantener el estado de tareas agénticas prolongadas (por ejemplo, migraciones de código o investigación multi-paso) sin perder el hilo de la conversación.
- Atención al cliente multimodal: el modelo acepta imágenes y vídeo además de texto, por lo que puede gestionar conversaciones multi-turno donde el usuario adjunta capturas de pantalla o vídeos de un producto o error, con contexto suficiente para recordar interacciones previas.
- Análisis de documentos e imágenes técnicas: con hasta 4.096 tokens visuales por imagen, puede extraer información de diagramas, tablas o capturas de interfaz y responder preguntas sobre ellos en un mismo hilo.
- Despliegue en hardware de consumo: gracias a las variantes NVFP4 e INT4 (W4A16) y al motor muse-inference, puede ejecutarse en portátiles con Apple M5+ (aceleradores Neural nativos INT8), GPUs pre-Blackwell y GPUs AMD/Intel, sirviendo una API HTTP local a aplicaciones existentes.
- Automatización de pipelines de CI/CD: con tool calling y contexto largo, puede revisar diffs, ejecutar pruebas y proponer correcciones dentro de un flujo de integración continua, reduciendo la necesidad de enviar datos a servicios en la nube.
- Generación de código asistida en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse en local, es adecuado para organizaciones que no pueden enviar código propietario a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas de degradación por cuantización: NVFP4 presenta una pérdida media de precisión del 1,3 % frente al modelo BF16, e INT4 del 2,0 %. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de otros conjuntos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo de pesos completos ocupa 59,6 GB, por lo que se necesitan aproximadamente 60 GB de VRAM solo para los pesos, más la caché KV y activaciones (del orden de 70-80 GB en total según la longitud de contexto).
- VRAM estimada en NVFP4 o INT4 (W4A16): ambos esquemas tienen un consumo de memoria similar según la model card; con pesos de 4 bits el modelo ronda los 15-16 GB, más caché KV (global en NVFP4 o INT4 asimétrico, local en BF16/FP16) y el codificador de percepción (~1,8B).
- GPUs recomendadas: NVIDIA Blackwell (B100/B200/RTX 50) para NVFP4 con Tensor Cores nativos; GPUs pre-Blackwell, AMD/Intel y CPUs con operaciones INT8 nativas para el esquema INT4.
- Cabe en GPU de consumo: sí, en las variantes cuantizadas; en BF16 no cabe en GPUs de consumo de 24 GB. Con INT4/NVFP4 es viable en GPUs de 24 GB o superiores, y en Apple M5+ con Neural Accelerators.
- Opciones de despliegue: motor muse-inference (PyTorch, ExecuTorch y Helion) con servidor HTTP local; transformers para BF16; GGUF (Q4_1/Q8_0 para el codificador) para runtimes compatibles; la model card indica que hasta que los motores upstream soporten Muse Glimmer 1.5 de forma nativa, debe seguirse la guía GETTING_STARTED.
- Latencia y throughput estimados: no disponibles. La model card menciona aceleración mediante decodificación especulativa con DFlash-2 y mayor utilización de cómputo gracias a la fusión de kernels, pero no publica cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el propio modelo se presenta como evolución de Muse Glimmer 1.0 (mismo tamaño, contexto ampliado a 1M+ y mejoras agénticas), pero no se incluyen sus cifras de rendimiento para comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B (denso) | 1M+ | Apache 2.0 | Hugging Face (BF16, NVFP4, INT4) |
| Muse Glimmer 1.0 | ~30B (denso) | No disponible | No disponible | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al entrenarse con datos de productos y servicios de Meta y de terceros, es esperable que herede sesgos de esas fuentes.
- Riesgo de alucinación: no se cuantifica en la model card; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de código o razonamiento largo.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible, por lo que no se puede garantizar un rendimiento multilingüe homogéneo. El contexto es de 1M+ tokens, pero la ventana deslizante de 2048 en capas locales implica que la atención global solo se aplica en 13 de las 52 capas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el entrenamiento con datos de productos de Meta puede estar sujeto a términos adicionales no detallados.
- Caveats para producción: la model card advierte de que el soporte nativo en motores upstream aún no está disponible y remite a una guía temporal de inicio; el motor muse-inference es nuevo y su madurez en producción no está documentada. Las variantes cuantizadas introducen pérdidas de precisión del 1,3 % (NVFP4) y del 2,0 % (INT4) que deben validarse en la tarea concreta.
- El repositorio de Hugging Face indicado (unsloth/Muse-Glimmer-1.5-30B) tiene 0 descargas y 2 likes en el momento de la consulta, lo que sugiere que es una réplica o conversión de terceros y no el repositorio oficial de Meta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio (GETTING_STARTED): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor muse-inference en GitHub: https://github.com/meta-models/muse-inference
- Artículo arXiv sobre Muse Glimmer 30B: https://arxiv.org/html/2610.24628v1
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper sobre escalas globales en KV cache NVFP4: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Documentación de QAD en NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
