# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4 es una exportación cuantizada y empaquetada en bloques (tiles) del modelo Qwen3-VL-8B-Instruct de Qwen (Alibaba), preparada por Xylolabs para ejecutarse en aceleradores NPU Tenstorrent Tensix (Blackhole). No es un modelo nuevo: es un checkpoint de 8.316 GB con pesos MLP en `bfloat4_b`, atención en `bfloat8_b` y el resto en `bf16`, todo en formato de tiles Tensix, pensado para el runtime `tensix-runner` (v0.2.0 o superior) y no para GPU convencional.

El modelo base es un vision-language model denso de 8B parámetros con soporte nativo de contexto de 256K tokens (ampliable a 1M), orientado a comprensión de imagen y vídeo, agentes visuales, OCR en 32 idiomas y razonamiento multimodal. La versión BFP4 reduce el peso a ~8,3 GB con una divergencia media de KL de 0,0253 frente al BF16 original, lo que permite desplegar un VLM de 8B en hardware Tensix de bajo consumo (82,7 W a 62,69 tok/s en una sola chip Blackhole p300c).

Es relevante porque demuestra que la cuantización a 4 bits de bloque (`bfloat4_b`) en NPUs Tensix es viable para modelos multimodales, con escalado casi lineal en throughput al añadir chips por tensor parallelism (TP2 y TP4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (ViT + LLM) con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 8B (modelo base Qwen3-VL-8B-Instruct); recuento del repo sin verificar |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atención), `bf16` (resto), empaquetado en tiles Tensix; unpack a `bf16` disponible |
| Idiomas soportados | `en`, `ko` (etiquetas del repo); OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`), 8.316 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct combina un codificador visual ViT con un LLM denso de 8B. Incorpora tres innovaciones de la familia Qwen3-VL: Interleaved-MRoPE (asignación de frecuencias posicionales sobre tiempo, ancho y alto para razonamiento de vídeo de largo horizonte), DeepStack (fusión de características ViT multinivel para alinear imagen y texto con detalle fino) y Text-Timestamp Alignment (localización temporal precisa de eventos en vídeo, superando T-RoPE).

Esta exportación concreta no ha sido reentrenada: Xylolabs aplica GPTQ con cuantización de bloque `bfloat4_b`/`bfloat8_b` y empaqueta los pesos en el layout de tiles que espera el runtime `tensix-runner`. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La divergencia media de KL frente al BF16 original es de 0,0253.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen-texto-a-texto, pipeline `image-text-to-text`).
- Comprensión de imagen y vídeo, incluido vídeo de horas con indexación a nivel de segundo.
- Agente visual: reconocimiento de elementos en GUI de PC y móvil, comprensión de funciones e invocación de herramientas.
- Codificación visual: generación de Draw.io, HTML, CSS y JS a partir de imágenes o vídeos.
- Percepción espacial 2D y 3D (posiciones, puntos de vista, oclusiones), orientada a IA encarnada.
- OCR en 32 idiomas, robusto ante poca luz, desenfoque, inclinación y caracteres raros o antiguos.
- Razonamiento STEM y matemático con análisis causal y respuestas basadas en evidencia.
- Comprensión de texto equiparable a LLM puros (fusión texto-visión sin pérdida).
- Soporte de contexto largo (256K, hasta 1M tokens).
- Capacidades multilingües limitadas a `en` y `ko` según las etiquetas del repo (además del OCR multilingüe).

## Casos de uso

- Agentes de automatización de GUI: el modelo reconoce elementos de interfaz, entiende su función e invoca herramientas para completar tareas en escritorio o móvil, aprovechando su entrenamiento específico como "visual agent".
- Procesado de documentos escaneados: OCR en 32 idiomas con tolerancia a baja calidad, útil para digitalización de archivos históricos, formularios y documentos con jerga técnica.
- Análisis de vídeo de vigilancia o deportes: con contexto de 256K y Text-Timestamp Alignment, permite localizar eventos a nivel de segundo en grabaciones largas.
- Generación de interfaces a partir de mockups: convierte capturas o bocetos en código HTML/CSS/JS o diagramas Draw.io, integrándose en flujos de diseño a código.
- Razonamiento STEM asistido por imagen: interpretación de gráficas, diagramas y figuras científicas con análisis causal y matemático, útil en educación y soporte técnico.
- Despliegue en borde con NPU Tenstorrent: en una sola Blackhole p300c consume 82,7 W y entrega 62,69 tok/s en decodificación, adecuado para inferencia local en entornos con restricciones de consumo.
- Servicio multi-chip escalable: con TP4 alcanza 106,02 tok/s (tg128 d0) y 7.547 tok/s en prefill (pp512), válido para servir un VLM 8B en producción sobre TT-QuietBox 2.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `tensix-runner` de diciembre de 2026, `ttnn 0.83.0`). Coincidencia con `transformers`: 31+1/32 tokens greedy en 1 chip, 32/32 en TP2 y TP4. Ruta de texto.

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.904 | 62,69 | 56,01 | 82,7 | 1,254 |
| `bfp4-packed/` | 2 (TP2) | 5.530 | 87,09 | 76,26 | 131,6 | 1,450 |
| `bfp4-packed/` | 4 (TP4) | 7.547 | 106,02 | 94,78 | 223,8 | 1,942 |

Divergencia media de KL frente a BF16: 0,0253. No se han publicado en la información disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para esta cuantización; la model card del modelo base enlaza gráficas de rendimiento multimodal y de texto puro sin cifras textuales.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2). No está pensado para GPU NVIDIA/AMD ni para ejecución con `transformers` estándar sin desempaquetar.
- Tamaño en disco: 8,316 GB para `bfp4-packed/`.
- VRAM/RAM estimada en GPU: no disponible; el formato de tiles Tensix no es directamente cargable en CUDA. Tras `python -m tensix_bfp.packed unpack` a `bf16`, el peso sería aproximadamente el doble (no confirmado en la información proporcionada).
- Runtime obligatorio: `tensix-runner` v0.2.0 o superior (repositorio `XylolabsInc/tensix-runner`).
- Escalado: 1 chip (62,69 tok/s), 2 chips TP2 (87,09 tok/s), 4 chips TP4 (106,02 tok/s) en tg128 d0.
- Consumo: 82,7 W (1 chip), 131,6 W (TP2), 223,8 W (TP4).
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato empaquetado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4 (este) | 8B denso | 256K (hasta 1M) | Apache 2.0 | NPU Tenstorrent Tensix | Cuantización BFP4/BFP8 de bloque, KL 0,0253 |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B denso | 256K (hasta 1M) | Apache 2.0 | GPU/CPU estándar | Pesos BF16 originales, sin cuantizar |
| Qwen3-VL-4B-Instruct | 4B denso | 256K (hasta 1M) | Apache 2.0 | GPU/CPU estándar | Misma familia, menor tamaño, menor coste |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a otros VLM de 8B (Llama 3.2 Vision, InternVL, etc.) ni de cifras de benchmarks de calidad para esta cuantización.

## Limitaciones y advertencias

- El formato de pesos está empaquetado en tiles Tensix y requiere `tensix-runner` v0.2.0 o superior; no es utilizable directamente con `transformers`, vLLM ni llama.cpp.
- La cuantización BFP4/BFP8 introduce una divergencia media de KL de 0,0253 frente a BF16; puede degradar tareas sensibles a precisión numérica (OCR fino, grounding espacial, matemáticas).
- Los benchmarks publicados cubren solo la ruta de texto; el rendimiento multimodal en Tensix no está medido en la información disponible.
- Idiomas declarados en el repo: `en` y `ko`; el soporte multilingüe fuera de esos idiomas (aparte del OCR) no está garantizado.
- Riesgo de alucinación inherente a modelos VLM de 8B, especialmente en descripciones de imágenes ambiguas o vídeos largos.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- El repo tiene muy baja adopción (19 descargas, 0 likes) y fechas de creación/actualización de 2026; conviene validar la reproducibilidad antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat Qwen: https://chat.qwenlm.ai/
- Papers referenciados en las etiquetas: arXiv:2505.09388, arXiv:2502.13923, arXiv:2409.12191, arXiv:2308.12966
