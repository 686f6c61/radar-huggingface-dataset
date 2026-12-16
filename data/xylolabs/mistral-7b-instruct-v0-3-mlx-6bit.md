# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit

## Resumen

`Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit` es una version cuantizada a 6 bits en formato MLX affine del modelo `mistralai/Mistral-7B-Instruct-v0.3`, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un transformer denso de 7B parametros afinado para instrucciones por Mistral AI, con vocabulario extendido a 32768 tokens, soporte de function calling y tokenizador v3.

La cuantizacion se realizo con OBS/GPTQ en grupos de 64, manteniendo proyecciones de atencion y MLP en 6 bits, embeddings y LM head en 8 bits, y RMSNorms en BF16. El resultado ocupa 5.957 GB (6.57 bits por peso) y conserva una divergencia KL de 0.001894 frente al BF16 en WikiText-2, con un 97.90 % de acuerdo top-1, lo que lo hace adecuado para inferencia local en Mac con memoria unificada.

Es relevante porque permite ejecutar un modelo instructivo de 7B con calidad cercana al original en portatiles y equipos Apple Silicon sin GPU dedicada, usando la libreria `mlx-lm` y pesos safetensors listos para `mlx_lm.generate`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral-7B-v0.3) |
| Parametros totales | 7B (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6-bit MLX affine, group size 64 (OBS/GPTQ); embeddings y LM head en 8-bit; RMSNorms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards: `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors` |

## Arquitectura y entrenamiento

El modelo base es Mistral-7B-Instruct-v0.3, un transformer denso de 7B parametros derivado de Mistral-7B-v0.3 y afinado para instrucciones. Respecto a v0.2 incorpora vocabulario ampliado a 32768 tokens, tokenizador v3 y soporte de function calling. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La version de Xylolabs aplica cuantizacion post-entrenamiento con OBS/GPTQ en formato MLX affine con group size 64. Las proyecciones de atencion (`q/k/v/o_proj`) y de MLP (`gate/up/down_proj`) se cuantizan a 6 bits; los embeddings de tokens y la LM head se mantienen en 8 bits; las RMSNorms permanecen en BF16. El modelo base esta fijado al commit `c170c708c41d`. Xylolabs publica tambien variantes de 8, 4 y 3 bits con la misma metodologia.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Razonamiento y respuesta a instrucciones multi-turno.
- Soporte de function calling y tool calling (heredado de Mistral-7B-Instruct-v0.3).
- Tokenizador v3 con vocabulario de 32768 tokens.
- Ejecucion nativa en Apple Silicon mediante `mlx-lm`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.chat` en un Mac con memoria unificada suficiente para 6 GB de pesos, ofreciendo un chatbot privado sin conexion a la nube.
- Automatizacion de tareas de oficina en portatil: resumenes, redaccion y clasificacion de documentos en local, aprovechando que el modelo cabe en equipos Apple Silicon de gama alta.
- Integracion en pipelines de function calling: el modelo base soporta tool calling, por lo que puede invocarse desde scripts que orquesten APIs externas con el formato de herramientas de Mistral.
- Prototipado de agentes conversacionales: usar la variante 6-bit como sustituto economico del BF16 durante desarrollo y pruebas en local antes de desplegar en servidor.
- Evaluacion comparativa de cuantizaciones: al existir variantes 8/6/4/3 bits del mismo autor con metricas KL publicadas, sirve para medir el impacto de la cuantizacion en una tarea concreta antes de elegir formato.
- Generacion de codigo asistida en editor local: el modelo base tiene capacidad de generacion de codigo, y la version 6-bit reduce el consumo de memoria frente al BF16 para uso interactivo en IDE.
- Educacion e investigacion: ejecutar experimentos de prompting y evaluacion de modelos instructivos en equipos sin GPU NVIDIA, con pesos safetensors y licencia Apache 2.0.

## Benchmarks y rendimiento

Metricas publicadas por el autor frente al modelo base BF16 (`mistralai/Mistral-7B-Instruct-v0.3`). KL divergence (menor es mejor) y acuerdo top-1 en WikiText-2 (80 chunks de 512) y texto held-out (40 chunks de 512), con token de inicio ID 1 por chunk.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7.701 | 0.000540 | 98.60 | 0.000732 | 98.65 | 6/7 |
| Xylolabs MLX 6-bit | 5.957 | 0.001894 | 97.90 | 0.002579 | 97.77 | 6/7 |
| Xylolabs MLX 4-bit | 4.203 | 0.021049 | 93.50 | 0.025143 | 93.57 | 6/7 |
| Xylolabs MLX 3-bit | 3.390 | 0.102687 | 86.45 | 0.133357 | 84.07 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 6 GB para los pesos en 6-bit, mas overhead de contexto y buffers; se recomienda al menos 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante `mlx-lm`.
- No esta pensado para GPU NVIDIA; el formato MLX es especifico de Apple Silicon.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 6-bit | 7B | no disponible | 6-bit MLX (5.957 GB) | Apache 2.0 | Hugging Face, libreria mlx |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 8-bit | 7B | no disponible | 8-bit MLX (7.701 GB) | Apache 2.0 | Hugging Face, libreria mlx |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 4-bit | 7B | no disponible | 4-bit MLX (4.203 GB) | Apache 2.0 | Hugging Face, libreria mlx |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7B | no disponible | BF16 | Apache 2.0 | Hugging Face |

La variante 6-bit ocupa un 22.6 % menos que la 8-bit con un aumento de KL de 0.001894 frente a 0.000540; la 4-bit reduce el tamano a 4.203 GB pero eleva la KL a 0.021049. La 6-bit se situa como punto intermedio entre calidad y memoria.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de 7B; no se han publicado evaluaciones especificas de factualidad para esta cuantizacion.
- La cuantizacion introduce degradacion medible: KL de 0.001894 y acuerdo top-1 del 97.90 % frente al BF16, por lo que tareas sensibles a precision pueden verse afectadas.
- El formato MLX solo es ejecutable en Apple Silicon; no es portable a CUDA sin reconversion.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales segun la model card de Mistral AI; conviene revisar la licencia upstream.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- El recuento de descargas (391) y likes (0) indica un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria mistral-inference: https://github.com/mistralai/mistral-inference
