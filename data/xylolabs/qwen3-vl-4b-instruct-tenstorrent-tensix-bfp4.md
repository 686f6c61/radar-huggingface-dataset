# Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantización del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, preparada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es un vision-language model de 4.000 millones de parámetros de la familia Qwen3-VL, que combina un codificador visual ViT con un LLM de arquitectura transformer densa y una ventana de contexto nativa de 256K tokens, ampliable a 1M.

La contribución de Xylolabs es un empaquetado específico de pesos cuantizados en formato BFP4 (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en bf16) almacenados como tiles de Tensix, con un tamaño empaquetado de 4,136 GB y una divergencia media KL de 0,0284 frente a BF16. El modelo está pensado para despliegue en hardware Tenstorrent, no en GPU convencionales, y se carga mediante `tensix-runner`.

Su relevancia radica en que permite ejecutar un modelo multimodal moderno con contexto largo en NPUs Tenstorrent, una alternativa emergente a las GPU para inferencia de bajo consumo, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (ViT + LLM), con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct; el alcance del recuento no está verificado) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M |
| Tipos de cuantizacion | BFP4: MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en bf16; almacenado como tiles de Tensix |
| Idiomas soportados | Inglés y coreano según los metadatos del repo; OCR en 32 idiomas según la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles de Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempacable a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer denso multimodal que integra un codificador visual ViT con un modelo de lenguaje. La familia Qwen3-VL introduce tres innovaciones de arquitectura: Interleaved-MRoPE, que asigna frecuencias posicionales sobre tiempo, anchura y altura para mejorar el razonamiento en vídeo de largo horizonte; DeepStack, que fusiona características ViT de múltiples niveles para afinar el alineamiento imagen-texto; y Text-Timestamp Alignment, que sustituye a T-RoPE para localizar eventos con precisión temporal en vídeo.

La versión de Xylolabs no modifica la arquitectura, sino que cuantiza los pesos del modelo base para el formato Tensix BFP. El MLP se almacena en `bfloat4_b` y la atención en `bfloat8_b`, mientras el resto de capas permanece en bf16. Los pesos se empaquetan como tiles de Tensix (`tensix_pack.json`, `quant4.json`) y se cargan con `tensix-runner` (versión `e4361257` o posterior). La divergencia media KL frente a BF16 es de 0,0284, y el tamaño total del repo es de 4,1 GB. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multimodal (imagen-texto y vídeo-texto).
- Comprensión visual avanzada: percepción espacial 2D y 3D, posiciones de objetos, oclusiones y puntos de vista.
- OCR en 32 idiomas, robusto ante baja luz, desenfoque y rotación, con soporte de caracteres raros y jerga.
- Comprensión de vídeo de larga duración con indexación a nivel de segundo y contexto de hasta 256K tokens (ampliable a 1M).
- Visual agent: reconocimiento de elementos en GUIs de PC y móvil, comprensión de funciones e invocación de herramientas.
- Generación de código visual: Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- Razonamiento STEM y matemáticas con análisis causal y respuestas basadas en evidencia.
- Reconocimiento visual amplio: celebridades, anime, productos, monumentos, flora y fauna.
- Fusión texto-visión sin pérdida, con comprensión de texto a la par de LLMs puros.
- Soporte de tool calling y function calling (capacidad declarada del modelo base).
- Capacidades de agente y razonamiento multi-paso (capacidad declarada del modelo base).

## Casos de uso

- Automatización de atención al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto, manteniendo conversaciones multi-turno gracias a la ventana de 256K tokens. Es adecuado porque combina OCR, comprensión visual y generación de texto en un único modelo.
- Extracción de datos de documentos escaneados: con OCR en 32 idiomas y robustez ante rotación y baja calidad, el modelo puede extraer campos estructurados de facturas, contratos o formularios. Se usaría como paso previo a un pipeline de validación con reglas.
- Agente de automatización de GUIs: el modelo reconoce elementos de interfaz en capturas de PC o móvil, entiende su función e invoca herramientas para completar tareas. Es adecuado por su capacidad de visual agent y tool calling.
- Análisis de vídeo de vigilancia o deporte: con indexación temporal a nivel de segundo y contexto de 256K, el modelo puede localizar eventos concretos en vídeos de horas de duración y responder preguntas sobre ellos.
- Generación de interfaces a partir de bocetos: el modelo produce código Draw.io, HTML, CSS o JavaScript a partir de imágenes o vídeos, útil en prototipado rápido de front-end.
- Razonamiento STEM asistido por imágenes: el modelo analiza diagramas, gráficos o figuras científicas y resuelve problemas matemáticos o de física con razonamiento causal, adecuado para herramientas educativas.
- Despliegue en hardware Tenstorrent: al estar cuantizado en BFP4 para Tensix, es adecuado para entornos con NPUs Wormhole o Blackhole donde no hay GPU disponible, con un tamaño empaquetado de 4,136 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del modelo base incluye imágenes de rendimiento multimodal y de texto puro, pero no se proporcionan cifras numéricas en el texto. El único dato cuantitativo disponible es la divergencia media KL de 0,0284 frente a BF16 para la cuantización BFP4.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en GPU; el modelo está empaquetado para NPUs Tenstorrent Tensix (Wormhole y Blackhole). El tamaño empaquetado es de 4,136 GB.
- GPU recomendadas: no aplica; el formato de pesos es específico de Tensix y no se carga directamente en GPU. Para usar en GPU sería necesario desempacar a bf16 con `tensix_bfp.packed` y ejecutar con Transformers.
- Cabe en consumer GPU: no en su formato actual; tras desempacar a bf16, el modelo base de 4B requeriría aproximadamente 8 GB en bf16, aunque este dato no está confirmado en la información disponible.
- Opciones de despliegue: `tensix-runner` (versión `e4361257` o posterior) para Tensix; `tensix-bfp-gptq` para desempacar a bf16 y usar con Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4 | 4B | 256K (ampliable a 1M) | Apache 2.0 | Hugging Face, formato Tensix | Cuantizado BFP4 para NPUs Tenstorrent |
| Qwen/Qwen3-VL-4B-Instruct | 4B | 256K (ampliable a 1M) | Apache 2.0 | Hugging Face, safetensors | Modelo base en bf16, ejecutable en GPU |
| Qwen3-VL-8B-Instruct | 8B | 256K (ampliable a 1M) | Apache 2.0 | Hugging Face | Versión de mayor tamaño de la misma familia |
| Qwen3-VL-4B-Thinking | 4B | 256K (ampliable a 1M) | Apache 2.0 | Hugging Face | Variante con razonamiento extendido |

La comparativa se limita a la familia Qwen3-VL, ya que no se dispone de datos de rendimiento de la versión cuantizada frente a otros modelos multimodales de tamaño similar.

## Limitaciones y advertencias

- El formato de pesos es específico de Tenstorrent Tensix; no se puede cargar directamente en GPU ni en frameworks estándar sin desempacar a bf16.
- La cuantización BFP4 introduce una divergencia media KL de 0,0284 frente a BF16, lo que puede degradar ligeramente la calidad en tareas sensibles.
- Los idiomas declarados en los metadatos del repo son inglés y coreano; aunque el modelo base soporta OCR en 32 idiomas, el soporte multilingüe de generación de texto puede ser limitado.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje, especialmente en OCR de documentos degradados o en razonamiento visual complejo.
- La licencia Apache 2.0 permite uso comercial, pero se deben revisar los avisos (`NOTICE`) por los cambios introducidos por Xylolabs.
- El modelo base puede tener sesgos en reconocimiento visual y generación de texto; no se documentan mitigaciones específicas en la información disponible.
- La versión `e4361257` o posterior de `tensix-runner` es obligatoria; versiones anteriores no cargarán el formato empaquetado.
- El alcance del recuento de parámetros no está verificado, por lo que no se deben inferir tamaños de pesos o VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- README upstream: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/blob/ebb281ec70b05090aa6165b016eac8ec08e71b17/README.md
- Paper Qwen3-VL: https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL: https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL: https://arxiv.org/abs/2409.12191
- Paper Qwen-VL: https://arxiv.org/abs/2308.12966
