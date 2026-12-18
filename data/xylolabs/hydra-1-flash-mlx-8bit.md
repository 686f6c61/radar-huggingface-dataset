# Xylolabs/hydra-1-flash-MLX-8bit

## Resumen

Hydra 1 Flash MLX 8-bit es una cuantización de 8 bits en formato MLX del modelo multimodal Perplexity Hydra 1 Flash, publicada por Xylolabs. El modelo original es un MoE de 321B parámetros totales con 8 de 288 expertos activos por token, post-entrenado mediante RL asíncrono a gran escala desde GLM-5.3-Flash para investigación web en modo agente único y multiagente. Esta variante mantiene las proyecciones lineales del lenguaje y los expertos enrutados en pesos afines de 8 bits (group_size=64, escalas float16), mientras que la torre de visión, las normas, las hiperconexiones y los routers permanecen en BF16/F32.

El checkpoint ocupa 334,24 GB repartidos en 47 shards safetensors en el layout nativo de `mlx-vlm` (`glm5_next`), frente a los 328,37 GB del checkpoint FP8 original. La cuantización apenas introduce degradación: la KL media frente al FP8 de referencia es 0,0655, con un Top-1 del 95,59% en WikiText-2 y del 94,27% en texto retenido.

Su relevancia radica en que permite ejecutar un modelo de razonamiento y visión de escala fronteriza en Apple Silicon con memoria unificada, algo inviable con el checkpoint FP8 original en esa plataforma. La licencia MIT, heredada del modelo base, facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión (layout `glm5_next` en `mlx-vlm`) |
| Parametros totales | 321B (modelo base) |
| Parametros activos | 8 de 288 expertos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (group_size=64, escalas float16); disponibles también NVFP4, MLX-6bit, MLX-4bit y MLX-3bit |
| Idiomas soportados | no disponible (la evaluación incluye texto en inglés y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 47 shards, 334,24 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE post-entrenado desde GLM-5.3-Flash (321B parámetros totales, 288 expertos por capa, 8 activos por token). El post-entrenamiento consistió en RL puro con LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica y coste de herramientas, sin supervisión sobre los mensajes entre agentes. Se entrenaron unos 212B tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante aproximadamente 5 días.

Los pesos originales se distribuyen en FP8-GPTQ fusionado. Esta variante MLX aplica cuantización afín de 8 bits únicamente a las proyecciones lineales del modelo de lenguaje y a los expertos MoE enrutados; la torre de visión, las normas, las hiperconexiones y los routers conservan la precisión BF16/F32 del checkpoint upstream. El modelo incluye tokenizer, plantilla de chat y procesador de visión originales.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables (`low`, `high`, `max`).
- Comprensión de imagen y texto (pipeline `image-text-to-text`).
- Investigación web agéntica: búsqueda web y ejecución de código en sandbox JavaScript.
- Coordinación multiagente asíncrona mediante un tablero de mensajes compartido, con generalización zero-shot de K=1 a K=8 y K=16 pares.
- Soporte de tool calling y uso de herramientas externas a través del harness Rust `perplexityai/hydra`.
- Razonamiento multi-paso en tareas de investigación legal y financiera.
- Capacidades multilingües: la evaluación del cuantizado incluye texto en inglés y coreano; el conjunto completo de idiomas no está documentado.

## Casos de uso

- Investigación web automatizada: el modelo ejecuta búsquedas y código en sandbox para responder preguntas complejas, con modos de esfuerzo que permiten ajustar coste y latencia por consulta.
- Investigación legal asistida: en Legal Research Bench v2 alcanza el 55,77% con un coste de 0,09 dólares por tarea, siendo el modelo open-weight número 1 en esa evaluación a diciembre de 2026.
- Análisis financiero agéntico: en Finance Agent v2.1 obtiene el 63,52% con 0,06 dólares por tarea, mejorando al modelo base (60,59% a 0,07 dólares).
- Flujos multiagente de research: equipos de K=4 pares elevan la recompensa media del 65,5% al 80,6% en WANDR y reducen la latencia modelada de 97 a 69,3 minutos.
- Procesamiento de documentos con imagen: al incluir torre de visión, puede extraer información de capturas, gráficos y documentos escaneados dentro de pipelines de análisis.
- Despliegue local en Apple Silicon: para equipos con Mac de 512 GB de memoria unificada o clústeres de dos nodos que necesiten inferencia privada sin depender de API externa.
- Evaluación comparativa de cuantizaciones: las métricas KL y Top-1 publicadas permiten elegir entre 8, 6, 4 y 3 bits según el presupuesto de memoria y la tolerancia a degradación.

## Benchmarks y rendimiento

Evaluación del cuantizado frente al checkpoint FP8 upstream dequantizado a BF16, en ventanas de 512 tokens (WikiText-2, transcripciones de chat formateadas y texto retenido en inglés y coreano):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59% | 94,27% | 7/7 |
| Xylolabs MLX-6bit | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86% | 94,46% | 6/7 |
| Xylolabs MLX-4bit | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99% | 91,46% | 7/7 |
| Xylolabs MLX-3bit | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68% | 87,54% | 6/7 |

Resultados del modelo base en evaluaciones agénticas (no específicos del cuantizado):

| Evaluacion | Hydra (K=1) | GLM-5.3-Flash | Referencia |
|---|---|---|---|
| WANDR, esfuerzo alto, K=1 | 65,5% recompensa media | más de 35 puntos porcentuales por debajo | supera a Claude Sonnet 5.5 |
| WANDR, esfuerzo alto, K=4 | 80,6% recompensa media | no disponible | latencia modelada 69,3 min |
| Legal Research Bench v2 | 55,77% a 0,09 USD | 47,60% a 0,23 USD | #1 open-weight a 16/12/2026 |
| Finance Agent v2.1 | 63,52% a 0,06 USD | 60,59% a 0,07 USD | cerca de la frontera Pareto |

## Requisitos de hardware

- Memoria: requiere un Mac con 512 GB de memoria unificada o un clúster de dos nodos Apple Silicon; el checkpoint pesa 334,24 GB, por lo que no cabe en ningún equipo con menos memoria.
- GPU: el formato MLX está orientado a Apple Silicon (M-series con memoria unificada); no está pensado para GPU NVIDIA. El modelo base se entrenó en NVIDIA GB300.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090 con 24 GB, etc.).
- Despliegue: `mlx-vlm` desde `main` con soporte `glm5_next`; el harness y CLI oficiales son `perplexityai/hydra` (Rust). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta variante MLX.
- Latencia y throughput: no disponibles para el cuantizado; el modelo base reporta una latencia modelada de 97 minutos con K=1 y 69,3 minutos con K=4 en WANDR a esfuerzo alto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX-8bit (este) | 321B MoE, 8 activos | no disponible | Mean KL 0,0655; 334,24 GB | MIT | Hugging Face, formato MLX |
| Xylolabs MLX-4bit | 321B MoE, 8 activos | no disponible | Mean KL 0,1282; 182,03 GB | MIT | Hugging Face, formato MLX |
| perplexity-ai/hydra-1-flash (FP8) | 321B MoE, 8 activos | no disponible | referencia; 328,37 GB | MIT | Hugging Face |
| zai-org/GLM-5.3-Flash (base) | 321B MoE, 8 activos | no disponible | Legal Research 47,60%; Finance 60,59% | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El requisito de 512 GB de memoria unificada limita el despliegue a hardware Apple Silicon de gama muy alta o clústeres de dos nodos.
- El cuantizado de 8 bits introduce una KL media de 0,0655 frente al FP8; la KL en chat es la más alta (0,1553), por lo que conviene validar en dominios conversacionales propios.
- Las cuantizaciones por debajo de 4,5 bits por peso (3-bit) requieren verificación en prompts propios antes de uso en producción, según el autor.
- El modelo está post-entrenado específicamente para investigación web agéntica; su rendimiento en otras tareas puede ser inferior al de modelos generalistas del mismo tamaño.
- No hay datos sobre sesgos conocidos, riesgo de alucinación ni cobertura completa de idiomas en la información disponible.
- La licencia MIT permite uso comercial con atribución (incluida en NOTICE), pero el harness oficial es un componente separado que debe revisarse por su propia licencia.
- El modelo depende de herramientas externas (búsqueda web, sandbox JavaScript) para su caso de uso principal; sin ellas su rendimiento agéntico puede degradarse.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo del que deriva el base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Benchmark Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Benchmark Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
