# YuCollection/Muse-Glimmer-1.5-30B-BF16

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal de 30.000 millones de parámetros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un transformer denso con un codificador de percepción dedicado (ViT-G/14 de ~1,8B de parámetros) que acepta entradas de texto, imagen y vídeo y produce salida de texto. La versión de este repositorio contiene los pesos en precisión completa BF16.

El modelo está orientado a flujos de trabajo agénticos y generación de código, con énfasis en despliegue local eficiente. Respecto a Muse Glimmer 1.0 mantiene el tamaño pero mejora las capacidades de agente y programación, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, y amplía la ventana de contexto hasta más de 1 millón de tokens. Incluye además esquemas cuantizados (NVFP4 e INT4) obtenidos mediante destilación con conciencia de cuantización y borradores de decodificación especulativa DFlash-2.

Su relevancia actual radica en combinar contexto de 1M+ tokens, multimodalidad nativa y soporte de tool calling en un modelo de 30B que puede ejecutarse en hardware de consumo o en GPUs no-Blackwell gracias a los formatos INT4 y a su motor de inferencia propio, muse-inference.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parámetros totales | ~29,6B (incluye el codificador de visión; 29.776.626.688 según metadatos del Hub) |
| Parámetros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantización | BF16 (este repo), NVFP4, INT4 (INT4w/INT8a), W4A16; GGUF Q4_1/Q8_0 en el codificador de percepción |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); cuantizaciones NVFP4/INT4 y GGUF en variantes adicionales |

Dimensiones internas del transformer: hidden dimension 6656, 52 capas, patrón de atención [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atención con compuerta (gated attention), 32 cabezas Q y 2 cabezas KV (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968, codificación posicional RoPE (θ = 500.000) solo en capas locales. Vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales). Máximo de 4.096 tokens visuales por imagen. Fecha de corte de conocimiento: 2026-02-28.

## Arquitectura y entrenamiento

Muse Glimmer 1.5 emplea un transformer causal denso de 52 capas con un patrón de atención híbrido que alterna tres capas de atención local con ventana deslizante de 2048 tokens y una capa de atención global, lo que reduce el coste de atención en contextos largos. La codificación posicional RoPE con θ = 500.000 se aplica únicamente en las capas locales. La atención usa GQA con ratio 16:1 (32 cabezas de consulta frente a 2 de clave/valor) y compuerta de atención. El codificador de percepción es un ViT-G/14 de ~1,8B de parámetros, 50 capas y ancho 1536, con patch size 14, que procesa imagen y vídeo hasta 4.096 tokens visuales por imagen.

Los datos de entrenamiento son contenido multimodal procedente de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. La model card no detalla el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Como innovaciones destacables, el modelo se distribuye con dos esquemas cuantizados entrenados mediante destilación con conciencia de cuantización (QAD) desde el modelo BF16: NVFP4 para GPUs NVIDIA Blackwell y INT4 asimétrico (grupo 256) con activaciones INT8 dinámicas por token para hardware con operaciones INT8 nativas (Apple M5+, NVIDIA pre-Blackwell, AMD/Intel y CPU). Ambos esquemas se acompañan de borradores DFlash-2 de ~2,8B y 5 capas (QAT W4A16) para decodificación especulativa, y de codificadores de percepción con PTQ de precisión mixta. Según el autor, NVFP4 presenta una pérdida media de precisión del 1,3% frente al 2,0% de INT4. También se publica el motor muse-inference basado en PyTorch, ExecuTorch y Helion.

## Capacidades

- Generación de texto, razonamiento y programación, con trazas de razonamiento más concisas que en la versión 1.0.
- Comprensión multimodal nativa: entrada de texto, imagen y vídeo; salida únicamente de texto.
- Soporte de tool calling y function calling, con secuencias de llamadas a herramientas más breves.
- Capacidades agénticas y razonamiento multi-paso para tareas complejas de código y flujos automatizados.
- Manejo de contexto largo de más de 1M de tokens, reforzado con entrenamiento en contexto extendido.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Decodificación especulativa mediante borradores DFlash-2 en las variantes cuantizadas.
- Motor de inferencia local muse-inference con servidor HTTP, tool calling y multi-sesión.

## Casos de uso

- Asistente de programación en IDE: el modelo puede generar, revisar y refactorizar código en repositorios grandes gracias a la ventana de 1M+ tokens, que permite incluir múltiples ficheros y el historial de conversación en una sola petición.
- Agente autónomo de resolución de incidencias: con tool calling y razonamiento multi-paso, puede encadenar llamadas a APIs, consultas a bases de datos y ejecución de comandos para diagnosticar y corregir fallos en pipelines de CI/CD.
- Atención al cliente multimodal: acepta capturas de pantalla, fotos de productos o vídeos cortos junto con texto, lo que permite resolver consultas que requieren ver el problema del usuario (por ejemplo, un error en pantalla o un producto dañado).
- Análisis de documentación técnica con imágenes: extracción y razonamiento sobre diagramas de arquitectura, esquemas eléctricos o tablas escaneadas, integrando hasta 4.096 tokens visuales por imagen en el contexto de texto.
- Automatización de revisión de código en producción: integrado como paso de CI, puede analizar diffs y ficheros relacionados con contexto largo y emitir comentarios estructurados mediante salida con formato y tool calling.
- Despliegue local de asistente privado: las variantes INT4 y NVFP4, junto con muse-inference, permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo o Apple Silicon sin enviar datos a la nube.
- Procesamiento de vídeo para resumen y búsqueda: el codificador de percepción acepta vídeo como entrada, útil para generar resúmenes, etiquetas o respuestas sobre contenido audiovisual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la pérdida media de precisión de las cuantizaciones frente al modelo BF16: 1,3% para NVFP4 y 2,0% para INT4.

## Requisitos de hardware

- VRAM en BF16: el repositorio ocupa 59,6 GB, por lo que la inferencia en precisión completa requiere aproximadamente 60 GB de VRAM más el espacio de caché KV; encaja en una H100 80GB, A100 80GB o dos GPUs de 40-48 GB.
- VRAM en cuantización INT4/NVFP4: el autor indica que ambos esquemas tienen un consumo de memoria similar, sustancialmente inferior al BF16; no se proporciona la cifra exacta, pero un modelo de ~30B en 4 bits ocupa del orden de 15-18 GB de pesos, lo que permite ejecutarlo en una RTX 4090 (24 GB) o en Apple Silicon con memoria unificada de 32 GB o más.
- GPUs recomendadas: NVIDIA Blackwell para NVFP4 nativo; NVIDIA pre-Blackwell, AMD/Intel y Apple M5+ con aceleradores neuronales para INT4 con activaciones INT8; CPUs como alternativa en W4A16.
- Opciones de despliegue: motor muse-inference (servidor HTTP local con tool calling y multi-sesión, instalable con uv pip install), transformers para los pesos BF16, y formatos GGUF (Q4_1/Q8_0) para el codificador de percepción en runtimes compatibles. La model card advierte de que el soporte nativo de Muse Glimmer 1.5 aún no ha llegado a los motores upstream y remite a una guía de inicio temporal.
- Latencia y throughput: no disponibles. El autor menciona aceleración mediante decodificación especulativa con borradores DFlash-2 y fusión de kernels en muse-inference, sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo de referencia estructural, el modelo se sitúa en la categoría de transformers densos multimodales de ~30B con contexto de 1M+ tokens y licencia Apache 2.0, pero no se han facilitado alternativas concretas con las que contrastar parámetros, contexto, rendimiento y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse con datos públicos, de terceros y de productos de Meta, es esperable que herede sesgos de esas fuentes.
- Riesgo de alucinación: no se cuantifica; como modelo generativo de texto, puede producir afirmaciones incorrectas, especialmente en tareas de razonamiento largo o con contexto muy extenso.
- Limitaciones de contexto e idioma: aunque soporta 1M+ tokens, el rendimiento en ventanas muy largas no está cuantificado; los idiomas soportados no se especifican.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; no se indican restricciones adicionales.
- Caveats de producción: el soporte nativo en motores upstream (vLLM, TGI, llama.cpp) aún no está disponible según la model card, lo que obliga a usar muse-inference o la guía de inicio temporal; las cuantizaciones introducen pérdidas de precisión del 1,3% (NVFP4) y 2,0% (INT4); el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria; la fecha de corte de conocimiento es 2026-02-28 y el modelo no conoce eventos posteriores.
- Entrada de vídeo e imagen: el límite de 4.096 tokens visuales por imagen puede ser insuficiente para imágenes de muy alta resolución o documentos densos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YuCollection/Muse-Glimmer-1.5-30B-BF16
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio (GETTING_STARTED.md): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor muse-inference: https://github.com/meta-models/muse-inference
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper sobre cuantización de caché KV (referencia 2609.19969): https://arxiv.org/abs/2609.19969
- Blog DFlash-2: https://inco.ai/blog/dflash2/
- Blog de NVIDIA sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
