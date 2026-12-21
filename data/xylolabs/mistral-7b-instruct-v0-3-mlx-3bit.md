# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs. El objetivo es ofrecer una version de 3,39 GB del modelo de 7.000 millones de parametros que pueda ejecutarse en equipos con Apple Silicon y memoria unificada limitada, manteniendo un formato nativo para el framework MLX de Apple. La cuantizacion se realizo con tecnicas OBS/GPTQ y un mapa de precision mixta que protege determinadas capas (v_proj a 6 bits, embeddings y LM head a 8 bits) para reducir la perdida de calidad respecto a una cuantizacion uniforme a 3 bits.

El modelo base hereda las caracteristicas de Mistral-7B-Instruct-v0.3: arquitectura transformer de tipo decoder-only, vocabulario ampliado a 32.768 tokens, soporte de la version 3 del tokenizer y capacidad de function calling. La ficha es relevante para desarrolladores que necesitan desplegar un modelo instructivo de 7B en portatiles o equipos Mac con 8-16 GB de memoria unificada, donde las variantes de 4-8 bits no caben o dejan poco margen.

La licencia Apache 2.0 del modelo base se mantiene en esta derivada, lo que permite uso comercial sin restricciones adicionales conocidas, siempre que se cumplan las condiciones de atribucion de Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.242 millones (modelo base); recuento de parametros del repo sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B-v0.3 soporta 32K tokens segun su documentacion habitual, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | MLX affine 3-bit (3,74 bits por peso), con mapa de precision mixta: 6-bit en v_proj, 8-bit en embeddings y LM head, BF16 en RMSNorms |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), archivo model.safetensors |

## Arquitectura y entrenamiento

El modelo base Mistral-7B-Instruct-v0.3 es un transformer decoder-only de 7.242 millones de parametros, ajustado por instrucciones a partir de Mistral-7B-v0.3. Respecto a versiones anteriores, amplia el vocabulario a 32.768 tokens, incorpora el tokenizer v3 y anade soporte de function calling. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste de instrucciones.

La innovacion de esta derivada es el esquema de cuantizacion: se aplica MLX affine de 3 bits con group size 64 a la mayoria de proyecciones de atencion y MLP mediante OBS/GPTQ, pero se preservan capas sensibles con mayor precision. En concreto, las proyecciones v_proj de las 32 capas se mantienen a 6 bits, los embeddings de tokens y la LM head a 8 bits, y las RMSNorms en BF16. El resultado son 3,390 GB de pesos con 3,74 bits por peso, lo que reduce el tamano respecto al BF16 original (unos 14,5 GB) en mas de un 75 %. La evaluacion publicada mide divergencia KL y acuerdo top-1 frente al modelo BF16 en WikiText-2 y en un conjunto held-out.

## Capacidades

- Generacion de texto conversacional en modo instruct, con plantilla de chat compatible con el tokenizer v3 de Mistral.
- Razonamiento y respuesta a instrucciones multi-turno, heredadas del ajuste de Mistral-7B-Instruct-v0.3.
- Generacion de codigo y matematicas basicas, dentro de las capacidades tipicas de un modelo de 7B de su generacion.
- Soporte de function calling / tool calling, segun la model card del modelo base.
- Capacidades multilingues: no se detallan en la informacion disponible; el modelo base de Mistral tiene soporte multilingue parcial, pero no se confirma en esta ficha.
- No dispone de vision, audio ni modo de razonamiento explicito (etiquetas think) segun la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante la libreria mlx-lm.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en equipos Apple Silicon con memoria unificada limitada, gestionando conversaciones multi-turno con la plantilla de chat del tokenizer v3 sin depender de la nube.
- Prototipado rapido de aplicaciones de chat en portatiles: al ocupar 3,39 GB, cabe en Mac con 8 GB de memoria unificada y deja margen para el sistema y otras aplicaciones, lo que facilita iterar sobre prompts y plantillas de chat en local.
- Generacion de codigo asistida en entornos de desarrollo locales: el modelo puede completar funciones y explicar codigo en un IDE o script de CLI, aprovechando el soporte de instrucciones del modelo base.
- Automatizacion de tareas con function calling en flujos ligeros: el soporte de tool calling del modelo base permite integrarlo en agentes sencillos que consulten APIs o ejecuten acciones estructuradas, aunque la cuantizacion a 3 bits puede degradar la fiabilidad de las llamadas.
- Clasificacion y extraccion de informacion en documentos: el modelo puede resumir, etiquetar o extraer campos de textos cortos en pipelines batch ejecutados en local, reduciendo costes de inferencia en la nube.
- Educacion y experimentacion con cuantizacion: util para investigadores que quieran comparar la degradacion de calidad entre formatos MLX de 3, 4, 6 y 8 bits del mismo modelo base usando las metricas KL y top-1 publicadas.
- Evaluacion de despliegues en Apple Silicon: sirve como referencia para medir latencia y consumo de memoria en Mac antes de decidir entre las variantes de 3, 4, 6 u 8 bits.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al modelo BF16 (divergencia KL, menor es mejor, y acuerdo top-1 en porcentaje) sobre WikiText-2 (80 fragmentos de 512 tokens) y un conjunto held-out (40 fragmentos de 512 tokens):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,701 | 0,000540 | 98,60 | 0,000732 | 98,65 | 6/7 |
| Xylolabs MLX 6-bit | 5,957 | 0,001894 | 97,90 | 0,002579 | 97,77 | 6/7 |
| Xylolabs MLX 4-bit | 4,203 | 0,021049 | 93,50 | 0,025143 | 93,57 | 6/7 |
| Xylolabs MLX 3-bit | 3,390 | 0,102687 | 86,45 | 0,133357 | 84,07 | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden fidelidad respecto al BF16, no rendimiento absoluto en tareas.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: los pesos ocupan 3,390 GB; con overhead de ejecucion (KV cache, activaciones y runtime de MLX) se recomienda un minimo de 6-8 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada (series M1, M2, M3 y M4, en configuraciones de 8 GB o superiores). No esta pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU consumer: si, en Mac con 8 GB o mas de memoria unificada; no es compatible con GPUs consumer NVIDIA/AMD en su formato actual.
- Opciones de despliegue: mlx-lm (libreria oficial de Apple para MLX); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit | 7.242 M (base) | no disponible | 3,390 GB | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit | 7.242 M (base) | no disponible | 4,203 GB | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit | 7.242 M (base) | no disponible | 5,957 GB | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit | 7.242 M (base) | no disponible | 7,701 GB | Apache 2.0 | Hugging Face, formato MLX |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7.242 M | no disponible | ~14,5 GB (estimado) | Apache 2.0 | Hugging Face, safetensors |

La comparativa con modelos de otros autores (por ejemplo, cuantizaciones GGUF de Mistral-7B-Instruct-v0.3) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad respecto al BF16: la divergencia KL en WikiText-2 sube a 0,102687 y el acuerdo top-1 baja al 86,45 %, frente a 0,000540 y 98,60 % en la variante de 8 bits. Para tareas sensibles a la precision conviene usar 4, 6 u 8 bits.
- El mapa de precision mixta protege v_proj, embeddings y LM head, pero el resto de proyecciones a 3 bits puede introducir errores en razonamiento complejo, generacion de codigo y function calling.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del ingles en esta ficha; se recomienda evaluar antes de desplegar en produccion.
- Riesgo de alucinacion inherente a los modelos de 7B de su generacion, potencialmente amplificado por la cuantizacion agresiva.
- La licencia Apache 2.0 permite uso comercial, pero se deben cumplir las obligaciones de atribucion y aviso de cambios de Apache 2.0.
- El formato MLX solo es compatible con Apple Silicon; no se puede cargar directamente en GPUs NVIDIA/AMD ni en entornos Linux x86 sin conversion.
- La longitud de contexto no se especifica en la informacion proporcionada; no asumir 32K tokens sin verificar la configuracion del modelo base.
- El recuento de parametros del repositorio esta sin verificar; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio mistral-inference: https://github.com/mistralai/mistral-inference
