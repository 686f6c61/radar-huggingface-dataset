# Xylolabs/hydra-1-flash-MLX-8bit

## Resumen

Hydra 1 Flash MLX 8-bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal Perplexity Hydra 1 Flash, publicada por Xylolabs. El modelo original lo desarrolla Perplexity a partir de GLM-5.3-Flash y esta disenado para investigacion web en entornos de un solo agente y de multiples agentes, con pesos compartidos entre pares que ejecutan busquedas web y codigo en un sandbox de JavaScript coordinados mediante un tablero de mensajes asincrono.

Se trata de un modelo MoE de 321.000 millones de parametros totales con 288 expertos por capa y 8 activos por token, post-entrenado con aprendizaje por refuerzo puro (LoRA de rango 32, CISPO con centrado top-k de puntuaciones, entrenamiento con esfuerzo mixto y modelado de latencia en ruta critica y coste de herramientas). El checkpoint original en FP8-GPTQ ocupa 328,37 GB y esta cuantizacion MLX lo deja en 334,24 GB repartidos en 47 shards safetensors con el layout nativo `glm5_next` de `mlx-vlm`.

La relevancia de esta ficha radica en que permite ejecutar un modelo de investigacion agentica de escala frontier en Apple Silicon con memoria unificada, manteniendo una divergencia KL media de 0,0655 frente al checkpoint FP8 de referencia. Requiere un Mac con 512 GB de memoria unificada o un cluster de dos nodos Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + lenguaje), layout `glm5_next` en `mlx-vlm`; hiperconexiones y routers en BF16/F32 |
| Parametros totales | 321.000 millones |
| Parametros activos | 8 de 288 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (`group_size=64`, escalas float16) en proyecciones lineales de lenguaje y expertos MoE enrutados; torre de vision, normas, hiperconexiones y routers en BF16/F32 upstream |
| Idiomas soportados | no disponible (la evaluacion del cuantizador menciona texto en ingles y coreano) |
| Licencia | MIT, con atribucion en NOTICE, coincidente con perplexity-ai/hydra-1-flash |
| Formato de pesos | safetensors (47 shards, 334,24 GB), libreria MLX |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 321.000 millones de parametros con 288 expertos por capa y 8 activos por token, derivado de zai-org/GLM-5.3-Flash. Los pesos upstream se publican como FP8-GPTQ fusionados. La cuantizacion de Xylolabs convierte las proyecciones lineales del lenguaje y los expertos MoE enrutados a 8 bits affine con `group_size=64` y escalas float16, mientras que la torre de vision, las normas, las hiperconexiones y los routers permanecen en BF16/F32 del upstream. El resultado se empaqueta en el layout nativo `glm5_next` de `mlx-vlm`, con todos los ficheros de tokenizer, plantilla de chat y procesador de vision incluidos.

El post-entrenamiento de Perplexity es RL puro sobre el modelo base: LoRA de rango 32, CISPO con centrado top-k de puntuaciones, entrenamiento con esfuerzo mixto (niveles `low`, `high` y `max`) y modelado de latencia en ruta critica y coste de herramientas. No hay supervision sobre los mensajes entre agentes. El entrenamiento abarco aproximadamente 212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 dias. Los pares del sistema multiagente comparten los mismos pesos de politica, ejecutan busquedas web y codigo en un sandbox de JavaScript y se coordinan de forma asincrona mediante un tablero de mensajes compartido.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline `image-text-to-text`), con entrada de imagenes y texto.
- Investigacion web agentica: busqueda web y ejecucion de codigo en sandbox JavaScript.
- Razonamiento multi-paso y coordinacion multiagente asincrona sobre un tablero de mensajes compartido, con pesos compartidos entre pares.
- Escalado de equipo de agentes de K=1 a K=4, con generalizacion zero-shot a K=8 y K=16.
- Niveles de esfuerzo de razonamiento configurables (`low`, `high`, `max`).
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada, aunque la ejecucion de herramientas (busqueda web, sandbox de codigo) forma parte del entrenamiento.
- Capacidades multilingues: no disponible como lista; la evaluacion del cuantizador usa texto en ingles y coreano.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion web automatizada en produccion: el modelo puede lanzar busquedas web y ejecutar codigo en un sandbox JavaScript para sintetizar respuestas documentadas, gracias al post-entrenamiento RL especifico para investigacion web.
- Sistemas multiagente de analisis: desplegar K pares con los mismos pesos coordinados por un tablero de mensajes permite reducir la latencia modelada de 97 a 69,3 minutos al pasar de K=1 a K=4 en esfuerzo `high`, con recompensa media creciente de 65,5% a 80,6%.
- Investigacion legal y financiera asistida: en evaluaciones independientes de Vals AI (Legal Research Bench v2 y Finance Agent v2.1) el modelo se situa en la frontera coste-precision, adecuado para flujos de recuperacion documental con herramientas externas.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, puede procesar capturas, graficos y paginas escaneadas junto con texto para tareas de extraccion y sintesis.
- Ejecucion local en Apple Silicon para prototipado de agentes: la cuantizacion MLX 8-bit permite cargar el modelo en un Mac con 512 GB de memoria unificada mediante `mlx-vlm`, util para desarrollo y validacion sin infraestructura de GPU NVIDIA.
- Evaluacion comparativa de cuantizaciones: el repo incluye metricas KL y Top-1 frente al checkpoint FP8, lo que permite elegir entre variantes de 8, 6, 4 y 3 bits segun la memoria disponible (de 334,24 GB a 143,98 GB).
- Pipelines de generacion de codigo asistida en sandbox: el entrenamiento incluye ejecucion de codigo en JavaScript, apto para tareas de resolucion de problemas con verificacion ejecutable.

## Benchmarks y rendimiento

Evaluacion del cuantizador frente al checkpoint FP8 upstream dequantizado a BF16, sobre WikiText-2, transcripciones de chat formateadas y texto retenido en ingles y coreano (ventanas de 512 tokens):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59% | 94,27% | 7/7 |
| Xylolabs MLX-6bit | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86% | 94,46% | 6/7 |
| Xylolabs MLX-4bit | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99% | 91,46% | 7/7 |
| Xylolabs MLX-3bit | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68% | 87,54% | 6/7 |

La variante de 3 bits esta por debajo de 4,5 bpw y se indica para entornos con memoria limitada. El desglose completo, graficas y registros CSV estan en BENCHMARKS.md y accuracy-by-size.csv del repositorio.

Resultados del modelo base en WANDR (recompensa media en esfuerzos `low`, `high` y `max`):

| Configuracion | Resultado |
|---|---|
| Hydra K=1 frente a GLM-5.3-Flash | Mejora de mas de 35 puntos porcentuales a esfuerzo equivalente |
| Hydra K=1 frente a Claude Sonnet 5.5 | Lo supera |
| Hydra K=1 frente a Claude Opus 5.5 | Lo iguala con menor coste por tarea |
| K=1 a K=4 en esfuerzo `high` | Recompensa media de 65,5% a 80,6%; latencia modelada de 97 a 69,3 minutos |
| Generalizacion zero-shot | K=8 y K=16 |

En evaluaciones independientes de Vals AI (Legal Research Bench v2 y Finance Agent v2.1) con harness y herramientas de recuperacion externos, Hydra (K=1) aparece como el modelo open-weight numero 1 en Legal Research Bench v2, comparado con GLM-5.3-Flash, GPT-6.2 Sol y modelos de la frontera coste-precision.

## Requisitos de hardware

- Memoria: requiere un Mac con 512 GB de memoria unificada o un cluster de dos nodos Apple Silicon, segun indica la model card del cuantizador.
- Tamano en disco: 334,24 GB en 47 shards safetensors.
- GPU recomendadas: Apple Silicon con memoria unificada de 512 GB (Mac Studio o Mac Pro de gama alta) o cluster de dos nodos Apple Silicon. No se indica compatibilidad con GPU NVIDIA para este formato MLX.
- Cabe en GPU consumer: no; el tamano de 334,24 GB excede la VRAM de cualquier GPU consumer (RTX 4090 con 24 GB, por ejemplo).
- Opciones de despliegue: `mlx-vlm` desde la rama `main` con soporte `glm5_next`. Otras variantes del mismo autor para otros entornos: GGUF, NVFP4, MLX-6bit, MLX-4bit y MLX-3bit.
- Latencia y throughput: no disponible para esta cuantizacion. Como referencia del modelo base, el entrenamiento se realizo sobre 1.000 GPU NVIDIA GB300 durante unos 5 dias para 212.000 millones de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra 1 Flash MLX-8bit (esta ficha) | 321B MoE, 8/288 activos | no disponible | Mean KL 0,0655 frente a FP8; Top-1 Wiki 95,59% | MIT | Hugging Face, formato MLX |
| Hydra 1 Flash MLX-4bit | 321B MoE, 8/288 activos | no disponible | Mean KL 0,1282; Top-1 Wiki 90,99% | MIT | Hugging Face, formato MLX |
| GLM-5.3-Flash (modelo base) | 321B MoE, 8/288 activos | no disponible | Referencia; Hydra K=1 lo supera en mas de 35 puntos en WANDR | MIT | Hugging Face, FP8-GPTQ |
| Claude Sonnet 5.5 | no disponible | no disponible | Superado por Hydra K=1 en WANDR a esfuerzo equivalente | propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | Igualado por Hydra K=1 con menor coste por tarea en WANDR | propietaria | API |

## Limitaciones y advertencias

- Requisito de hardware muy elevado: 512 GB de memoria unificada en Apple Silicon o un cluster de dos nodos; no es desplegable en GPU consumer ni en servidores convencionales.
- La cuantizacion de 8 bits introduce divergencia respecto al checkpoint FP8: KL de chat de 0,1553, notablemente superior a la KL de WikiText-2 (0,0167), lo que sugiere mayor sensibilidad en conversacion formateada.
- La variante de 3 bits esta por debajo de 4,5 bpw y presenta un Mean KL de 0,2260; no recomendada para tareas sensibles a la precision.
- No hay datos publicados sobre sesgos conocidos, riesgo de alucinacion especifico ni cobertura de idiomas en la informacion disponible.
- La longitud de contexto no esta documentada; no debe asumirse una ventana concreta para planificacion de produccion.
- El post-entrenamiento RL no supervisa los mensajes entre agentes, por lo que el comportamiento de coordinacion multiagente puede ser menos predecible en dominios fuera de la investigacion web.
- Licencia MIT con atribucion obligatoria en NOTICE; el uso comercial esta permitido, pero debe conservarse la atribucion.
- El modelo esta orientado a investigacion web y ejecucion de codigo en sandbox; su uso fuera de esos dominios no ha sido validado en las evaluaciones publicadas.
- La libreria `mlx-vlm` debe usarse desde la rama `main` con soporte `glm5_next`; versiones estables anteriores pueden no cargar el modelo.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/hydra-1-flash-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Harness y CLI de Hydra: https://github.com/perplexityai/hydra
- Informe tecnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Benchmark Legal Research Bench v2 de Vals AI: https://www.vals.ai/benchmarks/legal_research
