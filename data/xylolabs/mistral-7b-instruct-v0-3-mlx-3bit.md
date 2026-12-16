# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-3bit es una cuantizacion a 3 bits en formato MLX affine del modelo instruct mistralai/Mistral-7B-Instruct-v0.3 (commit fijado `c170c708c41d`), publicada por Xylolabs. El objetivo es ofrecer una version de 3,390 GB (3,74 bits por peso) pensada para entornos Apple Silicon con memoria limitada, donde el modelo original en BF16 (~14,5 GB) no cabe o deja poco margen. La cuantizacion se ha realizado con OBS/GPTQ y un mapa de precision mixta que protege determinadas capas.

El modelo base es un transformer decoder-only de 7B parametros de Mistral AI, con vocabulario extendido a 32.768 tokens, tokenizer v3 y soporte de function calling. Esta version cuantizada mantiene la licencia Apache 2.0 del original y se distribuye en un unico fichero `model.safetensors` compatible con la libreria `mlx-lm`.

Su relevancia actual radica en que permite ejecutar un modelo instruct de 7B en Macs con 8-16 GB de memoria unificada, a costa de una perdida de fidelidad medible frente a BF16 (KL de 0,1027 en WikiText-2 y 86,45 % de acuerdo top-1), documentada explicitamente por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3, GQA, RoPE, SwiGLU) |
| Parametros totales | 7B (modelo base); pesos cuantizados en el repo: 3,390 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B-v0.3 soporta 32.768 tokens segun documentacion upstream, no confirmado en esta ficha) |
| Tipos de cuantizacion | 3-bit affine con mapa de precision mixta: v_proj a 6 bits (grupo 64), q/k/o_proj y MLP a 3 bits (grupo 64, OBS/GPTQ), embeddings y LM head a 8 bits, RMSNorms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.3, un transformer decoder-only de 7B parametros desarrollado por Mistral AI. Respecto a v0.2, v0.3 amplia el vocabulario a 32.768 tokens, incorpora el tokenizer v3 y anade soporte de function calling. El proceso de instruccion del modelo base no se detalla en la informacion proporcionada (no se especifican volumen de tokens, composicion del dataset ni si hubo RLHF o DPO).

La contribucion especifica de esta publicacion es la cuantizacion: se aplica OBS/GPTQ para minimizar el error de reconstruccion en las proyecciones de atencion y MLP, se protege `v_proj` de las 32 capas a 6 bits para preservar calidad, y se mantienen embeddings y LM head a 8 bits. El resultado son 3,74 bits por peso efectivos y un fichero de 3,390 GB. El autor publica tambien variantes de 4, 6 y 8 bits con la misma metodologia.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Razonamiento y respuesta a instrucciones en un solo turno y multi-turno.
- Soporte de function calling / tool calling (heredado de Mistral-7B-Instruct-v0.3).
- Tokenizer v3 con vocabulario de 32.768 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base es principalmente ingles, pero no se confirma en esta ficha).
- No se documentan capacidades de vision, audio ni modo thinking.
- Ejecucion nativa en Apple Silicon mediante MLX, con `mlx_lm` como libreria de referencia.

## Casos de uso

- Asistente local en Mac con memoria limitada: el modelo cabe en equipos con 8-16 GB de memoria unificada gracias a sus 3,390 GB de pesos, permitiendo inferencia offline sin GPU dedicada.
- Generacion de codigo asistida en un IDE local: el modelo base soporta function calling y puede integrarse en flujos de autocompletado o generacion de fragmentos de codigo, aunque la cuantizacion a 3 bits degrada la fidelidad frente a BF16.
- Automatizacion de tareas con tool calling: gracias al soporte de function calling de v0.3, se puede usar en pipelines que invocan APIs o funciones locales en un entorno de escritorio Apple Silicon.
- Chatbot de atencion al cliente en prototipos: para demos y pruebas internas donde el coste de inferencia en la nube no es viable y la calidad no es critica.
- Resumen y reescritura de documentos en local: adecuado para procesar texto de forma privada en el dispositivo, siempre que se acepte la perdida de calidad documentada (86,45 % de acuerdo top-1).
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de 3 bits frente a las variantes de 4, 6 y 8 bits del mismo autor en tareas de generacion.
- Experimentacion en investigacion con Apple Silicon: permite reproducir experimentos de inferencia de 7B en hardware de consumo sin acceso a GPUs de datacenter.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a Mistral-7B-Instruct-v0.3 en BF16 (divergencia KL, menor es mejor, y acuerdo top-1):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,701 | 0,000540 | 98,60 | 0,000732 | 98,65 | 6/7 |
| Xylolabs MLX 6-bit | 5,957 | 0,001894 | 97,90 | 0,002579 | 97,77 | 6/7 |
| Xylolabs MLX 4-bit | 4,203 | 0,021049 | 93,50 | 0,025143 | 93,57 | 6/7 |
| Xylolabs MLX 3-bit | 3,390 | 0,102687 | 86,45 | 0,133357 | 84,07 | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 3,4 GB de pesos mas overhead de activaciones y KV cache; encaja en Macs con 8 GB de memoria unificada, con margen comodo en 16 GB.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 en sus variantes con memoria unificada suficiente); el formato MLX no esta pensado para GPUs NVIDIA o AMD.
- Cabe en consumer GPU: si, en Macs Apple Silicon de gama de entrada; no aplica a GPUs de consumo x86 con CUDA.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX) mediante `mlx_lm.generate`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit | 7B (3,390 GB cuantizado) | no disponible | Apache 2.0 | safetensors (MLX) | Cuantizacion 3-bit OBS/GPTQ, solo Apple Silicon |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit | 7B (4,203 GB) | no disponible | Apache 2.0 | safetensors (MLX) | Misma metodologia, 4 bits; KL 0,0210 en WikiText-2 |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit | 7B (7,701 GB) | no disponible | Apache 2.0 | safetensors (MLX) | Misma metodologia, 8 bits; KL 0,00054 en WikiText-2 |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7B | no disponible en la informacion | Apache 2.0 | safetensors | Modelo base sin cuantizar, ~14,5 GB |

No se dispone de datos de benchmarks estandar para comparar frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una degradacion notable: KL de 0,1027 en WikiText-2 y 86,45 % de acuerdo top-1 frente a BF16, muy superior al error de las variantes de 4, 6 y 8 bits. El propio autor la etiqueta como "for memory-limited use".
- Riesgo de alucinacion incrementado respecto al modelo base por la perdida de fidelidad en la distribucion de tokens.
- El formato MLX solo es ejecutable en Apple Silicon mediante `mlx-lm`; no es portable a ecosistemas CUDA ni a llama.cpp sin conversion adicional.
- Idiomas soportados no documentados en la informacion proporcionada; el modelo base esta orientado principalmente al ingles.
- Longitud de contexto no confirmada en la informacion disponible; conviene verificar la del modelo base antes de usarlo en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir las condiciones de atribucion y aviso de la licencia.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Modelo con muy baja adopcion (379 descargas, 0 likes en el momento de la consulta): no hay validacion comunitaria extensa de su calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria mistral-inference: https://github.com/mistralai/mistral-inference
