# Xylolabs/Llama-3.1-8B-MLX-4bit

## Resumen

Llama-3.1-8B-MLX-4bit es una cuantizacion de 4 bits del modelo base Llama 3.1 8B de Meta, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El repositorio ocupa 4,7 GB y esta pensado para desarrolladores que quieren ejecutar un modelo de 8.000 millones de parametros en equipos con memoria unificada de gama alta (Mac con chip M-series) sin recurrir a GPUs dedicadas.

La relevancia de esta ficha radica en que aplica una cuantizacion mixta 4/6 bits con optimizacion de pesos de segundo orden (OBS/GPTQ), lo que reduce el impacto de la cuantizacion frente a un 4-bit ingenuo: segun la model card, la divergencia KL respecto al BF16 original es de 0,037686 en WikiText-2 con un top-1 del 90,66 %. Al partir de los pesos base (no instruction-tuned) de Llama 3.1, el modelo sirve como base para fine-tuning o para tareas de completado de texto, no como asistente conversacional listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.000 millones (base: meta-llama/Llama-3.1-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B; no verificada en la model card) |
| Tipos de cuantizacion | Mixta 4/6 bits (grupo de 64; 6 bits en 8 capas `mlp.down_proj` y 8 capas `self_attn.v_proj`, 4 bits en el resto; escalas, sesgos y normas en bfloat16) |
| Idiomas soportados | no disponible (la model card no lo detalla; Llama 3.1 soporta oficialmente 8 idiomas) |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint base `meta-llama/Llama-3.1-8B@d04e592b`, un transformer decoder-only con atencion causal estandar (no es MoE ni SSM). No se ha reentrenado: los pesos se convierten a MLX y se cuantizan con un esquema mixto de 4 y 6 bits por grupo de 64, manteniendo escalas, sesgos y normas en bfloat16. Las 16 capas seleccionadas para 6 bits son las proyecciones `mlp.down_proj` y `self_attn.v_proj`, que suelen ser mas sensibles a la cuantizacion.

La innovacion tecnica destacable es el proceso de optimizacion de pesos en dos pasadas por capas con metodos de segundo orden (OBS/GPTQ), incluyendo `lm_head`, sobre 192 secuencias de texto de 1024 tokens. Esto permite una cuantizacion de 4 bits con perdida de calidad medida y documentada: KL de 0,037686 y top-1 del 90,66 % en WikiText-2 (80 chunks de 512), y KL de 0,025261 con top-1 del 91,38 % en texto held-out (40 chunks de 512). No se documenta RLHF, DPO ni instruction tuning; el modelo es base.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas soportados por Llama 3.1 (la model card no detalla la lista).
- Razonamiento y conocimiento general heredados del checkpoint base Llama 3.1 8B.
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas en esta cuantizacion).
- No es un modelo instruction-tuned: no esta optimizado para seguir instrucciones conversacionales ni para tool calling nativo.
- No soporta vision, audio ni modo de razonamiento explicito (etiquetas think).
- Compatible con el ecosistema `mlx-lm` (generacion, carga de modelos cuantizados, fine-tuning con LoRA en MLX).

## Casos de uso

- Fine-tuning con LoRA en Apple Silicon: al ser un checkpoint base cuantizado a 4 bits y con soporte en `mlx-lm`, sirve como punto de partida para adaptar el modelo a dominios concretos en un Mac con memoria unificada, evitando el coste de una GPU dedicada.
- Prototipado local de aplicaciones de generacion de texto: desarrolladores que quieran validar prompts, plantillas y pipelines de completado en un portatil Mac antes de desplegar en infraestructura con GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL y top-1 frente al BF16 original y frente a su variante de 8 bits, lo que lo convierte en una referencia practica para medir el coste de calidad de cuantizar a 4 bits.
- Generacion de codigo en entornos de desarrollo local: el modelo base mantiene capacidades de completado de codigo de Llama 3.1 8B, util para autocompletado offline en editores sobre macOS.
- Investigacion en tecnicas de cuantizacion: el esquema mixto 4/6 bits con OBS/GPTQ y los ficheros `accuracy-by-size.csv` y `BENCHMARKS.md` sirven como caso de estudio reproducible para comparar metodos de cuantizacion.
- Despliegue en entornos con restricciones de conectividad o privacidad: al ejecutarse localmente con MLX, no requiere enviar datos a servicios externos, lo que encaja en escenarios con requisitos de soberania de datos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad respecto al BF16 original (`meta-llama/Llama-3.1-8B@d04e592b`), no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K no aparecen).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,64 GB | 0,037686 | 90,66 % | 0,025261 | 91,38 % |
| Xylolabs MLX 8-bit | 8,54 GB | 0,000610 | 98,190 % | 0,000529 | 98,390 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,7 GB; en la practica se necesita algo mas para el contexto y los buffers de inferencia (del orden de 6-8 GB para contextos moderados).
- Plataforma objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No esta pensado para GPUs NVIDIA ni CUDA.
- Cabe en Mac consumer con 16 GB de memoria unificada o superior; con 8 GB puede ser ajustado segun la longitud de contexto.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card) con `mlx_lm.generate`; tambien existen variantes GGUF del mismo autor para llama.cpp, pero este repositorio concreto es MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-MLX-4bit | 8B | 128K (heredado) | MLX safetensors | 4,64 GB | Llama 3.1 | Cuantizacion mixta 4/6 bits con OBS/GPTQ |
| Xylolabs/Llama-3.1-8B-MLX-8bit | 8B | 128K (heredado) | MLX safetensors | 8,54 GB | Llama 3.1 | Misma base, 8 bits, KL 0,000610 |
| Xylolabs/Llama-3.1-8B-GGUF | 8B | 128K (heredado) | GGUF | no disponible | Llama 3.1 | Variante para llama.cpp del mismo autor |
| meta-llama/Llama-3.1-8B | 8B | 128K | safetensors (BF16) | ~16 GB | Llama 3.1 | Modelo base original de Meta |

## Limitaciones y advertencias

- Es un modelo base, no instruction-tuned: no responde bien a instrucciones conversacionales sin fine-tuning o prompting adecuado.
- La cuantizacion a 4 bits introduce perdida de calidad medible (KL 0,037686 en WikiText-2, top-1 90,66 %), superior a la de la variante de 8 bits del mismo autor.
- Riesgo de alucinacion inherente a Llama 3.1 8B, no mitigado por la cuantizacion.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales) y obliga a cumplir la Acceptable Use Policy; es necesario revisar `LICENSE`, `USE_POLICY.md` y `NOTICE` del repositorio.
- Solo ejecutable en Apple Silicon con MLX; no hay soporte CUDA en este repositorio.
- La model card no detalla los idiomas soportados ni la longitud de contexto efectiva tras la cuantizacion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Repositorio con muy poca traccion (236 descargas, 0 likes) y creado en diciembre de 2026; conviene verificar la integridad de los pesos antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante GGUF: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
