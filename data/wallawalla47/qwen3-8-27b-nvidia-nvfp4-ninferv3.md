# wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3

## Resumen

Qwen3.8-27B-NVIDIA-NVFP4-NInferV3 es un artefacto de un solo fichero en formato `.ninfer` (NInfer V3) construido por el usuario wallawalla47 a partir del checkpoint `nvidia/Qwen3.8-27B-NVFP4`. No es un modelo entrenado desde cero, sino un reempaquetado optimizado para ejecución en GPUs NVIDIA Blackwell (sm_120a, en concreto una RTX 5090), pensado para los motores Infernix y NInfer. El objetivo es eliminar el paso de conversión en tiempo de carga: se apunta el servidor al fichero `.ninfer` y se ejecuta directamente.

El modelo subyacente es un Qwen3.8 de 27.000 millones de parámetros con backbone híbrido de la familia Qwen3.5: 64 capas que combinan atención lineal Gated Delta-Net con atención completa cada cuarta capa, dimensión oculta de 5120, vocabulario de 248.320 tokens y contexto nativo de 262.144 tokens. Incluye torre de visión (profundidad 27) para entrada de imagen y vídeo, además de un compañero MTP para decodificación especulativa.

La relevancia de este artefacto es práctica: preserva de forma bit-exacta los pesos mixtos NVFP4/FP8 generados con NVIDIA Model Optimizer, añade un modelo borrador DFlash2 de 5 capas y una cabeza de propuesta indexada de 131.072 filas, y permite rutas de decodificación especulativa (`--spec dflash2`, `--lm-head-draft`) sobre hardware de consumo. El repositorio ocupa 23,0 GB y acumula 5.886 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated Delta-Net (atencion lineal) + atencion completa cada 4 capas; 64 capas |
| Parametros totales | 27.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (W4A4), FP8 e4m3fn con escala por fila, BF16, FP32, Q4, Q5, Q6, Q8 agrupados; tabla de indices INT32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (artefacto NInfer V3 de un solo fichero); origen en `compressed-tensors` |
| Dimension oculta | 5120 |
| Vocabulario | 248.320 tokens |
| Torre de vision | qwen3_5_vision, profundidad 27 |
| Modelo borrador especulativo | DFlash2, 5 capas, ventana deslizante 2048, rango de selector 256 / top-16 |
| Cabeza de propuesta | 131.072 filas, Q4 agrupado + tabla INT32 |
| Tamano del repositorio | 23,0 GB |
| Hardware objetivo | NVIDIA Blackwell sm_120a (RTX 5090) |
| Libreria | ninfer |

## Arquitectura y entrenamiento

El backbone es un transformer híbrido de la familia Qwen3.5 con 64 capas. La innovación estructural principal es la alternancia entre capas de atención lineal Gated Delta-Net (GDN) y capas de atención completa cada cuatro capas, lo que reduce el coste computacional y de memoria en contextos largos manteniendo capacidad de recuperación exacta. La dimensión oculta es 5120 y el vocabulario alcanza 248.320 tokens. El modelo incorpora una torre de visión de 27 capas para entrada multimodal de imagen y vídeo.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados ni las fases de alineación (RLHF, DPO) del modelo base Qwen3.8-27B, ya que la model card del artefacto solo documenta el proceso de conversión y cuantización. Lo que sí está documentado con detalle es el tratamiento de pesos: de los 1.072 objetos de peso preparados, 128 son NVFP4 (proyecciones MLP, importadas bit-exactas con sus escalas de bloque calibradas por Hessiano local), 130 son FP8 e4m3fn con escala por fila (proyecciones de atención y GDN, importadas bit-exactas, más embedding y cabeza de salida recuantizados), 579 BF16, 96 FP32, 55 Q4, 54 Q5, 28 Q8, 1 Q6 y 1 tabla de índices INT32. Las proyecciones a/b de GDN permanecen en BF16 porque el layout de almacenamiento NVFP4 v3 exige teselas de 128 filas y estas son de 96.

La conversión se realizó en CPU en aproximadamente 28 minutos con la receta `qwen3_8_27b_nvfp4_nvidia` del conversor NInfer V3. Se añadieron dos componentes de decodificación especulativa: el borrador DFlash2 de 5 capas con atención deslizante (ventana 2048) y una cabeza de propuesta indexada de 131.072 filas extraída de la cabeza de salida de NVIDIA y ordenada por frecuencia. La cabeza de salida se recuantizó a FP8 por fila tras comprobar que es más rápida que Q8 en el rango de tokens de decodificación/verificación T=1..33 del motor.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) heredado de la familia Qwen3.8.
- Comprensión de imagen y vídeo mediante la torre de visión qwen3_5_vision de 27 capas; pipeline `image-text-to-text`.
- Procesamiento de contexto largo: ventana nativa de 262.144 tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades agénticas: los tags del repositorio incluyen `agentic`, y el artefacto está optimizado para motores de servicio con caché de prefijo.
- Decodificación especulativa mediante MTP (compañero Qwen3.5 MTP), borrador DFlash2 y cabeza de propuesta indexada con `--lm-head-draft`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (los tags no lo mencionan explícitamente).
- Capacidades multilingües: no disponible.
- Capacidades de código y matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Servicio local de un modelo multimodal de 27B en una RTX 5090: el artefacto está construido específicamente para sm_120a y elimina la conversión en carga, por lo que se puede arrancar `infernix-serve` apuntando al fichero `.ninfer` y servir texto e imagen desde una única GPU de consumo.
- Asistente de código en flujo agéntico: según las mediciones del autor, Infernix sirvió el 90 % de los tokens de prompt desde su caché de prefijo en una repetición de codificación agéntica sobre el modelo de 27B, lo que lo hace adecuado para sesiones largas con contexto repetido.
- Análisis de documentos largos con imágenes: la combinación de 262.144 tokens de contexto y torre de visión permite procesar informes, contratos o papers con figuras en una sola pasada sin troceado.
- Atención al cliente automatizada multi-turno: la ventana de contexto larga y la caché de prefijo del motor reducen el coste de mantener historiales extensos de conversación.
- Razonamiento con verificación especulativa en producción: las rutas `--spec dflash2` y `--lm-head-draft` aceleran la decodificación en cargas con alta repetición de tokens (copias, citas, código boilerplate), útil en pipelines de generación masiva.
- Prototipado e investigación en hardware de consumo: permite evaluar un modelo de 27B cuantizado a 4 bits con contexto largo en una única RTX 5090, sin necesidad de clústeres multi-GPU.
- Prefill rápido de prompts largos: el autor reporta que Infernix prellena prompts largos entre 1,3 y 1,5 veces más rápido que NInfer con la misma calidad, lo que resulta útil en tareas de resumen y extracción sobre entradas extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento aportados por el autor son comparativos entre motores de inferencia, medidos sobre el artefacto oficial de 27B de NInfer:

| Metrica | Infernix | NInfer |
|---|---|---|
| Tokens de prompt servidos desde cache de prefijo (replay agéntico de codigo) | 90 % | no disponible |
| Tiempo hasta el primer token | aproximadamente la mitad del promedio de NInfer | referencia |
| Velocidad de prefill en prompts largos | 1,3-1,5x | referencia |
| Calidad | misma | misma |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 23,0 GB, por lo que se necesita una GPU con al menos 24 GB para cargar los pesos; hay que sumar la memoria para caché KV, activaciones y buffers del motor, lo que en la práctica exige 32 GB o más para contextos largos.
- GPU objetivo: NVIDIA Blackwell sm_120a, en concreto RTX 5090. Los kernels W4A4 NVFP4 requieren esta arquitectura.
- GPU recomendadas: RTX 5090 (objetivo declarado). Otras GPUs Blackwell (B100, B200, RTX PRO 6000 Blackwell) son compatibles a nivel de arquitectura, aunque no están verificadas en la documentación. GPUs Hopper o Ada anteriores no soportan NVFP4 de forma nativa.
- Cabe en GPU de consumo: sí, en RTX 5090; en el resto de GPUs de consumo no hay soporte NVFP4 nativo.
- Opciones de despliegue: Infernix (`infernix-serve`, recomendado por el autor), NInfer (`ninfer-serve`) y ninfer-custom. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` es propietario de estos motores.
- Latencia y throughput: el autor reporta aproximadamente la mitad de tiempo hasta el primer token que NInfer y prefill 1,3-1,5 veces más rápido en prompts largos, pero no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-NVIDIA-NVFP4-NInferV3 | 27B | 262.144 | `.ninfer` (NVFP4/FP8) | Apache 2.0 | Hugging Face, motor Infernix/NInfer |
| nvidia/Qwen3.8-27B-NVFP4 (base) | 27B | 262.144 | `compressed-tensors` | Apache 2.0 | Hugging Face, requiere conversion |
| Artefacto oficial NInfer de 27B | 27B | 262.144 | `.ninfer` | Apache 2.0 | Hugging Face, motor NInfer |

La comparación con alternativas de otros fabricantes (Llama, Mistral, Gemma) no está disponible en la información proporcionada, ya que no se aportan datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Dependencia de hardware: los kernels NVFP4 W4A4 requieren GPU Blackwell (sm_120a). El artefacto no funciona en GPUs Hopper, Ada o anteriores.
- Dependencia de motor: el formato `.ninfer` solo lo interpretan Infernix, NInfer y ninfer-custom. No es portable a vLLM, llama.cpp, Ollama ni TGI.
- Artefacto de terceros: no lo publica el equipo de Qwen ni NVIDIA, sino un usuario individual (wallawalla47), con solo 2 likes en el repositorio. La procedencia de los pesos bit-exactos está documentada, pero la validación independiente es escasa.
- Componentes injertados: el borrador DFlash2 y la cabeza de propuesta indexada provienen de fuentes locales del autor, no del checkpoint oficial de NVIDIA; su comportamiento en dominios distintos del corpus de frecuencia usado para ordenar la cabeza de propuesta puede degradarse.
- Idiomas soportados no declarados: no hay información sobre cobertura multilingüe, lo que impide garantizar calidad fuera de los idiomas del modelo base.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben asumirse los del modelo base Qwen3.8-27B, no evaluados aquí.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del checkpoint base `nvidia/Qwen3.8-27B-NVFP4` y de los componentes injertados, cuya licencia no se detalla.
- Sin benchmarks de calidad publicados: no hay datos de MMLU, HumanEval ni GSM8K para este artefacto concreto, por lo que la calidad efectiva tras la recuantización de la cabeza de salida y el embedding no está verificada de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Benchmarks de Infernix frente a NInfer: https://github.com/Wallawalla47/Infernix#qwen38-27b-infernix-vs-ninfer
- Motor NInfer: https://github.com/Neroued/ninfer
- Fork ninfer-custom: https://github.com/Wallawalla47/ninfer-custom
- Receta de conversion: https://github.com/Wallawalla47/ninfer-custom/blob/master/tools/convert/official_recipes.py
