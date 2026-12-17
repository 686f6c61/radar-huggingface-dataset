# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix

## Resumen
Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix es una conversión cuantizada del modelo Qwen/Qwen3-1.7B, redistribuida por Xylolabs en formato de tiles nativos para aceleradores Tenstorrent Tensix (tt-metal/ttnn). No es un modelo nuevo: los pesos provienen del Qwen3-1.7B original de Alibaba, un transformer causal denso de 1.700 millones de parámetros (1.400 millones sin embeddings), 28 capas y 32.768 tokens de contexto, con atención de tipo GQA (16 cabezas Q, 8 KV).

El aporte de esta ficha es la cuantización en bloque de punto flotante (block-floating-point) con formatos `bfloat4_b` y `bfloat8_b`, empaquetados en tiles Tensix. Se ofrecen dos variantes: `bfp4-packed/` (2,402 GB empaquetados, KL medio de 0,04263 frente a BF16) y `bfp8-packed/` (2,758 GB, KL de 0,0016). La variante bfp4 cuantiza gate/up del MLP a 4 bits y atención/down del MLP a 8 bits; el resto permanece en BF16.

Es relevante ahora porque demuestra que un modelo de razonamiento de 1,7B puede ejecutarse en hardware Tenstorrent Blackhole con más de 170 tok/s de decodificación sostenida y un consumo de unos 68-70 W, abriendo la puerta a inferencia local de bajo consumo energético fuera del ecosistema NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), GQA 16Q/8KV, 28 capas |
| Parametros totales | 1,7B (1,4B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b (block-floating-point en tiles Tensix); BF16 para tensores restantes |
| Idiomas soportados | 100+ idiomas y dialectos (según model card de Qwen3); no se detalla lista específica |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento
La arquitectura subyacente es Qwen3-1.7B: un transformer causal denso con 28 capas, atención con Grouped-Query Attention (16 cabezas de consulta y 8 de clave/valor) y ventana de contexto de 32.768 tokens. Qwen3 se entrenó en dos fases (pretraining y post-training) y admite conmutación entre modo "thinking" y modo "non-thinking" en el mismo modelo, algo que la model card original destaca como su rasgo diferencial.

La contribución de Xylolabs no modifica la arquitectura: aplica cuantización block-floating-point (BFP) inspirada en GPTQ sobre los tiles Tensix. En `bfp4-packed/`, las proyecciones gate y up del MLP usan `bfloat4_b` y las de atención y down del MLP usan `bfloat8_b`; el resto se mantiene en BF16. En `bfp8-packed/`, atención y MLP van a `bfloat8_b` y el resto a BF16. La evaluación de fidelidad se realizó con KL-divergence frente a BF16 sobre 16.240 posiciones en inglés y coreano, y con PCC por capa (capas 0, 14 y 27 alcanzan ≥0,999990 en bfp4 y ≥0,999968 en bfp8). La decodificación greedy coincide con Transformers en 32/32 casos (bfp4) y 31/32 más un empate (bfp8).

## Capacidades
- Generación de texto y razonamiento en modo thinking y non-thinking conmutables dentro del mismo modelo.
- Razonamiento matemático y generación de código, con mejoras declaradas frente a Qwen2.5 instruct y QwQ en sus respectivos modos.
- Capacidades de agente: integración con herramientas externas y razonamiento multi-paso, tanto en modo thinking como non-thinking.
- Instrucciones multilingües y traducción en más de 100 idiomas y dialectos.
- Alineación con preferencias humanas orientada a escritura creativa, role-playing y diálogos multi-turno.
- Soporte de tool calling / function calling según la model card de Qwen3.
- No se declara soporte de visión ni audio en esta variante.

## Casos de uso
- Inferencia local de bajo consumo en Tenstorrent Blackhole: el modelo cabe en un único chip p300c con 68-70 W de consumo y ~197 tok/s sostenidos en bfp4, adecuado para estaciones de trabajo o edge con presupuesto energético estricto.
- Atención al cliente automatizada multi-turno: los 32.768 tokens de contexto permiten mantener historiales largos de conversación sin truncar, y el modo non-thinking reduce latencia en respuestas rutinarias.
- Asistentes de código en IDE: el modelo puede generar y revisar código con tool calling para consultar documentación o ejecutar tests, aprovechando el modo thinking para tareas complejas de depuración.
- Agentes autónomos de múltiples pasos: la combinación de tool calling y conmutación de modo permite planificar (thinking) y ejecutar (non-thinking) en el mismo bucle de agente.
- Traducción y procesamiento multilingüe en producción: con 100+ idiomas soportados, sirve como motor de traducción o normalización de texto en pipelines internos.
- Prototipado de investigación en hardware alternativo: útil para evaluar cuantización BFP y kernels tt-metal en un modelo de tamaño manejable antes de escalar a modelos mayores.
- Clasificación y extracción de información sobre documentos largos: el contexto de 32K permite procesar contratos, informes o logs completos en una sola pasada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de fidelidad de cuantización y rendimiento en hardware Tenstorrent Blackhole:

| Metrica | bfp4-packed | bfp8-packed |
|---|---|---|
| Tamano empaquetado (GB) | 2,402 | 2,758 |
| KL medio vs BF16 | 0,04263 | 0,0016 |
| PCC minimo (capas 0,14,27) | ≥0,999990 | ≥0,999968 |
| Coincidencia greedy vs Transformers | 32/32 | 31/32 + 1 empate |
| pp512 (tok/s, 1 chip) | 10.049,47 | 6.411,89 |
| tg128 d=0 (tok/s) | 178,04 | 158,44 |
| tg128 d=4096 (tok/s) | 140,94 | 131,13 |
| Decode sostenido (tok/s) | 197,30 | 172,67 |
| Consumo (W) | 68,3 | 69,6 |
| Energia (J/tok) | 0,346 | 0,403 |

Medido en un chip Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decode trazado, MTP desactivado, ttnn 0.83.0, tensix-runner ce67aea).

## Requisitos de hardware
- VRAM/hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2). Los pesos están empaquetados como tiles Tensix, no como safetensors estándar para GPU.
- Tamaño en disco: 2,402 GB (bfp4-packed) y 2,758 GB (bfp8-packed); el repo completo ocupa 3,9 GB.
- GPU consumer (NVIDIA/AMD): no ejecutable directamente con los pesos empaquetados; es necesario desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` del repo tensix-bfp-gptq para usar en otro backend.
- Despliegue: `tensix-runner` (commit ce67aea o posterior) para ejecución en Tenstorrent; `ttnn 0.83.0` como runtime.
- Latencia y throughput: ver tabla de benchmarks; decode sostenido de 197,30 tok/s (bfp4) y 172,67 tok/s (bfp8) en un solo chip p300c.
- Opciones alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para el formato empaquetado Tensix; solo tras desempaquetar a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix | 1,7B | 32.768 | Apache 2.0 | Hugging Face | Cuantizado BFP para Tensix; requiere tensix-runner |
| Qwen/Qwen3-1.7B (original) | 1,7B | 32.768 | Apache 2.0 | Hugging Face | Pesos BF16 estándar; ejecutable en GPU/CPU con transformers |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face | Generación anterior; sin modo thinking conmutable |
| Llama 3.2 1B Instruct | 1,2B | 128K | Llama 3.2 Community | Hugging Face | Contexto mayor pero licencia con restricciones de uso |

## Limitaciones y advertencias
- El formato de pesos es específico de Tenstorrent Tensix; no es utilizable directamente en GPUs NVIDIA/AMD ni en backends estándar sin desempaquetar a BF16.
- La variante bfp4 introduce un KL medio de 0,04263 frente a BF16, notablemente mayor que bfp8 (0,0016); para tareas sensibles conviene usar bfp8 o BF16.
- La model card original advierte de repeticiones infinitas si no se ajustan los parámetros de muestreo; recomienda `presence_penalty` de 1,5.
- Riesgo de alucinación inherente a modelos de 1,7B, especialmente en modo non-thinking y en tareas de razonamiento complejo.
- El soporte de idiomas declarado (100+) no está verificado en esta variante cuantizada; la evaluación de KL solo cubrió inglés y coreano.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (NOTICE) y la licencia del modelo base.
- El modelo no incluye capacidades de visión ni audio.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
