# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-NVFP4

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-NVFP4 es una cuantización de servicio en formato NVFP4 (FP4 de NVIDIA con microscaling de dos niveles) del modelo base Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, desarrollado originalmente por DavidAU y empaquetado para despliegue por Solstice-AI. El modelo parte de la familia Qwen 3.8, con 26.895.998.464 parámetros totales (aproximadamente 27B), y está orientado a razonamiento, generación de código y flujos agénticos de largo horizonte.

La propuesta principal es ofrecer un contexto nativo de 262.144 tokens (262K) sobre hardware NVIDIA Blackwell, con cabezas de decodificación especulativa Multi-Token Prediction (MTP) integradas y un adaptador de visión espaciotemporal 3D empaquetado aparte (`mmproj-BF16.gguf`). El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors (formato compressed-tensors) y GGUF.

Es relevante ahora porque combina una arquitectura híbrida de atención lineal (Gated Delta Recurrent Network) con atención global GQA, lo que reduce el coste de memoria en contextos largos, y porque el autor publica una comparativa empírica frente a Claude Opus 4.6 Max bajo el arnés de evaluación de Claude Code. Conviene tratar esas cifras con cautela: proceden de la model card del autor y no se han verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 75% capas de atención lineal GDN (Gated Delta Recurrent Network) + 25% atención global GQA; cabezas MTP de decodificación especulativa |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens (262K) nativos |
| Tipos de cuantizacion | NVFP4 (FP4 con microscaling de dos niveles); el repo incluye también GGUF y pesos de 8 bits; existen variantes 4-bit y 8-bit en la familia |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), GGUF; adaptador de visión `mmproj-BF16.gguf` |
| Tamano del repositorio | 20,6 GB |
| Pipeline | image-text-to-text |
| Modalidad | texto y visión (imagen/vídeo) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido en el que el 75% de las capas emplean atención lineal Gated Delta Recurrent Network, con complejidad de memoria O(1) respecto a la longitud de secuencia, y el 25% restante usa atención global con Grouped-Query Attention. Esta combinación permite sostener ventanas de 262K tokens sin el crecimiento cuadrático típico de la atención densa. Sobre esta base, DavidAU aplica una fusión de pesos denominada GAIN (Guided Activation Interleaved Normalization), que según la model card combina pesos de razonamiento sin degradación, y una ablación de alineación del "Project Heretic" orientada a eliminar los vectores de rechazo corporativos.

El checkpoint incorpora cabezas de Multi-Token Prediction que generan dos tokens por pasada forward, con una aceleración declarada de 1,72x a 2,20x. La cuantización NVFP4 aprovecha los Tensor Cores de 4 bits de NVIDIA Blackwell con factores de microscaling de dos niveles, lo que según el autor duplica el throughput de cómputo frente a GEMM INT4 estándar manteniendo el rango dinámico de coma flotante. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de cadena de pensamiento (el modelo se etiqueta como `cot` y `reasoning`; la model card menciona etiquetas think).
- Generación y depuración de código, con especial orientación a ingeniería de software agéntica (tags `coding`, `swe-bench`, `swe-bench-pro`).
- Razonamiento matemático y científico de nivel ARC (tags `arc-challenge`, `735-arc`, `882-arc`).
- Control de computadora y autonomía en sistemas operativos: los benchmarks declarados incluyen OSWorld-Verified y AndroidWorld.
- Seguimiento de restricciones complejas en instrucciones (IFBench).
- Flujos multiarchivo de largo horizonte (CoWorkBench).
- Capacidad multimodal image-text-to-text mediante el proyector de visión espaciotemporal 3D `mmproj-BF16.gguf`, orientada a esquemas arquitectónicos, interfaces de código y fotogramas de vídeo.
- Decodificación especulativa MTP integrada para acelerar la inferencia.
- Multilingüe limitado a inglés y chino.
- Modo sin censura (ablación de rechazos), según la model card.

## Casos de uso

- Ingeniería de software agéntica en producción: el modelo puede resolver tareas de reparación de repositorios y parches multiarchivo, apoyándose en su contexto de 262K tokens para mantener a la vista varios ficheros y el historial de cambios en una sola ventana.
- Automatización de atención al cliente multi-turno: la ventana de 262K permite conservar conversaciones largas, historial de tickets y documentación adjunta sin truncar, con latencia contenida gracias a la atención lineal GDN.
- Agentes autónomos de control de escritorio y móvil: los resultados declarados en OSWorld-Verified y AndroidWorld sugieren uso en pipelines de automatización de tareas de sistema operativo, con el modelo actuando como planificador de acciones.
- Asistente de desarrollo integrado en IDE: con tool calling y razonamiento multi-paso, puede encadenar lecturas de ficheros, ejecución de tests y propuestas de parche dentro de un bucle de CI/CD.
- Análisis de documentación técnica y diagramas: mediante el proyector de visión, el modelo puede interpretar esquemas de arquitectura, capturas de interfaz y fotogramas de vídeo para generar explicaciones o código asociado.
- Procesamiento de repositorios completos para auditoría o migración: el contexto largo y las capacidades de depuración de repositorio permiten resumir, indexar o refactorizar bases de código extensas en una sola pasada.
- Investigación en razonamiento científico: para tareas de abstracción tipo ARC y resolución de problemas con restricciones complejas, donde el modelo declara resultados de primer nivel.
- Despliegue de alto throughput en clúster Blackwell: con NVFP4 y MTP, es adecuado para servir muchas peticiones concurrentes en B200, GB200 o RTX 5090 con coste por token reducido.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no se han verificado de forma independiente. La evaluación se declara bajo el arnés de Claude Code, con contexto de 256K, temperatura 1,0 y top_p 0,95.

| Suite | Enfoque | Modelo | Claude Opus 4.6 Max | Margen declarado |
|---|---|---|---|---|
| SWE-bench Pro | Ingeniería de software agéntica | 61,7% | 53,4% | +8,3% |
| LiveCodeBench v6 | Resolución de problemas en tiempo real | 90,3% | 88,8% | +1,5% |
| QwenSWEBench | Depuración de repositorio completo | 79,0% | 63,8% | +15,2% |
| OSWorld-Verified | Control de computadora | 84,3% | 72,7% | +11,6% |
| AndroidWorld | Autonomía en SO móvil | 81,9% | 62,0% | +19,9% |
| IFBench | Seguimiento de restricciones | 79,5% | 62,5% | +17,0% |
| CoWorkBench | Flujos multiarchivo de largo horizonte | 70,7% | 68,2% | +2,5% |
| ARC-C (Challenge) | Abstracción científica | 735 (8 bits) / 719 (4 bits) | ~710-720 | Nivel frontera |
| ARC-E (Easy) | Razonamiento de sentido común | 882 | ~870 | Superior a frontera cerrada |

No se han publicado resultados independientes de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: en NVFP4, el peso del modelo ocupa aproximadamente 13,5 GB (27B a 4 bits); con overhead de activaciones, caché KV y contexto largo, se recomienda un mínimo de 24 GB y, para contexto de 262K, 48-80 GB o más.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 5090) para aprovechar los Tensor Cores FP4; también se declara compatible con Ada Lovelace (RTX 4090), aunque sin la aceleración nativa FP4.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y RTX 4090 (24 GB) con cuantización NVFP4 o GGUF de 4 bits; en configuraciones de contexto muy largo conviene repartir capas o usar offload.
- Opciones de despliegue: vLLM (detección automática de `compressed-tensors` desde `config.json`, sin flag `--quantization`), SGLang, llama.cpp y Ollama para los pesos GGUF; el proyector de visión se carga junto al modelo para inferencia multimodal.
- Latencia y throughput: no se han publicado cifras absolutas de tokens por segundo; la model card declara una aceleración de 1,72x a 2,20x por MTP frente a decodificación estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NVFP4 (este) | ~27B | 262K | Apache 2.0 | Hugging Face, safetensors + GGUF | Cuantización NVFP4 para Blackwell, visión, sin censura declarada |
| Modelo base DavidAU Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | ~27B | 262K | Apache 2.0 | Hugging Face | Mismo modelo sin cuantizar; mayor huella de VRAM |
| Claude Opus 4.6 Max | no disponible | no disponible | Propietaria | API de Anthropic | Referencia de comparación usada por el autor; sin pesos abiertos |
| Qwen 3.8 base (familia) | ~27B | no disponible | Apache 2.0 | Hugging Face | Modelo original sin fusiones GAIN ni ablación Heretic |

## Limitaciones y advertencias

- Las cifras de benchmarks y la afirmación de superioridad sobre Claude Opus 4.6 Max proceden únicamente de la model card del autor y no cuentan con verificación independiente; deben tratarse como indicativas.
- El modelo ha sido sometido a una ablación de alineación ("Project Heretic") que elimina los rechazos; esto implica riesgo de generar contenido dañino, inseguro o ilegal sin filtros, y traslada al desplegador toda la responsabilidad de moderación.
- Riesgo de alucinación inherente a los modelos de 27B, especialmente en contextos muy largos y en tareas de razonamiento científico.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- El contexto de 262K exige hardware con memoria abundante; en GPUs de 24 GB el contexto práctico será mucho menor.
- La cuantización NVFP4 requiere hardware Blackwell para aprovechar su rendimiento; en arquitecturas anteriores se degrada a rutas menos eficientes.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura puede incumplir las políticas de los proveedores de servicio o la normativa aplicable en materia de contenido.
- El pipeline declarado es image-text-to-text, pero la visión depende de un proyector separado; sin él, el modelo funciona solo como texto.
- No se documentan sesgos específicos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-NVFP4
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Organización Solstice-AI: https://huggingface.co/Solstice-AI
- Perfil de DavidAU: https://huggingface.co/DavidAU
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
