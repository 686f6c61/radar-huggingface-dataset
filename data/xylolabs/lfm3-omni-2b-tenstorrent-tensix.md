# Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix

## Resumen

LFM3-Omni-2B-Tenstorrent-Tensix es una exportación cuantizada en formato BFP8 (bfloat8_b) del decodificador de texto de 24 capas de LiquidAI/LFM3-Omni-2B, empaquetada en teselas nativas de 32x32 para los aceleradores Tenstorrent Blackhole y Wormhole. El proyecto lo mantiene Xylolabs como contribución comunitaria independiente, sin afiliación con Tenstorrent Inc., y su objetivo es permitir la ejecución del modelo base sobre hardware Tensix con un formato numérico nativo del chip (BFP8) en lugar de recurrir a cuantizaciones genéricas como Q4_K_M.

El artefacto publicado ocupa 2,083 GB en disco y promedia 9,64 bits por peso contando todos los pesos liberados, incluida la matriz de embeddings, que permanece en BF16 junto con las capas de normalización. Solo se incluye el decodificador de texto: los módulos de audio, imagen y voz del modelo Omni original no forman parte de esta exportación y requieren el checkpoint upstream. La fidelidad respecto al modelo BF16 es alta: KL media de 0,000715, 98,6 % de coincidencia en top-1 y 28/40 respuestas correctas en un conjunto de evaluación de 40 elementos, idéntico al resultado del BF16.

Su relevancia radica en que demuestra una ruta de despliegue de un modelo multimodal de 2B sobre silicio no-GPU con métricas de rendimiento publicadas y verificables: 7.936 tok/s en prefill (pp512) y 77,50-78,89 tok/s en decodificación con contexto de 4.096 tokens sobre un único chip Blackhole p300c, con 0,574 J/token en decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decodificador de texto de 24 capas); el modelo base Omni incluye módulos adicionales de audio, imagen y voz no incluidos en esta exportación |
| Parametros totales | 2B (heredados de LiquidAI/LFM3-Omni-2B; el recuento exacto de parámetros del decodificador no está detallado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; se han medido decodificaciones con contexto de 4.096 tokens (d4096) |
| Tipos de cuantizacion | BFP8 (bfloat8_b) en teselas nativas 32x32; embeddings y normalizaciones en BF16; 9,64 bits por peso en promedio |
| Idiomas soportados | 25 idiomas: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada sin cambios del modelo upstream |
| Formato de pesos | safetensors, empaquetados en teselas 32x32 para Blackhole y Wormhole; carpeta `bfp8/` de 2,083 GB |

## Arquitectura y entrenamiento

El artefacto es una cuantización post-entrenamiento del decodificador de texto de LFM3-Omni-2B, un transformer denso de 24 capas. La cuantización emplea BFP8 (bfloat8_b), un formato de bloque con exponente compartido que es nativo en los núcleos Tensix de Tenstorrent, y reorganiza los pesos en teselas de 32x32 para que coincidan con la disposición de memoria y el flujo de datos de los chips Blackhole y Wormhole. Las matrices de embeddings y las capas de normalización se mantienen en BF16 para preservar la precisión en los puntos más sensibles del modelo.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada; esa información corresponde a la model card de LiquidAI/LFM3-Omni-2B, no incluida aquí. La innovación técnica destacable de esta exportación es la combinación de cuantización BFP8 con empaquetado en teselas y kernels específicos para Tensix (`tensix-kernels`), que permite ejecutar el modelo con `tensix-runner` sobre `transformers >= 5.25.0` con una degradación de precisión mínima (KL de 0,000715 frente a BF16).

## Capacidades

- Generación de texto en 25 idiomas, incluidos español, inglés, árabe, chino, japonés, coreano, hindi y varios idiomas europeos.
- Razonamiento y respuesta a preguntas de propósito general, con calidad prácticamente idéntica al modelo BF16 en la evaluación publicada (28/40 respuestas correctas en ambos casos).
- Decodificación de secuencias largas: se han medido 77,50 tok/s con contexto de 4.096 tokens, lo que indica soporte estable de contextos medios.
- Ejecución en hardware Tenstorrent Tensix (Blackhole p300c y Wormhole) mediante `tensix-runner`, con trazas y kernels optimizados (`--trace --kernels`).
- Capacidades multimodales (audio, imagen, voz): no disponibles en esta exportación; requieren el checkpoint upstream LiquidAI/LFM3-Omni-2B.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia de bajo consumo en aceleradores Tenstorrent: el modelo está diseñado para ejecutarse en un único chip Blackhole p300c con 47,3 W en decodificación y 0,574 J/token, lo que lo hace adecuado para despliegues en edge o en servidores con presupuesto energético restringido donde no hay GPU.
- Evaluación y benchmarking de cuantizaciones BFP8: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con comparativas frente a Q4_K_M y BF16, por lo que sirve como referencia para investigar el impacto de la cuantización nativa de Tensix en la calidad del modelo.
- Generación de texto multilingüe en producción: con 25 idiomas soportados y una fidelidad del 98,6 % en top-1 respecto a BF16, es apto para tareas de generación, resumen y traducción en entornos con hardware Tensix.
- Procesamiento de documentos con contexto medio: los 77,50 tok/s a 4.096 tokens permiten tareas de resumen y extracción de información sobre documentos de varios miles de tokens con latencia interactiva.
- Prototipado de pipelines de IA sobre hardware no-GPU: la integración con `tensix-runner` y `transformers >= 5.25.0` facilita probar flujos de inferencia en Blackhole/Wormhole antes de llevarlos a producción.
- Investigación en eficiencia energética de LLM: las métricas publicadas de vatios y julios por token, integradas desde `hwmon` de TT-KMD, permiten estudios reproducibles de coste energético por token en silicio Tensix.
- Chatbots y asistentes de dominio general en inglés y español: el modelo base de 2B es suficiente para conversaciones multi-turno sencillas, siempre que no se requieran capacidades multimodales.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (QuietBox 2), batch 1, decodificación trazada, `--kernels`, relojes de fábrica, `ttnn 0.83.0`, media de 3 ejecuciones:

| Metrica | Valor |
|---|---|
| pp512 (tok/s) | 7.936 |
| tg128 d0 (tok/s) | 78,89 |
| tg128 d4096 (tok/s) | 77,50 |
| Steady (tok/s) | 82,33 |
| Potencia en decodificacion (W) | 47,3 |
| Energia por token (J/token) | 0,574 |
| Greedy-32 | 31+1/32 |

Calidad de la cuantización frente a BF16:

| Metrica | Valor |
|---|---|
| KL media a BF16 | 0,000715 |
| Coincidencia top-1 | 98,6 % |
| Respuestas correctas (40 items) | 28/40 (BF16: 28/40) |
| Bits por peso | 9,64 |
| Tamano en disco | 2,083 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en memoria del chip Tensix, no en VRAM de GPU. El artefacto ocupa 2,083 GB en disco.
- GPU recomendadas: ninguna; el formato BFP8 en teselas 32x32 está pensado para Tenstorrent Blackhole (p300c) y Wormhole.
- Cabe en consumer GPU: no es el objetivo de esta exportación; para GPU convencional habría que usar el checkpoint upstream LiquidAI/LFM3-Omni-2B en otro formato.
- Opciones de despliegue: `tensix-runner` (requiere `transformers >= 5.25.0`) sobre Tenstorrent Blackhole/Wormhole; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 7.936 tok/s en prefill (pp512), 78,89 tok/s en decodificación con contexto corto (d0), 77,50 tok/s con contexto de 4.096 tokens (d4096) y 82,33 tok/s en régimen estable, todo sobre un único chip Blackhole p300c.
- Consumo: 47,3 W en decodificación, 0,574 J/token, medido sobre `pp32 + tg512` (1.536 tokens) con integración desde `hwmon` de TT-KMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix | 2B (decodificador de 24 capas) | No disponible (medido a 4.096) | BFP8 en teselas 32x32 para Blackhole/Wormhole | LFM Open License v1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM3-Omni-2B (upstream) | 2B, multimodal (texto, audio, imagen, voz) | No disponible | BF16, checkpoint completo | LFM Open License v1.0 | Hugging Face |
| Cuantizacion Q4_K_M del mismo modelo | 2B | No disponible | GGUF para CPU/GPU | LFM Open License v1.0 | Referenciada en `BENCHMARKS.md` del repo |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos de 2B de otras familias) no está disponible en la información proporcionada. Frente al upstream, esta exportación sacrifica los módulos multimodales y la portabilidad a GPU a cambio de un formato nativo para Tensix con fidelidad casi idéntica al BF16.

## Limitaciones y advertencias

- Solo incluye el decodificador de texto: las capacidades de audio, imagen y voz del modelo Omni original no están disponibles; para usarlas hay que cargar el checkpoint upstream.
- Hardware restringido: el formato BFP8 en teselas 32x32 está acoplado a Tenstorrent Blackhole y Wormhole; no es portable a GPU ni a CPU sin reconvertir los pesos.
- Dependencias específicas: requiere `transformers >= 5.25.0` y `tensix-runner`; no se documenta compatibilidad con otros runtimes.
- Licencia LFM Open License v1.0: es una licencia "other" con términos propios; antes de uso comercial conviene revisar `LICENSE` y `NOTICE` del repositorio, ya que no es una licencia permisiva estándar.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual ni de tasas de alucinación en la información disponible; el modelo base es de 2B parámetros, por lo que cabe esperar limitaciones propias de ese tamaño.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Longitud de contexto: no se especifica la ventana máxima oficial; las mediciones publicadas llegan a 4.096 tokens, pero no se garantiza estabilidad más allá.
- Proyecto comunitario: no está afiliado ni respaldado por Tenstorrent Inc.; el soporte y las actualizaciones dependen de Xylolabs.
- Estado de adopción: 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Idiomas: aunque se listan 25 idiomas, no hay evaluación por idioma publicada; el rendimiento en idiomas distintos del inglés no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Carpeta de pesos BFP8: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix/tree/main/bfp8
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Accuracy por tamano: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix/blob/main/NOTICE
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/talk
- arXiv referenciado en tags: arxiv:2612.00514
