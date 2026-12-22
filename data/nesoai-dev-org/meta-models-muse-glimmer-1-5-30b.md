# nesoai-dev-org/meta-models-Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parámetros con un codificador de percepción dedicado, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. Se presenta como una evolución de la arquitectura Muse Glimmer 1.0 orientada a flujos de trabajo agénticos y generación de código, con especial énfasis en el despliegue local eficiente.

El modelo combina un transformer causal denso de 52 capas con atención híbrida local/global (ventana deslizante de 2048 tokens y patrones de atención con proporción GQA de 16:1) y un codificador visual ViT-G/14 de unos 1,8B parámetros. Su ventana de contexto supera el millón de tokens, lo que permite tareas de programación y agentes de larga duración. Admite entrada de texto, imagen y vídeo, y salida únicamente de texto.

Su relevancia actual radica en la combinación de contexto extendido, capacidades multimodales y esquemas de cuantización entrenados mediante destilación con conciencia de cuantización (QAD), junto con decodificación especulativa mediante borradores DFlash-2, pensados para acelerar la inferencia en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parámetros totales | ~29,6B (29.776.626.688 según metadatos del Hub, incluyendo codificador visual) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantización | BF16 (pesos completos), NVFP4, INT4 (INT4w/INT8a), W4A16, MXFP8 en el codificador |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 59,6 GB) |

Datos adicionales de arquitectura: dimensión oculta de 6656, 52 capas, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimensión de cabeza de 128, FFN SwiGLU con dimensión intermedia de 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), máximo de 4.096 tokens visuales por imagen, corte de conocimiento el 2026-02-28.

## Arquitectura y entrenamiento

El modelo emplea un transformer causal denso con patrón de atención repetido [Local, Local, Local, Global], ventana deslizante de 2048 tokens y atención con compuertas (gated attention). La codificación posicional RoPE se aplica únicamente en las capas locales. El codificador de percepción es un ViT-G/14 de 50 capas, anchura 1536 y tamaño de parche 14, con unos 1,8B parámetros.

Los datos de entrenamiento proceden de contenido multimodal de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO.

Como innovaciones destacadas, el modelo incorpora dos esquemas cuantizados obtenidos mediante destilación con conciencia de cuantización (QAD) desde el modelo BF16: NVFP4 (para GPU Blackwell con Tensor Cores nativos) e INT4 asimétrico con activaciones INT8 dinámicas (para hardware con operaciones INT8 nativas). Ambos se acompañan de borradores DFlash-2 de ~2,8B parámetros y 5 capas con QAT W4A16 para decodificación especulativa, y de codificadores de percepción con PTQ de precisión mixta. Según la model card, NVFP4 presenta una pérdida media de precisión del 1,3% frente al 2,0% de INT4. Se distribuye además el motor muse-inference, basado en PyTorch, ExecuTorch y Helion.

## Capacidades

- Generación de texto y razonamiento, con trazas de razonamiento más concisas que en la versión 1.0.
- Generación y finalización de código, orientada a tareas de programación complejas.
- Razonamiento agéntico multi-paso y uso de herramientas (tool calling), con secuencias de llamadas más breves.
- Entrada multimodal: texto, imagen y vídeo (hasta 4.096 tokens visuales por imagen); salida solo de texto.
- Manejo de contexto largo de más de 1M de tokens, reforzado con entrenamiento en contexto extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Despliegue local acelerado mediante cuantización QAD y decodificación especulativa con DFlash-2.
- Servidor HTTP local con soporte de tool calling y múltiples sesiones a través de muse-inference.

## Casos de uso

- Asistente de programación en repositorios grandes: el modelo puede analizar y modificar código en proyectos que superan el millón de tokens de contexto, manteniendo coherencia entre archivos y dependencias durante sesiones largas de desarrollo.
- Agentes autónomos de múltiples pasos: gracias al soporte de tool calling y a trazas de razonamiento y llamadas más concisas, resulta adecuado para pipelines que encadenan búsqueda, ejecución de código y verificación de resultados con menor coste computacional.
- Atención al cliente multimodal: puede procesar capturas de pantalla o vídeos enviados por el usuario junto con texto para diagnosticar problemas, con conversaciones multi-turno de contexto extenso.
- Análisis de documentación técnica y vídeos: la entrada de vídeo e imagen permite resumir tutoriales, extraer procedimientos de grabaciones de pantalla o revisar diagramas técnicos.
- Automatización de revisión de código en CI/CD: integrado como servicio local mediante muse-inference, puede revisar diffs, sugerir correcciones y ejecutar llamadas a herramientas de análisis estático.
- Despliegue en estación de trabajo con GPU de consumo: las variantes NVFP4 e INT4 con decodificación especulativa permiten ejecutar el modelo localmente en hardware Blackwell o en equipos con aceleradores INT8 (Apple M5+, GPU pre-Blackwell, AMD/Intel), manteniendo la privacidad de los datos.
- Investigación en agentes multimodales: su combinación de contexto de 1M+ tokens y percepción visual lo hace útil para experimentos de razonamiento sobre entornos visuales secuenciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta las pérdidas medias de precisión de los esquemas cuantizados frente al modelo BF16: 1,3% para NVFP4 y 2,0% para INT4.

## Requisitos de hardware

- Pesos BF16: el repositorio ocupa 59,6 GB, por lo que la inferencia en precisión completa requiere del orden de 60 GB o más de VRAM, además de la caché KV.
- Variantes cuantizadas (NVFP4 e INT4): la model card indica que ambos esquemas tienen un consumo de memoria similar y están pensados para despliegue local; no se proporcionan cifras exactas de VRAM en la información disponible.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 con Tensor Cores nativos; hardware con operaciones INT8 nativas (Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, GPU AMD/Intel y CPU) para INT4. Los runtimes sin aceleración nativa pueden servir ambos formatos en W4A16 con activaciones BF16/FP16.
- Cabe en GPU de consumo: sí, según la model card, mediante las variantes cuantizadas y decodificación especulativa en hardware de consumo compatible; no se detallan modelos concretos de GPU.
- Opciones de despliegue: motor muse-inference (PyTorch, ExecuTorch, Helion) con servidor HTTP local; también se mencionan formatos GGUF (Q4_1/Q8_0) para el codificador de percepción, lo que sugiere compatibilidad con runtimes GGUF, aunque no se confirma en la información disponible. La model card advierte de que el soporte nativo en motores upstream aún no está disponible y remite a una guía de inicio temporal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada. Como referencia estructural, la propia model card menciona la versión anterior Muse Glimmer 1.0 como base arquitectónica:

| Modelo | Parámetros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B | 1M+ | Texto, imagen, vídeo (entrada) | Apache 2.0 |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con datos públicos, de terceros y de productos de Meta, es previsible que herede sesgos de esas fuentes.
- Riesgo de alucinación: no se cuantifica en la model card; como modelo generativo de 30B, debe validarse la salida en aplicaciones críticas.
- Idiomas soportados: no se especifican; no hay garantía documentada de cobertura multilingüe.
- Contexto: aunque se anuncia 1M+ tokens, el rendimiento efectivo en contextos extremos no está cuantificado en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento de terceros, no detalladas.
- Soporte de motores: la model card indica que el soporte nativo de Muse Glimmer 1.5 en motores upstream todavía no está disponible y requiere una guía temporal de configuración; esto puede complicar la integración en producción.
- Cuantización: las variantes NVFP4 e INT4 introducen pérdidas de precisión medias del 1,3% y el 2,0% respectivamente; los runtimes sin aceleración nativa degradan el rendimiento al servir en W4A16.
- Fecha de corte de conocimiento: 2026-02-28; el modelo no conoce información posterior.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: procede de un espacio de usuario no verificado (nesoai-dev-org) que replica la model card de Meta; conviene verificar la procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/nesoai-dev-org/meta-models-Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio (GETTING_STARTED.md): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor muse-inference: https://github.com/meta-models/muse-inference
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper sobre escalas en caché KV NVFP4: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Documentación de quantización-aware training (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
