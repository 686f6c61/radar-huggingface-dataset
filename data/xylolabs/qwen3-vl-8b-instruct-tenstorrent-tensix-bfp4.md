# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4 es una exportación cuantizada del modelo vision-lenguaje Qwen3-VL-8B-Instruct de Qwen (Alibaba), empaquetada en formato *tile-packed* BFP4/BFP8 para aceleradores Tenstorrent Tensix. La publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent, y requiere su runtime `tensix-runner` (v0.4.0 o superior) para ejecutarse.

El modelo base resuelve tareas de imagen-texto a texto: comprensión visual, OCR multilingüe, razonamiento multimodal, agentes visuales y comprensión de vídeo con contexto nativo de 256K tokens ampliable a 1M. La exportación reduce el coste de memoria empaquetando las capas MLP en `bfloat4_b` y la atención en `bfloat8_b` sobre bloques Tensix, manteniendo el resto en `bf16`.

Es relevante ahora porque demuestra inferencia de un VLM de 8B parámetros sobre hardware NPU no-GPU (Blackhole p300c) con una degradación medida de 0.0253 KL media respecto a BF16 y rendimiento de hasta 7.547 tok/s en prefill y 106 tok/s en decodificación con 4 chips en tensor parallel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje denso (ViT + LLM, Qwen3-VL); en esta exportación, formato tile-packed para Tensix |
| Parametros totales | 8B (según nombre del modelo base; recuento no verificado en la información disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K nativo, ampliable a 1M (según model card del base) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en MLP, BFP8 (`bfloat8_b`) en atención, `bf16` en el resto; unpack a `bf16` disponible |
| Idiomas soportados | Inglés (`en`) y coreano (`ko`) declarados en la model card; OCR en 32 idiomas según el base |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`), 8.316 GB; desempaquetable a `bf16` |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un VLM denso que combina un codificador visual ViT con un LLM Qwen3. Incorpora tres innovaciones arquitectónicas declaradas por Qwen: Interleaved-MRoPE (asignación de frecuencias posicionales sobre tiempo, anchura y altura para razonamiento de vídeo de largo horizonte), DeepStack (fusión de características ViT multinivel para alinear mejor imagen y texto) y Text-Timestamp Alignment (localización temporal de eventos en vídeo con precisión de timestamp, superando a T-RoPE).

La exportación de Xylolabs no modifica la arquitectura: cuantiza pesos a bloques `bfloat4_b` (MLP) y `bfloat8_b` (atención) empaquetados en tiles compatibles con Tensix, dejando el resto en `bf16`. No se dispone de detalles sobre el proceso de entrenamiento del base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La model card reporta una KL media a BF16 de 0.0253 para el paquete `bfp4-packed/`.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen/vídeo + texto).
- Percepción visual avanzada: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D para IA encarnada.
- OCR en 32 idiomas, robusto en baja luminosidad, desenfoque y rotación; manejo de caracteres raros y jerga; análisis de estructura de documentos largos.
- Comprensión de vídeo de horas de duración con recuperación completa e indexación por segundo.
- Agente visual: reconoce elementos de GUI de PC y móvil, comprende funciones e invoca herramientas.
- Generación de código visual (Draw.io, HTML/CSS/JS) a partir de imágenes o vídeos.
- Razonamiento espacial y de matemáticas/STEM con respuestas basadas en evidencia.
- Capacidad de tool calling / function calling y razonamiento multi-paso como agente.
- Reconocimiento visual ampliado: celebridades, anime, productos, monumentos, flora y fauna.
- Capacidad de texto comparable a un LLM puro (fusión texto-visión sin pérdida según el fabricante).

## Casos de uso

- Automatización de atención al cliente con soporte visual: el modelo puede recibir capturas o fotos del usuario y responder en conversaciones multi-turno gracias al contexto nativo de 256K tokens.
- Agente de automatización de escritorio: interpreta capturas de GUI, identifica controles y emite acciones vía tool calling, adecuado en despliegues sobre NPUs Tenstorrent con requisitos de consumo moderado (180 W TDP en Blackhole).
- Digitalización y análisis de documentos: OCR multilingüe robusto en condiciones adversas más parsing estructural, para pipelines de archivo y extracción de datos.
- Análisis de vídeo de vigilancia o contenido: indexación temporal con localización por timestamp y comprensión de eventos en vídeo de larga duración.
- Generación de prototipos de interfaz: convierte bocetos o capturas en código HTML/CSS/JS o diagramas Draw.io.
- Razonamiento STEM asistido: resuelve problemas de matemáticas y ciencias a partir de imágenes (pizarras, gráficos, esquemas).
- Inferencia en edge sobre NPU: despliegue en TT-QuietBox 2 con TP2/TP4 para baja latencia en batch 1.
- Aplicaciones de robótica y IA encarnada: grounding 2D/3D y juicio espacial para planificación de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de fidelidad y rendimiento de inferencia en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano, kernels trazados, `ttnn 0.83.0`, coincidencia greedy 31+1/32 tokens en 1 chip y 32/32 en TP2/TP4):

| Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| 1 | 3.904 | 62,69 | 56,01 | 82,7 | 1,254 |
| 2 (TP2) | 5.530 | 87,09 | 76,26 | 131,6 | 1,450 |
| 4 (TP4) | 7.547 | 106,02 | 94,78 | 223,8 | 1,942 |

| Paquete | Formato | Tamaño (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`, atención `bfloat8_b`, resto `bf16` | 8,316 | 0,0253 |

## Requisitos de hardware

- Diseñado para NPUs Tenstorrent Tensix (Blackhole, Wormhole) con `tensix-runner` v0.4.0 o superior y `ttnn`.
- Tamaño del repositorio: 8,3 GB (paquete `bfp4-packed/` de 8,316 GB).
- Medido en Blackhole p300c: 1 chip (82,7 W), 2 chips TP2 (131,6 W) y 4 chips TP4 (223,8 W).
- No se indica soporte para GPU convencional (CUDA/ROCm) ni opciones como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Despliegue: `tensix-runner run .../bfp4-packed "prompt" --trace --kernels tensix-kernels`; también integrable en oTensix con el nombre corto `qwen3-vl:8b`.
- La primera ejecución compila kernels y tarda más.
- Se puede desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/hardware | Licencia |
|---|---|---|---|---|
| Este modelo (Qwen3-VL-8B BFP4 Tensix) | 8B | 256K (1M) | BFP4/BFP8 tile-packed, NPU Tensix | Apache 2.0 |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B | 256K (1M) | Safetensors BF16, GPU estándar | Apache 2.0 |
| Alternativas de la misma categoría (p. ej. otros VLM 7-9B) | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Descargas y likes registrados: 0; modelo muy reciente (creado en noviembre de 2026) con validación comunitaria limitada.
- Solo funciona con `tensix-runner` v0.4.0+ y kernels Tensix; no es un checkpoint ejecutable directamente en transformers.
- Fidelidad: KL media de 0.0253 respecto a BF16; pueden introducirse diferencias en salidas frente al base.
- Idiomas declarados oficialmente: inglés y coreano; no se garantiza calidad equivalente en castellano, aunque el base soporte OCR en 32 idiomas.
- Requiere compilación de kernels en el primer arranque, lo que penaliza la latencia inicial.
- Proyecto comunitario independiente, no respaldado por Tenstorrent; los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación inherente a modelos generativos; en tareas visuales puede confundir detalles finos a pesar de DeepStack.
- Alcance del recuento de parámetros no verificado: no infieras VRAM a partir del tamaño nominal.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- arXiv 2505.09388: https://arxiv.org/abs/2505.09388
- arXiv 2502.13923: https://arxiv.org/abs/2502.13923
- arXiv 2409.12191: https://arxiv.org/abs/2409.12191
- arXiv 2308.12966: https://arxiv.org/abs/2308.12966
- Qwen Chat: https://chat.qwenlm.ai/
