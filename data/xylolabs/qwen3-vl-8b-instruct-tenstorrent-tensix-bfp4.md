# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantización de los pesos de Qwen/Qwen3-VL-8B-Instruct, un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Alibaba Qwen y adaptado por Xylolabs para su ejecución en NPUs Tenstorrent Tensix (Wormhole y Blackhole). La cuantización emplea formatos de bloque bfloat4 y bfloat8 (BFP4/BFP8) propios de Tensix, con los pesos empaquetados en tiles TT-NN dentro de la carpeta `bfp4-packed/`.

El modelo base Qwen3-VL-8B-Instruct es un transformer denso de 8.000 millones de parámetros con soporte nativo de contexto de 256.000 tokens, ampliable a 1 millón, orientado a comprensión visual, razonamiento multimodal, OCR multilingüe (32 idiomas), comprensión de vídeo de larga duración y uso como agente visual. Esta versión cuantizada reduce el tamaño del repositorio a 8,3 GB con una divergencia media de KL de 0,0253 frente a BF16.

La relevancia de esta ficha radica en que permite desplegar un VLM de 8B en hardware Tenstorrent sin GPU, con licencia Apache 2.0 y una degradación de calidad medida y documentada. No obstante, el formato de pesos es propietario (tiles Tensix) y requiere el runtime `tensix-runner` o un paso de desempaquetado a BF16 para usarse con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (ViT + LLM) con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 8B (modelo base Qwen3-VL-8B-Instruct; recuento no verificado en esta ficha) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M (según model card del modelo base) |
| Tipos de cuantizacion | MLP en bfloat4_b, atención en bfloat8_b, resto en bf16; empaquetado en tiles Tensix |
| Idiomas soportados | Inglés y coreano (según metadatos); OCR en 32 idiomas según model card base |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetable a BF16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer denso que combina un codificador visual ViT con un LLM de 8B parámetros. Incorpora tres innovaciones arquitectónicas destacadas en la model card: Interleaved-MRoPE (asignación de frecuencias completas sobre tiempo, ancho y altura para razonamiento de vídeo de largo horizonte), DeepStack (fusión de características ViT multinivel para alinear imagen y texto con mayor granularidad) y Text-Timestamp Alignment (localización precisa de eventos en vídeo más allá de T-RoPE).

La cuantización de Xylolabs aplica bfloat4 con bloque a las capas MLP y bfloat8 con bloque a las capas de atención, manteniendo el resto en BF16. Según el registro de cambios, la mezcla actual de MLP reduce la KL media frente a BF16 de 0,0318 a 0,0253 y el tamaño de 6,40 GB a 7,15 GB (empaquetado final: 8,316 GB). No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multimodal con entrada de imagen y vídeo.
- Comprensión visual avanzada: percepción espacial 2D/3D, oclusión, puntos de vista y grounding de objetos.
- OCR en 32 idiomas, robusto ante baja iluminación, desenfoque, inclinación y caracteres raros o antiguos.
- Comprensión de vídeo de larga duración con indexación a nivel de segundo y contexto de 256K tokens.
- Agente visual: reconoce elementos de GUI de PC y móvil, comprende funciones e invoca herramientas.
- Generación de código visual: Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- Razonamiento STEM y matemáticas con análisis causal y respuestas basadas en evidencia.
- Capacidades de tool calling y razonamiento multi-paso orientadas a agentes.
- Comprensión de texto equiparable a LLM puros mediante fusión texto-visión sin pérdida.

## Casos de uso

- Automatización de atención al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto en conversaciones multi-turno, aprovechando la ventana de 256K tokens para mantener el historial completo.
- Agente de escritorio y móvil: reconocimiento de elementos de GUI e invocación de herramientas para completar tareas de automatización sobre interfaces de PC o móvil, adecuado por su capacidad de agente visual.
- Digitalización de documentos: extracción de texto mediante OCR en 32 idiomas con soporte para documentos largos, baja calidad de imagen y caracteres poco frecuentes, útil en archivos históricos y facturación.
- Análisis de vídeo de vigilancia o deportivo: indexación a nivel de segundo y localización temporal de eventos gracias a Text-Timestamp Alignment y al contexto extensible a 1M tokens.
- Generación de código a partir de maquetas: conversión de capturas de interfaces en HTML/CSS/JS o diagramas Draw.io, integrable en flujos de prototipado.
- Razonamiento STEM asistido: resolución de problemas de matemáticas y ciencias con análisis causal y evidencia visual, para tutoría o validación de ejercicios.
- Despliegue en hardware Tenstorrent: ejecución en NPUs Wormhole o Blackhole mediante `tensix-runner`, evitando dependencia de GPU en entornos de borde o centros de datos con aceleradores Tensix.

## Benchmarks y rendimiento

La model card del modelo base incluye gráficas de rendimiento multimodal y de texto puro (enlaces a imágenes alojadas en `qianwen-res.oss-accelerate.aliyuncs.com`), pero no se proporcionan cifras numéricas en la información disponible. Para la cuantización, la única métrica publicada es la divergencia media de KL frente a BF16:

| Metrica | Valor |
|---|---|
| Mean KL a BF16 (mezcla MLP actual) | 0,0253 |
| Mean KL a BF16 (mezcla MLP anterior) | 0,0318 |
| Tamano empaquetado | 8,316 GB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para GPU; el modelo está empaquetado para NPUs Tenstorrent Tensix (Wormhole, Blackhole) y ocupa 8,316 GB en disco.
- GPU recomendadas: no aplica en su formato empaquetado; tras desempaquetar a BF16 podría ejecutarse en GPU, pero no se especifican requisitos.
- Cabe en consumer GPU: no disponible (requiere desempaquetado previo a BF16 para Transformers).
- Opciones de despliegue: `tensix-runner` (versión e4361257 o posterior) para ejecución directa en Tensix; `tensix_bfp.packed` de `tensix-bfp-gptq` para desempaquetar a BF16 y usar con Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4 | 8B | 256K (ampliable a 1M) | Apache 2.0 | Hugging Face, formato Tensix |
| Qwen/Qwen3-VL-8B-Instruct | 8B | 256K (ampliable a 1M) | Apache 2.0 | Hugging Face, safetensors BF16 |
| Qwen3-VL-4B-Instruct | 4B | 256K (ampliable a 1M) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia Qwen3-VL, ya que no se dispone de datos de rendimiento de esta cuantización frente a otros VLM de 8B. La diferencia principal entre esta ficha y el modelo base es el formato de pesos (tiles Tensix frente a safetensors BF16) y la cuantización BFP4/BFP8 con KL media de 0,0253.

## Limitaciones y advertencias

- El formato de pesos es propietario de Tensix y requiere `tensix-runner` e4361257 o posterior; no es directamente cargable por Transformers sin desempaquetado.
- La cuantización introduce una divergencia media de KL de 0,0253 frente a BF16, lo que puede degradar tareas sensibles a precisión numérica.
- Los idiomas declarados en metadatos son inglés y coreano; el soporte multilingüe amplio del modelo base no está verificado en esta cuantización.
- Riesgo de alucinación inherente a los VLM, especialmente en OCR de baja calidad y razonamiento visual complejo.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se listan en `NOTICE` y deben respetarse.
- El paquete `bfp4/` desempaquetado fue eliminado el 2026-12-12; solo permanece `bfp4-packed/`, lo que obliga a desempaquetar para usar con Transformers.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- README upstream: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/blob/0c351dd01ed87e9c1b53cbc748cba10e6187ff3b/README.md
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat Qwen: https://chat.qwenlm.ai/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Papers citados en tags: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
