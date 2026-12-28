# superbolt-labs/LFM3-1.7B-GGUF

## Resumen

LFM3 1.7B SuperBolt Dynamic GGUF es un conjunto de cuantizaciones GGUF del modelo LiquidAI/LFM3-1.7B, publicado por superbolt-labs el 28 de diciembre de 2026. Se trata de una familia de pesos optimizada para llama.cpp que incluye la "escalera" completa de cuantizaciones (desde Q8_0 hasta IQ2_M), una matriz de importancia de cinco dominios y cabezas de borrador especulativo DSpark en formatos Q8_0 y BF16.

El modelo base es Liquid Foundation Model 3, una arquitectura híbrida de Liquid AI de 1.7B de parámetros orientada a modelos de frontera ligeros (edge). La propuesta de superbolt-labs añade cuantizaciones guiadas por sensibilidad verificadas con divergencia KL exacta en FP64 frente a la referencia BF16, además de decodificación especulativa que alcanza hasta 1,46× de aceleración (89,6 tok/s en DGX Spark GB10).

Es relevante ahora porque la familia LFM3 ha entrado en el ecosistema llama.cpp con soporte para decodificación especulativa nativa y cuantizaciones verificadas de alta fidelidad, lo que permite desplegar modelos de 1.7B con calidad casi equivalente a BF16 (98,22 % de coincidencia Top-1 en Q8_0) en hardware muy modesto, incluido consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida (transformer con 6 capas de atención completa GQA, 13 capas conv/lineales y 5 capas sliding window de 256) |
| Parametros totales | 1,7B (metadatos Hub: 899,013) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | 256K tokens nativos (tope por petición); mayor capacidad total con KV en pool multi-stream |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_M; KV cache en Q8_0/BF16/Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base de Liquid AI) |
| Formato de pesos | GGUF (compatible con llama.cpp); cabezas DSpark en Q8_0 y BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente, LFM3, es híbrida: combina 6 capas de atención completa con GQA, 13 capas convolucionales/lineales y 5 capas de atención con ventana deslizante de 256 tokens. El coste de KV cache es de 6,38 KiB por token en Q8_0 (12,00 KiB en BF16 y 3,38 KiB en Q4_0). Esta mezcla reduce el coste de atención en secuencias largas y mantiene latencia estable a 256K tokens.

El repositorio no documenta el entrenamiento del modelo base (tokens, composición de datos, RLHF/DPO), por lo que estos aspectos no están disponibles. La contribución de superbolt-labs se centra en el proceso de cuantización: matriz de importancia calibrada sobre un conjunto disjunto de cinco dominios, verificación KLD en FP64 frente a BF16 y cuantizaciones "SuperBolt Dynamic" con ficheros GGUF etiquetados como "kld-verified". Se incluyen además cabezas de borrador especulativo DSpark en Q8_0 (340 MiB) y BF16 (633 MiB), que habilitan decodificación especulativa con la opción `-md` de llama-server.

## Capacidades

- Generación de texto y razonamiento en un modelo de 1.7B con ventana de 256K tokens.
- Decodificación especulativa nativa mediante cabezas DSpark incluidas (aceleración medida de hasta 1,46×).
- Soporte de llama.cpp con `--jinja` (plantillas de chat), `-fa` (flash attention), KV cache cuantizado (`-ctk q8_0 -ctv q8_0`) y offload completo a GPU (`-ngl 99`).
- Capacidades multilingües: no documentadas.
- Tool calling, function calling, agentes y multimodal: no documentados en la información proporcionada.
- Thinking mode y otras capacidades especiales: no disponibles.

## Casos de uso

- Despliegue en portátil o máquina de escritorio: los ficheros de 1,44–2,32 GiB caben en GPU de consumo de 4–8 GB y permiten inferencia local con llama.cpp; IQ4_XS (1,74 GiB) o Q4_K_XL (1,82 GiB) son el punto dulce para 8 GB de VRAM.
- Servicio en DGX Spark GB10: la propia model card reporta 86,4 tok/s con Q8_0 y draft DSpark, lo que hace viable servir a varios usuarios concurrentes desde un dispositivo edge.
- Proxy de código o autocompletado en IDE: con 256K de contexto y decodificación especulativa, llama-server con `-md DSpark-Q8_0.gguf` mantiene baja latencia en completados cortos.
- RAG de documentos largos: el tope de 256K por petición y el bajo coste de KV (6,38 KiB/token en Q8_0) permiten indexar y resumir contratos, actas o memorandos con múltiples pasadas sin recortes agresivos.
- Investigación comparativa de cuantizaciones: la matriz de importancia y los ficheros de KLD (`gguf_5domain_kld.json`, `SHA256SUMS.txt`) permiten reproducir evaluaciones de fidelidad entre la cadena SB y la referencia BF16.
- Experimentos de decodificación especulativa: los dos ficheros DSpark (Q8_0 y BF16) son útiles para medir el impacto de cabezas de borrador cuantizadas frente a la versión de precisión completa en el mismo servidor llama.cpp.
- Pruebas de pipelines de inferencia en CI/edge: al no requerir GPU de gama alta, es un buen target para validar orquestadores de modelos, plantillas Jinja y configuraciones de KV cache antes de pasar a modelos mayores.

## Benchmarks y rendimiento

La model card ofrece métricas de fidelidad y velocidad por cuantización en DGX Spark GB10, no benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.):

| GGUF | Tamaño | KLD medio | Top-1% | Base GB10 (tg128) | Spec GB10 (draft-dspark) | KV avail 8G (Q8_0) |
|---|---:|---:|---:|---:|---:|---:|
| SB-Q8_0 | 2,32 GiB | 0,0028 | 98,22 % | 59,2 tok/s | 86,4 tok/s | 4,9G (783K) |
| SB-Q6_K_XL | 2,06 GiB | 0,0049 | 97,48 % | 65,7 tok/s | no disponible | 5,1G (825K) |
| SB-Q5_K_XL | 1,94 GiB | 0,0108 | 96,09 % | 69,7 tok/s | no disponible | 5,3G (844K) |
| SB-Q4_K_XL | 1,82 GiB | 0,0284 | 93,47 % | 73,5 tok/s | 79,3 tok/s | 5,4G (863K) |
| SB-IQ4_XS | 1,74 GiB | 0,0448 | 91,47 % | 77,5 tok/s | 84,8 tok/s | 5,5G (876K) |
| SB-Q3_K_XL | 1,60 GiB | 0,0976 | 87,91 % | 75,0 tok/s | 89,6 tok/s | 5,6G (898K) |
| SB-IQ3_XXS | 1,50 GiB | 0,1997 | 81,88 % | 77,2 tok/s | no disponible | 5,7G (914K) |
| SB-Q2_K_XL | 1,48 GiB | 0,3300 | 77,24 % | 82,5 tok/s | no disponible | 5,7G (918K) |
| SB-IQ2_M | 1,44 GiB | 0,3353 | 76,94 % | 75,2 tok/s | no disponible | 5,8G (924K) |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible. La columna GB10 Prefill (`pp2048`) aparece sin valores.

## Requisitos de hardware

- VRAM para inferencia: 1,44–2,32 GiB solo para pesos; añadiendo KV en Q8_0 (6,38 KiB/token) y overhead de flash attention.
- GPU recomendadas: DGX Spark GB10 (datos reales reportados), cualquier GPU con ≥8 GB para Q4_K_XL con contexto medio; ≥4 GB para IQ2_M/IQ3_XXS con contexto corto.
- Cabe en GPU de consumo: sí; RTX 3060/4060 (8-12 GB) para Q4_K_XL–Q8_0 con contexto hasta ~128K dependiendo de la reserva; RTX 4090 sobrada para toda la escalera.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama, LM Studio (por compatibilidad GGUF); vLLM y TGI no están documentados para este repositorio.
- Throughput medido en GB10: 59,2 tok/s (Q8_0) a 82,5 tok/s (Q2_K_XL) en generación base; con decodificación especulativa DSpark hasta 89,6 tok/s (Q3_K_XL) y 86,4 tok/s (Q8_0).
- Latencia de prefill (`pp2048`) no reportada; el KV cache disponible con Q8_0 varía de 4,9 GB (783K tokens) en 8 GB a 20,2 GB (3,32M tokens) en 24 GB.
- Contexto nativo limitado a 256K por petición; los totales mayores que aparecen en la tabla corresponden a capacidad agregada de KV entre flujos concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Qualidad / velocidad |
|---|---|---:|---|---|---|
| LFM3 1.7B SuperBolt GGUF | 1,7B | 256K | other (hereda la del base) | Hugging Face, llama.cpp | KLD Q8_0 = 0,0028; 86,4 tok/s con DSpark en GB10 |
| LiquidAI/LFM3-1.7B (BF16 original) | 1,7B | 256K | other | Hugging Face | Referencia; sin cuantizar, mayor peso y menor throughput en llama.cpp |
| Qwen2.5-1.5B-Instruct GGUF (referencia de categoría) | 1,5B | 32K | Apache 2.0 | Hugging Face, llama.cpp, Ollama | No comparable en esta ficha (sin datos en la fuente) |
| Llama 3.2 1B Instruct GGUF | 1B | 128K | Llama 3.2 Community | Hugging Face, llama.cpp, Ollama | No comparable en esta ficha |

La comparativa solo puede apoyarse en el propio repositorio, porque la model card no cita benchmarks frente a modelos competidores.

## Limitaciones y advertencias

- Licencia `other` heredada de Liquid AI: revisar los términos de LiquidAI/LFM3-1.7B antes de uso comercial en producción; no se detallan restricciones en la información proporcionada.
- No hay idiomas documentados ni evaluación multilingüe publicada.
- No se han publicado resultados de task benchmarks: MMLU, HumanEval y GSM8K no están disponibles, lo que impide afirmar calidad absoluta del modelo base.
- Las métricas de fidelidad KLD y Top-1 % miden proximidad respecto a BF16 del mismo modelo, no calidad intrínseca: una cuantización con KLD bajo no garantiza mejor rendimiento que otra familia de modelos.
- El repositorio aparece con 0 descargas y 0 likes y tamaño 0,0 GB en el momento de la consulta; verificar los `SHA256SUMS.txt` antes de confiar en los binarios.
- El contexto nativo por petición es de 256K; los totales de la columna "KV avail" indican capacidad agregada entre streams concurrentes, no contexto real por petición, y no deben interpretarse como ventana efectiva de 3M tokens.
- Las cabezas DSpark se distribuyen como archivos separados; sin ellas no se activa la aceleración especulativa y el rendimiento cae significativamente (59,2 tok/s vs 86,4 tok/s en Q8_0 en GB10).
- La cuantización IQ2_M e IQ2_K_XL pierden fidelidad notoria (KLD 0,33; Top-1 ~77 %), por lo que no se recomiendan para tareas sensibles a errores.
- Riesgo de alucinación no evaluado; como cualquier modelo de 1.7B, conviene validar salidas en código o tareas factuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbolt-labs/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Colección SuperBolt Labs LFM3 1.7B: https://huggingface.co/collections/superbolt-labs/lfm3-17b-6b32c48ca44a25c7f9ff8119
- Repositorio de recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Recursos embebidos en la model card: `https://huggingface.co/superbolt-labs/LFM3-1.7B-GGUF/resolve/main/assets/overview_light.png`, `quality_frontier_light.png`, `speed_throughput_light.png` (y versiones `_dark.png`)
