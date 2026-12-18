# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen3-VL-8B-Instruct-Tenstorrent-Tensix es una exportación cuantizada del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen, adaptada específicamente para las NPU Tensix de Tenstorrent (arquitectura Blackhole y Wormhole). La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su objetivo es permitir la inferencia de un modelo visión-lenguaje de 8.000 millones de parámetros sobre hardware acelerador no-GPU con un formato de pesos empaquetado en mosaicos (tiles) compatible con el runtime `tensix-runner`.

El modelo base es un transformer denso de 8B parámetros con capacidades de visión y lenguaje, contexto nativo de 256K tokens (ampliable a 1M) y soporte para razonamiento visual, agentes GUI, OCR multilingüe (32 idiomas) y comprensión de vídeo de larga duración. La versión de Xylolabs aplica cuantización GPTQ con formatos `bfloat4_b` y `bfloat8_b` empaquetados en tiles Tensix: las capas MLP en `bfloat4_b`, la atención en `bfloat8_b` y el resto en `bf16`, con una divergencia media de KL de 0,0253 frente al modelo original en BF16.

Su relevancia radica en que demuestra que un VLM de 8B puede ejecutarse en NPUs de bajo consumo (82,7 W en una sola Blackhole p300c) manteniendo una coincidencia codiciosa de 31 de 32 tokens con la implementación de referencia en `transformers`, lo que abre la puerta a despliegues de visión-lenguaje en placas de bajo TDP y edge computing.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision encoder ViT + LLM) con Interleaved-MRoPE, DeepStack y alineación texto-marca temporal |
| Parámetros totales | 8B (modelo base Qwen3-VL-8B-Instruct) |
| Parámetros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M |
| Tipos de cuantización | `bfloat4_b` (MLP), `bfloat8_b` (atención), `bf16` (resto), empaquetado en tiles Tensix |
| Idiomas soportados | Inglés (en) y coreano (ko) según metadatos; OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`) |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 8,3 GB |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Hardware objetivo | NPU Tenstorrent Tensix (Blackhole p300c, Wormhole) |
| Runtime requerido | `tensix-runner` (commit `e4361257` o superior) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct emplea un transformer denso con un codificador visual ViT acoplado a un LLM de 8B parámetros. La arquitectura incorpora tres innovaciones destacadas en la familia Qwen3-VL: Interleaved-MRoPE, que asigna posiciones de frecuencia completa sobre tiempo, anchura y altura para mejorar el razonamiento sobre vídeo de largo horizonte; DeepStack, que fusiona características multi-nivel del ViT para afinar la alineación imagen-texto; y alineación texto-marca temporal, que sustituye a T-RoPE para localizar eventos con precisión temporal. El modelo soporta modo Instruct y una edición Thinking con razonamiento extendido (etiquetas think).

La versión de Xylolabs no reentrena el modelo: aplica cuantización post-entrenamiento basada en GPTQ con formatos de bloque flotante `bfloat4_b` y `bfloat8_b` propios de la arquitectura Tensix, empaquetando los pesos en mosaicos para su ejecución eficiente en las NPU. El proceso se documenta en el repositorio `tensix-bfp-gptq`, que también permite desempaquetar los pesos a `bf16`. No se han publicado en la información disponible detalles sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF o DPO).

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto) con comprensión de escenas, objetos y relaciones espaciales.
- Agente visual: reconoce elementos de interfaces PC/móviles, comprende su función e invoca herramientas para completar tareas.
- Codificación visual: genera código Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- Percepción espacial avanzada: juicio de posiciones, puntos de vista y oclusiones; grounding 2D y 3D para IA encarnada.
- Comprensión de vídeo de larga duración con recuperación completa y indexación a nivel de segundo.
- OCR robusto en 32 idiomas, tolerante a baja iluminación, desenfoque e inclinación, con soporte para caracteres raros y jerga técnica.
- Razonamiento STEM y matemático con análisis causal y respuestas basadas en evidencia.
- Reconocimiento visual amplio: celebridades, anime, productos, monumentos, flora y fauna.
- Comprensión de texto equiparable a LLM puros, con fusión texto-visión sin pérdida.
- Soporte de tool calling y flujos agénticos multi-paso (heredado del modelo base).
- Modo Thinking con razonamiento explícito mediante etiquetas think.

## Casos de uso

- Automatización de atención al cliente con visión: el modelo puede analizar capturas de pantalla o fotos enviadas por el usuario (por ejemplo, un error en una app) y responder con contexto de hasta 256K tokens, manteniendo conversaciones multi-turno extensas con historial visual.
- Agente de automatización GUI en escritorio y móvil: reconoce botones, campos y menús en capturas de pantalla e invoca herramientas para ejecutar acciones, adecuado para pruebas de interfaz o asistentes de accesibilidad.
- Generación de código front-end desde mockups: convierte imágenes de diseños en HTML/CSS/JS o diagramas Draw.io, útil en pipelines de prototipado rápido.
- Digitalización y análisis documental con OCR multilingüe: extrae texto y estructura de documentos escaneados en 32 idiomas, incluyendo manuscritos o documentos degradados, con parsing de estructura de documentos largos.
- Análisis de vídeo de vigilancia o deportivo: indexación temporal a nivel de segundo sobre vídeos de horas, útil para búsqueda de eventos, resúmenes automáticos o análisis de jugadas.
- Asistente para IA encarnada y robótica: grounding 3D y juicio de oclusiones permiten generar instrucciones espaciales para manipulación de objetos o navegación.
- Despliegue en edge con NPU Tenstorrent: ejecución en placas Blackhole p300c a 82,7 W (1 chip) para escenarios donde no hay GPU disponible o el presupuesto térmico es limitado, como quioscos interactivos o estaciones de inspección visual.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`), ruta de texto:

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.904 | 62,69 | 56,01 | 82,7 | 1,254 |
| `bfp4-packed/` | 2 (TP2) | 5.530 | 87,09 | 76,26 | 131,6 | 1,450 |
| `bfp4-packed/` | 4 (TP4) | 7.547 | 106,02 | 94,78 | 223,8 | 1,942 |

Fidelidad respecto al modelo BF16 original: divergencia media de KL de 0,0253; coincidencia codiciosa de 31+1/32 tokens con `transformers` en 1 chip, 32/32 en TP2 y TP4.

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MMMU, etc.) para esta versión cuantizada. La model card del modelo base incluye gráficas de rendimiento multimodal y de texto puro, pero sin cifras tabuladas en la información proporcionada.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en NPU Tenstorrent Tensix, no en GPU. El repositorio ocupa 8,3 GB en disco (`bfp4-packed/`).
- Hardware recomendado: Tenstorrent Blackhole p300c (1, 2 o 4 chips en TP), arquitectura Wormhole también soportada según la documentación del runtime.
- No cabe en GPU de consumo en este formato: los pesos están empaquetados en tiles Tensix y requieren `tensix-runner` para su ejecución. La versión original Qwen3-VL-8B-Instruct en BF16 sí puede ejecutarse en GPU (por ejemplo RTX 4090 con cuantización GGUF o AWQ), pero esta exportación no es portable a CUDA.
- Opciones de despliegue: `tensix-runner` (commit `e4361257`+), con soporte de tensor parallelism TP2 y TP4. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: ver tabla de benchmarks (62,69 tok/s en decodificación con 1 chip, 106,02 tok/s con 4 chips en TP4; 3.904 tok/s de prefill en 1 chip).
- Consumo: 82,7 W (1 chip), 131,6 W (2 chips), 223,8 W (4 chips).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct (original) | 8B denso | 256K (1M ext.) | Apache 2.0 | GPU NVIDIA/AMD, CPU | Hugging Face |
| Qwen3-VL-8B-Instruct-Tenstorrent-Tensix | 8B denso (cuantizado bfp4/bfp8) | 256K (1M ext.) | Apache 2.0 | NPU Tenstorrent Tensix | Hugging Face (87 descargas) |
| Qwen2.5-VL-7B-Instruct | 7B denso | 128K | Apache 2.0 | GPU NVIDIA/AMD, CPU | Hugging Face |
| Llama-3.2-11B-Vision-Instruct | 11B denso | 128K | Llama 3.2 Community | GPU NVIDIA/AMD | Hugging Face |

La comparativa directa más relevante es con el propio Qwen3-VL-8B-Instruct original: misma arquitectura y capacidades, pero la versión de Xylolabs sacrifica portabilidad (solo NPU Tensix) a cambio de eficiencia energética y ejecución en hardware no-GPU. Frente a Qwen2.5-VL-7B, la generación 3-VL aporta contexto 2x mayor, OCR en 32 idiomas (frente a 19) y mejor grounding 3D. Frente a Llama-3.2-11B-Vision, Qwen3-VL-8B ofrece contexto significativamente mayor y licencia Apache 2.0 más permisiva.

## Limitaciones y advertencias

- Formato no portable: los pesos están empaquetados en tiles Tensix y solo se ejecutan con `tensix-runner`; no funcionan en GPU, CPU ni con runtimes estándar (vLLM, llama.cpp, Ollama).
- Dependencia de versión de runtime: requiere `tensix-runner` commit `e4361257` o superior y `ttnn 0.83.0`; versiones anteriores pueden no cargar los pesos.
- Idiomas declarados limitados: los metadatos indican solo inglés y coreano, aunque el modelo base soporta más idiomas y el OCR cubre 32; el soporte multilingüe del LLM puede estar degradado respecto al original.
- Cuantización agresiva en MLP (`bfloat4_b`): divergencia media de KL de 0,0253 frente a BF16; puede afectar a tareas sensibles a precisión numérica (matemáticas complejas, código de precisión).
- Riesgo de alucinación: como todo VLM, puede generar descripciones visuales plausibles pero incorrectas, especialmente en escenas ambiguas, texto degradado o vídeos de baja calidad.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el modelo base hereda los sesgos de sus datos de entrenamiento.
- Proyecto comunitario: Xylolabs no está afiliado a Tenstorrent Inc.; el soporte y la continuidad del proyecto dependen de la comunidad.
- Benchmarks limitados: solo se publican métricas de inferencia en Blackhole p300c (ruta de texto); no hay datos de rendimiento multimodal medido en esta exportación.
- Uso comercial: licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base y las marcas registradas de Tenstorrent.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat Qwen: https://chat.qwenlm.ai/
- Paper Qwen3-VL (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (arXiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (arXiv:2308.12966): https://arxiv.org/abs/2308.12966
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
