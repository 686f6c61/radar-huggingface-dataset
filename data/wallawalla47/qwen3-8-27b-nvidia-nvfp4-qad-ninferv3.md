# wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3

## Resumen

Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3 es un artefacto de inferencia en un único fichero (formato propietario `.ninfer`, 20.943.081.216 bytes) del checkpoint `nvidia/Qwen3.8-27B-NVFP4-QAD`, la versión con cuantización NVFP4 y destilación consciente de cuantización (QAD) del modelo multimodal Qwen3.8-27B de NVIDIA. Lo publica el usuario wallawalla47 en Hugging Face y está pensado para ejecutarse en una NVIDIA RTX 5090 (sm_120a) mediante el motor NInfer V3, sin paso de conversión en tiempo de carga.

El modelo base es un transformer híbrido de la familia Qwen3.5: 64 capas que combinan atención lineal Gated Delta-Net con atención completa cada cuatro capas, dimensión oculta 5120, vocabulario de 248.320 tokens y contexto nativo de 262.144 tokens. Incluye una torre de visión de 27 capas para entrada de imagen y vídeo, un módulo MTP (multi-token prediction) para decodificación especulativa y un draft model DFlash2 de 5 capas con atención deslizante.

La relevancia de este artefacto es de ingeniería de despliegue: preserva bit a bit los códigos NVFP4 y FP8 de NVIDIA para todas las proyecciones lineales del transformer (excepto la cabeza del modelo de lenguaje), lo que permite ejecutar un modelo de 27B en 4 bits reales (w4a4) sobre hardware Blackwell de consumo con rutas de decodificación rápida. No es un modelo nuevo ni un entrenamiento adicional: es una reempaquetado optimizado para un motor concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 64 capas (Gated Delta-Net linear attention + full attention cada 4 capas), más torre de visión qwen3_5_vision (depth 27) |
| Parametros totales | 27B (según nombre del checkpoint base; desglose exacto no disponible) |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (w4a4), FP8 e4m3fn con escala por fila, Q4, Q5, Q6, Q8 agrupado, BF16 y FP32 en normas y convoluciones |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | `.ninfer` (artefacto de un solo fichero del motor NInfer V3); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone de texto es un híbrido de 64 capas con dimensión oculta 5120 y vocabulario de 248.320 tokens. La mayoría de capas usan atención lineal Gated Delta-Net (GDN) y cada cuarta capa emplea atención completa, una configuración que reduce el coste de cómputo y memoria en contextos largos manteniendo capacidad de atención global. La torre de visión tiene 27 capas y procesa imagen y vídeo. El módulo MTP (multi-token prediction) y un draft model DFlash2 de 5 capas con atención deslizante (ventana 2048, selector de rango 256 con top-16) habilitan decodificación especulativa.

El entrenamiento original corresponde a NVIDIA: el checkpoint base es una versión con cuantización NVFP4 y destilación consciente de cuantización (QAD) de Qwen3.8-27B, producida con Model Optimizer 0.46 en esquema mixto NVFP4/FP8. Este artefacto no entrena nada: convierte el checkpoint con la receta `qwen3_8_27b_nvfp4_nvidia` del convertidor v3 en CPU. Las proyecciones NVFP4 (todas las proyecciones MLP y las proyecciones GDN de 38 capas) se importan bit a bit con sus escalas de bloque E4M3; las proyecciones FP8 (q/k/v/o de las 16 capas de atención completa y las GDN de las capas 0, 1, 2, 4, 5, 57, 58, 60, 61 y 62) se importan con su forma FP8 por fila. La cabeza de salida se desconvierte de NVFP4 y se recuantiza a Q8 agrupado, y el embedding de tokens pasa a FP8 con escala por fila. El censo del fichero es de 1.454 tensores: 204 NVFP4, 53 FP8, 579 BF16, 478 FP32, 55 Q4, 54 Q5, 29 Q8, 1 Q6 y 1 tabla de índices INT32.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) según los tags de la model card.
- Razonamiento matemático y generación de código (tags `reasoning`, `thinking`).
- Comprensión de imagen y vídeo mediante la torre de visión (pipeline `image-text-to-text`).
- Procesamiento de contexto largo: 262.144 tokens nativos, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades agénticas y de tool calling, con correcciones específicas en el fork de NInfer recomendado por el autor.
- Decodificación especulativa mediante MTP y draft model DFlash2, más una cabeza de propuesta indexada de 131.072 filas para borrador barato.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes o bases de código completas en una sola pasada sin truncar, manteniendo coherencia entre secciones distantes.
- Asistente de código en local: un desarrollador con una RTX 5090 puede ejecutar el artefacto con NInfer para autocompletado, refactorización y explicación de código sin enviar datos a la nube, gracias al formato de 4 bits que reduce el peso a ~21 GB.
- Agente con tool calling: el soporte agéntico y las correcciones de tool calling del fork de NInfer permiten construir pipelines que invocan APIs, consultan bases de datos y encadenan pasos de razonamiento.
- Procesamiento de imagen y vídeo: la torre de visión de 27 capas permite tareas de image-text-to-text como descripción de imágenes, extracción de información de capturas o análisis de fotogramas de vídeo.
- Razonamiento matemático asistido: el modo de pensamiento y el contexto largo permiten resolver problemas de varios pasos mostrando el desarrollo intermedio, útil en entornos educativos o de investigación.
- Despliegue en estación de trabajo con GPU de consumo: el artefacto está optimizado para sm_120a (RTX 5090) con decodificación especulativa, lo que lo hace viable para prototipado e inferencia local de un modelo de 27B en 4 bits.
- Servicio de atención al cliente multi-turno: el contexto de 262.144 tokens y el razonamiento agéntico permiten gestionar conversaciones largas con historial completo y derivación a herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas de perplejidad: la recuantización de la cabeza de salida a Q8 reduce la perplejidad de 4,3537 a 4,3423 (−0,0026 nats por token, intervalo del 95 % de −0,0033 a −0,0019) a cambio de un 0,5–0,7 % de velocidad de decodificación plana; DFlash2 es un 0,3 % más lento en el mismo texto.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 20,9 GB; la inferencia requiere al menos ~21 GB de VRAM para los pesos, más overhead de activaciones y caché KV (no cuantificado en la información disponible).
- GPU objetivo: NVIDIA RTX 5090 (sm_120a), arquitectura Blackwell, para la que está construido el artefacto. Se requieren kernels NVFP4 de Blackwell; GPUs anteriores no son compatibles con las rutas NVFP4.
- GPU recomendadas: RTX 5090 como objetivo declarado; A100/H100 no soportan nativamente NVFP4 en la misma forma y no están indicadas en la model card.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB de VRAM).
- Opciones de despliegue: motor NInfer V3, concretamente el fork del autor `ninfer-custom` (recomendado por mejoras de prefix caching, tool calling y velocidad); se lanza con `ninfer-serve` apuntando al fichero `.ninfer`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reportan diferencias relativas de velocidad entre variantes de cuantización de la cabeza (0,5–0,7 % y 0,3 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3 (este) | 27B | 262.144 | NVFP4/FP8 mixto, Q8 head | NVIDIA Open Model License | `.ninfer` (NInfer V3) |
| Qwen3.8-27B-NVIDIA-NVFP4-QAD (base) | 27B | 262.144 | NVFP4/FP8 mixto | NVIDIA Open Model License | safetensors (ModelOpt) |
| Qwen3.8-27B-NVIDIA-NVFP4-NInferV3 (mismo autor) | 27B | 262.144 | NVFP4/FP8 con GDN en FP8 | NVIDIA Open Model License | `.ninfer` (NInfer V3) |
| Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact (mismo autor) | 27B | 262.144 | NVFP4/FP8 bit-exacto | NVIDIA Open Model License | Infernix |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las diferencias de perplejidad y velocidad citadas.

## Limitaciones y advertencias

- Dependencia de hardware: requiere GPU Blackwell (sm_120a) por los kernels NVFP4; no funciona en arquitecturas anteriores.
- Dependencia de software: solo se ejecuta con el motor NInfer V3, y el autor recomienda su fork personal (`ninfer-custom`) en lugar del upstream; no hay soporte para ecosistemas estándar como vLLM o llama.cpp.
- Formato propietario: el fichero `.ninfer` no es interoperable con otras herramientas; migrar a otro motor exige reconvertir desde el checkpoint base.
- Licencia: NVIDIA Open Model License, con términos específicos para uso comercial que deben revisarse antes de producción; no es una licencia de código abierto permisiva tipo Apache 2.0.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan evaluaciones de fiabilidad en la información disponible.
- Sesgos: no documentados en la model card; se heredan los del checkpoint base Qwen3.8-27B, no evaluados aquí.
- Idiomas: no se especifica la cobertura lingüística; no asumir soporte multilingüe amplio sin verificación.
- Artefacto de comunidad: publicado por un usuario individual (wallawalla47), no por NVIDIA; aunque la conversión es bit-exacta en las proyecciones lineales, la cabeza de salida y el embedding se recuantizan, lo que introduce pequeñas desviaciones numéricas.
- Sin métricas de benchmarks publicadas: no hay datos de MMLU, HumanEval, GSM8K ni similares para este artefacto concreto.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3
- Checkpoint base: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Fork de NInfer recomendado: https://github.com/Wallawalla47/ninfer-custom
- Variante sin QAD del mismo autor: https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3
- Variante Infernix bit-exacta: https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
