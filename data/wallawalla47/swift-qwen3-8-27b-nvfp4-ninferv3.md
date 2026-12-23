# wallawalla47/Swift-Qwen3.8-27B-NVFP4-NInferV3

## Resumen

Swift-Qwen3.8-27B-NVFP4-NInferV3 es un artefacto de un solo fichero en formato `.ninfer` (NInfer V3) derivado de `ukisai/Swift-Qwen3.8-27B-NVFP4`, una cuantización mixta NVFP4/FP8 del fine-tune orientado a razonamiento eficiente Swift-Qwen3.8-27B, que a su vez parte de Qwen3.8-27B. Lo publica el usuario wallawalla47 y está empaquetado para ejecutarse directamente sobre GPU NVIDIA RTX 5090 (sm_120a) con los motores Infernix (recomendado) y NInfer, sin paso de conversión en carga.

El modelo es multimodal (entrada de imagen y texto), con backbone híbrido de la familia Qwen3.5 de 64 capas que combina atención lineal Gated Delta-Net con atención completa cada cuarta capa, torre de visión de 27 capas y contexto nativo de 262.144 tokens. El fichero añade dos componentes de decodificación especulativa (un draft model DFlash2 de 5 capas y una cabeza de propuesta indexada de 131.072 filas) y la cabeza MTP afinada por UkisAI.

Su relevancia es práctica: ofrece pesos NVFP4/FP8 importados bit-exactos desde el checkpoint de UkisAI, con kernels W4A4 para proyecciones MLP, en un único fichero de 22,8 GB listo para servir. La licencia es Swift Open License v1.0 (más Apache 2.0 para los componentes de Qwen3.8-27B y DFlash2), y el propio autor advierte de que es trabajo amateur generado en gran parte con IA y no verificado de forma exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: 64 capas (Gated Delta-Net linear attention + full attention cada 4 capas), hidden 5120, vocab 248.320; torre de visión qwen3_5_vision (profundidad 27) |
| Parametros totales | 27B (según denominación del modelo base; desglose exacto no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Mixta NVFP4/FP8 (ModelOpt): 128 objetos NVFP4 (MLP), 130 FP8 e4m3fn row-scale (atención, GDN, embedding y cabeza de salida), más 579 BF16, 96 FP32, 55 Q4, 54 Q5, 28 Q8, 1 Q6 y 1 tabla de índices INT32 |
| Idiomas soportados | No disponible |
| Licencia | swift-open-license-1.0 (componentes Apache 2.0 de Qwen3.8-27B y DFlash2) |
| Formato de pesos | `.ninfer` (NInfer V3, fichero único de 22.783.240.704 bytes) + informe de conversión JSON |

## Arquitectura y entrenamiento

El backbone de texto es híbrido: 64 capas con Gated Delta-Net (atención lineal) y atención completa cada cuarta capa, dimensión oculta 5120 y vocabulario de 248.320 tokens, con contexto nativo de 262.144. Se acompaña de una torre de visión de 27 capas para imagen y vídeo, una cabeza MTP afinada por UkisAI para decodificación especulativa MTP, un draft model DFlash2 de 5 capas con atención deslizante (ventana 2048, selector de rango 256 / top-16) y una cabeza de propuesta indexada de 131.072 filas extraída de la cabeza de salida para el camino `--lm-head-draft`.

La cuantización procede de NVIDIA Model Optimizer siguiendo el mapeo de precisión de `nvidia/Qwen3.8-27B-NVFP4`, calibrada por UkisAI con Local-Hessian NVFP4 sobre 2.048 muestras de post-entrenamiento de Nemotron. En este artefacto, las 128 proyecciones MLP NVFP4 y las 128 proyecciones FP8 de atención y GDN se importan bit-exactas sin re-cuantización; la cabeza de salida se des-cuantiza y re-cuantiza a FP8 row-scale. La conversión se realizó en CPU (unos 4-5 minutos) con la receta `qwen3_8_27b_nvfp4_nvidia` de Infernix. No se detallan en la información disponible los datos de entrenamiento del fine-tune Swift ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (etiquetas think) y enfoque de eficiencia de tokens ("efficient-thinking", "token-efficient").
- Entrada multimodal de imagen y vídeo mediante la torre de visión (pipeline `image-text-to-text`).
- Razonamiento multi-paso y capacidades agénticas declaradas en las etiquetas ("agentic", "long-context").
- Decodificación especulativa: MTP, draft model DFlash2 y cabeza de propuesta indexada para `--lm-head-draft`.
- Contexto largo de hasta 262.144 tokens.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Servicio local de razonamiento multimodal en RTX 5090: apuntar `infernix-serve` o `ninfer-serve` al fichero `.ninfer` y servir un modelo de 27B en 4 bits sin conversión previa, aprovechando los kernels W4A4 NVFP4 de las proyecciones MLP.
- Revisión de código y asistencia a la programación con contexto largo: los 262.144 tokens permiten cargar repositorios o ficheros extensos; el modo thinking reducido de Swift busca respuestas equivalentes con menos tokens de razonamiento.
- Flujos agénticos con caché de prefijo: el autor reporta que Infernix sirvió el 90 % de los tokens de prompt desde su caché de prefijo en una repetición de codificación agéntica sobre el 27B, con primer token en la mitad del tiempo medio de NInfer.
- Análisis de documentos con imágenes: la torre de visión de 27 capas permite procesar capturas, diagramas o páginas escaneadas junto con texto en una sola petición.
- Decodificación de baja latencia: los componentes DFlash2 y la cabeza de propuesta indexada habilitan los caminos de decodificación especulativa más rápidos de los motores, adecuados para generación interactiva.
- Prellenado de prompts largos en producción: el autor reporta un prellenado 1,3-1,5 veces más rápido en Infernix frente a NInfer con la misma calidad, relevante para cargas con entradas extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no ha medido las afirmaciones de UkisAI sobre la eficiencia de razonamiento de Swift y remite a las model cards de `ukisai/Swift-Qwen3.8-27B-NVFP4` y `ukisai/Swift-Qwen3.8-27b`. Los únicos datos de rendimiento aportados son comparativas de motor (Infernix frente a NInfer: 90 % de tokens de prompt desde caché de prefijo, primer token en aproximadamente la mitad del tiempo medio, prellenado 1,3-1,5 veces más rápido), medidas sobre el artefacto oficial de 27B de NInfer.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 22,8 GB; se necesita una GPU con al menos ~24 GB de VRAM para cargarlo completo, más margen para KV cache y activaciones.
- GPU objetivo: NVIDIA RTX 5090 (sm_120a), explícitamente indicada por el autor; los kernels NVFP4 W4A4 requieren arquitectura Blackwell.
- Cabe en GPU de consumo: sí, en RTX 5090 (Blackwell); no se garantiza en GPU de consumo anteriores por la falta de soporte NVFP4.
- Opciones de despliegue: Infernix (`infernix-serve`, recomendado), NInfer (`ninfer-serve`) y ninfer-custom (según la sección "Tested").
- Latencia y throughput estimados: no disponibles de forma absoluta; solo las comparativas relativas entre motores mencionadas arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen3.8-27B-NVFP4-NInferV3 (este) | 27B | 262.144 | NVFP4/FP8 mixta, fichero `.ninfer` | swift-open-license-1.0 | Hugging Face, 45 descargas |
| ukisai/Swift-Qwen3.8-27B-NVFP4 | 27B | 262.144 (heredado) | NVFP4/FP8 ModelOpt | no disponible en la información | Hugging Face (modelo base) |
| nvidia/Qwen3.8-27B-NVFP4 | 27B | no disponible | NVFP4/FP8 ModelOpt | no disponible en la información | Hugging Face |
| Qwen3.8-27B (BF16) | 27B | no disponible | BF16 | Apache 2.0 (según NOTICE) | Hugging Face |

La diferencia principal de este artefacto frente a los anteriores es el empaquetado en un solo fichero `.ninfer` con los componentes DFlash2 y la cabeza de propuesta indexada añadidos, y la importación bit-exacta de los pesos NVFP4/FP8. No hay datos de benchmarks comparativos disponibles.

## Limitaciones y advertencias

- El autor declara que el artefacto, su conversión y gran parte de la model card se hicieron con IA (principalmente Claude Opus 5.5) y que es trabajo amateur, probablemente incompleto o no del todo exacto.
- Las afirmaciones sobre la eficiencia de razonamiento de Swift provienen de UkisAI y no han sido verificadas por el autor de este artefacto.
- Dependencia fuerte de hardware: los kernels NVFP4 W4A4 y el objetivo sm_120a limitan la ejecución a GPU Blackwell como la RTX 5090.
- Licencia Swift Open License v1.0: no es una licencia open source estándar; deben revisarse las restricciones de uso comercial en el fichero LICENSE antes de producción.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe sin verificarla.
- Riesgo de alucinación y sesgos: no hay información específica publicada para este artefacto; aplican los riesgos habituales de un modelo de 27B cuantizado a 4 bits.
- La cuantización mixta (NVFP4 en MLP, FP8 en atención y GDN) puede introducir degradación de calidad frente al BF16; no se aportan mediciones al respecto.
- El número de descargas (45) y likes (0) indica un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Swift-Qwen3.8-27B-NVFP4-NInferV3
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-27B-NVFP4
- Modelo BF16 de referencia: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Cuantización NVIDIA de referencia: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Artefacto hermano: https://huggingface.co/Wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3
- Artefacto Swift 1.5 Flash-Next: https://huggingface.co/Wallawalla47/Swift-1.5-Qwen3.8-Flash-Next-NVFP4-Dense8-Infernix
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Receta de conversión: https://github.com/Wallawalla47/Infernix/blob/main/tools/convert/official_recipes.py
- Benchmarks Infernix vs NInfer: https://github.com/Wallawalla47/Infernix#qwen38-27b-infernix-vs-ninfer
- Motor NInfer: https://github.com/Neroued/ninfer
