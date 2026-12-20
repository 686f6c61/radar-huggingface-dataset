# nokkela-ai/Muse-Glimmer-1.5-30B-INT4

## Resumen

Muse Glimmer 1.5 30B INT4 es la variante cuantizada en 4 bits del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta Superintelligence Labs y redistribuido como fork independiente por nokkela-ai. Se trata de un transformer causal denso de aproximadamente 29,6 mil millones de parametros que incorpora un encoder de percepcion ViT-G/14 de unos 1,8 mil millones de parametros, orientado a flujos de trabajo agenticos, generacion de codigo y despliegue local eficiente. Acepta texto, imagen y video como entrada y produce texto como salida.

El modelo se apoya en la arquitectura de Muse Glimmer 1.0 y anade mejoras en razonamiento mas conciso, cadenas de llamadas a herramientas mas cortas, manejo de contexto largo (mas de 1 millon de tokens) e inferencia local acelerada mediante decodificacion especulativa con borradores DFlash-2. La cuantizacion no es un post-entrenamiento ingenuo: se obtiene mediante destilacion con conciencia de cuantizacion (QAD) desde el modelo BF16, lo que permite mantener precision en un formato INT4 asimetrico con grupo de 256 y activaciones INT8 dinamicas.

Su relevancia actual radica en que combina capacidades multimodales y agenticas de un modelo de 30B con un formato de pesos de 16 GB en repositorio, pensado para ejecutarse en hardware consumer y aceleradores con operaciones INT8 nativas, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion ViT-G/14 |
| Parametros totales | ~29,6B (incluye encoder de vision de ~1,8B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | INT4 asimetrico (grupo 256, escalas y puntos cero FP16) para pesos del LLM; activaciones INT8 simetricas por token; KV cache global INT4 asimetrico (grupo 32) y local BF16/FP16; encoder de percepcion mixto INT4/INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado, configuracion en `packed_quant_config.json`); existe variante GGUF en el repositorio oficial |

## Arquitectura y entrenamiento

El LLM es un transformer causal denso de 52 capas con dimension oculta de 6656, atencion con patron repetido [Local, Local, Local, Global], ventana deslizante de 2048 tokens, atencion con compuerta (gated attention) y GQA con 32 cabezas de consulta y 2 de clave/valor (ratio 16:1), dimension de cabeza 128. El FFN es SwiGLU con dimension intermedia de 19.968. La codificacion posicional es RoPE con theta de 500.000, aplicada solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE mas 2.048 especiales), con un maximo de 4.096 tokens visuales por imagen.

El encoder de percepcion es un ViT-G/14 de 50 capas, ancho 1536 y patch size 14, con unos 1,8B de parametros. El entrenamiento se realizo sobre contenido multimodal de fuentes publicas, datos de terceros e informacion de productos de Meta, con corte de conocimiento el 28 de febrero de 2026. La cuantizacion INT4 se obtuvo por destilacion con conciencia de cuantizacion (QAD) desde el modelo BF16, y se acompana de un borrador DFlash-2 de ~2,8B y 5 capas en QAT W4A16 para decodificacion especulativa. El encoder de percepcion se cuantizo por PTQ en precision mixta.

## Capacidades

- Generacion de texto, razonamiento y resolucion de tareas de codigo complejas.
- Razonamiento multi-paso con trazas mas concisas y secuencias de llamadas a herramientas mas breves que la version 1.0.
- Soporte de tool calling y function calling orientado a agentes.
- Entrada multimodal nativa: texto, imagen y video; salida solo de texto.
- Manejo de contexto largo de mas de 1M de tokens para flujos de codigo y agentes de larga duracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa con borradores DFlash-2 para acelerar la inferencia local.

## Casos de uso

- Asistentes de codigo en IDE: el modelo puede mantener conversaciones multi-turno sobre repositorios extensos gracias a su ventana de 1M+ tokens, y su soporte de tool calling permite invocar herramientas de edicion y ejecucion dentro del flujo de desarrollo.
- Agentes autonomos multi-paso: las trazas de razonamiento y las secuencias de llamadas a herramientas mas concisas reducen el coste computacional en bucles agenticos que encadenan decenas de acciones.
- Analisis de imagenes y video en local: el encoder ViT-G/14 con hasta 4.096 tokens visuales por imagen permite describir, resumir y responder preguntas sobre contenido visual sin enviar datos a la nube.
- Revision de codigo en pipelines de CI/CD: integrado mediante tool calling, puede analizar diffs, sugerir correcciones y consultar documentacion en un contexto largo de repositorio.
- Atencion al cliente multimodal: gestiona conversaciones con imagenes adjuntas (capturas, documentos escaneados) en un despliegue local con licencia Apache 2.0 sin restricciones comerciales.
- Extraccion estructurada de informacion de documentos: combina vision y contexto largo para procesar facturas, formularios o informes de varias paginas y devolver campos estructurados.
- Despliegue en hardware consumer: el formato INT4 con activaciones INT8 y decodificacion especulativa esta disenado para ejecutarse en GPUs pre-Blackwell, aceleradores Neural de Apple M5+ y CPUs, lo que habilita prototipos y aplicaciones privadas en estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 16,0 GB en pesos INT4 empaquetados; la inferencia anade KV cache (global INT4, local BF16/FP16) y activaciones INT8, por lo que se recomienda al menos 24 GB de VRAM para contexto moderado y mas para contexto muy largo.
- GPU recomendadas: NVIDIA Blackwell con Tensor Cores NVFP4 para la variante NVFP4; GPUs NVIDIA pre-Blackwell, AMD/Intel y aceleradores Neural de Apple M5+ para la variante INT4 con operaciones INT8 nativas.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores con cuantizacion INT4; en GPUs con menos VRAM sera necesario reducir contexto o usar la variante GGUF.
- Opciones de despliegue: llama.cpp mediante la variante GGUF oficial; el resto de motores requiere soporte nativo de Muse Glimmer 1.5, que segun la model card aun no esta disponible en motores upstream (existe una guia de inicio temporal).
- Latencia y throughput: no disponibles; la model card menciona aceleracion por decodificacion especulativa con DFlash-2, pero sin cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparacion posible es interna al propio modelo: la variante INT4 (INT4w/INT8a, grupo 256, para hardware con INT8 nativo) frente a la variante NVFP4 (bloques 1x16 con escalas FP8, para NVIDIA Blackwell). Ambas parten del mismo modelo BF16 destilado con QAD y comparten borradores DFlash-2 y encoder de percepcion en precision mixta.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento usa datos publicos y de productos de Meta, con el sesgo habitual de ese tipo de corpus.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo generativo de 30B con conocimiento congelado a febrero de 2026, puede producir contenido incorrecto en temas posteriores o poco representados.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el contexto de 1M+ tokens puede degradar la calidad en posiciones muy lejanas y consume VRAM adicional por el KV cache.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; este repositorio es un fork independiente de nokkela-ai, por lo que la trazabilidad de los pesos debe verificarse contra el repositorio oficial de meta-models.
- Caveats para produccion: el soporte nativo de Muse Glimmer 1.5 aun no esta en motores upstream, lo que exige seguir la guia de inicio temporal; el recuento de parametros del repositorio no esta verificado; el modelo solo genera texto aunque acepte video e imagen; la cuantizacion INT4 con activaciones INT8 requiere hardware con operaciones INT8 nativas para rendir segun lo previsto, y en su defecto se sirve en W4A16 con activaciones BF16/FP16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokkela-ai/Muse-Glimmer-1.5-30B-INT4
- Modelo base oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante INT4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre KV cache sin escala global: https://arxiv.org/abs/2609.19969
- Blog de QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
