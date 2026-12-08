# wallawalla47/Swift-Qwen3.8-27B-NVFP4-NInferV3

## Resumen

Swift-Qwen3.8-27B-NVFP4-NInferV3 es un artefacto de inferencia empaquetado en un único fichero `.ninfer` (22,8 GB) que contiene una cuantización mixta NVFP4/FP8 del modelo Swift-Qwen3.8-27B, un fine-tune de Qwen3.8-27B orientado a razonamiento eficiente en tokens. Lo publica el desarrollador independiente wallawalla47 (autor del motor Infernix) a partir del checkpoint de UkisAI, que a su vez cuantizó el modelo base con NVIDIA Model Optimizer siguiendo el mapeo de precisión de nvidia/Qwen3.8-27B-NVFP4. El artefacto está construido específicamente para GPUs Blackwell (sm_120a, RTX 5090) y no requiere paso de conversión en carga.

El modelo subyacente es multimodal (texto, imagen y vídeo), con una columna vertebral híbrida de 64 capas que combina atención lineal Gated Delta-Net con atención completa cada cuatro capas, 5.120 dimensiones ocultas, vocabulario de 248.320 tokens y contexto nativo de 262.144 tokens. Incluye además componentes de decodificación especulativa (cabeza MTP afinada, draft model DFlash2 de 5 capas y una cabeza de propuesta indexada de 131.072 filas) que habilitan las rutas de decodificación rápida de los motores Infernix y NInfer.

Su relevancia es doble: por un lado demuestra el empaquetado de pesos NVFP4 bit-exactos (sin re-cuantización) para kernels W4A4 en hardware consumer Blackwell; por otro, materializa la propuesta de "thinking eficiente" de Swift, que busca respuestas equivalentes con cadenas de razonamiento más cortas. Es trabajo de hobby, según advierte el propio autor, y no debe tratarse como un artefacto de producción validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 64 capas (Gated Delta-Net linear attention + full attention cada 4 capas), hidden 5120, más torre de visión qwen3_5_vision (depth 27) |
| Parametros totales | 27B (según denominación del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Mixta: 128 objetos NVFP4 (W4A4, proyecciones MLP), 130 FP8 e4m3fn con escala por fila (atención y GDN), 579 BF16, 96 FP32, 55 Q4, 54 Q5, 28 Q8, 1 Q6 (escalas FP16 agrupadas), 1 tabla de índices INT32 |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiquetada como "other"); componentes Apache 2.0 de Qwen3.8-27B y DFlash2 |
| Formato de pesos | `.ninfer` (single-file, motor NInfer/Infernix); no safetensors ni GGUF |
| Vocabulario | 248.320 tokens |
| Tamaño del artefacto | 22.783.240.704 bytes (22,8 GB) |
| Hardware objetivo | NVIDIA Blackwell sm_120a (RTX 5090) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La columna vertebral textual pertenece a la familia Qwen3.5 y es híbrida: 64 capas en las que la atención lineal Gated Delta-Net se intercala con atención completa cada cuarta capa, lo que reduce el coste de atención en contextos largos manteniendo capacidad de recuperación exacta. Sobre esa base se añade una torre de visión de 27 capas para entrada de imagen y vídeo, una cabeza MTP afinada por UkisAI para decodificación especulativa multi-token, un draft model DFlash2 de 5 capas con atención deslizante (ventana 2.048, selector de rango 256 con top-16) y una cabeza de propuesta indexada de 131.072 filas derivada de la cabeza de salida, que permite drafting barato por copia.

El entrenamiento del modelo base corresponde a Qwen3.8-27B; el fine-tune Swift de UkisAI busca respuestas equivalentes con menos tokens de pensamiento. La cuantización la realizó UkisAI con NVIDIA Model Optimizer, calibrando NVFP4 con Local-Hessian sobre 2.048 muestras de post-entrenamiento de Nemotron. En este artefacto concreto, las 128 proyecciones MLP en NVFP4 y las 128 proyecciones de atención en FP8 se importan bit-exactas desde el checkpoint fuente; solo la cabeza de salida (almacenada en NVFP4 en origen) se desconvierte y re-cuantiza a FP8 con escala por fila, y la embedding se re-cuantiza igualmente. La conversión se ejecutó en CPU en unos 4-5 minutos con la receta `qwen3_8_27b_nvfp4_nvidia` del conversor de Infernix.

## Capacidades

- Generación de texto, razonamiento y matemáticas con modo de pensamiento (etiquetas think) y énfasis en eficiencia de tokens.
- Entrada multimodal: imagen y vídeo mediante la torre de visión qwen3_5_vision.
- Contexto largo de 262.144 tokens, apto para documentos extensos y repositorios completos.
- Decodificación especulativa mediante tres mecanismos: cabeza MTP, draft model DFlash2 y cabeza de propuesta indexada (`--lm-head-draft`).
- Capacidades agénticas y de razonamiento multi-paso, según los tags del autor (agentic, reasoning).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Ejecución sin conversión en carga: el fichero `.ninfer` se sirve directamente con `infernix-serve` o `ninfer-serve`.

## Casos de uso

- Razonamiento con presupuesto de tokens ajustado: el fine-tune Swift está diseñado para alcanzar las mismas respuestas con cadenas de pensamiento más cortas, lo que reduce coste por consulta en tareas de clasificación, extracción y respuesta factual donde el razonamiento extenso no aporta.
- Análisis de documentos largos: con 262.144 tokens de contexto nativo y atención híbrida, el modelo puede procesar contratos, informes o expedientes completos en una sola pasada sin troceado, manteniendo la atención completa cada cuarta capa para recuperación precisa.
- Procesamiento de imagen y vídeo: la torre de visión de 27 capas permite tareas image-text-to-text como descripción de capturas, extracción de datos de formularios escaneados o análisis de fotogramas en pipelines de inspección.
- Asistencia a la programación en local: el artefacto cabe en 22,8 GB y está pensado para una RTX 5090, de modo que un desarrollador puede ejecutar un modelo de 27B con contexto largo en su estación de trabajo sin depender de la nube.
- Servicio de agente conversacional multi-turno: el prefix cache de Infernix, que según el autor sirvió el 90 % de los tokens de prompt en una repetición de codificación agéntica, reduce el coste de contexto acumulado en diálogos largos con herramientas.
- Evaluación de cuantización NVFP4: investigadores que estudien kernels W4A4 en Blackwell pueden usar el artefacto para medir degradación de calidad frente al BF16, dado que las proyecciones se importan bit-exactas desde el checkpoint de NVIDIA.
- Prototipado de decodificación especulativa: las tres rutas de drafting (MTP, DFlash2, propuesta indexada) permiten comparar latencia y tasa de aceptación en un mismo modelo y hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no ha medido las afirmaciones de eficiencia de tokens de UkisAI, y remite a las model cards del modelo base para sus cifras. Los únicos datos de rendimiento citados son de motor, no de calidad: en una repetición de codificación agéntica sobre el 27B, Infernix sirvió el 90 % de los tokens de prompt desde su prefix cache, alcanzó el primer token en aproximadamente la mitad del tiempo medio de NInfer y prellenó prompts largos entre 1,3 y 1,5 veces más rápido, con la misma calidad, medido sobre el artefacto oficial de NInfer para el 27B.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 22,8 GB, por lo que se necesita al menos ~24 GB de VRAM para cargarlo completo; el espacio adicional para caché KV depende de la longitud de contexto y del número de secuencias concurrentes.
- GPU objetivo: NVIDIA Blackwell sm_120a, con la RTX 5090 como referencia explícita del autor. Los kernels NVFP4 W4A4 requieren esta generación.
- GPU no soportadas: no hay información sobre funcionamiento en Ada (RTX 4090), Hopper (H100) o Ampere (A100); los kernels NVFP4 no están disponibles en esas arquitecturas.
- Despliegue: `infernix-serve` (motor recomendado por el autor) y `ninfer-serve`; también compatible con el fork ninfer-custom. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.ninfer`.
- Latencia y throughput: no disponibles como cifras absolutas; solo las comparativas relativas entre motores citadas en la sección anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / motor | Hardware |
|---|---|---|---|---|---|---|
| Swift-Qwen3.8-27B-NVFP4-NInferV3 (este) | 27B | 262.144 | NVFP4/FP8 mixta | swift-open-license-1.0 | `.ninfer` / Infernix, NInfer | Blackwell sm_120a |
| ukisai/Swift-Qwen3.8-27B-NVFP4 | 27B | 262.144 (heredado) | NVFP4/FP8 mixta | no disponible en la información | safetensors (ModelOpt) | Blackwell recomendado |
| nvidia/Qwen3.8-27B-NVFP4 | 27B | 262.144 (heredado) | NVFP4/FP8 mixta | no disponible en la información | safetensors (ModelOpt) | Blackwell |
| wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3 | 27B | 262.144 (heredado) | NVFP4/FP8 mixta | no disponible en la información | `.ninfer` / Infernix, NInfer | Blackwell sm_120a |

Los cuatro artefactos comparten la misma base Qwen3.8-27B y el mismo mapeo de precisión; las diferencias están en el fine-tune (Swift frente a base), en el empaquetado (single-file `.ninfer` frente a safetensors) y en los componentes de decodificación especulativa añadidos. No se dispone de datos de benchmarks que permitan comparar calidad entre ellos.

## Limitaciones y advertencias

- El propio autor declara que el artefacto, la conversión y buena parte de la model card se hicieron con IA (mayoritariamente Claude Opus 5.5) y que es trabajo de hobby, probablemente incompleto o no del todo exacto.
- Las afirmaciones de eficiencia de tokens del fine-tune Swift no han sido verificadas por el autor de este artefacto; proceden de UkisAI.
- No se han publicado benchmarks de calidad para este empaquetado concreto.
- Dependencia de hardware muy específica: requiere GPU Blackwell sm_120a; no hay información de compatibilidad con generaciones anteriores.
- Formato propietario `.ninfer`: fuera de Infernix y NInfer no hay ecosistema de herramientas, y no se ofrece GGUF ni safetensors.
- Licencia swift-open-license-1.0 (etiquetada como "other"): no se detallan en la información disponible las condiciones de uso comercial; deben consultarse los ficheros LICENSE y NOTICE del repositorio antes de cualquier despliegue productivo.
- Idiomas soportados no declarados: no puede asumirse cobertura multilingüe sin verificación.
- Riesgo de alucinación inherente a modelos de 27B en modo de razonamiento; no hay evaluación publicada de tasas de error.
- El contexto nativo es de 262.144 tokens, pero el coste de memoria de la caché KV a esa longitud no está cuantificado en la información disponible.
- El repositorio registra 377 descargas y 0 likes, con última actualización en diciembre de 2026; no hay evidencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Swift-Qwen3.8-27B-NVFP4-NInferV3
- Modelo base (checkpoint cuantizado de UkisAI): https://huggingface.co/ukisai/Swift-Qwen3.8-27B-NVFP4
- Modelo base en BF16: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Cuantización de referencia de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Artefacto equivalente sobre el modelo NVIDIA: https://huggingface.co/Wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3
- Artefacto Swift 1.5 para Qwen3.8-Flash-Next: https://huggingface.co/Wallawalla47/Swift-1.5-Qwen3.8-Flash-Next-NVFP4-Dense8-Infernix
- Motor Infernix (repositorio): https://github.com/Wallawalla47/Infernix
- Benchmarks de Infernix frente a NInfer: https://github.com/Wallawalla47/Infernix#qwen38-27b-infernix-vs-ninfer
- Receta de conversión: https://github.com/Wallawalla47/Infernix/blob/main/tools/convert/official_recipes.py
- Motor NInfer: https://github.com/Neroued/ninfer
- Fork ninfer-custom: https://github.com/Wallawalla47/ninfer-custom
