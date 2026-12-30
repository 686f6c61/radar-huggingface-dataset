# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit

## Resumen
Mistral-7B-Instruct-v0.3-MLX-3bit es una version cuantizada a 3 bits de `mistralai/Mistral-7B-Instruct-v0.3`, distribuida por Xylolabs. Se trata de pesos MLX (formato affine de 3 bits, 3,74 bits por peso) generados para ejecutar el modelo en Apple Silicon con memoria muy limitada. El repositorio ocupa 3,4 GB (el checkpoint de pesos son 3,390 GB segun la model card) y se publica bajo licencia Apache 2.0.

El modelo base es un transformer decoder-only de 7B parametros de Mistral AI, con vocabulario ampliado a 32768 tokens, tokenizer v3 y soporte de function calling. La cuantizacion aplica OBS/GPTQ a las proyecciones q/k/o y MLP en 3 bits, protege `v_proj` de las 32 capas en 6 bits, mantiene embeddings y LM head en 8 bits y los RMSNorm en BF16, buscando limitar la perdida de calidad frente a una cuantizacion uniforme a 3 bits.

Es relevante ahora porque permite ejecutar en local un modelo instruct de 7B con function calling en equipos con poca memoria unificada, y porque el autor publica la tasa de acuerdo top-1 frente al BF16 original (84-86 %), de modo que el usuario puede medir el coste real de bajar por debajo de 4,5 bits por peso. No obstante, la caida de KL respecto a las variantes 4-bit es notable (0,103 frente a 0,021 en WikiText-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B v0.3), pesos MLX affine cuantizados |
| Parametros totales | 7B (modelo base); parametros del checkpoint cuantizado no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base v0.3 usa ventana deslizante y contexto de 32k, pero este dato no aparece en la ficha del repo) |
| Tipos de cuantizacion | 3-bit affine con group size 64 (OBS/GPTQ) en q/k/o y MLP; 6-bit affine en `v_proj` de las 32 capas; 8-bit affine en embeddings y LM head; BF16 en RMSNorm |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`), ~3,74 bits por peso |

## Arquitectura y entrenamiento
La arquitectura es la del modelo base Mistral-7B-Instruct-v0.3: transformer decoder-only de 7B parametros, con 32 capas segun se desprende de la tabla de mapa de precision (`Attention v_proj (all 32 layers)`), tokenizer v3 y vocabulario de 32768 tokens introducido en v0.3. No es MoE ni un modelo hibrido SSM/attention. El modelo base es una afinacion instruct de Mistral-7B-v0.3 que anade soporte de function calling; los detalles de composicion del dataset de preentrenamiento y de ajuste (RLHF, DPO u otros) no aparecen en la informacion disponible.

El checkpoint distribuido no se ha reentrenado: es una cuantizacion posentrenamiento del BF16 original, fijado al commit `c170c708c41d`. Xylolabs aplica cuantizacion con metodo OBS/GPTQ a las proyecciones de atencion q/k/o y a las proyecciones MLP, y deja fuera de ese esquema de 3 bits las capas mas sensibles: `v_proj` pasa a 6 bits affine, embeddings y LM head a 8 bits y los RMSNorm permanecen en BF16. El resultado son 3,390 GB de pesos a 3,74 bpw. El autor publica las variantes MLX 8-bit, 6-bit, 4-bit y 3-bit, y un documento `BENCHMARKS.md` con la comparativa frente a alternativas de la comunidad.

## Capacidades
- Generacion de texto y conversacion multi-turno en formato instruct.
- Sigue instrucciones y responde en estilo chat mediante el tokenizer v3 del modelo base.
- Soporte de function calling y tool calling, heredado de Mistral-7B-Instruct-v0.3.
- Escritura y analisis de codigo y razonamiento basico, en la medida en que lo soporta el modelo base de 7B.
- Ejecucion local en Apple Silicon mediante `mlx-lm` (comando `mlx_lm.generate`).
- Capacidad de razonamiento multi-paso y uso como agente: no declarada explicitamente en la ficha del repo; depende del prompt y del modelo base.
- Multilingue: no disponible; no se especifica el conjunto de idiomas.
- Vision y audio: no disponibles; el pipeline es solo `text-generation`.

## Casos de uso
- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.generate` sobre Apple Silicon consumiendo 3,4 GB de pesos, lo que permite mantener un asistente instruct en equipos de 8 o 16 GB de memoria unificada sin depender de la nube.
- Integracion de un chatbot en una aplicacion de escritorio macOS: `mlx-lm` se invoca desde Python o mediante el CLI, y el checkpoint de 3,4 GB cabe en un bundle de aplicacion o en una descarga inicial razonable.
- Extraccion estructurada y function calling en un servidor hogareño: el modelo base soporta tools, de modo que puede decidir que funcion invocar en flujos simples de automatizacion del hogar o de scripts personales.
- Prototipado rapido de prompts y evaluacion de calidad: dado que el autor publica la divergencia KL y el acuerdo top-1 frente al BF16, sirve para comparar en una misma maquina el comportamiento de 3-bit, 4-bit y 6-bit antes de elegir formato para produccion.
- Generacion de texto y resumen en local sin conexion: para lotes pequeños de documentos personales en un portatil Mac, donde la privacidad o la falta de red impiden usar una API.
- Docencia y demos de cuantizacion: el mapa de precision y las metricas publicadas permiten illustrar en clase el impacto de bajar de 4,5 bits por peso sobre el acuerdo con el modelo original.
- Relleno y autocompletado de codigo en un editor para Mac con GPU integrada: con la ventana de contexto del modelo base y el formato instruct, puede ofrecer sugerencias de baja latencia en equipos sin GPU dedicada.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion frente al BF16 de `mistralai/Mistral-7B-Instruct-v0.3` (WikiText-2: 80 fragmentos de 512 tokens; texto de validacion externo: 40 fragmentos de 512; token de inicio ID 1 por fragmento). No hay resultados de MMLU, HumanEval, GSM8K ni de otras tareas agente o de razonamiento en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Validacion externa KL | Validacion externa top-1 (%) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,701 | 0,000540 | 98,60 | 0,000732 | 98,65 |
| Xylolabs MLX 6-bit | 5,957 | 0,001894 | 97,90 | 0,002579 | 97,77 |
| Xylolabs MLX 4-bit | 4,203 | 0,021049 | 93,50 | 0,025143 | 93,57 |
| Xylolabs MLX 3-bit | 3,390 | 0,102687 | 86,45 | 0,133357 | 84,07 |

No se han publicado resultados de benchmarks de tareas (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria unificada estimada: los pesos son 3,390 GB; sumando buffers de ejecucion y cache KV, la ejecucion requiere mas de 4 GB de memoria disponible. El autor no publica una cifra de pico.
- Entorno objetivo: Apple Silicon (tags `mlx` y `apple-silicon`). No hay pesos GGUF ni safetensors para `transformers` en este repo, por lo que no se ejecuta directamente en CUDA sin reconvertir.
- GPU recomendadas: no aplica en el sentido de GPU dedicada; el formato MLX esta pensado para chips Apple M1, M2, M3 y M4. No hay datos publicados de rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 8 GB o superior, al ser 3,39 GB de pesos en una cuantizacion de muy bajo ancho de bit.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API de Python). No se indican soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion (WikiText-2 KL / top-1) | Licencia | Formato y plataforma |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 3-bit | 7B (base) | no disponible | 0,102687 / 86,45 % | Apache 2.0 | MLX safetensors, Apple Silicon |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 4-bit | 7B (base) | no disponible | 0,021049 / 93,50 % | Apache 2.0 | MLX safetensors, Apple Silicon |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 6-bit | 7B (base) | no disponible | 0,001894 / 97,90 % | Apache 2.0 | MLX safetensors, Apple Silicon |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 8-bit | 7B (base) | no disponible | 0,000540 / 98,60 % | Apache 2.0 | MLX safetensors, Apple Silicon |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7B | no disponible en esta informacion | referencia | Apache 2.0 | safetensors, multiplataforma |

La model card menciona que existe una comparativa completa con alternativas de la comunidad en `BENCHMARKS.md`, pero no se han proporcionado los datos de esos rivales, por lo que la comparativa se limita a los formatos del mismo autor.

## Limitaciones y advertencias
- Perdida de fidelidad apreciable: el acuerdo top-1 frente al BF16 baja al 84,07 % en validacion externa (86,45 % en WikiText-2) y la KL sube a 0,133357, un orden de magnitud por encima de la variante 4-bit. El propio autor la etiqueta como "below 4.5 bits per weight: for memory-limited use".
- La cuantizacion no es uniforme: `v_proj` en 6 bits y embeddings y LM head en 8 bits implican que el ahorro de memoria se concentra en las proyecciones q/k/o y MLP; no es comparable bit a bit con otros checkpoints de 3 bits.
- Riesgo de alucinacion: inherente a un modelo instruct de 7B, y previsiblemente exacerbado por la cuantizacion agresiva, sobre todo en tareas largas y de razonamiento. No hay evaluaciones de alucinacion publicadas.
- Idiomas: la ficha no declara el conjunto de idiomas soportados; no se debe asumir cobertura multilingue sin verificar con el modelo base.
- Contexto: la ficha del repo no declara la longitud de contexto de esta variante; el modelo base v0.3 emplea ventana deslizante, comportamiento que debe validarse tras la cuantizacion.
- Licencia: Apache 2.0, por lo que el uso comercial esta permitido con las obligaciones de atribucion y aviso de licencia. Conviene conservar el aviso del modelo base de Mistral AI.
- Plataforma: los pesos son exclusivamente MLX; no son utilizables en `transformers`, vLLM ni llama.cpp sin reconversion, lo que limita su portabilidad fuera de Apple Silicon.
- No hay resultados publicados de MMLU, HumanEval ni GSM8K para este checkpoint; cualquier afirmacion de rendimiento en tareas debe medirse en el caso de uso concreto.
- Fecha de creacion y actualizacion del repo: diciembre de 2026; el checkpoint cuantiza el commit `c170c708c41d` del modelo base y no incorpora cambios posteriores de este.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-mlx-3bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de inferencia de Mistral: https://github.com/mistralai/mistral-inference
