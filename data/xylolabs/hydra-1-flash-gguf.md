# Xylolabs/hydra-1-flash-GGUF

## Resumen

Hydra 1 Flash es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Perplexity AI, con 321 000 millones de parámetros totales y 8 de 288 expertos activos por token. Se obtiene mediante post-entrenamiento con aprendizaje por refuerzo a gran escala sobre GLM-5.3-Flash, orientado específicamente a investigación web en modo agente único y multiagente. El modelo está pensado para que varias instancias compartan los mismos pesos de política, ejecuten búsquedas web y código en un sandbox de JavaScript y coordinen su trabajo de forma asíncrona mediante un tablón de mensajes compartido.

La ficha que nos ocupa, Xylolabs/hydra-1-flash-GGUF, es una cuantización en formato GGUF del modelo original de Perplexity, publicada por Xylolabs para su uso con llama.cpp (soporte `glm5_next`). Incluye doce niveles de cuantización, desde Q8_0 (333,58 GB) hasta IQ1_S (90,79 GB), repartidos en partes de 45 GB, junto con proyectores multimodales (`mmproj`) para entrada de imagen. La relevancia actual radica en que permite ejecutar un modelo de 321B parámetros con capacidades de visión y razonamiento agéntico en infraestructura local o privada, con licencia MIT y métricas de degradación por cuantización publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 288 expertos por capa, 8 activos por token |
| Parámetros totales | 313 326 811 966 (≈313B según metadatos del Hub; 321B según la model card del modelo base) |
| Parámetros activos | 8 de 288 expertos por token (el número exacto de parámetros activos no está disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_XXS, IQ1_M, IQ1_S (con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | MIT (con atribución en NOTICE) |
| Formato de pesos | GGUF (partido en ficheros de 45 GB); proyectores `mmproj-Q8_0.gguf` (0,62 GB), `mmproj-F16.gguf` (1,13 GB) y `mmproj-BF16.gguf` (1,16 GB) |

## Arquitectura y entrenamiento

El modelo base, Perplexity Hydra 1 Flash, es un MoE de 321B parámetros con 288 expertos por capa y 8 activos por token, post-entrenado a partir de GLM-5.3-Flash. Los pesos se distribuyen en formato FP8-GPTQ fusionado. El post-entrenamiento es de refuerzo puro (RL), sin supervisión sobre los mensajes entre agentes: emplea LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica junto con coste de herramientas. El entrenamiento abarcó aproximadamente 212 000 millones de tokens en 12 000 sandboxes sobre 1 000 GPU NVIDIA GB300 durante unos 5 días.

La cuantización de Xylolabs se ha realizado con imatrix y se publica en doce niveles, cada uno dividido en partes de 45 GB. El repositorio incluye además variantes en otros formatos (NVFP4 y MLX en 8, 6, 4, 3 bits) y un conjunto de métricas de degradación por nivel (KL sobre Wiki, Chat y Held, y Top-1) que permite elegir el compromiso tamaño-fidelidad.

## Capacidades

- Generación de texto y razonamiento en modo agente único y multiagente.
- Investigación web: búsqueda web y ejecución de código en sandbox de JavaScript.
- Coordinación asíncrona entre pares mediante tablón de mensajes compartido, con pesos de política compartidos entre instancias.
- Escalado de equipo: funciona con K=1 y generaliza zero-shot a K=8 y K=16 pares.
- Entrada de imagen (pipeline `image-text-to-text`) mediante los proyectores `mmproj`.
- Modos de esfuerzo de razonamiento (`low`, `high`, `max`) y entrenamiento de esfuerzo mixto.
- Conversacional (etiqueta `conversational` en el Hub).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling: no confirmado explícitamente en la información disponible, aunque el modelo ejecuta herramientas (búsqueda web y código) en su harness.

## Casos de uso

- Investigación web automatizada: el modelo está entrenado específicamente para búsqueda web y ejecución de código en sandbox, por lo que puede resolver consultas de investigación complejas de forma autónoma con su harness y CLI de Perplexity.
- Investigación multiagente: varias instancias con pesos compartidos pueden repartirse subtareas y coordinarse por un tablón de mensajes, escalando de K=1 a K=4 (y generalizando a K=8/K=16) para reducir latencia y aumentar la recompensa media.
- Análisis de documentos con imagen: gracias al pipeline `image-text-to-text` y a los proyectores `mmproj`, puede procesar capturas, gráficos o páginas escaneadas junto con texto.
- Despliegue local o privado de un modelo de 321B: las cuantizaciones IQ1_S (90,79 GB) e IQ2_XXS (99,55 GB) permiten ejecutar el modelo en entornos con memoria limitada, a costa de una mayor degradación (KL medio 0,61 y 0,44 respectivamente).
- Evaluación de compromiso precisión-tamaño: los doce niveles con métricas KL y Top-1 publicadas permiten seleccionar el punto de operación adecuado para cada presupuesto de memoria y requisito de calidad.
- Integración en pipelines con llama.cpp: al ser GGUF compatible con `llama.cpp` (`glm5_next`), se puede integrar en aplicaciones existentes que ya usen llama.cpp o servidores compatibles.
- Investigación legal y financiera: las evaluaciones externas de Vals AI (Legal Research Bench v2 y Finance Agent v2.1) sugieren su uso en tareas de investigación especializada con herramientas de recuperación externas.

## Benchmarks y rendimiento

Métricas de degradación por cuantización publicadas por Xylolabs (KL y Top-1):

| Cuantización | GB | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 333,58 | 0,021570 | 0,158246 | 0,022754 | 0,067523 | 95,27% | 94,34% | 7/7 |
| Q6_K_XL | 285,60 | 0,020405 | 0,166763 | 0,026734 | 0,071301 | 95,08% | 94,18% | 7/7 |
| Q5_K_XL | 235,30 | 0,027597 | 0,180628 | 0,031031 | 0,079752 | 94,47% | 93,53% | 6/7 |
| Q4_K_XL | 195,62 | 0,051520 | 0,230511 | 0,043630 | 0,108554 | 92,48% | 92,38% | 7/7 |
| Q4_K_M | 189,56 | 0,073946 | 0,304371 | 0,063280 | 0,147199 | 90,88% | 90,99% | 6/7 |
| IQ4_XS | 153,68 | 0,117450 | 0,349842 | 0,090612 | 0,185968 | 88,51% | 89,05% | 7/7 |
| Q3_K_XL | 144,39 | 0,156545 | 0,386308 | 0,104358 | 0,215737 | 86,75% | 88,07% | 7/7 |
| IQ3_XXS | 118,06 | 0,283040 | 0,526847 | 0,175156 | 0,328347 | 82,54% | 84,99% | 7/7 |
| Q2_K_XL | 106,43 | 0,377732 | 0,582126 | 0,223489 | 0,394449 | 79,31% | 82,80% | 6/7 |
| IQ2_XXS | 99,55 | 0,447519 | 0,608439 | 0,274416 | 0,443458 | 77,14% | 81,39% | 7/7 |
| IQ1_M | 95,29 | 0,567680 | 0,717445 | 0,341016 | 0,542047 | 73,91% | 78,82% | 6/7 |
| IQ1_S | 90,79 | 0,670937 | 0,777560 | 0,388356 | 0,612284 | 71,22% | 77,54% | 6/7 |

Resultados del modelo base en WANDR (recompensa media): Hydra en modo agente único (K=1) mejora a GLM-5.3-Flash en más de 35 puntos porcentuales a igual esfuerzo, supera a Claude Sonnet 5.5 y empata a Claude Opus 5.5 con menor coste por tarea. Al escalar el equipo de K=1 a K=4 en esfuerzo `high`, la recompensa media sube del 65,5% al 80,6% y la latencia modelada baja de 97 a 69,3 minutos. También hay evaluaciones externas de Vals AI (Legal Research Bench v2 y Finance Agent v2.1) bajo harnesses y herramientas de recuperación externas.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del nivel de cuantización, desde 90,79 GB (IQ1_S) hasta 333,58 GB (Q8_0), más el proyector `mmproj` (0,62–1,16 GB) y el espacio para caché KV (la longitud de contexto no está disponible, por lo que no se puede calcular con precisión).
- GPU recomendadas: el entrenamiento del modelo base se realizó sobre NVIDIA GB300. Para inferencia no se especifican GPU concretas en la información disponible.
- ¿Cabe en GPU de consumo? No con los niveles publicados: el nivel más pequeño (IQ1_S, 90,79 GB) supera la VRAM de cualquier GPU de consumo actual (RTX 4090 con 24 GB). Requiere configuraciones multi-GPU o memoria unificada de gran capacidad.
- Opciones de despliegue: `llama.cpp` (compilado con soporte `glm5_next`), usando `-m` sobre el primer fichero de partición de cualquier nivel y `--mmproj` para imagen. También hay formatos NVFP4 y MLX (8/6/4/3 bits) en repositorios separados de Xylolabs.
- Latencia y throughput: no disponibles para la inferencia GGUF. Sí se conoce la latencia modelada del modelo base en WANDR (97 minutos con K=1 y 69,3 minutos con K=4 en esfuerzo `high`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hydra 1 Flash (GGUF, Xylolabs) | ≈313B totales, 8/288 expertos activos | No disponible | MIT | Hugging Face (GGUF, NVFP4, MLX) |
| GLM-5.3-Flash (modelo base) | 321B totales, 8/288 expertos activos | No disponible | No disponible | Hugging Face (zai-org) |
| Claude Sonnet 5.5 | No disponible | No disponible | Propietaria | API de Anthropic |
| Claude Opus 5.5 | No disponible | No disponible | Propietaria | API de Anthropic |

Según la model card, Hydra (K=1) supera a Claude Sonnet 5.5 y empata a Claude Opus 5.5 en WANDR con menor coste por tarea, y mejora a GLM-5.3-Flash en más de 35 puntos porcentuales a igual esfuerzo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se cuantifica en la información disponible; el modelo está orientado a investigación web con herramientas, por lo que el riesgo depende del harness y de la calidad de las fuentes recuperadas.
- Idiomas soportados: no disponibles; no se puede confirmar el soporte multilingüe.
- Longitud de contexto: no disponible.
- Restricciones de licencia: MIT con atribución en NOTICE, lo que permite uso comercial siempre que se respete la atribución.
- Caveats para producción: los niveles por debajo de 4,5 bpw (IQ4_XS e inferiores) están pensados para entornos con memoria limitada y muestran degradación notable (KL medio de 0,19 a 0,61). El nivel IQ1_S pierde más de 20 puntos de Top-1 en Wiki respecto a Q8_0. Requiere `llama.cpp` con soporte `glm5_next`; las versiones sin ese soporte no cargarán el modelo. El tamaño del repositorio (2050,8 GB) implica descargas muy grandes y almacenamiento considerable.
- El modelo está entrenado específicamente para investigación web multiagente; su rendimiento fuera de ese dominio no está documentado en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base de GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/hydra-1-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Harness y CLI de Hydra: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
