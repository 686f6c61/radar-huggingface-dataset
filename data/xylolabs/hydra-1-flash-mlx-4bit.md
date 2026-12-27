# Xylolabs/hydra-1-flash-MLX-4bit

## Resumen
hydra-1-flash-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo multimodal de Perplexity, `perplexity-ai/hydra-1-flash`, publicada por Xylolabs el 17 de diciembre de 2026. El modelo base es un MoE de 321B parámetros post-entrenado con refuerzo a gran escala desde GLM-5.3-Flash para investigación web en entornos monoagente y multiagente. Esta variante reduce el checkpoint FP8 original de 328,37 GB a 182,03 GB distribuidos en 47 shards safetensors, manteniendo el layout nativo `glm5_next` de `mlx-vlm`.

La relevancia de esta ficha radica en que hace viable la ejecución local en Apple Silicon de un modelo de 321B parámetros que de otro modo requeriría infraestructura de datacenter. La cuantización es mixta: los expertos MoE enrutados usan 4-bit afín (`group_size=64`), mientras que embeddings, `lm_head`, bloques de atención, expertos compartidos y capas densas 0 a 2 se conservan en 8-bit; el vision tower, norms, hyper-connections y routers permanecen en BF16/F32.

El modelo resuelve tareas de razonamiento multimodal imagen-texto con énfasis en agentes de investigación que coordinan búsquedas web, ejecución de código en sandbox JavaScript y comunicación asíncrona entre pares mediante un tablero de mensajes compartido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (base: GLM-5.3-Flash), layout `glm5_next` en MLX |
| Parámetros totales | 321B (modelo base); recuento de parámetros de esta cuantización sin verificar |
| Parámetros activos | 8 de 288 expertos por token |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit afín (`group_size=64`) en expertos MoE enrutados; 8-bit en embeddings, `lm_head`, atención, expertos compartidos y capas densas 0-2; BF16/F32 en vision tower, norms, hyper-connections y routers |
| Idiomas soportados | No disponible (evaluación del autor incluye inglés y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (47 shards, 182,03 GB), librería `mlx` |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 321B parámetros totales y 8 de 288 expertos activos por token, derivado de `zai-org/GLM-5.3-Flash`. Incluye un vision tower en BF16 para entrada de imágenes y hyper-connections como mecanismo de innovación arquitectónica. El checkpoint upstream se distribuye como pesos FP8-GPTQ fusionados.

El post-entrenamiento es exclusivamente RL (sin supervisión sobre mensajes inter-agente): LoRA de rango 32, CISPO con top-k score centering, entrenamiento de esfuerzo mixto y shaping de latencia de camino crítico y coste de herramientas. Se procesaron aproximadamente 212B tokens de entrenamiento en 12.000 sandboxes con 1.000 NVIDIA GB300 durante unos 5 días. El resultado son políticas que cooperan como pares con pesos compartidos, ejecutan búsquedas web y código en sandbox JavaScript, y se coordinan de forma asíncrona mediante un tablero de mensajes compartido.

## Capacidades
- Generación de texto y razonamiento multimodal imagen-texto (`pipeline: image-text-to-text`).
- Investigación web: ejecución de búsquedas y manipulación de resultados dentro de un sandbox de JavaScript.
- Coordinación multi-agente: varias instancias comparten pesos de política y sincronizan vía tablero de mensajes compartido; escala zero-shot de K=1 a K=4, K=8 y K=16.
- Ejecución de código en sandbox JavaScript: interpretación y uso de herramientas de código dentro del bucle de agente.
- Modos de esfuerzo de razonamiento configurables (`low`, `high`, `max` en Hydra; `low`, `medium`, `high` para Claude en las comparativas).
- Soporte de tool calling y function calling dentro del harness de agentes.
- Capacidades multilingües verificadas en inglés y coreano en la evaluación de la cuantización; lista completa de idiomas no disponible.
- Capacidades de visión mediante el vision tower en BF16.

## Casos de uso
- Investigación web agéntica: desplegar el modelo como agente que realiza búsquedas, sintetiza resultados y redacta informes con citas. El entrenamiento RL específico para búsqueda web y el uso de sandbox JavaScript lo hacen adecuado para este flujo sin ingeniería adicional.
- Orquestación multi-agente en un clúster de Macs con memoria unificada alta: mediante el tablero de mensajes compartido, varios nodos (K=4, 8 o 16) cooperan en una misma tarea de investigación reduciendo latencia de camino crítico, como demuestra la evaluación WANDR del autor.
- Análisis de documentos con imágenes: combinar la entrada de imágenes del vision tower con el razonamiento de 321B parámetros para extraer información de capturas, diagramas y páginas escaneadas en entornos de investigación legal o financiero.
- Automatización de análisis financiero: el modelo fue evaluado en Vals AI Finance Agent v2.1 dentro de fronteras de Pareto coste-precisión, lo que lo hace apto para pipelines de extracción y síntesis de datos financieros con herramientas de recuperación externas.
- Evaluación legal asistida: evaluado en Vals AI Legal Research Bench v2 bajo harnesses externos; puede integrarse en flujos de investigación jurisprudencial con recuperación aumentada.
- Ejecución local en estación de trabajo Apple Silicon: con 256 GB o 512 GB de memoria unificada, esta cuantización permite correr un modelo de 321B parámetros sin GPU de datacenter, útil para prototipar agentes antes de escalar a producción.
- Generación de código asistida por visión: el modelo acepta entrada imagen-texto, por lo que puede convertir bocetos de interfaz o capturas de errores en código ejecutable dentro del sandbox JavaScript.

## Benchmarks y rendimiento
La única evaluación publicada corresponde a la fidelidad de la cuantización frente al checkpoint FP8 upstream dequantizado a BF16, medida en KL divergence y top-1 agreement sobre WikiText-2, transcripciones de chat formateadas y texto inglés/coreano reservado con ventanas de 512 tokens.

| Cuantización | Tamaño | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59% | 94,27% | 7/7 |
| Xylolabs MLX-6bit | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86% | 94,46% | 6/7 |
| Xylolabs MLX-4bit | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99% | 91,46% | 7/7 |
| Xylolabs MLX-3bit | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68% | 87,54% | 6/7 |

En tareas agénticas, el informe técnico de Hydra reporta que Hydra K=1 supera a GLM-5.3-Flash en más de 35 puntos porcentuales de recompensa media en WANDR a igualdad de esfuerzo, supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea. Al escalar de K=1 a K=4 en esfuerzo alto, la recompensa media sube de 65,5% a 80,6% y la latencia modelada baja de 97 a 69,3 minutos. No constan resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- Memoria unificada mínima: 256 GB o 512 GB en Mac según el autor; con 182,03 GB de pesos en disco, el margen de KV cache y overhead exige la configuración de 256 GB como mínimo práctico.
- No cabe en GPU consumer convencional (RTX 4090 de 24 GB, A100 de 80 GB o H100 de 80 GB) por el tamaño del checkpoint; requiere nodos de memoria unificada alta o configuraciones multinodo.
- Opciones de despliegue: `mlx-vlm` desde `main` con soporte `glm5_next`; el autor publica además variantes GGUF (`Xylolabs/hydra-1-flash-GGUF`) y NVFP4 (`Xylolabs/hydra-1-flash-NVFP4`) para otros entornos.
- Latencia y throughput: no disponible para esta cuantización; el informe base reporta latencias de 97 a 69,3 minutos por tarea en los experimentos de investigación web, pero no equivalen a una estimación de inferencia por token.
- El modelo base FP8 upstream ocupa 328,37 GB y fue entrenado en 1.000 NVIDIA GB300; esta variante es la única de las cuatro cuantizaciones MLX con 7/7 en Question Check.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización/Formato | Tamaño | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| hydra-1-flash-MLX-4bit | 321B MoE (8/288 activos) | MLX 4-bit mixto | 182,03 GB | MIT | Hugging Face (249 descargas) |
| hydra-1-flash-MLX-6bit | 321B MoE | MLX 6-bit | 258,14 GB | MIT | Hugging Face |
| hydra-1-flash-MLX-8bit | 321B MoE | MLX 8-bit | 334,24 GB | MIT | Hugging Face |
| perplexity-ai/hydra-1-flash | 321B MoE | FP8-GPTQ | 328,37 GB | MIT | Hugging Face |
| GLM-5.3-Flash (base) | 321B MoE | FP8 | no disponible | MIT (según upstream) | Hugging Face |
| Claude Sonnet 5.5 / Opus 5.5 | no disponible | cerrado | no disponible | propietaria | API |

El modelo se distingue de las variantes 6-bit y 8-bit por ahorrar 76 y 152 GB respectivamente a cambio de un Mean KL de 0,128 frente a 0,073 y 0,066. Las alternativas cotizadas como referencia agéntica (Claude Sonnet 5.5 y Opus 5.5) son modelos cerrados accesibles por API, sin cuantizaciones ni pesos descargables.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la documentación; el comportamiento proviene de RL puro sin supervisión sobre mensajes inter-agente, lo que deja el control de calidad de la comunicación cooperativa únicamente al entrenamiento por recompensa.
- Riesgo de alucinación: inherente a modelos entrenados con RL para investigación; el uso del sandbox JavaScript y la búsqueda web mitiga parcialmente, pero la precisión factual depende del harness.
- La cuantización 4-bit degrada la fidelidad frente al modelo base: Mean KL 0,128 frente a 0,066 en 8-bit, con Top-1 de 90,99% en Wiki frente a 95,59% en 8-bit.
- Lista de idiomas soportados no disponible; la evaluación de cuantización solo cubre inglés y coreano.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento a contextos largos.
- Requisito de hardware muy elevado: mínimo 256 GB de memoria unificada en Apple Silicon, lo que excluye la práctica totalidad de portátiles y GPUs de consumo.
- Licencia MIT con atribución obligatoria en NOTICE; no constan restricciones adicionales de uso comercial, pero debe conservarse la atribución de Xylolabs y Perplexity.
- Para producción, el soporte `mlx-vlm` con `glm5_next` requiere la rama `main`, lo que implica que la integración no está en una versión estable.
- Las métricas de escalado multi-agente del informe upstream corresponden al modelo base FP8, no a esta cuantización.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base subyacente: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/hydra-1-flash-mlx-4bit/
- Librería de inferencia: https://github.com/Neywa-Labs/mlx-vlm
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
