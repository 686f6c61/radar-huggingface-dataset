# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4 es una exportación empaquetada en tiles (bloques de memoria nativa) del modelo Qwen/Qwen3-VL-8B-Instruct, preparada específicamente para ejecutarse en NPUs Tenstorrent de arquitectura Tensix (Wormhole y Blackhole). El modelo original lo desarrolla Qwen (Alibaba) y combina un transformer multimodal denso de 8.000 millones de parámetros con un codificador visual ViT, orientado a tareas de imagen-texto-a-texto con contexto nativo de 256.000 tokens ampliable a 1 millón.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una cuantización hardware-específica: la capa MLP se cuantiza a `bfloat4_b` (~4 bits en formato BFP), la atención a `bfloat8_b` (~8 bits) y el resto de módulos se mantienen en `bf16`, con una divergencia media de KL frente al original BF16 de 0,0253. Esto permite ejecutar un VLM de 8B con 8,3 GB de pesos en tarjetas Tenstorrent de bajo consumo, alcanzando 62,69 tok/s de generación en un solo chip Blackhole p300c a 82,7 W (1,254 J/token).

La licencia Apache 2.0 del modelo base se conserva, y el proyecto se presenta como comunidad independiente sin afiliación con Tenstorrent Inc. El repositorio tiene 3 descargas y 0 likes en el momento de la consulta, lo que indica un empleo todavía muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (VLM): LLM Qwen3-VL + ViT con Interleaved-MRoPE, DeepStack y alineacion texto-timestamp |
| Parametros totales | 8B (tamaño nominal del modelo base; recuento exacto no disponible) |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M (modelo base) |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atencion), `bf16` (resto); empaquetado en tiles Tensix |
| Idiomas soportados | en, ko (etiquetas del repositorio); el modelo base declara OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles (`bfp4-packed/`), 8,316 GB |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Modo de ejecucion | Tenstorrent Tensix via `tensix-runner` v0.2.0 o superior |
| Desempaquetado a BF16 | `python -m tensix_bfp.packed unpack` (tensix-bfp-gptq) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de Qwen3-VL. Sobre el LLM de 8B se incorporan tres innovaciones descritas por el autor del modelo base: Interleaved-MRoPE, que reparte frecuencias posicionales entre tiempo, anchura y altura para razonamiento sobre vídeo de largo horizonte; DeepStack, que fusiona características de múltiples niveles del ViT para mejorar el alineamiento imagen-texto en detalles finos; y alineación texto-timestamp, que supera T-RoPE con localización temporal precisa de eventos en vídeo.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La cuantización aplicada por Xylolabs es una exportación GPTQ-específica para Tensix con error KL medio de 0,0253 frente a BF16.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto).
- Percepción visual avanzada: reconocimiento de objetos, celebridades, anime, productos, lugares, flora y fauna.
- OCR ampliado a 32 idiomas, robusto ante poca luz, desenfoque, inclinación, caracteres raros o antiguos y jerga técnica.
- Comprensión de vídeo de larga duración con indexación a nivel de segundo.
- Agente visual: navegación de GUIs de escritorio y móvil, reconocimiento de elementos, invocación de herramientas.
- Generación de código visual (Draw.io, HTML/CSS/JS a partir de imágenes o vídeos).
- Percepción espacial 2D y 3D para razonamiento espacial y embodied AI.
- Razonamiento matemático y STEM con análisis causal.
- Tool calling y function calling multiturno.
- Modo Instruct (el modelo base dispone también de variante Thinking separada).
- Soporte multilingüe limitado al inglés y coreano según las etiquetas del repo.

## Casos de uso

- Automatización de atención al cliente con capturas de pantalla: el modelo puede interpretar capturas de interfaz y responder con contexto largo (hasta 256K tokens), integrándose en un backend de chat sobre NPUs Tenstorrent.
- OCR documental en producción: digitalización de documentos con tablas y estructura compleja en 32 idiomas, usando la ventana larga para documentos extensos sin segmentación previa.
- Agentes visuales de escritorio: control de GUIs con tool calling para tareas de RPA ligero, aprovechando la percepción espacial 2D/3D y el grounding de elementos.
- Análisis de vídeo de vigilancia o deportes: eventos indexados a nivel de segundo con Interleaved-MRoPE para consultas temporales ("¿cuándo cruzó el peatón?").
- Generación de código a partir de mockups: conversión de capturas y vídeos en diagramas Draw.io o plantillas HTML/CSS/JS.
- Despliegue en entornos de bajo consumo energético: inferencia en un chip Blackhole p300c con 82,7 W y 62,7 tok/s permite aplicaciones edge con restricción térmica.
- Clasificación y descripción de catálogo de productos: reconocimiento de productos, lugares y especies con prompts de sistema predefinidos.

## Benchmarks y rendimiento

Rendimiento medido por Xylolabs en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode trazado, `tensix-runner` del 15-17 de diciembre de 2026, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.904 | 62,69 | 56,01 | 82,7 | 1,254 |
| `bfp4-packed/` | 2 (TP2) | 5.530 | 87,09 | 76,26 | 131,6 | 1,450 |
| `bfp4-packed/` | 4 (TP4) | 7.547 | 106,02 | 94,78 | 223,8 | 1,942 |

Calidad: divergencia KL media de 0,0253 frente a BF16 en `bfp4-packed/`. Coincidencia de salida con `transformers` en 31+1/32 tokens greedy en 1 chip, 32/32 en 2 y 4 chips.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MMMU) en la información disponible. El autor del modelo base enlaza gráficos de rendimiento cuyas cifras numéricas no se han incluido en el extracto.

## Requisitos de hardware

- Peso del repositorio: 8,3 GB empaquetado (formato Tensix, no apto para GPU estándar sin desempaquetado).
- Destino de inferencia: NPUs Tenstorrent Tensix (Wormhole o Blackhole); no está diseñado para GPU NVIDIA/AMD ni apples-to-apples con llama.cpp.
- Un solo chip Blackhole p300c es suficiente para 1-batch: 62,69 tok/s de generación y 3.904 tok/s de prefilling.
- Escalado multi-chip: TP2 y TP4 disponibles vía `tensix-runner`.
- Despliegue: `tensix-runner` v0.2.0 o superior, `ttnn 0.83.0`. No hay soporte documentado para vLLM, Ollama, TGI ni llama.cpp.
- Consumo: 82,7 W (1 chip), 131,6 W (2 chips), 223,8 W (4 chips); energía por token entre 1,254 y 1,942 J.
- Consumer GPU: no aplicable; el formato tile-packed es específico de Tensix. Para GPU habría que partir del modelo base Qwen/Qwen3-VL-8B-Instruct original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4 | 8B denso | 256K (1M ext.) | Apache 2.0 | Tenstorrent Tensix | Cuantizado BFP4/BFP8, 8,3 GB, 62,7 tok/s por chip |
| Qwen/Qwen3-VL-8B-Instruct (original) | 8B denso | 256K (1M ext.) | Apache 2.0 | GPU/CPU | Pesos BF16, requiere ~16 GB VRAM |
| Qwen/Qwen3-VL-8B-Thinking | 8B denso | 256K (1M ext.) | Apache 2.0 | GPU/CPU | Variante con razonamiento explícito |
| Qwen3-VL-4B-Instruct | 4B denso | 256K (1M ext.) | Apache 2.0 | GPU/CPU | Familia reducida para edge |

No se dispone de comparativas numéricas de benchmarks entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Exclusion de responsabilidad de marca: proyecto de comunidad, no afiliado ni patrocinado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent.
- Formato propietario: los pesos están empaquetados en tiles Tensix y no son directamente cargables por librerías estándar; se requiere `tensix-runner` o desempaquetado a BF16 con `tensix-bfp-gptq`.
- Cuantización agresiva (BFP4 en MLP): aunque la KL media es 0,0253, puede degradar tareas sensibles a precisión numérica (matemáticas finas, OCR de caracteres muy similares).
- Idiomas declarados: solo en y ko en las etiquetas del repositorio, aunque el modelo base soporta OCR en 32 idiomas.
- Alucinación: como cualquier VLM, no hay datos específicos sobre mitigación en esta cuantización; la medición de calidad se limita a 32 tokens greedy.
- Descargas muy bajas (3) y 0 likes: comunidad y soporte reducidos; riesgo de mantenimiento del runtime `tensix-runner`.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del NOTICE; el upstream README y la licencia del modelo base deben respetarse.
- Riesgo de desactualización: depende de versiones concretas de `tensix-runner` (v0.2.0+) y `ttnn 0.83.0`; versiones superiores pueden requerir cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat Qwen: https://chat.qwenlm.ai/
- Referencias arXiv asociadas a las etiquetas: arXiv:2505.09388, arXiv:2502.13923, arXiv:2409.12191, arXiv:2308.12966
- BENCHMARKS.md del autor (referenciado en la model card): ruta relativa `./BENCHMARKS.md` en el repositorio
