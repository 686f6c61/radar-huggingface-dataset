# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4 es una exportación cuantizada en formato empaquetado por tiles del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, adaptada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original, desarrollado por Alibaba Qwen, es un modelo de visión-lenguaje de 8.000 millones de parámetros con arquitectura densa, contexto nativo de 256.000 tokens ampliable a 1 millón, y capacidades avanzadas de comprensión visual, agente visual, OCR multilingüe y razonamiento multimodal.

Esta variante, publicada por Xylolabs como proyecto comunitario independiente, aplica una cuantización GPTQ con formatos `bfloat4_b` para las capas MLP y `bfloat8_b` para la atención, manteniendo el resto en `bf16`. El objetivo es reducir el peso del repositorio a 8,3 GB y permitir la inferencia sobre hardware Tenstorrent, que no utiliza CUDA sino el stack `ttnn`. Es relevante porque ofrece una vía práctica de desplegar un VLM de 8B en aceleradores alternativos de bajo consumo (180 W TDP en Blackhole p300c) con una pérdida de calidad medida de 0,0253 KL medio respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (ViT + LLM) con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 8B (según el nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atención), `bf16` (resto), empaquetado por tiles Tensix; GPTQ |
| Idiomas soportados | Inglés y coreano según la model card; OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`), 8,316 GB |
| Pipeline | image-text-to-text |
| Librería | transformers |
| Tamaño del repo | 8,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct combina un codificador visual ViT con un LLM denso de 8B parámetros. La arquitectura introduce tres innovaciones principales respecto a generaciones anteriores: Interleaved-MRoPE, que asigna frecuencias posicionales de forma completa sobre tiempo, ancho y altura para mejorar el razonamiento en vídeo de largo horizonte; DeepStack, que fusiona características multi-nivel del ViT para capturar detalles finos y alinear imagen y texto con mayor precisión; y Text-Timestamp Alignment, que sustituye a T-RoPE para localización temporal de eventos con precisión de segundo.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la model card proporcionada. La cuantización aplicada por Xylolabs es GPTQ con formatos `bfloat4_b` y `bfloat8_b` específicos de Tensix, con una pérdida media de 0,0253 KL respecto a BF16 y coincidencia de 31+1/32 tokens greedy en un chip y 32/32 en TP2 y TP4 frente a `transformers`.

## Capacidades

- Generación de texto y razonamiento multimodal con fusión texto-visión sin pérdida.
- Comprensión de imágenes y vídeo, incluyendo vídeos de varias horas con indexación a nivel de segundo.
- Agente visual: opera interfaces gráficas de PC y móvil, reconoce elementos, comprende funciones e invoca herramientas.
- Codificación visual: genera Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- Percepción espacial avanzada: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D para IA encarnada.
- OCR en 32 idiomas, robusto ante poca luz, desenfoque e inclinación, con soporte de caracteres raros y jerga.
- Razonamiento STEM y matemáticas con análisis causal y respuestas basadas en evidencia.
- Reconocimiento visual amplio: celebridades, anime, productos, lugares, flora y fauna.
- Soporte de tool calling y function calling para agentes multi-paso.
- Capacidades multilingües en inglés y coreano (idiomas declarados), con OCR en 32 idiomas.

## Casos de uso

- Automatización de atención al cliente con soporte visual: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto, manteniendo conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite gestionar historiales largos sin truncamiento.
- Agente de escritorio y móvil: gracias a su capacidad de operar GUIs, reconocer elementos e invocar herramientas, puede integrarse en pipelines de automatización de tareas como rellenar formularios, navegar menús o ejecutar acciones sobre aplicaciones.
- Generación de código front-end desde diseños: a partir de una captura de un mockup o un diagrama, el modelo produce HTML, CSS, JavaScript o ficheros Draw.io, útil en flujos de prototipado rápido.
- Procesamiento de documentos con OCR multilingüe: extracción de texto estructurado de facturas, contratos o libros en 32 idiomas, con robustez ante condiciones degradadas de imagen y capacidad de parsear estructura de documentos largos.
- Análisis de vídeo de vigilancia o deportes: con contexto de 1M tokens y alineación temporal a nivel de segundo, puede localizar eventos concretos en grabaciones de varias horas y responder preguntas sobre ellos.
- Razonamiento STEM asistido por imagen: resolución de problemas de matemáticas o ciencias a partir de fotografías de pizarras, gráficos o diagramas, con análisis causal y respuestas basadas en evidencia.
- Despliegue en entornos de borde con NPU Tenstorrent: inferencia en Blackhole p300c a 180 W TDP con 62,69 tok/s en decodificación de un solo chip, adecuado para escenarios donde no hay GPU CUDA disponible o se prioriza eficiencia energética.

## Benchmarks y rendimiento

La model card no incluye tablas numéricas de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para el modelo base; solo referencia figuras externas de rendimiento multimodal y de texto puro. Los únicos datos numéricos disponibles son los de inferencia en hardware Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.904 | 62,69 | 56,01 | 82,7 | 1,254 |
| `bfp4-packed/` | 2 (TP2) | 5.530 | 87,09 | 76,26 | 131,6 | 1,450 |
| `bfp4-packed/` | 4 (TP4) | 7.547 | 106,02 | 94,78 | 223,8 | 1,942 |

La fidelidad respecto a `transformers` es de 31+1/32 tokens greedy en un chip y 32/32 en TP2 y TP4. La pérdida media de calidad por cuantización es de 0,0253 KL respecto a BF16.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole), no GPU CUDA. Requiere `tensix-runner` en versión `e4361257` o superior.
- VRAM: no aplica; el modelo se ejecuta sobre memoria de las NPU Tensix. El repositorio empaquetado ocupa 8,316 GB.
- GPU recomendadas: no aplica para esta exportación. Para el modelo base en GPU se requeriría hardware con suficiente VRAM para 8B parámetros en BF16 (aproximadamente 16 GB), aunque este dato no está confirmado en la información proporcionada.
- Cabe en consumer GPU: no aplica a esta variante Tensix. La variante original podría ejecutarse en GPUs de consumo con cuantización, pero no se dispone de datos confirmados.
- Opciones de despliegue: `tensix-runner` (comando `tensix-runner run .../bfp4-packed "prompt"`), y desempaquetado a `bf16` mediante `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`. Para el modelo base, `transformers` (build desde source, se recomienda `transformers==4.57.0` cuando esté disponible).
- Latencia y throughput: ver tabla de benchmarks. En un chip Blackhole p300c se obtienen 3.904 tok/s en prefill (pp512) y 62,69 tok/s en decodificación (tg128 d0); con TP4 se alcanzan 7.547 tok/s y 106,02 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct (base) | 8B | 256K (1M ampliable) | Apache 2.0 | Hugging Face | BF16, requiere GPU o stack estándar |
| Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4 | 8B | 256K (1M ampliable) | Apache 2.0 | Hugging Face | Cuantizado GPTQ para NPU Tensix, 8,3 GB |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables en la información disponible |

## Limitaciones y advertencias

- La cuantización `bfloat4_b`/`bfloat8_b` introduce una pérdida de calidad medible (0,0253 KL medio frente a BF16); en tareas sensibles a precisión numérica o razonamiento fino puede degradarse el rendimiento respecto al modelo original.
- El modelo está empaquetado en formato de tiles Tensix y no es directamente cargable con `transformers` estándar; requiere `tensix-runner` o desempaquetado previo con `tensix_bfp.packed unpack`.
- Los idiomas declarados en la model card son inglés y coreano; aunque el OCR cubre 32 idiomas, el soporte generativo en otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje, especialmente en reconocimiento visual de entidades poco frecuentes o en OCR de documentos degradados.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- El rendimiento medido corresponde al camino de texto; no se proporcionan métricas de inferencia para el camino visual en hardware Tensix.
- El repositorio tiene 87 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- No se dispone de información sobre sesgos específicos del modelo base ni sobre restricciones adicionales de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwenlm.ai/
- Paper Qwen3-VL: arxiv:2505.09388
- Paper Qwen2.5-VL: arxiv:2502.13923
- Paper Qwen2-VL: arxiv:2409.12191
- Paper Qwen-VL: arxiv:2308.12966
