# Xylolabs/hydra-1-flash-MLX-6bit

## Resumen

Hydra 1 Flash MLX 6bit es una cuantización de 6 bits en formato MLX del modelo Perplexity Hydra 1 Flash, publicada por Xylolabs. El modelo original es un MoE de 321.000 millones de parámetros (8 de 288 expertos activos por token) desarrollado por Perplexity AI mediante post-entrenamiento con RL asíncrono a gran escala sobre GLM-5.3-Flash, orientado a investigación web en modo agente único y multiagente.

El checkpoint original en FP8 ocupa 328,37 GB; esta versión lo reduce a 258,14 GB repartidos en 47 shards safetensors con el layout nativo de `mlx-vlm` (tipo `glm5_next`). Los expertos MoE enrutados se cuantizan a 6 bits afines (`group_size=64`), mientras que embeddings, `lm_head`, bloques de atención, expertos compartidos y las capas densas 0 a 2 permanecen a 8 bits; la torre de visión, normas, hyper-connections y routers se mantienen en BF16/F32.

Es relevante porque permite ejecutar un modelo multimodal de 321B en hardware Apple Silicon con memoria unificada muy grande (Mac Studio de 512 GB o clústeres de 2x192/256 GB), con una degradación de perplejidad medida y acotada frente al checkpoint FP8 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base GLM-5.3-Flash), con torre de visión y hyper-connections |
| Parametros totales | 321B (modelo base); tamaño del repo cuantizado: 258,14 GB en 47 shards |
| Parametros activos | 8 de 288 expertos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit afín en expertos enrutados (group_size=64, escalas float16); 8-bit en embeddings, lm_head, atención, expertos compartidos y capas densas 0-2; BF16/F32 en torre de visión, normas, hyper-connections y routers |
| Idiomas soportados | no disponible (la evaluación de cuantización menciona inglés y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 47 shards) |

## Arquitectura y entrenamiento

El modelo base es Perplexity Hydra 1 Flash, un MoE de 321B parámetros con 288 expertos por capa y 8 activos por token, derivado de zai-org/GLM-5.3-Flash. El post-entrenamiento se realizó con RL puro (LoRA de rango 32, CISPO con centrado top-k de puntuaciones, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica más coste de herramientas), sin supervisión sobre los mensajes entre agentes. Se entrenaron unos 212B tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante aproximadamente 5 días. Los pesos upstream se distribuyen como FP8-GPTQ fusionado.

Esta ficha corresponde a la cuantización MLX de 6 bits de Xylolabs, que mantiene el layout nativo `mlx-vlm` (`glm5_next`) y aplica cuantización afín selectiva: 6 bits solo en los expertos enrutados y 8 bits en el resto de componentes sensibles a la precisión, dejando en BF16/F32 la torre de visión, normas, hyper-connections y routers. El modelo soporta razonamiento de esfuerzo variable (low, high, max) y coordinación multiagente asíncrona mediante un tablón de mensajes compartido, con ejecución de búsquedas web y código en un sandbox JavaScript.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Capacidad multimodal image-text-to-text: procesa imágenes mediante torre de visión.
- Ejecución de búsquedas web y código en sandbox JavaScript como parte del bucle de agente.
- Coordinación multiagente asíncrona: varios pares comparten pesos de política y se comunican por un tablón de mensajes compartido.
- Escalado de equipo: generaliza zero-shot de K=1 a K=4, K=8 y K=16 pares.
- Soporte de tool calling implícito en el harness de investigación (búsqueda web, ejecución de código).
- Capacidades multilingües: no disponible como lista cerrada; la evaluación de cuantización cubre inglés y coreano.
- Modo de razonamiento con esfuerzo variable y modelado de coste de herramientas.

## Casos de uso

- Investigación web automatizada en modo agente único: el modelo ejecuta búsquedas y código en sandbox para responder preguntas complejas, con niveles de esfuerzo ajustables según el presupuesto de latencia y coste.
- Investigación multiagente con K pares: escalar de K=1 a K=4 reduce la latencia modelada de 97 a 69,3 minutos y eleva la recompensa media de 65,5% a 80,6% en WANDR, útil para tareas de research profundo.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, gráficos o PDFs renderizados dentro de un pipeline de investigación.
- Automatización de tareas legales y financieras: las evaluaciones externas de Vals AI (Legal Research Bench v2 y Finance Agent v2.1) sitúan al modelo en la frontera coste-precisión, adecuado para asistentes de análisis documental.
- Despliegue local en Apple Silicon: con 258,14 GB cabe en un Mac Studio de 512 GB de memoria unificada, permitiendo inferencia privada sin nube para flujos de investigación sensibles.
- Evaluación de cuantización y selección de formato: Xylolabs publica variantes GGUF, NVFP4, MLX-8bit, MLX-6bit, MLX-4bit y MLX-3bit con métricas KL, lo que permite elegir el compromiso tamaño/precisión según el hardware disponible.
- Generación de código asistida en pipelines de investigación: el sandbox JavaScript integrado permite validar y ejecutar código generado antes de devolver resultados.

## Benchmarks y rendimiento

Evaluación de cuantización frente al checkpoint FP8 upstream dequantizado a BF16, sobre WikiText-2, transcripciones de chat formateadas y texto inglés/coreano reservado (ventanas de 512 tokens):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59% | 94,27% | 7/7 |
| **Xylolabs MLX-6bit** | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86% | 94,46% | 6/7 |
| Xylolabs MLX-4bit | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99% | 91,46% | 7/7 |
| Xylolabs MLX-3bit | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68% | 87,54% | 6/7 |

Resultados del modelo base (Hydra 1 Flash, no de esta cuantización): en WANDR, Hydra con K=1 supera a GLM-5.3-Flash en más de 35 puntos porcentuales a esfuerzo equivalente, supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea. Escalar de K=1 a K=4 en esfuerzo alto eleva la recompensa media de 65,5% a 80,6% y reduce la latencia modelada de 97 a 69,3 minutos. En evaluaciones independientes de Vals AI (Legal Research Bench v2 y Finance Agent v2.1) el modelo aparece en la frontera coste-precisión junto a GPT-6.2 Sol y modelos de frontera públicos.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 258,14 GB de pesos en 6 bits; el modelo card indica que cabe en un Mac Studio con 512 GB de memoria unificada o en un clúster de 2x192 GB / 256 GB.
- GPU recomendadas: Apple Silicon con memoria unificada muy grande (Mac Studio 512 GB) para ejecución nativa MLX; el checkpoint upstream FP8 se entrenó en NVIDIA GB300, pero esta versión MLX está pensada para Apple Silicon.
- Cabe en consumer GPU: no en GPU de consumo convencional (24-48 GB); requiere hardware de memoria unificada o clúster multi-GPU.
- Opciones de despliegue: `mlx-vlm` (rama `main` con soporte `glm5_next`) para esta versión MLX; para el modelo base existen formatos alternativos de Xylolabs en GGUF, NVFP4 y MLX-8bit/4bit/3bit.
- Latencia y throughput estimados: no disponibles para esta cuantización; la latencia modelada de la tarea multiagente (69,3-97 minutos) corresponde al modelo base en WANDR, no a inferencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hydra 1 Flash MLX-6bit (esta ficha) | 321B MoE (8/288 activos), 258,14 GB en 6 bits | no disponible | MIT | safetensors MLX | Cuantización 6-bit, Mean KL 0,072980 |
| Hydra 1 Flash MLX-8bit | 321B MoE, 334,24 GB | no disponible | MIT | safetensors MLX | Cuantización 8-bit, Mean KL 0,065514 |
| Hydra 1 Flash MLX-4bit | 321B MoE, 182,03 GB | no disponible | MIT | safetensors MLX | Cuantización 4-bit, Mean KL 0,128245 |
| GLM-5.3-Flash (base) | 321B MoE (8/288 activos) | no disponible | no disponible | FP8-GPTQ | Modelo base del que deriva Hydra |
| Claude Sonnet 5.5 / Claude Opus 5.5 | no disponible | no disponible | propietaria | API | Referencia de comparación en WANDR; Hydra K=1 los supera o empata a menor coste |

## Limitaciones y advertencias

- La cuantización a 6 bits introduce degradación medible: Mean KL 0,072980 frente a 0,065514 en 8 bits y 0,021682 de Wiki KL; el Question Check baja a 6/7 frente a 7/7 en 8 bits y 4 bits.
- El modelo está orientado a investigación web y agentes; su comportamiento fuera de ese dominio no está documentado en la información disponible.
- La lista de idiomas soportados no está publicada; la evaluación de cuantización solo cubre inglés y coreano.
- La longitud de contexto no está especificada en la información disponible.
- Riesgo de alucinación: no se han publicado tasas de alucinación específicas para esta cuantización; el modelo base se evalúa en tareas de investigación con herramientas, no en generación libre.
- Restricciones de licencia: MIT con atribución en NOTICE, coherente con el modelo base; no se indican restricciones adicionales de uso comercial.
- Requiere hardware de memoria unificada o clúster de al menos 256-512 GB; no es desplegable en GPU de consumo.
- El soporte `glm5_next` en `mlx-vlm` está en la rama `main`, no en una release estable, lo que implica riesgo de cambios de API.
- El tamaño del repo (258,2 GB) y los 47 shards complican la descarga y el almacenamiento en entornos con cuotas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base de GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/hydra-1-flash-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Harness y CLI de Hydra: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Variante GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
