# ridloabelian/nusahukum-qwen3-8b-mlx-4bit

## Resumen

NusaHukum-8B v1.0 (MLX 4-bit) es una cuantizacion en formato MLX de 4 bits del modelo NusaHukum-8B, un LLM especializado en derecho estatutario indonesio y en la deteccion de "fake pasal" (articulos legales inventados o citados de forma incorrecta). Lo desarrolla el autor ridloabelian como parte del ecosistema NusaStack, una suite de IA soberana para Indonesia. El modelo se obtiene fusionando el adaptador PEFT LoRA `ridloabelian/nusahukum-qwen3-8b-lora` sobre el modelo base `Qwen/Qwen3-8B` y convirtiendo el resultado con `mlx_lm.convert`.

La relevancia de esta variante concreta reside en su formato: pesos MLX 4-bit con `q-bits=4` y `q-group-size=64`, pensados para ejecutarse en Apple Silicon con memoria unificada. El autor indica un minimo de aproximadamente 6 GB de memoria unificada para inferencia, con recomendacion de 16 GB o mas para contextos largos. El repositorio ocupa 4,6 GB y se distribuye bajo licencia Apache-2.0, con soporte declarado para indonesio (id) e ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-8B); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona "konteks panjang" sin cifra) |
| Tipos de cuantizacion | MLX 4-bit affine safetensors (`q-bits=4`, `q-group-size=64`); existe variante GGUF Q4_K_M en otro repo |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors cuantizados en formato MLX |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de un merge de LoRA. Segun la model card, el procedimiento es: partir de `Qwen/Qwen3-8B` (Apache-2.0), aplicar `merge_and_unload` con el adaptador PEFT LoRA `ridloabelian/nusahukum-qwen3-8b-lora` y convertir el resultado a MLX 4-bit mediante `mlx_lm.convert` con `q-bits=4` y `q-group-size=64`.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones tecnicas especificas del adaptador LoRA mas alla de su dominio de especializacion (derecho indonesio y anti-fake-pasal). El autor incluye verificacion mediante un test de humo de inferencia (`mlx_smoke_test.txt`) y sumas de comprobacion (`checksums.sha256`).

## Capacidades

- Generacion de texto en indonesio e ingles, con especializacion en derecho estatutario indonesio.
- Deteccion y correccion de "fake pasal": articulos legales inventados o citas normativas incorrectas.
- Explicacion de obligaciones y requisitos legales (por ejemplo, notificacion de violaciones de datos personales segun la UU PDP n.º 27 de 2022).
- Conversacion multi-turno mediante `mlx_lm.chat`.
- Generacion con limite de tokens configurable (`--max-tokens`).
- Capacidades de razonamiento y codigo heredadas de Qwen3-8B: no verificadas en la informacion disponible para esta variante.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistencia legal en indonesio: el modelo responde consultas sobre normativa estatutaria (por ejemplo, la UU PDP n.º 27 de 2022) en lenguaje natural, lo que permite desplegar un asistente legal interno sin salir del ecosistema Apple.
- Revision de citas normativas: dado su enfoque anti-fake-pasal, es adecuado para comprobar si un articulo citado en un borrador existe y corresponde a la norma indicada, reduciendo el riesgo de referencias inventadas en documentos legales.
- Formacion y onboarding juridico: generacion de explicaciones breves de obligaciones legales para equipos no juristas, con la ventaja de ejecutarse localmente en un Mac.
- Prototipado en Apple Silicon: gracias al formato MLX 4-bit y al minimo de ~6 GB de memoria unificada, sirve para experimentar con un LLM especializado en un portatil Mac sin GPU dedicada.
- Integracion en pipelines documentales: mediante `mlx_lm.generate` se puede invocar desde scripts para clasificar o resumir fragmentos normativos en lotes.
- Evaluacion comparativa con NusaBench: el modelo forma parte de NusaStack y se puede evaluar frente al dataset `ridloabelian/nusahukum-bench` para medir su comportamiento en tareas legales indonesias.
- Demo interactiva: el autor publica un Space (`ridloabelian/nusahukum-playground`) para probar el modelo sin instalacion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia el dataset `ridloabelian/nusahukum-bench` y el informe tecnico NusaBench 1.0 (arXiv:2612.31735), pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni de tareas legales en la model card proporcionada.

## Requisitos de hardware

- Memoria minima estimada: ~6 GB de memoria unificada en Apple Silicon, segun la model card.
- Recomendacion del autor: Mac con 16 GB o mas para contextos largos.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; no se indican requisitos para GPU NVIDIA.
- Compatibilidad con GPU consumer: disenado para Mac; no se declara soporte para RTX 4090 u otras GPU consumer en esta variante (existe una variante GGUF Q4_K_M para otros entornos).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`); variante GGUF + Ollama en `ridloabelian/nusahukum-qwen3-8b-gguf`.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 4,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaHukum-8B MLX 4-bit (este) | No disponible (base Qwen3-8B) | No disponible | MLX 4-bit safetensors | Apache-2.0 | Hugging Face, 25 descargas |
| Qwen/Qwen3-8B (base) | 8B (segun nombre del modelo) | No disponible | Safetensors | Apache-2.0 | Hugging Face |
| NusaHukum-8B GGUF Q4_K_M | No disponible | No disponible | GGUF | Apache-2.0 | Hugging Face (`ridloabelian/nusahukum-qwen3-8b-gguf`) |
| NusaHukum-8B LoRA adapter | No aplica (adaptador) | No disponible | PEFT LoRA | Apache-2.0 | Hugging Face (`ridloabelian/nusahukum-qwen3-8b-lora`) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros del repositorio figura como no verificado; no se deben inferir tamano de pesos ni VRAM a partir de el.
- La especializacion legal se limita al derecho indonesio; su utilidad fuera de ese ordenamiento no esta documentada.
- Solo se declaran indonesio e ingles como idiomas soportados; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion en citas normativas: aunque el modelo esta orientado a evitar "fake pasal", no se aportan metricas que cuantifiquen esa fiabilidad.
- La cuantizacion 4-bit puede degradar la precision respecto al modelo base; no se publican comparativas de calidad.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que usar la variante GGUF.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B y del adaptador LoRA.
- El modelo tiene un uso muy bajo (25 descargas, 0 likes) y fue creado y actualizado en diciembre de 2026; no hay validacion independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-mlx-4bit
- Adaptador PEFT LoRA: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-lora
- Variante GGUF + Ollama: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusahukum-bench
- Space interactivo: https://huggingface.co/spaces/ridloabelian/nusahukum-playground
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Coleccion Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
