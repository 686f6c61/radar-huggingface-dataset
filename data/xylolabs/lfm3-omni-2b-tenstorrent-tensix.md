# Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix

## Resumen

LFM3-Omni-2B-Tenstorrent-Tensix es una exportación cuantizada del decodificador de texto de 24 capas del modelo LiquidAI/LFM3-Omni-2B, publicada por Xylolabs para su ejecución nativa sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). No es un modelo nuevo, sino un empaquetado en formato BFP8 (bloque de punto flotante de 8 bits) dispuesto en mosaicos nativos de 32x32 que permite ejecutar inferencia local sobre hardware Tensix mediante el ecosistema tensix-runner/tensix-kernels.

El problema que resuelve es la falta de soporte de primera clase para los aceleradores Tensix en el ecosistema habitual de modelos de lenguaje: en lugar de portar un modelo generalista a mano, se ofrece un checkpoint ya cuantizado y empaquetado, con métricas de fidelidad frente al original en BF16 (KL medio de 0,000715 y 98,6 % de coincidencia top-1), además de un procedimiento de arranque reproducible.

Es relevante ahora por dos motivos: el hardware Tenstorrent está ganando tracción en despliegues de inferencia de bajo consumo y esta ficha documenta uno de los primeros exportes públicos de la familia LFM3 Omni para esa plataforma, junto con cifras medidas de rendimiento y consumo (78,89 tok/s en decodificación sobre un solo Blackhole p300c, con 0,574 J/token). Hay que subrayar que solo el decodificador de texto está incluido: los módulos de audio, imagen y voz requieren el checkpoint original de LiquidAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 24 capas (decodificador de texto del modelo omni LFM3), cuantizado y empaquetado en mosaicos Tensix de 32x32 |
| Parámetros totales | 2B (según el identificador del modelo base; el recuento exacto de pesos liberados no se detalla) |
| Parámetros activos | No disponible (no consta que sea un modelo MoE) |
| Longitud de contexto | No disponible (los benchmarks miden profundidad de decodificación hasta 4096 tokens; la longitud máxima no se especifica) |
| Tipos de cuantización | BFP8 (bfloat8_b, formato Block Floating Point de 8 bits de Tenstorrent); embeddings de tokens y capas de normalización permanecen en BF16 |
| Idiomas soportados | 24 idiomas: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr |
| Licencia | LFM Open License v1.0 (heredada sin cambios del modelo base; campo `license: other`) |
| Formato de pesos | safetensors empaquetados en BFP8 (carpeta `bfp8/`), 2,083 GB |

## Arquitectura y entrenamiento

El checkpoint es una conversión de precisión del decodificador de texto de LFM3-Omni-2B: 24 capas transformadas a BFP8 y dispuestas en mosaicos 32x32 nativos de Tensix, de modo que el acelerador puede consumirlos sin reempaquetado en tiempo de ejecución. Las capas de embedding y normalización se mantienen en BF16 para preservar la calidad numérica en los puntos más sensibles. La conversión no altera la arquitectura subyacente del modelo base, cuyos detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están documentados en la información disponible.

La innovación técnica destacable de este exporte es la cuantización BFP8 asistida por GPTQ (según la referencia al repositorio tensix-bfp-gptq) combinada con empaquetado nativo de tensores para Blackhole y Wormhole. Los kernels de ejecución se distribuyen por separado en el repositorio tensix-kernels (versión v0.3.0 citada) y requieren `transformers >= 5.25.0` y el runner tensix-runner. No se documentan técnicas como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva con el decodificador de 24 capas del modelo base LFM3-Omni-2B.
- Razonamiento y generación de código: capacidades heredadas del modelo base, no verificadas con benchmarks en esta publicación.
- Multilingüismo amplio: 24 idiomas declarados, incluidos español, inglés, árabe, chino, japonés, coreano, hindi, ruso y tailandés.
- Ejecución nativa en hardware Tenstorrent Tensix (Blackhole y Wormhole) con trazas de decodificación (`--trace`) soportadas por tensix-runner.
- Compatibilidad con el flujo de descarga de Hugging Face (`hf download`) y ejecución mediante `tensix-runner run`.
- Capacidades omni (audio, imagen y voz) NO incluidas: los módulos correspondientes requieren el checkpoint original de LiquidAI/LFM3-Omni-2B.
- Tool calling, uso de agentes y modos de razonamiento extendido: no disponibles como funcionalidad documentada en esta exporte (el pipeline declarado es únicamente text-generation).

## Casos de uso

- Investigación en aceleradores Tenstorrent: validación de la pila tensix-runner/tensix-kernels con un modelo de 2B; sirve para medir fidelidad de los kernels frente a la referencia BF16 con las métricas KL y coincidencia top-1 publicadas.
- Despliegue de inferencia de bajo consumo: el exporte permite servir un modelo de 2B en un único chip Blackhole p300c con 47,3 W de consumo en decodificación y 0,574 J/token, útil en entornos con límite térmico o de potencia.
- Pruebas de cuantización BFP8 en pipelines propios: el repo incluye BENCHMARKS.md y accuracy-by-size.csv para comparar BFP8 con referencias Q4_K_M, lo que facilita evaluar el impacto de la cuantización en una tarea concreta.
- Prototipado de asistentes multilingües: los 24 idiomas declarados permiten experimentar con generación de texto en producción en idiomas europeos y asiáticos sobre hardware Tensix, aunque sin capacidades multimodales.
- Benchmarking de hardware en laboratorio: las cifras pp512 (7.936 tok/s) y tg128 (78,89 tok/s) con greedy-32 = 31+1/32 sirven como línea base reproducible para comparar chip, relojes o versiones de kernel.
- Educación y demostraciones técnicas: el flujo "Slowstart for humans" (descarga, clon de kernels y ejecución con un solo comando) es adecuado para talleres sobre aceleradores alternativos a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de fidelidad frente al modelo BF16 y de rendimiento en hardware:

| Métrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,000715 |
| Coincidencia top-1 | 98,6 % |
| Tamaño empaquetado (bfp8) | 2,083 GB |
| pp512 (prefill, 1 chip Blackhole p300c) | 7.936 tok/s |
| tg128, profundidad 0 | 78,89 tok/s |
| tg128, profundidad 4096 | 77,50 tok/s |
| Velocidad sostenida ("Steady") | 82,33 tok/s |
| Consumo en decodificación (pp32 + tg512, 1.536 tokens) | 47,3 W |
| Energía por token | 0,574 J/token |
| Greedy-32 | 31+1/32 |

Condiciones de medida: un chip Tenstorrent Blackhole p300c, batch 1, decodificación trazada simple con `--kernels`, relojes de fábrica, ttNN 0.83.0, tensix-runner y tensix-kernels con código fuente de 2026-12-17, media de 3 ejecuciones.

## Requisitos de hardware

- VRAM/HBM: el exporte ocupa 2,083 GB empaquetados; el modelo requiere un chip Tenstorrent con capacidad para tensores 32x32 (no se documenta el consumo de memoria adicional por buffers de ejecución).
- GPU/accelerador recomendado: Tenstorrent Blackhole p300c (medido) o Wormhole (soportado por el empaquetado). No es ejecutable en GPU NVIDIA/AMD por el empaquetado específico Tensix.
- GPU de consumo: no aplicable; el formato BFP8 en mosaicos Tensix no es portable directamente a CUDA/ROCm.
- Opciones de despliegue: tensix-runner v0.3.0 con tensix-kernels, ttNN 0.83.0 y `transformers >= 5.25.0`. No consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 78,89 tok/s en decodificación a profundidad 0 y 77,50 tok/s a 4096 tokens; 7.936 tok/s en prefill de 512 tokens; 47,3 W en decodificación.
- Flujo mínimo de arranque: `hf download`, `git clone` de tensix-kernels y `tensix-runner run LFM3-Omni-2B-Tenstorrent-Tensix/bfp8 --trace "..." --kernels tensix-kernels`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/hardware | Licencia | Rendimiento/Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix | 2B (decodificador de texto) | No disponible | BFP8 en mosaicos 32x32, Tenstorrent Blackhole/Wormhole | LFM 1.0 | 78,89 tok/s en Blackhole p300c; 0 descargas y 0 likes en HF |
| LiquidAI/LFM3-Omni-2B | 2B (omni, incluye audio/imagen/voz) | No disponible | BF16/original; GPU convencional | LFM 1.0 | Modelo base de referencia; mismo estado de licencia |
| Alternativas de 2B en cuantización GGUF (Q4_K_M) | No disponible | No disponible | GGUF; CPU/GPU híbrida | Variable | Se citan como referencia comparativa en accuracy-by-size.csv, sin cifras detalladas aquí |
| Alternativas para Tenstorrent Tensix | No disponible | No disponible | Tensix nativo | No disponible | No se identifican en la información proporcionada |

## Limitaciones y advertencias

- El exporte solo incluye el decodificador de texto; los módulos de audio, imagen y voz no están presentes y obligan a acudir al checkpoint original de LiquidAI, por lo que no es realmente un modelo "omni" en uso.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de calidad de generación para esta cuantización; las métricas publicadas solo miden fidelidad frente a BF16.
- La cuantización BFP8 introduce una pérdida no nula (KL de 0,000715, coincidencia top-1 del 98,6 %): el 1,4 % de divergencia top-1 puede manifestarse en respuestas divergentes en tareas de código o razonamiento.
- El contexto máximo del modelo base no se documenta en esta ficha; las mediciones solo prueban profundidades de hasta 4096 tokens.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE y NOTICE antes de producción.
- La ejecución está ligada al ecosistema tabsix-runner/tensix-kernels y a versiones concretas (transformers >= 5.25.0, ttNN 0.83.0); cambios de versión pueden romper el flujo.
- El proyecto es comunitario y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- El modelo no declara soporte de tool calling ni de agentes, lo que limita su uso en pipelines de orquestación sin capa adicional.
- Con 0 descargas y 0 likes en el momento de la ficha, es una publicación reciente y poco validada por la comunidad (creada el 2026-12-10).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/lfm3-omni-2b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels (rama v0.3.0)
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia y aviso: LICENSE y NOTICE en el repositorio de Hugging Face
- Paper citado en tags: arXiv:2612.00514
- API de Liquid AI: https://console.liquid.ai/dashboard
- Playground de Liquid AI: https://playground.liquid.ai/talk
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
