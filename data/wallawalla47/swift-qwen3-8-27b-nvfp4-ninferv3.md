# wallawalla47/Swift-Qwen3.8-27B-NVFP4-NInferV3

## Resumen

Swift-Qwen3.8-27B-NVFP4-NInferV3 es un artefacto de inferencia en formato NInfer V3 (`.ninfer`) construido por el usuario wallawalla47 a partir de `ukisai/Swift-Qwen3.8-27B-NVFP4`, que a su vez es una cuantización mixta NVFP4/FP8 de Swift-Qwen3.8-27B, un fine-tune de Qwen3.8-27B orientado a reducir la longitud del razonamiento manteniendo la calidad de las respuestas. El objetivo del artefacto es empaquetar en un único fichero de 22,8 GB los pesos cuantizados junto con dos componentes de decodificación especulativa (un draft model DFlash2 y una cabeza de propuesta indexada), de modo que los motores Infernix y NInfer puedan servirlo sin paso de conversión en tiempo de carga.

El modelo base es un backbone híbrido de la familia Qwen3.5 con 64 capas, atención lineal Gated Delta-Net combinada con atención completa cada cuarta capa, dimensión oculta de 5120, vocabulario de 248.320 tokens y contexto nativo de 262.144 tokens. Incluye una torre de visión de 27 capas para entrada de imagen y vídeo, y una cabeza MTP (multi-token prediction) afinada por UkisAI para decodificación especulativa. El artefacto está pensado específicamente para GPUs Blackwell consumer, en concreto una RTX 5090 (sm_120a), aprovechando los kernels W4A4 NVFP4.

La relevancia de esta ficha es doble: por un lado documenta una cuantización de 4 bits activaciones y pesos (W4A4) con importación bit-exacta de los tensores NVFP4 y FP8 originales, sin round-trip de recuantización; por otro, ilustra el ecosistema incipiente de formatos de serving alternativos (NInfer, Infernix) que compiten con las rutas más establecidas como vLLM o llama.cpp. Conviene subir la cautela: el propio autor declara que el artefacto y buena parte de la model card se generaron con IA y que se trata de trabajo de aficionado, sin garantías de exhaustividad ni exactitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 64 capas con Gated Delta-Net (atención lineal) y atención completa cada 4 capas; torre de visión qwen3_5_vision de 27 capas; cabeza MTP |
| Parametros totales | 27B (según nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Mixta NVFP4/FP8 (W4A4 en proyecciones MLP) más componentes BF16, FP32, Q4, Q5, Q6, Q8 e INT32 en el artefacto |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiquetada como `other` en Hugging Face); componentes Apache 2.0 de Qwen3.8-27B y DFlash2 |
| Formato de pesos | `.ninfer` (NInfer V3, fichero único de 22.783.240.704 bytes); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es un transformer híbrido de la familia Qwen3.5: 64 capas en las que la atención lineal Gated Delta-Net se alterna con atención completa cada cuarta capa, dimensión oculta de 5120 y vocabulario de 248.320 tokens. Esta combinación busca reducir el coste de atención en contextos largos (hasta 262.144 tokens) manteniendo capacidad de recuperación exacta en las capas de atención completa. El artefacto incorpora además una torre de visión de 27 capas para entrada image-text-to-text y una cabeza MTP afinada por UkisAI que habilita decodificación especulativa multi-token.

La cuantización la realizó UkisAI con NVIDIA Model Optimizer siguiendo el mapeo de precisión de `nvidia/Qwen3.8-27B-NVFP4`, calibrando con Local-Hessian NVFP4 sobre 2.048 muestras de post-entrenamiento de Nemotron. El reparto de los 1.072 objetos de peso preparados es: 128 NVFP4 (proyecciones MLP gate/up/down, importadas bit-exactas), 130 FP8 e4m3fn con escala por fila (proyecciones de atención y GDN, también bit-exactas, más embedding y cabeza de salida recuantizados), 579 BF16, 96 FP32, 55 Q4, 54 Q5, 28 Q8, 1 Q6 y 1 tabla de índices INT32 de propuesta. La cabeza de salida se desquantiza de NVFP4 y se recuantiza a FP8 por fila porque los motores solo registran la proyección de vocabulario en Q8/Q6/FP8.

Sobre el entrenamiento del fine-tune Swift no hay detalles en la información disponible más allá de la afirmación de UkisAI de que alcanza las mismas respuestas con razonamiento más corto; el autor del artefacto declara explícitamente que no ha medido esas afirmaciones. La conversión al formato `.ninfer` se hizo en CPU en unos 4-5 minutos con la receta `qwen3_8_27b_nvfp4_nvidia` del conversor de Infernix, y el componente DFlash2 se añadió después: un draft model de 5 capas con atención deslizante de ventana 2048 y selector de rango 256/top-16, más una cabeza de propuesta indexada de 131.072 filas extraída de la cabeza de salida.

## Capacidades

- Generación de texto y razonamiento con modo thinking, optimizado para producir cadenas de razonamiento más cortas que el modelo base.
- Procesamiento multimodal image-text-to-text mediante la torre de visión de 27 capas, con soporte declarado de imagen y vídeo en las etiquetas del artefacto.
- Razonamiento agéntico y multi-step, con la etiqueta `agentic` en la model card.
- Decodificación especulativa en dos rutas: MTP con la cabeza afinada por UkisAI y DFlash2 con draft model dedicado (`--spec dflash2`).
- Borrador por copia mediante la cabeza de propuesta indexada de 131.072 filas (`--lm-head-draft`).
- Contexto largo de hasta 262.144 tokens, adecuado para repositorios de código y documentos extensos.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistencia de código en IDE con contexto de repositorio: los 262.144 tokens de contexto permiten cargar múltiples ficheros y el historial de la sesión; la ruta DFlash2 y la cabeza de propuesta reducen la latencia de decodificación en turnos repetidos.
- Agentes de codificación con caché de prefijo: el motor Infernix reporta servir el 90 % de los tokens de prompt desde su caché de prefijo en una replay agéntica sobre el 27B, lo que abarata las iteraciones sucesivas sobre el mismo repositorio.
- Análisis de documentación técnica con imágenes: la torre de visión permite procesar diagramas de arquitectura, capturas de pantalla de errores o tablas escaneadas junto al texto asociado en una sola pasada.
- Razonamiento eficiente en producción: el fine-tune Swift está orientado a recortar la longitud del thinking, lo que reduce tokens de salida y coste por consulta en tareas de clasificación, extracción o respuesta factual donde el razonamiento extenso no aporta.
- Servicio local en estación de trabajo con RTX 5090: el artefacto está construido para sm_120a y cabe en 22,8 GB, por lo que puede servirse en una GPU consumer Blackwell sin infraestructura de datacenter.
- Procesamiento por lotes de vídeo e imagen: la pipeline image-text-to-text con contexto largo permite describir o resumir secuencias de fotogramas manteniendo coherencia entre ellos.
- Evaluación de motores de inferencia alternativos: sirve como banco de pruebas para comparar Infernix frente a NInfer en throughput de prefill y tiempo hasta el primer token sobre el mismo artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no ha medido las afirmaciones de eficiencia de razonamiento de UkisAI. Los únicos datos de rendimiento presentes son comparativos entre motores sobre el artefacto oficial de NVIDIA, no sobre este: Infernix alcanza el primer token en aproximadamente la mitad del tiempo medio de NInfer y prefill de prompts largos entre 1,3 y 1,5 veces más rápido, con la misma calidad, en una replay de codificación agéntica sobre el 27B.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 22,8 GB, por lo que se necesita algo más de 23 GB de VRAM libre para los pesos; el espacio de trabajo para KV cache y estados de atención se suma aparte y no está cuantificado en la información disponible.
- GPU objetivo: NVIDIA RTX 5090 (sm_120a), arquitectura Blackwell, requisito para los kernels W4A4 NVFP4.
- GPU recomendadas: RTX 5090 como plataforma de referencia; GPUs Blackwell de datacenter (B200 y similares) son compatibles a nivel de arquitectura pero no están validadas en la información disponible.
- Cabe en GPU consumer: sí, en RTX 5090. En GPUs consumer anteriores (Ada, Ampere) no se pueden usar los kernels NVFP4 nativos y el artefacto no está pensado para ellas.
- Opciones de despliegue: Infernix (`infernix-serve`, recomendado por el autor), NInfer (`ninfer-serve`) y el fork ninfer-custom. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible de forma absoluta; solo las comparativas relativas entre Infernix y NInfer citadas en la sección anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen3.8-27B-NVFP4-NInferV3 (este) | 27B | 262.144 | NVFP4/FP8 mixta, formato `.ninfer` | swift-open-license-1.0 | Hugging Face, 384 descargas |
| ukisai/Swift-Qwen3.8-27B-NVFP4 | 27B | 262.144 | NVFP4/FP8 mixta (ModelOpt) | no disponible en la información | Hugging Face, modelo base |
| nvidia/Qwen3.8-27B-NVFP4 | 27B | 262.144 | NVFP4/FP8 mixta (ModelOpt) | no disponible en la información | Hugging Face, referencia de layout |
| Qwen3.8-27B (BF16 original) | 27B | 262.144 | BF16 | Apache 2.0 | Hugging Face |

La diferencia principal frente a los tres anteriores no está en parámetros ni contexto, sino en el formato y los componentes añadidos: este artefacto empaqueta en un solo fichero la torre de visión, la cabeza MTP, el draft DFlash2 y la cabeza de propuesta indexada, y solo es consumible por Infernix y NInfer. Los pesos NVFP4 y FP8 de las proyecciones se importan bit-exactos desde el checkpoint de UkisAI, por lo que la calidad numérica debería coincidir con la del modelo base en esas capas.

## Limitaciones y advertencias

- El autor declara que el artefacto, la conversión y buena parte de la model card se generaron con IA (mayoritariamente Claude Opus 5.5) y que es trabajo de aficionado, probablemente incompleto o inexacto.
- Las afirmaciones de eficiencia de razonamiento del fine-tune Swift no han sido verificadas por el autor del artefacto; no hay mediciones independientes en la información disponible.
- Dependencia fuerte de hardware: los kernels NVFP4 requieren Blackwell (sm_120a). En GPUs anteriores el artefacto no es utilizable tal cual.
- Dependencia de motores concretos: solo Infernix, NInfer y ninfer-custom. No hay ruta de exportación a GGUF ni soporte en vLLM, lo que limita la portabilidad y el despliegue en infraestructura estándar.
- Licencia swift-open-license-1.0 (etiquetada como `other`), con componentes Apache 2.0. No hay en la información disponible detalle sobre restricciones de uso comercial; debe revisarse el fichero LICENSE antes de cualquier despliegue productivo.
- Idiomas soportados no documentados, lo que impide garantizar calidad multilingüe.
- Riesgo de alucinación inherente a los modelos de 27B con modo thinking; no hay datos de evaluación en la información disponible.
- Sesgos conocidos: no disponible.
- El contexto nativo es de 262.144 tokens, pero el consumo de memoria de la KV cache a esa longitud no está cuantificado y puede exceder la VRAM de una RTX 5090.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/wallawalla47/Swift-Qwen3.8-27B-NVFP4-NInferV3
- Modelo base de la cuantización: https://huggingface.co/ukisai/Swift-Qwen3.8-27B-NVFP4
- Modelo BF16 de referencia de UkisAI: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Cuantización oficial de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Artefacto equivalente sobre el modelo de NVIDIA: https://huggingface.co/Wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3
- Artefacto Swift 1.5 Qwen3.8-Flash-Next: https://huggingface.co/Wallawalla47/Swift-1.5-Qwen3.8-Flash-Next-NVFP4-Dense8-Infernix
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Benchmarks de Infernix frente a NInfer: https://github.com/Wallawalla47/Infernix#qwen38-27b-infernix-vs-ninfer
- Recetas de conversión: https://github.com/Wallawalla47/Infernix/blob/main/tools/convert/official_recipes.py
- Motor NInfer: https://github.com/Neroued/ninfer
- Fork ninfer-custom: https://github.com/Wallawalla47/ninfer-custom
