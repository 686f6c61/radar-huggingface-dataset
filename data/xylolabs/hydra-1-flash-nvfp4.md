# Xylolabs/hydra-1-flash-NVFP4

## Resumen

Hydra 1 Flash NVFP4 es la cuantización en NVFP4 (formato de 4 bits E2M1 con escalas de bloque FP8) del modelo Perplexity Hydra 1 Flash, publicada por Xylolabs sobre el checkpoint upstream `0932da0b0130`. El modelo base es un MoE de 321B parámetros con 288 expertos por capa y 8 activos por token, post-entrenado desde GLM-5.3-Flash mediante RL asíncrono a gran escala para investigación web en modo agente único y multi-agente. La cuantización reduce el release FP8 upstream de 328,37 GB a 204,43 GB repartidos en 48 shards de safetensors.

La relevancia de esta build es de tipo práctico: permite servir un modelo de 321B en hardware Blackwell (DGX Spark, B200) con pesos de 4 bits en los bloques MLP densos (capas 0 a 2) y en todos los expertos MoE enrutados (capas 3 a 44), manteniendo en BF16 el tower de visión, embeddings, `lm_head`, atención, expertos compartidos, routers, layer norms y los pesos MTP de la capa 45. La model card advierte de un problema conocido: algunas capas se guardaron con escalas separadas que vLLM fusiona, lo que provoca pérdida de precisión en ese runtime; hasta que se publique una build corregida, el autor recomienda usar el checkpoint original o los ficheros GGUF.

Se distribuye bajo licencia MIT, con atribución en el fichero NOTICE, y conserva la compatibilidad de pipeline `image-text-to-text` del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (288 expertos por capa, 8 activos por token), con tower de visión y pesos MTP en la capa 45; derivado de GLM-5.3-Flash |
| Parametros totales | 321B (modelo base upstream) |
| Parametros activos | 8 de 288 expertos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt `group_size=16`), 4 bits E2M1 con escalas de bloque FP8 E4M3 y escalas de entrada calibradas; etiqueta 8-bit en los metadatos; variantes W4A16_NVFP4 y W4A4_NVFP4 evaluadas |
| Idiomas soportados | no disponible (evaluaciones parciales en inglés y coreano) |
| Licencia | MIT, con atribución en NOTICE |
| Formato de pesos | safetensors (48 shards, 204,43 GB en el repo; 204,5 GB de tamaño total); variantes GGUF y MLX 8/6/4/3-bit publicadas por separado |

## Arquitectura y entrenamiento

El modelo base es un MoE de 321B parámetros construido sobre GLM-5.3-Flash, con 288 expertos por capa y 8 activos por token. El post-entrenamiento consistió en RL puro sobre LoRA de rango 32 con CISPO y centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y modelado de latencia en camino crítico junto con costes de herramientas; no hubo supervisión sobre los mensajes entre agentes. El entrenamiento consumió aproximadamente 212B tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 días. Los pares del sistema comparten los mismos pesos de política, ejecutan búsquedas web y código en un sandbox de JavaScript y se coordinan de forma asíncrona mediante un tablón de mensajes compartido.

La build NVFP4 de Xylolabs no altera la arquitectura: cuantiza a 4 bits E2M1 con `group_size=16`, escalas de bloque FP8 E4M3 y escalas de entrada calibradas los bloques MLP densos de las capas 0 a 2 y todos los expertos MoE enrutados de las capas 3 a 44 (288 expertos por capa). Quedan en BF16 el tower de visión, los token embeddings, `lm_head`, los bloques de atención, los expertos compartidos, los routers, las layer norms y los pesos MTP de la capa 45. La evaluación de la cuantización se hizo en una NVIDIA DGX Spark contra el checkpoint FP8 upstream de-cuantizado a BF16, sobre WikiText-2, transcripciones de chat formateadas y texto inglés/coreano held-out con ventanas de 512 tokens.

## Capacidades

- Generación de texto, razonamiento y código dentro de flujos de investigación web.
- Modalidad de entrada imagen-texto a texto (pipeline `image-text-to-text`, tower de visión conservado en BF16).
- Investigación web agente: ejecución de búsquedas y de código en un sandbox de JavaScript.
- Coordinación multi-agente asíncrona entre pares que comparten pesos de política y se comunican por un tablón de mensajes compartido (K=1, K=4 evaluados; generalización zero-shot a K=8 y K=16).
- Modos de esfuerzo de razonamiento (`low`, `high`, `max`) heredados del entrenamiento de esfuerzo mixto.
- Soporte de tool calling y function calling: no se detalla en la información disponible, aunque el entrenamiento con modelado de costes de herramientas y la ejecución en sandbox implican uso de herramientas.
- Capacidades multilingües: no disponibles más allá de las evaluaciones en inglés y coreano.
- Etiquetas think: la model card no las menciona.

## Casos de uso

- Investigación legal asistida: el modelo alcanza el 55,77% en Legal Research Bench v2 de Vals AI a 0,09 USD por tarea, frente al 47,60% a 0,23 USD de GLM-5.3-Flash, lo que lo hace apto para recuperación y síntesis de jurisprudencia con coste controlado.
- Análisis financiero agente: en Finance Agent v2.1 obtiene 63,52% a 0,06 USD frente a 60,59% a 0,07 USD del base, adecuado para pipelines que consultan datos de mercado y redactan informes con herramientas.
- Investigación web multi-agente: escalar de 1 a 4 pares a esfuerzo `high` eleva la recompensa media en WANDR de 65,5% a 80,6% y reduce la latencia modelada de 97 a 69,3 minutos, útil para tareas de research que se benefician de paralelismo.
- Automatización de navegación y extracción de datos: el entrenamiento en sandbox de JavaScript permite ejecutar scripts de scraping y validación dentro del propio bucle del agente.
- Evaluación comparativa de cuantizaciones: la build publica curvas de KL y de acuerdo top-1 frente al BF16 de referencia, útil para equipos que deciden entre W4A16 y W4A4 antes de desplegar.
- Despliegue en hardware Blackwell con VRAM limitada: al reducir el checkpoint de 328,37 a 204,43 GB, permite cargar el modelo en nodos DGX Spark o B200 donde la versión FP8 no entra.
- Asistentes con entrada de imagen: el tower de visión en BF16 permite consultas sobre capturas o documentos escaneados sin cuantizar la parte visual.

## Benchmarks y rendimiento

Evaluación de la cuantización en NVIDIA DGX Spark contra el checkpoint FP8 upstream de-cuantizado a BF16 (ventanas de 512 tokens):

| Variante | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 204,43 GB | 0,071948 | 0,270599 | 0,055372 | 0,132640 | 91,39% | 91,50% | 6/7 |
| Xylolabs W4A4_NVFP4 | 204,43 GB | 0,123862 | 0,376254 | 0,087802 | 0,195973 | 88,47% | 89,27% | 7/7 |

Resultados del modelo base citados en la model card upstream:

| Benchmark | Resultado |
|---|---|
| WANDR, agente único K=1, esfuerzo alto | 65,5% de recompensa media; mejora de más de 35 puntos sobre GLM-5.3-Flash a esfuerzo equivalente; supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea |
| WANDR, K=4, esfuerzo alto | 80,6% de recompensa media; latencia modelada de 69,3 minutos frente a 97 con K=1 |
| Vals AI Legal Research Bench v2 | 55,77% a 0,09 USD; #1 entre modelos open-weight a 16 de diciembre de 2026 |
| Vals AI Finance Agent v2.1 | 63,52% a 0,06 USD (base GLM-5.3-Flash: 60,59% a 0,07 USD) |
| MMLU, HumanEval, GSM8K | no disponible |

## Requisitos de hardware

- El checkpoint ocupa 204,43 GB en safetensors (48 shards); es el mínimo de almacenamiento y de memoria para cargar pesos en NVFP4.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint, se necesita al menos ~205 GB de memoria de dispositivo para pesos, más KV cache y activaciones. El modelo base se entrenó en NVIDIA GB300 y la cuantización se evaluó en DGX Spark.
- GPU recomendadas: NVIDIA GB300/B300, B200 o DGX Spark, únicas familias con soporte de NVFP4; no cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en A100/H100 sin dividir el modelo entre muchas unidades.
- Cabe en consumer GPU: no.
- Opciones de despliegue: transformers (`library_name: transformers`, `endpoints_compatible`); el autor advierte de que vLLM pierde precisión con esta build por escalas separadas que el runtime fusiona, y recomienda el checkpoint original o los GGUF de Xylolabs mientras se publica una build corregida.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/hydra-1-flash-NVFP4 | 321B totales, 8/288 expertos activos | no disponible | Mean KL 0,1326 (W4A16) y 0,1960 (W4A4) frente al BF16 de referencia | MIT | Hugging Face, 190 descargas, creado 2026-12-17 |
| perplexity-ai/hydra-1-flash (FP8 upstream) | 321B totales, 8/288 activos | no disponible | Referencia de cuantización; 328,37 GB | MIT | Hugging Face |
| zai-org/GLM-5.3-Flash (base) | 321B totales, 8/288 activos | no disponible | WANDR K=1 con esfuerzo equivalente: más de 35 puntos por debajo de Hydra; Legal Research Bench v2 47,60% a 0,23 USD | no disponible | Hugging Face |
| Xylolabs/hydra-1-flash-GGUF | 321B totales | no disponible | Alternativa recomendada por el autor para vLLM con menor pérdida | MIT | Hugging Face |

Frente al resto de alternativas de la familia, la diferencia de esta build es el formato NVFP4 para hardware Blackwell; no se dispone de comparativas con otros modelos de 300B fuera de la familia.

## Limitaciones y advertencias

- Pérdida de precisión conocida en vLLM: las escalas separadas de algunas capas se fusionan en ese runtime; el autor recomienda esperar a la build corregida o usar el checkpoint original o los GGUF.
- La cuantización introduce divergencia frente al BF16 de referencia: Mean KL de 0,1326 en W4A16 y 0,1960 en W4A4, con acuerdo top-1 de 91,39%/91,50% y 88,47%/89,27% respectivamente.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados son de recompensa en tareas de investigación, no de fidelidad factual.
- Idiomas soportados sin declarar: no hay cobertura documentada fuera de inglés y coreano en las evaluaciones.
- Longitud de contexto y capacidades de ventana larga sin datos.
- Licencia MIT con obligación de atribución según NOTICE; el modelo base también es MIT, por lo que no hay restricciones comerciales adicionales documentadas.
- El modelo está orientado a flujos agente y multi-agente con herramientas; fuera de ese escenario no se documentan capacidades conversacionales genéricas.
- Descargas muy bajas y repositorio reciente (creado el 17 de diciembre de 2026, actualizado el 22): el ecosistema de soporte (vLLM, TGI) está en evolución.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo de origen: https://huggingface.co/zai-org/GLM-5.3-Flash
- GGUF de Xylolabs: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- MLX 8-bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- MLX 4-bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- MLX 3-bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Vals AI Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Vals AI Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
- Benchmarks de la cuantización: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4/blob/main/BENCHMARKS.md
- Datos de precisión por tamaño: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4/blob/main/accuracy-by-size.csv
- Repo de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
