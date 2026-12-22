# OSMIA1/OPO-IA-Muse-Glimmer-1.5-30B

## Resumen

OPO-IA-Muse-Glimmer-1.5-30B es un re-upload del modelo Muse Glimmer 1.5-30B, desarrollado por Meta Superintelligence Labs y publicado originalmente en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parametros (29.776.626.688 segun los metadatos del Hub) con un encoder de percepcion dedicado de ~1,8B parametros, disenado para flujos de trabajo agenticos, generacion de codigo y despliegue local eficiente.

El modelo emplea una arquitectura de transformer causal denso con patron de atencion hibrido [Local, Local, Local, Global] repetido, ventana deslizante de 2048 tokens y atencion con compuertas (gated attention), con GQA de ratio 16:1 (32 cabezas Q y 2 KV). Soporta entradas multimodales de texto, imagen y video, con salida exclusivamente textual, y una longitud de contexto de 1M+ tokens.

Su relevancia actual radica en que combina capacidades agenticas y de codigo mejoradas respecto a Muse Glimmer 1.0 sin aumentar el tamano del modelo, junto con dos esquemas de cuantizacion entrenados mediante destilacion consciente de cuantizacion (QAD) —NVFP4 e INT4— y un drafter DFlash-2 de ~2,8B parametros para decodificacion especulativa, orientados a acelerar la inferencia en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (29.776.626.688 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos), NVFP4, INT4 (INT4w/INT8a), W4A16, GGUF (Q4_1/Q8_0 en encoder) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

Especificaciones adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido |
| Ventana deslizante | 2048 |
| Cabezas de atencion (Q / KV) | 32 / 2 (GQA 16:1) |
| Dimension de cabeza | 128 |
| Tipo de FFN | SwiGLU |
| Dimension intermedia FFN | 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Encoder de percepcion | ~1,8B parametros, ViT-G/14, 50 capas, ancho 1536, patch 14 |
| Vocabulario | 202.048 (200.000 BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades soportadas | Entrada: texto + imagen + video; salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 se construye sobre la arquitectura de Muse Glimmer 1.0: un transformer causal denso con 52 capas, dimension oculta de 6656 y FFN SwiGLU de dimension intermedia 19.968. La innovacion principal en atencion es el patron hibrido [Local, Local, Local, Global], donde tres de cada cuatro capas usan atencion de ventana deslizante de 2048 tokens y una es global, lo que reduce el coste de atencion en contextos largos manteniendo capacidad de recuperacion global. La codificacion posicional RoPE (theta = 500.000) se aplica solo en las capas locales. El modelo usa atencion con compuertas y GQA con ratio 16:1 (32 cabezas Q frente a 2 KV), lo que reduce significativamente el tamano del KV cache.

El encoder de percepcion es un ViT-G/14 de ~1,8B parametros con 50 capas, ancho 1536 y patch de 14, con un maximo de 4096 tokens visuales por imagen. Respecto al entrenamiento, la model card indica que los datos provienen de contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta; no se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO. Si se menciona entrenamiento con contexto extendido para reforzar el manejo de 1M+ tokens.

Destaca la destilacion consciente de cuantizacion (QAD) aplicada para producir dos esquemas cuantizados (NVFP4 e INT4) a partir del modelo BF16, cada uno acompanado de un drafter DFlash-2 de ~2,8B parametros y 5 capas (QAT W4A16) para decodificacion especulativa, y encoders de percepcion con PTQ de precision mixta. Segun el autor, NVFP4 presenta una perdida media de precision del 1,3% frente al 2,0% de INT4. Se libera tambien el motor *muse-inference*, basado en PyTorch, ExecuTorch y Helion, que aprovecha fusion de kernels para mejorar la utilizacion de computo en inferencia local.

## Capacidades

- Generacion de texto, razonamiento y codigo en un modelo denso de ~29,6B parametros.
- Capacidades agenticas y de codigo reforzadas respecto a la version 1.0, con trazas de razonamiento mas cortas y secuencias de llamadas a herramientas mas concisas.
- Soporte multimodal nativo: entrada de imagen y video, con hasta 4096 tokens visuales por imagen.
- Manejo de contexto largo de 1M+ tokens, reforzado mediante entrenamiento con contexto extendido, orientado a tareas de codigo y agentes de larga duracion.
- Uso de herramientas y function calling, segun la orientacion agentica declarada por el autor.
- Razonamiento multi-paso en flujos agenticos.
- Inferencia local acelerada mediante cuantizacion QAD y decodificacion especulativa con el drafter DFlash-2.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de programacion en local: el modelo puede ejecutarse en hardware de consumo gracias a los esquemas NVFP4 e INT4 y al drafter especulativo, ofreciendo generacion y revision de codigo sin depender de la nube.
- Agentes autonomos de larga duracion: con 1M+ tokens de contexto y entrenamiento en contexto extendido, es adecuado para tareas agenticas que mantienen estado durante sesiones prolongadas de edicion de codigo o investigacion.
- Automatizacion de pipelines de CI/CD: su soporte de tool calling y razonamiento multi-paso permite integrarlo como agente que interpreta errores de build, propone parches y ejecuta acciones sobre el repositorio.
- Analisis de imagenes y video en flujos de trabajo: el encoder ViT-G/14 con hasta 4096 tokens visuales por imagen permite describir, clasificar o extraer informacion de capturas, diagramas y fotogramas de video.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con contexto largo e incorporar imagenes enviadas por el usuario (capturas de error, productos) para resolver incidencias.
- Documentacion tecnica y generacion de informes: la combinacion de contexto de 1M+ tokens y entrada multimodal permite resumir repositorios completos o documentacion extensa junto con diagramas.
- Despliegue en portatiles y estaciones de trabajo: el motor *muse-inference* y los formatos GGUF (Q4_1/Q8_0 en el encoder) facilitan la ejecucion en Apple M5+, GPUs pre-Blackwell, AMD/Intel y CPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento proporcionada es la perdida media de precision de las variantes cuantizadas frente al modelo BF16: 1,3% para NVFP4 y 2,0% para INT4.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB de pesos (el repositorio ocupa 59,6 GB), por lo que se requiere hardware de clase servidor o varias GPUs.
- VRAM estimada en cuantizacion NVFP4 o INT4: el autor indica que ambos esquemas tienen un consumo de memoria similar, sustancialmente inferior al BF16; no se proporciona una cifra exacta.
- GPU recomendadas: NVIDIA Blackwell con Tensor Cores NVFP4 nativos para el esquema NVFP4; GPUs NVIDIA pre-Blackwell, AMD/Intel y Apple M5+ con Neural Accelerators para el esquema INT4 (INT8 nativo).
- Hardware de consumo: el modelo esta explicitamente optimizado para despliegue local y aceleracion en hardware de consumo compatible con NVFP4 o INT8, aunque no se detallan modelos concretos de GPU.
- Opciones de despliegue: transformers (safetensors), GGUF (llama.cpp y similares), y el motor *muse-inference* (PyTorch, ExecuTorch, Helion). La model card advierte de que el soporte nativo en motores upstream aun no estaba disponible en el momento de la publicacion y remite a una guia de inicio.
- Latencia y throughput: no disponibles; el autor menciona aceleracion mediante decodificacion especulativa con DFlash-2 y fusion de kernels, sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OPO-IA-Muse-Glimmer-1.5-30B | ~29,6B | 1M+ | Apache 2.0 | Re-upload de Muse Glimmer 1.5-30B; multimodal texto/imagen/video |
| Muse Glimmer 1.0 | No disponible | No disponible | Apache 2.0 | Arquitectura base de la que deriva la 1.5 |
| Alternativas de ~30B | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Este repositorio es un re-upload no oficial de `meta-models/Muse-Glimmer-1.5-30B`; conviene verificar la integridad de los pesos frente al repositorio original antes de usarlo en produccion.
- No se especifican los idiomas soportados; el rendimiento fuera de los idiomas principales de entrenamiento es desconocido.
- Riesgo de alucinacion no cuantificado: no se publican benchmarks de fiabilidad ni tasas de error.
- Sesgos conocidos: no disponibles; los datos de entrenamiento incluyen contenido de productos y servicios de Meta y de terceros, sin detalle sobre filtrado o mitigacion de sesgos.
- Las variantes cuantizadas introducen una perdida de precision documentada (1,3% en NVFP4, 2,0% en INT4), que puede afectar a tareas sensibles.
- El soporte nativo en motores upstream (vLLM, TGI, etc.) no estaba disponible en el momento de la publicacion segun la propia model card; el despliegue puede requerir el motor *muse-inference* o formatos GGUF.
- La fecha de corte de conocimiento es 2026-02-28; el modelo no conoce informacion posterior.
- La licencia Apache 2.0 permite uso comercial, pero el re-upload no incluye garantias adicionales del autor original.
- El repositorio tiene un numero muy bajo de descargas (30) y 0 likes, lo que sugiere poca validacion comunitaria de esta copia concreta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Muse-Glimmer-1.5-30B
- Repositorio original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion del KV cache: https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre quantization-aware training de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Discord del autor del re-upload: https://discord.gg/hKrYsatX9X
