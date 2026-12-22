# wallawalla47/Qwen3.8-27B-Quasar-NVFP4-NInferV3

## Resumen

Qwen3.8-27B-Quasar-NVFP4-NInferV3 es un artefacto de inferencia en formato `.ninfer` (NInfer V3) derivado del checkpoint QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4, publicado por el usuario wallawalla47. Se trata de un empaquetado listo para ejecutar, sin paso de conversión en carga, pensado para los motores Infernix (recomendado) y NInfer sobre GPU NVIDIA RTX 50 (sm_120a, construido y ajustado en una RTX 5090).

El modelo subyacente es un backbone híbrido de la familia Qwen3.5 de 64 capas (atención lineal Gated Delta-Net combinada con atención completa cada cuarta capa), dimensión oculta 5120, vocabulario de 248.320 tokens y contexto nativo de 262.144 tokens. Incluye torre de visión (qwen3_5_vision, profundidad 27) para entrada de imagen y vídeo, y un componente MTP para decodificación especulativa. Los pesos cuantizados NVFP4 (W4A4) se importan bit a bit desde el checkpoint QAT, por lo que la calidad del modelo base se preserva por construcción.

Su relevancia radica en combinar cuantización FP4 entrenada con QAT y dos mecanismos de decodificación especulativa adicionales (modelo borrador DFlash2 e índice de propuestas de 131.072 filas), lo que permite servir un modelo multimodal de 27B en aproximadamente 20 GB de VRAM de una GPU de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: 64 capas con Gated Delta-Net (atención lineal) y atención completa cada 4 capas; torre de visión qwen3_5_vision (profundidad 27); componente MTP; borrador DFlash2 de 5 capas con atención deslizante (ventana 2048) |
| Parametros totales | 27B (según denominación del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | NVFP4 (W4A4, 256 objetos), Q8 agrupado (q8_g32_fp16, 6 objetos), Q4 agrupado (q4_g64_fp16, 1 objeto), BF16 (646 objetos), FP32 (96 objetos), INT32 (tabla de índices) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (NInfer V3, archivo único), 21,6 GB en el repositorio |

## Arquitectura y entrenamiento

El backbone sigue la arquitectura de la familia Qwen3.5: 64 capas que alternan proyecciones de atención lineal Gated Delta-Net con capas de atención completa cada cuarta capa, dimensión oculta 5120 y vocabulario de 248.320 tokens. La torre de visión tiene profundidad 27 y procesa imagen y vídeo. El componente MTP (multi-token prediction) permite decodificación especulativa nativa, complementado por el borrador DFlash2 de 5 capas con atención deslizante de ventana 2048 y selector de rango 256 con top-16.

El entrenamiento del modelo base incluye cuantización consciente del entrenamiento (QAT) en formato NVFP4 con empaquetado `nvfp4-pack` de compressed-tensors. En este artefacto, los 256 objetos NVFP4 se importan en su forma codificada original sin recuantización, de modo que los pesos FP4 entrenados y sus escalas de bloque se conservan bit a bit y se deconvierten en tiempo de ejecución contra las escalas almacenadas, con cuantización de activaciones dentro del kernel (W4A4). Las únicas recuantizaciones reales son el paso BF16 a Q8 de la capa MTP y del `lm_head` compartido (requisito del operador fusionado del motor) y la conversión de las proyecciones GDN a/b de NVFP4 a BF16, que es un upcast sin pérdida porque esas tensores de 48 filas no cumplen el diseño de teselas de 128 filas del layout NVFP4 v3. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Procesamiento de imagen y vídeo mediante la torre de visión integrada.
- Modo de razonamiento con etiquetas think (según las etiquetas del repositorio: reasoning, thinking).
- Contexto largo de hasta 262.144 tokens, apto para tareas agénticas.
- Decodificación especulativa mediante MTP, borrador DFlash2 (`--spec dflash2`) y cabeza de propuestas indexada (`--lm-head-draft`).
- Capacidad agéntica y de código (según etiquetas del repositorio: agentic).
- Soporte multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación agéntico en local: el modelo puede ejecutarse en una RTX 5090 con ~20 GB de VRAM y, según el autor, en una reproducción de programación agéntica el motor Infernix sirvió el 90 % de los tokens de prompt desde su caché de prefijo y alcanzó el primer token en aproximadamente la mitad del tiempo medio de NInfer, lo que lo hace adecuado para bucles de edición de código con contexto largo.
- Análisis de documentos extensos: con 262.144 tokens de contexto nativo, puede ingerir informes, expedientes o bases de código completas en una sola pasada sin fragmentación agresiva.
- Atención al cliente multimodal: al aceptar imagen y texto, puede atender consultas que incluyan capturas, facturas o fotografías de producto dentro de conversaciones multi-turno largas.
- Procesamiento de vídeo e imagen en pipelines de inspección: la torre de visión de profundidad 27 permite clasificar o describir contenido visual en flujos automatizados ejecutados en hardware local.
- Generación aumentada por recuperación (RAG) de baja latencia: la caché de prefijo del motor Infernix, con un 90 % de acierto en tokens de prompt en el escenario medido por el autor, reduce el coste de reenviar contextos largos repetidos.
- Servicio de inferencia en estación de trabajo: el artefacto de archivo único `.ninfer` elimina la conversión al cargar; basta con apuntar `infernix-serve` o `ninfer-serve` al archivo, lo que simplifica el despliegue en entornos de desarrollo con GPU RTX 50.
- Decodificación especulativa para cargas interactivas: los caminos `--spec dflash2` y `--lm-head-draft` están pensados para reducir la latencia de generación en tareas de copia intensiva de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta mediciones comparativas de motor (Infernix frente a NInfer sobre el artefacto oficial de 27B): 90 % de tokens de prompt servidos desde caché de prefijo en una reproducción de programación agéntica, primer token en aproximadamente la mitad del tiempo medio de NInfer y prefill de prompts largos entre 1,3 y 1,5 veces más rápido, con la misma calidad. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB para los pesos; se requiere margen adicional para caché KV y activaciones.
- GPU requerida: NVIDIA RTX 50 (arquitectura Blackwell, sm_120a), construido y ajustado en una RTX 5090. Los kernels NVFP4 W4A4 dependen de esa generación.
- Cabe en GPU de consumo: sí, en RTX 5090 (y presumiblemente en otras RTX 50 con VRAM suficiente); no es compatible con generaciones anteriores por la falta de soporte NVFP4.
- Opciones de despliegue: Infernix (recomendado, con ejecutables precompilados para Windows en su página de releases), NInfer y ninfer-custom. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; solo las comparativas relativas de motor indicadas en la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Quasar-NVFP4-NInferV3 | 27B | 262.144 | NVFP4 W4A4 + Q8/Q4/BF16 mixto | Apache-2.0 | Hugging Face, formato `.ninfer` |
| QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4 (modelo base) | 27B | No disponible | NVFP4 (compressed-tensors `nvfp4-pack`) | No disponible | Hugging Face |
| Artefacto oficial NInfer de 27B | 27B | No disponible | NVFP4 | No disponible | Referenciado por el autor (id `3aec71e9…`) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere GPU NVIDIA RTX 50 (sm_120a); no funciona en GPU anteriores ni en hardware no NVIDIA.
- El formato `.ninfer` solo es consumible por Infernix, NInfer o ninfer-custom; no hay pesos en safetensors ni GGUF en este repositorio.
- El artefacto es una conversión de terceros (wallawalla47) del checkpoint QUASAR-QAT; no es una publicación oficial de Qwen.
- La capa MTP y el `lm_head` compartido se recuantizan a Q8 por requisito del operador del motor, lo que introduce una diferencia respecto al checkpoint base.
- Las proyecciones GDN a/b se almacenan en BF16 en lugar de NVFP4 por restricciones del layout de teselas.
- Idiomas soportados no documentados en el repositorio.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Aunque la licencia declarada es Apache-2.0, conviene verificar las condiciones del modelo base QUASAR-QAT antes de uso comercial en producción.
- El rendimiento reportado (caché de prefijo, tiempos de primer token) procede de mediciones del autor y no de una evaluación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-27B-Quasar-NVFP4-NInferV3
- Modelo base: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Motor NInfer: https://github.com/Neroued/ninfer
- Fork ninfer-custom y script de conversión: https://github.com/Wallawalla47/ninfer-custom/blob/master/tools/convert/quasar_nvfp4.py
- Benchmarks Infernix frente a NInfer: https://github.com/Wallawalla47/Infernix#qwen38-27b-infernix-vs-ninfer
- Página de releases de Infernix: https://github.com/Wallawalla47/Infernix/releases
- Paper referenciado en las etiquetas: arXiv:2608.13966
