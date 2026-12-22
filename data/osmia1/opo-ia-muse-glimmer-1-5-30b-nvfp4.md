# OSMIA1/OPO-IA-Muse-Glimmer-1.5-30B-NVFP4

## Resumen

OPO-IA-Muse-Glimmer-1.5-30B-NVFP4 es una cuantizacion NVFP4 del modelo multimodal Muse Glimmer 1.5 30B, desarrollado originalmente por Meta Superintelligence Labs y redistribuido en este repositorio por OSMIA1. Se trata de un transformer causal denso de aproximadamente 29,6 mil millones de parametros con un encoder de percepcion ViT-G/14 de unos 1,8B, disenado para flujos de trabajo agenticos y generacion de codigo, con enfasis en despliegue local eficiente.

El modelo acepta entradas de texto, imagen y video, y genera texto. Su contexto supera el millon de tokens, gracias a un patron de atencion con ventanas deslizantes de 2048 tokens y capas globales intercaladas. La version NVFP4 esta entrenada mediante quantization-aware distillation sobre el modelo BF16 y esta optimizada para GPUs NVIDIA Blackwell con Tensor Cores NVFP4 nativos.

Es relevante ahora porque combina capacidades agenticas y multimodales con una huella de memoria reducida, permitiendo ejecutar un modelo de ~30B en hardware de consumo o estaciones de trabajo con cuantizacion de 4 bits, manteniendo una perdida media de precision del 1,3% frente al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion ViT-G/14 |
| Parametros totales | ~29,6B (incluye encoder de vision de ~1,8B) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (1x16 bloques, escalas FP8 por bloque y FP32 por tensor); INT4 asimetrico (grupo 256) en la variante INT4; PTQ mixto en el encoder de percepcion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint ModelOpt), NVFP4 |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 es un transformer causal denso con 52 capas, dimension oculta de 6656, FFN de tipo SwiGLU con dimension intermedia de 19.968 y atencion con patron repetido [Local, Local, Local, Global]. Las capas locales usan ventana deslizante de 2048 tokens; las globales permiten el manejo de contexto extendido. La atencion tiene 32 cabezas de consulta y 2 de clave/valor (ratio GQA 16:1), dimension de cabeza 128, atencion con compuerta (gated attention) y codificacion posicional RoPE con theta 500.000 aplicada solo en capas locales. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales) y se admiten hasta 4.096 tokens visuales por imagen.

La version NVFP4 se obtiene mediante quantization-aware distillation (QAD) desde el modelo BF16, cuantizando pesos lineales, embeddings y lm_head a NVFP4, activaciones FFN a NVFP4 y cache KV global a NVFP4 (sin escala global), mientras que las proyecciones de atencion, lm_head y la cache KV local permanecen en BF16. El encoder de percepcion usa PTQ mixto W4A16 NVFP4 + MXFP8. El modelo incluye un drafter DFlash-2 de ~2,8B y 5 capas para decodificacion especulativa, tambien cuantizado (W4A16 NVFP4). Segun la model card, la perdida media de precision es del 1,3% para NVFP4 frente al 2,0% de la variante INT4.

## Capacidades

- Generacion de texto, razonamiento y codigo en tareas complejas y de multiples pasos.
- Comprension multimodal nativa de imagen y video (entrada), con salida de texto.
- Soporte de tool calling y function calling con trazas de razonamiento mas concisas.
- Flujos agenticos multi-paso con contexto de 1M+ tokens.
- Razonamiento eficiente: la model card indica trazas de razonamiento mas cortas y secuencias de llamadas a herramientas mas concisas.
- Decodificacion especulativa integrada mediante el drafter DFlash-2 para acelerar la inferencia local.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en produccion: integracion en pipelines de CI/CD para revision de cambios, generacion de tests y refactorizacion, aprovechando el soporte de tool calling y el contexto de 1M+ tokens para analizar repositorios completos.
- Agentes autonomos de larga duracion: ejecucion de tareas multi-paso que requieren mantener estado durante miles de tokens, gracias al contexto extendido y al entrenamiento en flujos agenticos.
- Analisis de documentos e imagenes: extraccion de informacion de capturas, diagramas o informes escaneados mediante el encoder de vision ViT-G/14 con hasta 4.096 tokens visuales por imagen.
- Procesamiento de video para resumenes o descripcion: entrada de video nativa para generar descripciones o responder preguntas sobre el contenido.
- Despliegue local en estaciones de trabajo: la cuantizacion NVFP4 reduce la huella de memoria para ejecutar un modelo de ~30B en GPUs Blackwell de consumo o profesionales.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad de invocar herramientas para consultar sistemas internos.
- Generacion aumentada por recuperacion (RAG) sobre corpus extensos: el contexto de 1M+ tokens permite incluir documentos largos sin fragmentacion agresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la perdida media de precision por cuantizacion: 1,3% para NVFP4 y 2,0% para INT4 frente al modelo BF16.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 17,4 GB en safetensors NVFP4; la inferencia requiere ademas cache KV y el drafter DFlash-2 (~2,8B). La model card indica que NVFP4 e INT4 tienen un consumo de memoria similar.
- GPU recomendadas: NVIDIA Blackwell (Tensor Cores NVFP4 nativos) para la variante NVFP4; hardware con INT8 nativo (Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, AMD/Intel) para la variante INT4.
- Compatibilidad con GPU de consumo: si, en GPUs Blackwell con suficiente VRAM; en runtimes sin aceleracion NVFP4 o INT8 nativa se puede servir en W4A16 con activaciones BF16/FP16.
- Opciones de despliegue: la model card menciona el runtime muse-inference; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card menciona aceleracion mediante decodificacion especulativa con DFlash-2.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida media de precision del 1,3% frente al modelo BF16; la variante INT4 pierde un 2,0%.
- La variante NVFP4 esta optimizada para GPUs NVIDIA Blackwell; en otro hardware se sirve en W4A16 con posible menor rendimiento.
- La model card advierte de que el soporte nativo de Muse Glimmer 1.5 aun no esta disponible en motores upstream y remite a una guia temporal de inicio.
- Riesgo de alucinacion: no se detalla en la informacion disponible, aunque es inherente a los modelos de lenguaje generativos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; se deben cumplir las condiciones de la licencia.
- El cutoff de conocimiento es 2026-02-28; el modelo no conoce eventos posteriores.
- Los datos de entrenamiento provienen de fuentes publicas, terceros y productos de Meta, curados por proveedores externos y personal de Meta.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4 original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper NVFP4 KV cache: https://arxiv.org/abs/2609.19969
- Blog QAD de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog DFlash-2: https://inco.ai/blog/dflash2/
- Discord: https://discord.gg/hKrYsatX9X
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
