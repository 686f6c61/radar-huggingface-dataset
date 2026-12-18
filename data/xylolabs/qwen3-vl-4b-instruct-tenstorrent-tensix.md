# Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen3-VL-4B-Instruct-Tenstorrent-Tensix es una exportación cuantizada del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, empaquetada en formato de tiles (`bfloat4_b`/`bfloat8_b`) para su ejecución en NPUs Tenstorrent Tensix (Blackhole y Wormhole). La publica el proyecto comunitario Xylolabs, que no tiene relación con Tenstorrent Inc., y requiere el runtime `tensix-runner` en versión `e4361257` o posterior.

El modelo original es un VLM denso de 4.000 millones de parámetros con arquitectura transformer, contexto nativo de 256.000 tokens ampliable a 1 millón, y capacidades de percepción visual, OCR multilingüe, comprensión de vídeo de larga duración y razonamiento multimodal. Esta variante concreta pesa 4,1 GB en disco y reduce el modelo a `bfloat4_b` en las capas MLP, `bfloat8_b` en atención y `bf16` en el resto, con una divergencia media de KL de 0,0284 respecto al BF16.

Su relevancia radica en que demuestra que un VLM de 4B puede ejecutarse en hardware de inferencia no-GPU con bajo consumo: en un chip Blackhole p300c a 180 W TDP se miden 5.265 tok/s en prefill (pp512) y 98 tok/s en generación a contexto cero, con 0,765 J/token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (ViT + LLM) con Interleaved-MRoPE, DeepStack y alineación texto-marca temporal |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atención), `bf16` (resto); empaquetado en tiles Tensix |
| Idiomas soportados | Inglés y coreano según la model card; el modelo base soporta además OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`) |
| Tamano del repositorio | 4,1 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | Tenstorrent Tensix (Blackhole, Wormhole) |
| Runtime requerido | `tensix-runner` `e4361257`+ |

## Arquitectura y entrenamiento

La exportación mantiene la arquitectura del Qwen3-VL-4B-Instruct original: un codificador visual ViT acoplado a un LLM denso de 4B parámetros. El modelo base incorpora tres innovaciones destacadas: Interleaved-MRoPE, que asigna frecuencias posicionales completas a tiempo, ancho y alto para mejorar el razonamiento sobre vídeo de largo horizonte; DeepStack, que fusiona características ViT de múltiples niveles para afinar la alineación imagen-texto; y alineación texto-marca temporal, que sustituye a T-RoPE para localizar eventos con precisión de segundos en vídeo.

No se dispone de información detallada sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Lo que sí documenta esta ficha es el proceso de cuantización: Xylolabs aplica GPTQ con formatos de bloque `bfloat4_b`/`bfloat8_b` propios del hardware Tensix, y publica una divergencia media de KL de 0,0284 frente al BF16 de referencia, lo que indica una degradación moderada en la distribución de salida.

## Capacidades

- Generación de texto y razonamiento multimodal (texto + imagen + vídeo).
- Comprensión visual avanzada: percepción espacial 2D y 3D, juicio de posiciones, puntos de vista y oclusiones, grounding de objetos.
- OCR en 32 idiomas, robusto ante baja iluminación, desenfoque, inclinación y caracteres raros o antiguos.
- Comprensión de vídeo de larga duración con indexación a nivel de segundo y contexto de hasta 1M tokens.
- Agente visual: reconoce elementos de interfaces PC/móvil, comprende funciones e invoca herramientas para completar tareas.
- Generación de código visual: Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- Razonamiento STEM y matemático con análisis causal y respuestas basadas en evidencia.
- Reconocimiento visual amplio: celebridades, anime, productos, monumentos, flora y fauna.
- Comprensión de texto a la par que LLM puros, con fusión texto-visión sin pérdidas.
- Soporte de tool calling y razonamiento multi-paso orientado a agentes.
- Capacidades multilingües en inglés y coreano (según la model card de la exportación).

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas de error, fotos de producto) gracias a su ventana de 256K tokens, manteniendo el contexto completo de la conversación sin truncar.
- Automatización de tareas de escritorio y móvil: como agente visual, identifica elementos de la GUI, comprende su función e invoca herramientas para completar flujos de trabajo, adecuado para RPA y asistentes de accesibilidad.
- Digitalización de documentos: extracción de texto y estructura de documentos largos mediante OCR en 32 idiomas, con buen rendimiento en escaneos degradados, útil en archivos, facturación y expedientes.
- Generación de código a partir de mockups: produce HTML/CSS/JS o diagramas Draw.io desde capturas de interfaz, integrable en pipelines de diseño a producción.
- Análisis de vídeo de vigilancia o deporte: indexación temporal a nivel de segundo sobre vídeos de horas, con grounding espacial 2D/3D para localizar eventos y objetos.
- Inferencia en edge con NPU Tenstorrent: despliegue en Blackhole p300c a 75 W de consumo medio y 0,765 J/token, adecuado para entornos con restricciones térmicas o energéticas donde no se quiere depender de GPU.
- Razonamiento STEM asistido: resolución de problemas científicos y matemáticos con análisis causal sobre diagramas, gráficos o figuras, útil en herramientas educativas y de análisis técnico.
- Accesibilidad visual: descripción de imágenes y vídeos para usuarios con discapacidad visual, con reconocimiento de objetos, texto y contexto espacial.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación plana, kernels trazados, commit `fc5416c`, `ttnn 0.83.0`; coincide con `transformers` en 32/32 tokens greedy). Ruta de texto medida:

| Metrica | Valor |
|---|---:|
| pp512 (prefill, tok/s) | 5.265 |
| tg128 d0 (decode contexto 0, tok/s) | 98,00 |
| tg128 d4096 (decode contexto 4096, tok/s) | 81,92 |
| Consumo (W) | 75,3 |
| Energia (J/token) | 0,765 |
| Divergencia media KL vs BF16 | 0,0284 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta exportación concreta. El modelo base Qwen3-VL-4B-Instruct publica gráficas comparativas de rendimiento multimodal y de texto en su model card, pero sin cifras textuales en la información proporcionada.

## Requisitos de hardware

- VRAM/VRAM equivalente: el repositorio ocupa 4,1 GB en disco; la inferencia requiere cargar los pesos empaquetados en memoria del dispositivo Tensix.
- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, Wormhole). No está pensado para GPU NVIDIA/AMD ni para CPU.
- Consumo medido: 75,3 W de media en Blackhole p300c con 180 W TDP.
- No cabe en GPU consumer convencional con este formato de pesos; para GPU se debe usar el modelo base Qwen3-VL-4B-Instruct en safetensors estándar.
- Despliegue: `tensix-runner` (`e4361257`+), con descarga mediante `hf download` y ejecución con `tensix-runner run`. Para desempaquetar a BF16 se usa `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.
- Throughput medido: 98 tok/s en decode a contexto 0 y 81,92 tok/s a 4096 tokens; 5.265 tok/s en prefill de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Tenstorrent-Tensix (esta ficha) | 4B | 256K (1M ampliable) | NPU Tenstorrent Tensix | Apache 2.0 | Hugging Face (82 descargas) |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | 256K (1M ampliable) | GPU/CPU genéricos | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct | 8B | 256K (1M ampliable) | GPU/CPU genéricos | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7B | 128K | GPU/CPU genéricos | Apache 2.0 | Hugging Face |

La exportación de Xylolabs se diferencia del modelo base por el formato de pesos y el hardware objetivo, no por capacidades: es la misma arquitectura con cuantización específica para Tensix y una pequeña degradación medida (KL 0,0284). Frente a Qwen3-VL-8B-Instruct, esta variante de 4B ofrece menor capacidad pero menor huella y consumo, y es la única de la tabla ejecutable en NPU Tenstorrent sin conversión adicional.

## Limitaciones y advertencias

- El modelo está empaquetado exclusivamente para NPUs Tenstorrent Tensix; no se puede cargar directamente con `transformers`, vLLM, llama.cpp ni Ollama sin desempaquetar a BF16.
- Requiere `tensix-runner` en versión `e4361257` o superior; versiones anteriores no son compatibles.
- La cuantización `bfloat4_b`/`bfloat8_b` introduce una divergencia media de KL de 0,0284 frente a BF16, lo que puede degradar tareas sensibles a precisión numérica.
- La model card de la exportación declara solo inglés y coreano como idiomas; el modelo base soporta más, pero no está verificado en esta variante cuantizada.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en OCR de documentos degradados y razonamiento multimodal complejo.
- Los benchmarks publicados cubren solo la ruta de texto en un chip Blackhole p300c; no hay mediciones de la ruta visual en la información disponible.
- Proyecto comunitario independiente de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base están documentados en `NOTICE` y deben respetarse.
- No se dispone de información sobre sesgos específicos del modelo base en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat Qwen: https://chat.qwenlm.ai/
- Paper Qwen3-VL (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (arXiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (arXiv:2308.12966): https://arxiv.org/abs/2308.12966
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
