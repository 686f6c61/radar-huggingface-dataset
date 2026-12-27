# Xylolabs/hydra-1-flash-MLX-3bit

## Resumen

Hydra 1 Flash es un modelo de lenguaje multimodal de tipo MoE (mezcla de expertos) desarrollado por Perplexity AI, postentrenado a partir de GLM-5.3-Flash mediante aprendizaje por refuerzo asíncrono a gran escala para investigación web monoagente y multiagente. Cuenta con 321.000 millones de parámetros totales, con 288 expertos por capa y 8 activos por token, y una ventana de contexto no especificada en la información disponible.

La ficha que nos ocupa, `Xylolabs/hydra-1-flash-MLX-3bit`, es una cuantización de 3 bits en formato MLX del checkpoint FP8 original de Perplexity, creada por Xylolabs para su uso en Apple Silicon con `mlx-vlm`. Reduce el peso original de 328,37 GB a 143,98 GB distribuidos en 47 shards safetensors, lo que permite ejecutar el modelo en Macs con 192 GB o 256 GB de memoria unificada.

Su relevancia radica en que democratiza el acceso a un modelo de razonamiento multiagente de gran escala en hardware de consumo de gama alta, manteniendo una licencia MIT permisiva y proporcionando métricas de degradación cuantificada (divergencia KL y acuerdo Top-1) frente al modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), 288 expertos por capa, 8 activos por token; derivado de GLM-5.3-Flash |
| Parámetros totales | 321.000 millones (según modelo base) |
| Parámetros activos | 8 de 288 expertos activos por token (número absoluto de parámetros activos no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLX 3 bits (expertos enrutados), 8 bits (embeddings, lm_head, atención, expertos compartidos, capas densas 0 a 2), BF16/F32 (torre de visión, normas, hiperconexiones, routers) |
| Idiomas soportados | No disponible (evaluación incluye inglés y coreano) |
| Licencia | MIT (con atribución en NOTICE) |
| Formato de pesos | Safetensors en layout nativo `mlx-vlm` (`glm5_next`), 47 shards |

## Arquitectura y entrenamiento

Hydra 1 Flash se construye sobre GLM-5.3-Flash, un transformer de tipo MoE con 321.000 millones de parámetros totales y 288 expertos por capa, de los que 8 se activan por token. El modelo base fue postentrenado con aprendizaje por refuerzo puro (RL) mediante LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica más coste de herramientas. No hubo supervisión directa sobre los mensajes entre agentes. El entrenamiento abarcó aproximadamente 212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 días.

La cuantización MLX-3bit de Xylolabs aplica pesos afines de 3 bits con `group_size=64` a los expertos enrutados, mientras que mantiene en 8 bits (también con `group_size=64`) los embeddings, la cabeza de salida, los bloques de atención, los expertos compartidos y las capas densas 0 a 2. La torre de visión, las normas, las hiperconexiones y los routers permanecen en BF16/F32. El checkpoint original FP8 de 328,37 GB se ha reducido a 143,98 GB.

## Capacidades

- Generación de texto y razonamiento multi-turno, con modo de esfuerzo de razonamiento configurable (bajo, alto y máximo en el modelo base).
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con torre de visión conservada en BF16.
- Razonamiento agéntico multi-paso con coordinación asíncrona mediante un tablón de mensajes compartido entre agentes.
- Ejecución de búsquedas web y código en sandbox JavaScript, según el diseño del modelo base.
- Escalado de equipos de agentes (K=1 a K=4, con generalización zero-shot a K=8 y K=16).
- Soporte multilingüe evaluado al menos en inglés y coreano (lista completa no disponible).
- Compatible con `mlx-vlm` (rama `main` con soporte `glm5_next`) en Apple Silicon.

## Casos de uso

- Investigación web automatizada: el modelo coordina agentes que lanzan búsquedas y ejecutan código en sandbox, integrándose en flujos de recopilación y síntesis de información con varios agentes trabajando en paralelo.
- Analista legal o financiero asistido: los resultados de Vals AI (Legal Research Bench v2 y Finance Agent v2.1) muestran el modelo en la frontera coste-precisión, idóneo para tareas documentales con herramientas externas de recuperación.
- Agente de código en local sobre Mac: al caber en configuraciones de 192 GB de memoria unificada, permite ejecutar un MoE de 321B en estación de trabajo Apple Silicon sin GPU dedicada.
- Asistente multimodal de escritorio: la torre de visión en BF16 posibilita consultas sobre capturas, documentos escaneados o gráficos dentro de aplicaciones nativas de macOS.
- Prototipado de sistemas multiagente: la política compartida entre agentes y la coordinación asíncrona facilitan experimentos de escalado de equipos (K) sin reentrenamiento.
- Evaluación comparativa de cuantizaciones: la disponibilidad de variantes 3, 4, 6 y 8 bits con métricas KL permite estudiar el compromiso precisión-memoria en modelos de gran escala.

## Benchmarks y rendimiento

Evaluación de la cuantización frente al checkpoint FP8 original des-cuantizado a BF16 (ventanas de 512 tokens, WikiText-2, transcripciones de chat y texto mantenido en inglés y coreano):

| Cuantización | Tamaño | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59 % | 94,27 % | 7/7 |
| MLX-6bit | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86 % | 94,46 % | 6/7 |
| MLX-4bit | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99 % | 91,46 % | 7/7 |
| MLX-3bit | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68 % | 87,54 % | 6/7 |

En el modelo base, Hydra (K=1) supera a GLM-5.3-Flash en más de 35 puntos porcentuales de recompensa media en WANDR a esfuerzo equivalente, y escalar el equipo de K=1 a K=4 a esfuerzo alto eleva la recompensa media de 65,5 % a 80,6 %, reduciendo la latencia modelada de 97 a 69,3 minutos.

## Requisitos de hardware

- Memoria unificada: Mac con 192 GB o 256 GB según la guía oficial de Xylolabs; el checkpoint ocupa 143,98 GB, por lo que 128 GB no es suficiente.
- GPU recomendadas: Apple Silicon de gama alta (M-series Ultra) con 192 o 256 GB de memoria unificada; GPU NVIDIA sugeridas por el entrenamiento del base (GB300) no aplican a esta cuantización MLX.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, por ejemplo).
- Despliegue: `mlx-vlm` desde `main` con soporte `glm5_next`; descarga con `hf download Xylolabs/hydra-1-flash-MLX-3bit --local-dir ./model`. Alternativas en otros formatos: GGUF y NVFP4, ambos publicados por Xylolabs.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Hydra 1 Flash MLX-3bit (esta ficha) | 321B MoE (8/288 activos) | No disponible | MIT | MLX 3/8 bits safetensors | Hugging Face |
| Hydra 1 Flash MLX-4bit | 321B MoE | No disponible | MIT | MLX 4/8 bits (182,03 GB) | Hugging Face |
| Hydra 1 Flash GGUF | 321B MoE | No disponible | MIT | GGUF | Hugging Face |
| Hydra 1 Flash NVFP4 | 321B MoE | No disponible | MIT | NVFP4 | Hugging Face |
| GLM-5.3-Flash (modelo base) | 321B MoE (8/288 activos) | No disponible | No disponible | FP8-GPTQ | Hugging Face |

Frente a las versiones de mayor precisión del mismo modelo, la 3-bit sacrifica aproximadamente 0,16 puntos de KL media respecto a la 4-bit y reduce el peso en 38 GB, a cambio de una caída en Top-1 de WikiText-2 de 90,99 % a 85,68 %.

## Limitaciones y advertencias

- Pérdida de precisión notable en la cuantización de 3 bits: Mean KL de 0,226 frente a 0,065 en 8-bit; el propio autor la marca como por debajo de 4,5 bpw y destinada a entornos con memoria limitada.
- El modelo base es un postentrenamiento mediante RL, por lo que puede alucinar cuando no dispone de herramientas de búsqueda o sandbox.
- La longitud de contexto no está documentada en la información disponible, por lo que no puede garantizarse el comportamiento en ventanas muy largas.
- Los idiomas soportados no están enumerados; la evaluación solo cubre inglés y coreano.
- Licencia MIT permisiva (comercial permitida), pero requiere atribución según NOTICE.
- El modelo depende de `mlx-vlm` en su rama `main` con soporte `glm5_next`; los cambios en esa librería pueden romper la carga.
- El tamaño del repo (144 GB) y la memoria unificada exigida (192/256 GB) limitan su uso a estaciones de trabajo Apple Silicon, no a equipos convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/hydra-1-flash-mlx-3bit/
- Librería mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Harness y CLI de Hydra: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
