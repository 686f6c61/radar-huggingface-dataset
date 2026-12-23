# px123456/my-muse-gguf

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29.600 millones de parámetros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Incorpora un codificador de percepción dedicado (ViT-G/14 de unos 1.800 millones de parámetros) que le permite aceptar entradas de texto, imagen y vídeo, y está orientado a flujos de trabajo agénticos y generación de código con énfasis en el despliegue local eficiente.

La arquitectura es un transformer causal denso con 52 capas, dimensión oculta de 6656, atención con patrón repetido [Local, Local, Local, Global], ventana deslizante de 2048 tokens, GQA con ratio 16:1 (32 cabezas Q y 2 KV) y FFN SwiGLU de dimensión intermedia 19.968. El contexto declarado supera el millón de tokens y el vocabulario es de 202.048 tokens (200.000 BPE más 2.048 especiales). La ficha que nos ocupa, `px123456/my-muse-gguf`, es una conversión comunitaria a GGUF del modelo base `meta-models/Muse-Glimmer-1.5-30B`, con el proyector de visión (`mmproj`) y un drafter DFlash-2 en INT4 para decodificación especulativa.

Es relevante ahora porque combina ventana de contexto de más de 1M tokens, multimodalidad nativa y esquemas de cuantización entrenados mediante destilación con conciencia de cuantización (QAD), lo que reduce la pérdida de precisión respecto a cuantizaciones post-entrenamiento convencionales y facilita la ejecución en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador de visión de ~1,8B); 27.854.794.240 según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | GGUF Q4_K (INT4), proyector `mmproj`; el modelo base ofrece además NVFP4 e INT4 (INT4w/INT8a) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de conversión); el modelo base en safetensors/BF16 |

Datos adicionales de arquitectura del modelo base:

| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido |
| Ventana deslizante | 2048 |
| Cabezas Q / KV | 32 / 2 (GQA 16:1) |
| Dimension de cabeza | 128 |
| Tipo de FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + video; salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Muse Glimmer 1.0: un transformer causal denso con atención híbrida que alterna tres capas locales de ventana deslizante de 2048 tokens por cada capa global, GQA con ratio 16:1 y RoPE con theta de 500.000 aplicado únicamente en las capas locales. El codificador de percepción es un ViT-G/14 de 50 capas, anchura 1536 y parche de 14 píxeles, con hasta 4.096 tokens visuales por imagen. El contexto de 1M+ tokens se apoya en entrenamiento con contexto extendido.

Los datos de entrenamiento son contenido multimodal procedente de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curado y enriquecido por proveedores externos y personal de Meta. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La innovación técnica destacable es la destilación con conciencia de cuantización (QAD) aplicada desde el modelo BF16 para producir los esquemas NVFP4 e INT4, cada uno acompañado de drafters DFlash-2 (unos 2,8B parámetros, 5 capas, QAT W4A16) para decodificación especulativa, y de codificadores de percepción PTQ de precisión mixta. Según la model card, NVFP4 presenta una pérdida media de precisión del 1,3 % frente al 2,0 % de INT4.

## Capacidades

- Generación de texto y razonamiento con trazas de razonamiento más concisas que la versión 1.0.
- Generación y edición de código, incluidos flujos de trabajo agénticos multi-paso.
- Comprensión multimodal de imagen y vídeo como entrada, con salida en texto.
- Soporte de tool calling y function calling, con secuencias de llamadas más breves.
- Ejecución de agentes y razonamiento multi-paso con contexto de 1M+ tokens.
- Capacidades multilingües: no se especifican los idiomas soportados en la información disponible.
- Decodificación especulativa mediante el drafter DFlash-2 incluido en el repositorio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y modo conversacional.

## Casos de uso

- Asistente de programación local: con 1M+ tokens de contexto y tool calling, el modelo puede mantener el estado de un repositorio completo en una sesión agéntica y ejecutar tareas de edición multi-archivo sin salir de la máquina del desarrollador.
- Atención al cliente multimodal: el modelo acepta imágenes y vídeo además de texto, de modo que puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o grabaciones, manteniendo el historial gracias al contexto extendido.
- Automatización de agentes en CI/CD: las secuencias de tool calling más concisas reducen el coste computacional de los bucles agénticos, lo que lo hace adecuado para pipelines que invocan herramientas de compilación, pruebas y despliegue.
- Análisis de documentos e imágenes técnicas: el codificador ViT-G/14 con hasta 4.096 tokens visuales por imagen permite extraer información de planos, diagramas o capturas de pantalla y combinarla con texto de referencia en una misma ventana.
- Despliegue en estaciones de trabajo sin GPU de centro de datos: las variantes GGUF Q4_K y el proyector `mmproj` permiten ejecutar el modelo con llama.cpp en hardware de consumo, con el drafter DFlash-2 acelerando la generación.
- Procesamiento de vídeo para resumen y descripción: la entrada de vídeo nativa, junto con el contexto de 1M+ tokens, permite resumir grabaciones largas o generar descripciones estructuradas de secuencias.
- Investigación sobre cuantización: el repositorio sirve como referencia práctica de QAD y decodificación especulativa con drafters INT4, útil para estudiar la degradación de precisión entre esquemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica pérdidas medias de precisión de las cuantizaciones respecto al modelo BF16: 1,3 % para NVFP4 y 2,0 % para INT4.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 19,2 GB, lo que corresponde a la variante Q4_K más el proyector y el drafter; en BF16 el modelo de ~29,6B parámetros requeriría del orden de 60 GB de VRAM.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; GPUs NVIDIA pre-Blackwell, AMD/Intel y aceleradores Neural de Apple M5+ para el esquema INT4 (INT8 nativo).
- GPU de consumo: la variante Q4_K de 19,2 GB cabe en GPUs de consumo con 24 GB de VRAM (por ejemplo, RTX 4090) y, con cuantizaciones más agresivas no incluidas en este repositorio, en tarjetas de 16 GB; el drafter añade unos 2,8B parámetros en W4A16.
- Opciones de despliegue: llama.cpp (formato GGUF de este repositorio), el motor `muse-inference` de Meta (PyTorch, ExecuTorch y Helion) con servidor HTTP local, tool calling y multi-sesión; la model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream es temporalmente limitado.
- Latencia y throughput: no disponibles. La model card menciona aceleración mediante decodificación especulativa con DFlash-2 y mayor utilización de cómputo por fusión de kernels, sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el propio modelo base `meta-models/Muse-Glimmer-1.5-30B` es la alternativa directa en BF16 con los esquemas NVFP4 e INT4 oficiales, frente a esta conversión comunitaria a GGUF Q4_K.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| px123456/my-muse-gguf | ~29,6B | 1M+ | Apache 2.0 | GGUF Q4_K |
| meta-models/Muse-Glimmer-1.5-30B | ~29,6B | 1M+ | Apache 2.0 | BF16, NVFP4, INT4 |
| Muse Glimmer 1.0 | No disponible | No disponible | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- Repositorio comunitario con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de terceros de la calidad de la conversión GGUF.
- La model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream es temporalmente limitado y remite a una guía de inicio temporal.
- La cuantización INT4 introduce una pérdida media de precisión del 2,0 % frente al BF16 (1,3 % en NVFP4), según el autor del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fiabilidad en la información disponible.
- Idiomas soportados no especificados, lo que impide garantizar el rendimiento multilingüe.
- La fecha de corte de conocimiento es 2026-02-28; el modelo no conoce información posterior.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen contenido de productos y servicios de Meta y de terceros, sin detalle sobre restricciones derivadas.
- El repositorio incluye un drafter DFlash-2 adicional que incrementa el consumo de memoria respecto al modelo solo.
- No se han publicado benchmarks que permitan verificar las afirmaciones de mejora en capacidades agénticas y de código.

## Enlaces

- Repositorio GGUF: https://huggingface.co/px123456/my-muse-gguf
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper sobre cuantización de KV cache: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Documentación de QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
