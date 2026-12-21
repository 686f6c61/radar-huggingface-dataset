# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs. Se trata de una version optimizada para Apple Silicon que reduce el peso de los pesos originales en BF16 a aproximadamente 5,957 GB (6,57 bits por peso), manteniendo una fidelidad alta respecto al modelo original: la divergencia KL en WikiText-2 es de 0,001894 y la coincidencia top-1 con el modelo BF16 es del 97,90 %.

El modelo base es un transformer decoder-only de 7.000 millones de parametros, con vocabulario ampliado a 32.768 tokens, que soporta function calling y esta afinado para instrucciones. La cuantizacion se ha realizado con el metodo OBS/GPTQ, aplicando 6 bits a las proyecciones de atencion y MLP, 8 bits a los embeddings y la cabeza LM, y manteniendo las RMSNorm en BF16.

Su relevancia radica en que permite ejecutar Mistral-7B-Instruct-v0.3 en equipos con Apple Silicon (macOS) usando la libreria MLX, con un equilibrio entre calidad y huella de memoria que lo hace adecuado para desarrollo local y prototipado de aplicaciones de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3) |
| Parametros totales | 7.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B-v0.3 soporta 32.768 tokens) |
| Tipos de cuantizacion | MLX affine 6 bits (grupo 64) con OBS/GPTQ; embeddings y LM head en 8 bits; RMSNorm en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (model-00001-of-00002.safetensors, model-00002-of-00002.safetensors) |

## Arquitectura y entrenamiento

El modelo base Mistral-7B-Instruct-v0.3 es un transformer decoder-only de 7.000 millones de parametros desarrollado por Mistral AI. Respecto a la version v0.2, amplia el vocabulario a 32.768 tokens, emplea el tokenizador v3 y anade soporte para function calling. Es una version afinada para instrucciones del modelo Mistral-7B-v0.3.

La cuantizacion publicada por Xylolabs aplica el formato MLX affine de 6 bits con group size 64 y el metodo OBS/GPTQ a las proyecciones de atencion (q/k/v/o_proj) y de MLP (gate/up/down_proj). Los embeddings de tokens y la cabeza LM se mantienen en 8 bits, y las RMSNorm en BF16. El resultado son 5,957 GB de pesos (6,57 bits por peso), con una divergencia KL frente al modelo BF16 de 0,001894 en WikiText-2 (80 chunks de 512 tokens) y 0,002579 en texto held-out (40 chunks de 512 tokens). La coincidencia top-1 es del 97,90 % y 97,77 % respectivamente. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional e instrucciones en ingles y otros idiomas (idiomas concretos no disponibles).
- Razonamiento y respuesta a preguntas.
- Generacion de codigo (capacidad heredada del modelo base Mistral-7B-Instruct-v0.3).
- Soporte de function calling / tool calling, segun la model card del modelo base.
- Soporte de conversaciones multi-turno mediante plantilla de chat instruct.
- Capacidades multilingues no detalladas en la informacion proporcionada.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con `mlx-lm` en equipos Apple Silicon para mantener conversaciones multi-turno con una huella de memoria de unos 6 GB, adecuado para prototipado y uso personal sin depender de la nube.
- Generacion de codigo en el editor: gracias al soporte de function calling heredado del modelo base, puede integrarse en flujos de autocompletado o generacion de fragmentos de codigo en entornos de desarrollo locales.
- Automatizacion de tareas con tool calling: el modelo puede invocar funciones definidas por el usuario (APIs, consultas a bases de datos) en pipelines de agentes sencillos, aprovechando la plantilla de chat instruct.
- Procesamiento de texto y resumen: adecuado para resumir documentos o extraer informacion de textos en aplicaciones de escritorio, con la ventaja de ejecucion local y sin coste de API.
- Chatbot de atencion al cliente para prototipos: permite validar flujos conversacionales en local antes de desplegar en produccion, con la ventaja de que la cuantizacion de 6 bits preserva el 97,90 % de coincidencia top-1 respecto al modelo BF16.
- Educacion e investigacion: util para experimentar con modelos de 7B en portatiles Apple Silicon, comparando el efecto de la cuantizacion (6 bits frente a 8, 4 y 3 bits del mismo autor) en tareas de generacion de texto.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles son los de fidelidad de la cuantizacion frente al modelo BF16, publicados por el autor:

| Quant | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,701 | 0,000540 | 98,60 | 0,000732 | 98,65 | 6/7 |
| Xylolabs MLX 6-bit | 5,957 | 0,001894 | 97,90 | 0,002579 | 97,77 | 6/7 |
| Xylolabs MLX 4-bit | 4,203 | 0,021049 | 93,50 | 0,025143 | 93,57 | 6/7 |
| Xylolabs MLX 3-bit | 3,390 | 0,102687 | 86,45 | 0,133357 | 84,07 | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 6 GB para los pesos en 6 bits, mas el overhead de la cache KV y el runtime de MLX; se recomienda al menos 8 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: equipos Apple Silicon (series M1, M2, M3, M4) con al menos 8 GB de memoria unificada; no esta pensado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en consumer GPU: si, en Macs con Apple Silicon de 8 GB o mas; no aplica a GPUs consumer NVIDIA en este formato.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX), con el comando `mlx_lm.generate`; tambien puede usarse a traves del Model Zoo de Xylolabs.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit | 7B | no disponible (base: 32.768) | MLX safetensors 6 bits | Apache 2.0 | Hugging Face |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit | 7B | no disponible (base: 32.768) | MLX safetensors 8 bits | Apache 2.0 | Hugging Face |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit | 7B | no disponible (base: 32.768) | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 | 7B | 32.768 | safetensors BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo derivado de Mistral-7B-Instruct-v0.3, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier LLM de 7B; la cuantizacion de 6 bits introduce una degradacion adicional medible (KL de 0,001894 frente a BF16).
- Limitaciones de contexto o idioma: la longitud de contexto no se detalla en la ficha del modelo cuantizado; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Mistral-7B-Instruct-v0.3.
- Caveats para produccion: el formato MLX solo es compatible con Apple Silicon y la libreria `mlx-lm`; no es desplegable en GPUs NVIDIA ni en servidores x86 sin adaptacion. La cuantizacion de 6 bits reduce la calidad frente al modelo BF16 (coincidencia top-1 del 97,90 % en WikiText-2), por lo que conviene validar en la tarea concreta antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante 8 bits: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio mistral-inference: https://github.com/mistralai/mistral-inference
