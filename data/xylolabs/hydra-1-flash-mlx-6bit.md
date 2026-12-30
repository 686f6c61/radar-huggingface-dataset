# Xylolabs/hydra-1-flash-MLX-6bit

## Resumen
Hydra 1 Flash es un modelo de lenguaje y visión de tipo MoE (mezcla de expertos) post-entrenado por Perplexity a partir de GLM-5.3-Flash y orientado a investigación web en modalidad de agente único y multiagente. Dispone de 321.000 millones de parámetros totales con 288 expertos por capa y 8 activos por token, y se entrenó con refuerzo asíncrono a gran escala usando entorno de ejecución de código en JavaScript y un tablón de mensajes compartido entre agentes.

La ficha que nos ocupa es la cuantización de 6 bits en formato MLX realizada por Xylolabs (`Xylolabs/hydra-1-flash-MLX-6bit`), que reduce el checkpoint original FP8 de 328,37 GB a 258,14 GB repartidos en 47 ficheros safetensors compatibles con `mlx-vlm` (disposición `glm5_next`). Es relevante ahora porque permite ejecutar en Apple Silicon un modelo de esta escala con pérdida de calidad medida y cuantificada frente al modelo original (divergencia KL media de 0,072980), algo crítico para investigadores que necesitan reproducir flujos de agentes de investigación sin infraestructura de GPU de centro de datos.

El modelo resuelve el problema del bucle de investigación autónoma con coste controlado: lanza búsquedas web y ejecuta código, y coordina varios agentes con latencia y coste de herramientas modelados durante el entrenamiento. La licencia MIT facilita su uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer derivada de GLM-5.3-Flash (288 expertos por capa, 8 activos por token) con torre de visión e hyper-connections |
| Parámetros totales | 321.000 millones (base); el recuento de este repo no está verificado |
| Parámetros activos | 8 expertos de 288 por token (la cifra de parámetros activos no está disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits MLX: expertos enrutados en 6 bits afines (`group_size=64`, escalas float16); embeddings, `lm_head`, bloques de atención, expertos compartidos y capas densas 0-2 en 8 bits (`group_size=64`); torre de visión, normalizaciones, hyper-connections y routers en BF16/F32. Otras variantes publicadas: GGUF, NVFP4, MLX-8bit, MLX-4bit y MLX-3bit |
| Idiomas soportados | no disponible (la evaluación cita texto inglés y coreano en retención, pero no hay lista oficial) |
| Licencia | MIT, con atribución en `NOTICE` |
| Formato de pesos | safetensors (47 shards, 258,14 GB), layout nativo de `mlx-vlm` (`glm5_next`) |

## Arquitectura y entrenamiento
El modelo base es Perplexity Hydra 1 Flash: un MoE de 321.000 millones de parámetros post-entrenado desde GLM-5.3-Flash, con pesos FP8-GPTQ fusionados. La arquitectura contiene 288 expertos por capa con 8 activos por token y un pipeline de visión (`image-text-to-text`). El post-entrenamiento es refuerzo puro (sin supervisión sobre los mensajes entre agentes) mediante LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y modelado de la latencia en la ruta crítica junto al coste de las herramientas. La escala de entrenamiento fue de unos 212.000 millones de tokens en 12.000 entornos aislados sobre 1.000 GPU NVIDIA GB300 durante aproximadamente 5 días.

La cuantización de Xylolabs aplica una estrategia mixta deliberada: los expertos enrutados, que concentran la mayor parte del peso, se rebajan a 6 bits, mientras que las capas sensibles a la cuantización (embeddings, `lm_head`, atención, expertos compartidos y capas densas iniciales) permanecen en 8 bits y los componentes críticos (vision tower, normas, hyper-connections, routers) en BF16/F32. El checkpoint original en FP8 se reduce de 328,37 GB a 258,14 GB manteniendo la fidelidad que documenta la tabla de evaluación del autor.

## Capacidades
- Generación de texto y razonamiento de largo alcance, con tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`).
- Comprensión y razonamiento sobre imágenes (pipeline `image-text-to-text`, torre de visión incluida en BF16/F32).
- Ejecución autónoma de búsquedas web y de código dentro de un entorno aislado en JavaScript.
- Orquestación multiagente: varios agentes comparten los mismos pesos de política, ejecutan búsquedas y código y se coordinan de forma asíncrona sobre un tablón de mensajes compartido.
- Escalado de equipo de K=1 a K=4 agentes (y generalización zero-shot a K=8 y K=16), con planificación de latencia y coste de herramientas heredada del entrenamiento.
- Capacidad conversacional con plantilla de chat y procesador de visión incluidos en el repo.
- Multi-turno y coordinación asíncrona entre agentes, con espacio de mensajes compartido sin supervisión directa durante el entrenamiento.

## Casos de uso
- Investigación web automatizada con un solo agente: el modelo lanza búsquedas, lee resultados, ejecuta código de verificación y redacta el informe final; el entrenamiento específico en WANDR y el mejora documentada de más de 35 puntos sobre GLM-5.3-Flash lo hacen adecuado para informes de mercado o estado del arte.
- Investigación jurídica y financiera con fuentes externas: los benchmarks de Vals AI (Legal Research Bench v2, Finance Agent v2.1) muestran que el modelo compite en la frontera coste-precision frente a modelos de propósito general; se usaría dentro de un harness con retrieval y herramientas de búsqueda.
- Revisión de código con acceso a ejecución en sandbox: el modelo puede escribir y ejecutar JavaScript en un entorno aislado para reproducir bugs o validar parches, integrándose en un flujo de CI como paso de análisis opcional.
- Pipelines multiagente de I+D: varios Hydra con la misma política pueden repartirse subpreguntas y coordinarse por un tablón de mensajes, escalando de K=1 a K=4 para reducir latencia estimada (de 97 a 69,3 minutos en el experimento del autor).
- Análisis de documentos con imágenes en flujos locales de Apple Silicon: la torre de visión permiten extraer información de capturas, diagramas y figuras en un Mac con memoria unificada suficiente, sin salida a la nube.
- Prototipado de agentes de investigación en un solo equipo de desarrollo: al estar disponible la variante MLX-6bit con `mlx-vlm`, un equipo puede iterar prompts, formatos de herramientas y estrategias de esfuerzo sin alquilar GPUs de centro de datos.
- Evaluación comparativa de cuantizaciones: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, útil como caso de estudio de cómo afecta la cuantización (de 8 a 3 bits) a un MoE grande.

## Benchmarks y rendimiento
Los únicos datos publicados en la información disponible son las métricas de fidelidad de la cuantización frente al checkpoint FP8 original desescalado a BF16, medidas en WikiText-2, transcripciones de chat formateadas y texto inglés/coreano retenido con ventanas de 512 tokens:

| Cuantización | Tamaño | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59 % | 94,27 % |
| **Xylolabs MLX-6bit** | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86 % | 94,46 % |
| Xylolabs MLX-4bit | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99 % | 91,46 % |
| Xylolabs MLX-3bit | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68 % | 87,54 % |

Resultados del modelo base en tareas de agente (artículo técnico de Perplexity): en WANDR, Hydra (K=1) mejora a GLM-5.3-Flash en más de 35 puntos porcentuales con el mismo esfuerzo, supera a Claude Sonnet 5.5 y iguala a Claude Opus 5.5 con menor coste por tarea; el escalado de K=1 a K=4 en esfuerzo `high` eleva la recompensa media del 65,5 % al 80,6 % y reduce la latencia modelada de 97 a 69,3 minutos. No hay resultados publicados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- Inferencia en Apple Silicon: el propio autor recomienda un Mac con 512 GB de memoria unificada o dos Macs de 192 GB o 256 GB cada uno para el MLX-6bit de 258,14 GB.
- No cabe en GPU de consumo con VRAM estándar (24-48 GB): el checkpoint completo supera ampliamente ese tamaño.
- GPU de centro de datos: para el modelo base FP8 (328,37 GB) son necesarias varias GPU de 80 GB o GB300; para esta variante MLX el destino declarado son equipos Apple, no NVIDIA.
- Opciones de despliegue: `mlx-vlm` desde `main` con soporte `glm5_next` para esta variante; el autor publica además variantes GGUF (compatible con llama.cpp/Ollama) y NVFP4 (compatible con backends NVIDIA modernos).
- Latencia y throughput: no disponibles para la variante MLX; la latencia modelada mencionada (97 → 69,3 minutos) corresponde al experimento de entrenamiento del modelo base, no a mediciones de ejecución en hardware concreto.
- Cuantizaciones alternativas: MLX-4bit (182,03 GB) y MLX-3bit (143,98 GB) reducen requisitos de memoria a costa de un aumento significativo de la divergencia KL.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra 1 Flash (base FP8) | 321.000 M totales, 8/288 activos | no disponible | WANDR: supera a GLM-5.3-Flash en >35 pp; iguala a Claude Opus 5.5 a menor coste | MIT | Hugging Face |
| Xylolabs MLX-6bit (esta ficha) | mismo, cuantizado | no disponible | Mean KL 0,072980; Top-1 retenido 94,46 % | MIT | Hugging Face |
| GLM-5.3-Flash (modelo origen) | 321.000 M, 8/288 activos | no disponible | Base del post-entrenamiento; inferido inferior en WANDR según el artículo | no disponible (MIT en el repo derivado) | Hugging Face (`zai-org/GLM-5.3-Flash`) |
| Claude Sonnet 5.5 / Opus 5.5 | no disponible | no disponible | Comparados en WANDR; Hydra K=1 los iguala o supera con menor coste | propietaria | servicio cerrado |

## Limitaciones y advertencias
- Los sesgos específicos del modelo base no están documentados en la información disponible.
- Riesgo de alucinación habitual en agentes de investigación web; el entrenamiento multiagente no supervisó los mensajes entre agentes, por lo que las coordinaciones pueden degradarse en condiciones fuera de distribución.
- No se ha publicado la longitud de contexto oficial ni la lista de idiomas soportados; la evaluación solo cubre inglés y coreano en retención.
- La cuantización a 6 bits introduce una divergencia medible frente al original (Mean KL 0,072980 frente a 0,065514 en 8 bits); para tareas sensibles a precisión conviene evaluar 8 bits.
- La variante MLX requiere un Mac de altísima memoria (512 GB o dos máquinas de 192-256 GB); no es un despliegue apto para un solo portátil de consumo.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir VRAM.
- Licencia MIT con obligación de atribución vía `NOTICE`; revisar los términos de los tokens de terceros y del modelo base.
- El repositorio pesa 258,2 GB, lo que implica coste de almacenamiento y descarga considerables en desarrollo.

## Enlaces
- [Hugging Face: Xylolabs/hydra-1-flash-MLX-6bit](https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit)
- [Modelo base: perplexity-ai/hydra-1-flash](https://huggingface.co/perplexity-ai/hydra-1-flash)
- [Modelo origen: zai-org/GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash)
- [Informe técnico: Hydra: Scaling Multi-Agent Reinforcement Learning for Research](https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf)
- [Harness y CLI: github.com/perplexityai/hydra](https://github.com/perplexityai/hydra)
- [mlx-vlm (fork de Neywa-Labs)](https://github.com/Neywa-Labs/mlx-vlm)
- [Guía Model Zoo](https://modelzoo.xylolabs.com/m/hydra-1-flash-mlx-6bit/)
- [Variante GGUF](https://huggingface.co/Xylolabs/hydra-1-flash-GGUF)
- [Variante NVFP4](https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4)
- [Variante MLX-8bit](https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit)
- [Variante MLX-4bit](https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit)
- [Variante MLX-3bit](https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit/blob/main/accuracy-by-size.csv)
- [LICENSE](https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit/blob/main/LICENSE)
- [NOTICE](https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit/blob/main/NOTICE)
