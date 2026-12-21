# Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen3-VL-4B-Instruct-Tenstorrent-Tensix es una exportación cuantizada del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, empaquetada en formato de tiles para las NPU Tensix de Tenstorrent. El autor de la conversión es Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc. El objetivo es ejecutar un modelo visión-lenguaje de 4.000 millones de parámetros sobre hardware Tenstorrent (Blackhole p300c y plataformas compatibles) mediante el runtime `tensix-runner`.

El repositorio contiene una única carpeta `bfp4-packed/` de 4,136 GB con pesos en formato `bfloat4_b` para las capas MLP, `bfloat8_b` para la atención y `bf16` para el resto, todo dispuesto en tiles Tensix. La cuantización introduce una divergencia media de KL de 0,0284 respecto al modelo en BF16. El modelo subyacente es un transformer denso de 4B parámetros con ventana de contexto nativa de 256K tokens, ampliable a 1M, y capacidades de razonamiento visual, OCR multilingüe, agente visual y comprensión de vídeo.

Su relevancia radica en que permite desplegar un VLM de última generación sobre aceleradores de inferencia alternativos a GPU, con licencia Apache 2.0 y métricas de eficiencia energética publicadas (0,765 J/token en una sola chip Blackhole p300c).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (ViT + LLM) con Interleaved-MRoPE, DeepStack y alineación texto-timestamp |
| Parámetros totales | 4B (modelo base Qwen3-VL-4B-Instruct) |
| Parámetros activos | no disponible (arquitectura densa) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M |
| Tipos de cuantización | `bfloat4_b` (MLP), `bfloat8_b` (atención), `bf16` (resto); empaquetado en tiles Tensix |
| Idiomas soportados | en, ko (según metadatos del repo); OCR en 32 idiomas según la model card upstream |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`) |
| Tamaño del repositorio | 4,1 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Runtime requerido | tensix-runner (commit `e4361257` o superior) |
| Hardware objetivo | NPU Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct emplea un transformer denso multimodal que combina un codificador visual ViT con un LLM de 4.000 millones de parámetros. La model card upstream destaca tres innovaciones arquitectónicas: Interleaved-MRoPE, que distribuye las frecuencias de los embeddings posicionales sobre tiempo, anchura y altura para mejorar el razonamiento en vídeos de horizonte largo; DeepStack, que fusiona características ViT de múltiples niveles para afinar el alineamiento imagen-texto; y alineación texto-timestamp, que sustituye a T-RoPE para localizar eventos con precisión temporal en vídeo.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni del uso de RLHF o DPO. La exportación de Xylolabs aplica una cuantización post-entrenamiento (GPTQ sobre formatos de bloque `bfloat4_b`/`bfloat8_b`) y un empaquetado en tiles Tensix. La model card indica que los pesos pueden desempaquetarse a `bf16` mediante `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`. El runtime soporta decodificación trazada simple (traced decode) y desactiva MTP (multi-token prediction) en las mediciones publicadas.

## Capacidades

- Generación de texto y razonamiento multimodal, con especial énfasis en STEM y matemáticas.
- Comprensión de imagen y vídeo, incluyendo vídeos de varias horas con indexación a nivel de segundo.
- OCR en 32 idiomas, robusto ante baja iluminación, desenfoque, inclinación, caracteres raros y jerga técnica.
- Agente visual: reconoce elementos de interfaces PC y móviles, comprende su función e invoca herramientas para completar tareas.
- Generación de código visual: produce Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- Percepción espacial avanzada: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D para IA encarnada.
- Razonamiento multimodal con análisis causal y respuestas basadas en evidencia.
- Reconocimiento visual amplio: celebridades, anime, productos, monumentos, flora y fauna.
- Comprensión de texto equiparable a LLM puros, con fusión texto-visión sin pérdida.
- Soporte de tool calling / function calling y razonamiento multi-paso orientado a agentes (según la model card upstream).
- Capacidad multilingüe limitada a inglés y coreano según los metadatos del repo; el OCR cubre 32 idiomas.

## Casos de uso

- Automatización de interfaces GUI: el modelo puede interpretar capturas de pantalla de escritorio o móvil, identificar botones y campos, y emitir acciones o llamadas a herramientas para completar flujos de trabajo, aprovechando su capacidad de agente visual.
- Extracción de datos de documentos escaneados: con OCR en 32 idiomas y soporte para baja iluminación, inclinación y caracteres raros, es adecuado para digitalizar facturas, formularios y archivos históricos con estructura compleja.
- Análisis de vídeo de vigilancia o industrial: la ventana de 256K tokens y la alineación texto-timestamp permiten localizar eventos concretos en grabaciones de varias horas con indexación a nivel de segundo.
- Generación de código front-end a partir de mockups: la capacidad de producir HTML, CSS, JS y Draw.io desde imágenes acelera la conversión de diseños en prototipos funcionales.
- Asistente de accesibilidad: descripción de escenas, lectura de texto en imágenes y respuesta a preguntas sobre el entorno visual para usuarios con discapacidad visual.
- Razonamiento STEM sobre figuras: resolución de problemas de matemáticas o ciencias que incluyen diagramas, gráficos o ecuaciones manuscritas, con análisis causal y respuestas justificadas.
- Despliegue en entornos de borde con NPU: al ejecutarse sobre Tenstorrent Blackhole p300c con 75,3 W de consumo en una sola chip, es viable en equipos con restricciones térmicas o de potencia donde no cabe una GPU dedicada.
- Clasificación y catalogación de imágenes de producto: reconocimiento de productos, monumentos y especies para inventario o comercio electrónico.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de eficiencia en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, relojes de fábrica, batch 1, decodificación trazada simple, MTP desactivado, `ttnn 0.83.0`, `tensix-runner fc5416c`/`2e9d5c7`). La ruta de texto fue la medida; coincidencia greedy 32/32.

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.264,75 | 98,00 | 81,92 | 98,45 | 75,3 | 0,765 |
| `bfp4-packed/` | 2 | 4.980,52 | 109,39 | 95,80 | 123,67 | 118,7 | 0,960 |
| `bfp4-packed/` | 4 | 5.789,30 | 125,93 | 113,82 | 145,88 | 204,7 | 1,403 |

Divergencia media de KL respecto a BF16: 0,0284 para `bfp4-packed/`.

La model card upstream incluye gráficas de rendimiento multimodal y de texto puro para Qwen3-VL-4B-Instruct y 8B-Instruct, pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, validado en Blackhole p300c (TT-QuietBox 2). No está pensado para GPU convencional sin desempaquetado previo a `bf16`.
- Tamaño en disco: 4,1 GB para la carpeta `bfp4-packed/`.
- VRAM equivalente: no aplica en el formato empaquetado; tras desempaquetar a `bf16` el modelo ocupa aproximadamente 8 GB, por lo que cabría en GPU consumer de 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) usando el modelo base original, no esta exportación.
- Consumo medido: 75,3 W con 1 chip, 118,7 W con 2 chips, 204,7 W con 4 chips (Blackhole p300c, 180 W TDP por chip).
- Throughput de generación (tg128): 98,00 tok/s con 1 chip, 109,39 tok/s con 2 chips, 125,93 tok/s con 4 chips a profundidad 0; 81,92 / 95,80 / 113,82 tok/s a profundidad 4096.
- Throughput en régimen estable: 98,45 / 123,67 / 145,88 tok/s según número de chips.
- Prefill (pp512): 5.264,75 / 4.980,52 / 5.789,30 tok/s según número de chips.
- Eficiencia energética: 0,765 J/token con 1 chip, 0,960 J/token con 2 chips, 1,403 J/token con 4 chips.
- Opciones de despliegue: `tensix-runner` (commit `e4361257` o superior) para el formato empaquetado; `transformers` con el modelo base Qwen3-VL-4B-Instruct para GPU; `tensix_bfp.packed unpack` para desempaquetar a `bf16`.
- No se dispone de datos de latencia en GPU para esta exportación concreta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Tenstorrent-Tensix (este) | 4B | 256K (ampliable a 1M) | Apache 2.0 | NPU Tenstorrent Tensix | Hugging Face, 48 descargas |
| Qwen/Qwen3-VL-4B-Instruct | 4B | 256K (ampliable a 1M) | Apache 2.0 | GPU / CPU | Hugging Face, modelo upstream |
| Qwen3-VL-8B-Instruct | 8B | 256K (ampliable a 1M) | Apache 2.0 | GPU / CPU | Hugging Face, citado en la model card |
| Qwen2.5-VL-7B-Instruct | 7B | 128K | Apache 2.0 | GPU / CPU | Hugging Face, generación anterior |

La ventaja diferencial de esta exportación frente al modelo base es la ejecución sobre NPU Tenstorrent con consumo medido de 75,3 W en una sola chip. Frente a Qwen3-VL-8B-Instruct, ofrece la mitad de parámetros y menor demanda de memoria a costa de capacidad de razonamiento. Frente a Qwen2.5-VL-7B-Instruct, duplica la ventana de contexto y añade agente visual, OCR en 32 idiomas y grounding 3D. No se dispone de comparativas de benchmarks estándar entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización `bfloat4_b`/`bfloat8_b` introduce una divergencia media de KL de 0,0284 respecto a BF16; puede degradar tareas sensibles a precisión numérica como matemáticas complejas u OCR de caracteres poco frecuentes.
- El repositorio solo declara inglés y coreano como idiomas soportados; el resto de idiomas del OCR (32 en total) no implican necesariamente capacidad de generación fluida en ellos.
- Riesgo de alucinación inherente a los VLM, especialmente en descripción de escenas ambiguas, reconocimiento de personas y lectura de texto degradado.
- Restricción de hardware: la exportación requiere NPU Tenstorrent Tensix y el runtime `tensix-runner` en una versión concreta; no es directamente ejecutable en GPU sin desempaquetar a `bf16`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El rendimiento publicado corresponde a la ruta de texto; no se han publicado métricas de la ruta visual en hardware Tenstorrent en la información disponible.
- La ventana de contexto de 256K es nativa, pero la ampliación a 1M puede requerir ajustes de configuración y aumentar el consumo de memoria.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base upstream puede tener condiciones adicionales que conviene revisar en su propia model card.
- Las métricas de eficiencia se midieron con MTP desactivado y decodificación trazada simple; configuraciones optimizadas podrían variar los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat de Qwen: https://chat.qwenlm.ai/
- Paper arXiv 2505.09388: https://arxiv.org/abs/2505.09388
- Paper arXiv 2502.13923: https://arxiv.org/abs/2502.13923
- Paper arXiv 2409.12191: https://arxiv.org/abs/2409.12191
- Paper arXiv 2308.12966: https://arxiv.org/abs/2308.12966
