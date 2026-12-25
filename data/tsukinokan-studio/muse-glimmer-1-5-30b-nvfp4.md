# TSUKINOKAN-STUDIO/Muse-Glimmer-1.5-30B-NVFP4

## Resumen
Muse-Glimmer-1.5-30B-NVFP4 es la variante cuantizada en NVFP4 del modelo multimodal Muse Glimmer 1.5 (30B parámetros) desarrollado por Meta Superintelligence Labs, publicada en el repositorio de TSUKINOKAN-STUDIO. Se trata de un checkpoint de ModelOpt generado mediante entrenamiento consciente de cuantización (quantization-aware training, QAD) a partir del modelo BF16, con el codificador de visión también cuantizado (PTQ mixto), orientado a GPUs NVIDIA Blackwell con Tensor Cores NVFP4 nativos.

El modelo combina un transformer causal denso de 29.6B parámetros con un codificador de percepción ViT-G/14 de ~1.8B parámetros. Soporta entradas de texto, imagen y vídeo (salida solo texto), con una ventana de contexto de 1M+ tokens y un vocabulario de 202.048 tokens. Está diseñado para flujos agénticos, tareas de programación y despliegue local eficiente, e incluye un drafter de decodificación especulativa DFlash-2 (~2.8B) empaquetado en el esquema de cuantización.

Es relevante porque combina razonamiento multimodal, contexto extremadamente largo y agentes con una cuantización FP4 de 4 bits con bloques 1x16 y escalas FP8, pensada para reducir la huella de memoria y acelerar la inferencia en hardware local Blackwell sin depender exclusivamente de GPUs de centro de datos. La pérdida media de precisión declarada es del 1.3% frente al modelo BF16, menor que el 2.0% de la variante INT4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29.6B (incluyendo encoder de vision) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (QAT), INT4/INT8, W4A16, MXFP8 en encoder; GGUF Q4_1/Q8_0 en encoder INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (ModelOpt checkpoint); sin confirmacion de GGUF en este repo |

## Arquitectura y entrenamiento
El LLM es un transformer causal denso de 29.6B parámetros con 52 capas, dimensión oculta 6656, patrón de atención [Local, Local, Local, Global] repetido con ventana deslizante de 2048 tokens, atención con puerta (gated attention) y GQA 16:1 (32 cabezas Q, 2 KV, dimensión de cabeza 128). La FFN es SwiGLU con dimensión intermedia 19.968. El posicionamiento usa RoPE con θ = 500.000, aplicado solo en capas locales. El codificador de percepción es un ViT-G/14 de ~1.8B parámetros, 50 capas, anchura 1536 y parche 14, que admite hasta 4096 tokens visuales por imagen.

La cuantización se realizó mediante destilación consciente de cuantización (QAD) desde el modelo BF16. En el esquema NVFP4, los pesos lineales, embeddings y lm_head están en NVFP4 (bloques 1x16, escalas de bloque FP8 y escala de tensor FP32); las activaciones en FFN son NVFP4 mientras las proyecciones de atención y lm_head permanecen BF16; la caché KV global va en NVFP4 (1x16, sin escala global) y la local en BF16. El drafter de decodificación especulativa DFlash-2 (~2.8B, 5 capas) está entrenado en QAT W4A16 NVFP4. El encoder de percepción usa cuantización PTQ mixta: W4A16 NVFP4 en la MLP up-proj y MXFP8 en atención y MLP down-proj. No se especifica el número de tokens de entrenamiento ni la composición del dataset, solo que provienen de datos públicos, proveedores terceros y productos de Meta, con fecha de corte 2026-02-28.

## Capacidades
- Generación de texto, razonamiento y programación de forma nativa.
- Capacidades multimodal de entrada: texto, imagen y vídeo (salida solo texto), con hasta 4096 tokens visuales por imagen.
- Soporte de tool calling / function calling para flujos agénticos.
- Ejecución de tareas multi-paso y agentes con trazas de razonamiento y secuencias de llamadas a herramientas más concisas.
- Contexto de 1M+ tokens reforzado mediante entrenamiento en contexto extendido.
- Razonamiento multimodal sobre imágenes y vídeo (comprensión de contenido visual).
- Decodificación especulativa mediante drafter DFlash-2 para acelerar inferencia local.
- Motor Python propio: *muse-inference* (PyTorch, ExecuTorch, Helion) con servidor HTTP local.

## Casos de uso
- Programación asistida en producción: al disponer de 1M+ tokens de contexto y tool calling, el modelo puede analizar repositorios completos, generar parches y ejecutar ciclos de corrección integrados en pipelines de CI/CD.
- Agentes autónomos de múltiples pasos: las trazas de razonamiento cortas y concisas y las llamadas a herramientas compactas reducen sobrecarga de cómputo en bucles agénticos.
- Atención al cliente con modalidad mixta: el modelo maneja conversaciones multi-turno con texto e imágenes (capturas, facturas) sobre una ventana de contexto muy amplia.
- Análisis de vídeo y documentos visuales: puede ingerir vídeo e imágenes (hasta 4096 tokens visuales por imagen) para resumir, extraer datos o responder preguntas sobre contenido visual.
- Asistente de desarrollo local en estaciones de trabajo con GPU Blackwell: la versión NVFP4 está pensada para despliegue local con cuantización de 4 bits, manteniendo 1.3% de pérdida media de precisión.
- Análisis de código heredado a gran escala: la ventana de 1M+ tokens permite procesar código extenso y contextos de documentación técnica sin truncar.
- Generación de documentación técnica multimodal: descripción y explicación de capturas, diagramas y vídeos de demostración integrados en documentación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Como dato de referencia, la model card declara una pérdida media de precisión del 1.3% con NVFP4 frente al modelo BF16 (2.0% en la variante INT4).

## Requisitos de hardware
- GPU NVIDIA Blackwell con Tensor Cores NVFP4 nativos es el objetivo principal; en hardware sin aceleración NVFP4 o INT8 nativa se puede servir el modelo en W4A16 (activaciones BF16/FP16).
- Tamaño del repositorio: 17.4 GB, que incluye pesos NVFP4 y componentes del checkpoint (drafter y encoder incluidos).
- No se especifica VRAM exacta por configuración; la model card únicamente indica que ambos esquemas de cuantización tienen un consumo de memoria similar.
- Opciones de despliegue recomendadas: *muse-inference* (PyTorch, ExecuTorch, Helion) con servidor HTTP local; la guía de inicio previene de que todavía no hay soporte nativo en motores upstream.
- La variante INT4 alterna soporta hardware con operaciones INT8 nativas (Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, GPUs AMD/Intel y CPUs).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4 (este) | ~29.6B | 1M+ | NVFP4 (QAT) | Apache 2.0 | Hugging Face (TSUKINOKAN-STUDIO) |
| Muse-Glimmer-1.5-30B (BF16 base) | ~29.6B | 1M+ | BF16 | Apache 2.0 | Hugging Face (meta-models) |
| Variante INT4 de Muse Glimmer 1.5 | ~29.6B | 1M+ | INT4w/INT8a | Apache 2.0 | Coleccion Muse Glimmer 1.5 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No se dispone de información sobre sesgos del modelo en la documentación proporcionada.
- Riesgo de alucinación: no documentado; el modelo puede generar contenido inexacto, especialmente en tareas de razonamiento abierto.
- Idiomas soportados: no disponibles; no hay confirmación de cobertura multilingüe.
- La cuantización NVFP4 está optimizada para GPUs NVIDIA Blackwell; en hardware sin estas aceleraciones el rendimiento y la fidelidad pueden variar.
- Es necesario consultar la guía de inicio (*GETTING_STARTED.md*) hasta que el soporte nativo llegue a motores upstream; no se garantiza compatibilidad directa con vLLM, llama.cpp u Ollama.
- Licencia Apache 2.0 permite uso comercial sin restricciones de redistribución, pero el dato de pesos del encoder cuantizado en GGUF solo se confirma para la variante INT4, no para esta NVFP4.
- El repositorio tiene 0 descargas y 1 like, por lo que no existe validación comunitaria adicional del checkpoint.

## Enlaces
- Hugging Face: https://huggingface.co/TSUKINOKAN-STUDIO/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper encoder de percepcion (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper sobre escala global KV (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
- Blog QAD de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog DFlash-2: https://inco.ai/blog/dflash2/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
