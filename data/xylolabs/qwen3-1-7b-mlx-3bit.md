# Xylolabs/Qwen3-1.7B-MLX-3bit

## Resumen

Qwen3-1.7B-MLX-3bit es una cuantizacion de 3 bits del modelo denso Qwen3-1.7B de Alibaba Qwen, publicada por Xylolabs mediante la tecnica OBS/GPTQ y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo base es un transformer causal de 1.700 millones de parametros (1.400 millones sin contar embeddings) con 28 capas y atencion GQA (16 cabezas de consulta, 8 de clave-valor), disenado para generacion de texto, razonamiento, codigo y dialogo multilingue.

La relevancia de esta variante concreta reside en su huella de memoria: 0,749 GB de pesos, lo que permite ejecutar un modelo de la familia Qwen3 en equipos con memoria unificada limitada (Macs de gama de entrada, portatiles con 8-16 GB de RAM), a costa de una perdida notable de fidelidad respecto al modelo original. El modelo conserva la ventana de contexto de 32.768 tokens del Qwen3-1.7B original y la licencia Apache 2.0.

Esta ficha describe principalmente la variante cuantizada (precision, tamano, metricas de divergencia) y, cuando procede, las capacidades heredadas del modelo base Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 28 capas, GQA (16 cabezas Q / 8 KV) |
| Parametros totales | 1,7 mil millones (1,4 mil millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3 bits (esta variante); existen variantes MLX de 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | 100+ idiomas y dialectos segun el modelo base (no verificado en esta cuantizacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`); tamano del repo 0,8 GB |

Detalle de la precision por grupo de capas:

| Grupo de capas | Precision |
|---|---|
| `model.embed_tokens` (lm_head atado) | 4 bits afino, group_size=128 |
| `layers.*.self_attn.{q,k,v,o}_proj` | 3 bits afino, group_size=64 |
| `layers.*.mlp.{gate,up,down}_proj` | 3 bits afino, group_size=128 |
| Pesos RMSNorm (layernorm, q_norm, k_norm, norm) | BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer causal denso con 28 capas, atencion con query-key normalization y GQA, entrenado por Alibaba Qwen en dos fases (pretraining y post-training, incluyendo alineacion de preferencias). Soporta conmutacion entre modo "thinking" y modo "non-thinking" dentro del mismo modelo, lo que permite activar razonamiento extendido para matematicas y codigo o desactivarlo para dialogo general. El contexto nativo es de 32.768 tokens.

Sobre esta variante: Xylolabs aplico cuantizacion OBS/GPTQ (basada en observacion de activaciones y compensacion de error) para reducir los pesos a por debajo de 4,5 bits por peso, manteniendo embeddings en 4 bits y normas en BF16. No se especifican en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset) ni detalles adicionales del proceso de cuantizacion (calibracion, tamano del conjunto de calibracion).

## Capacidades

Capacidades heredadas del modelo base Qwen3-1.7B (no verificadas especificamente en esta cuantizacion de 3 bits):

- Generacion de texto y dialogo conversacional multi-turno.
- Razonamiento logico, matematicas y generacion de codigo, con modo "thinking" opcional (etiquetas think).
- Modo "non-thinking" para respuestas rapidas de uso general.
- Soporte de tool calling / function calling e integracion con herramientas externas en ambos modos.
- Capacidades de agente y razonamiento multi-paso.
- Instrucciones y traduccion multilingue en mas de 100 idiomas.
- Alineacion de preferencias humana orientada a escritura creativa, role-play e instrucciones.

## Casos de uso

- Prototipado local en Apple Silicon: ejecutar un modelo Qwen3 en un Mac con memoria unificada limitada usando `mlx_lm.generate`, sin GPU dedicada, para experimentar con prompts y flujos conversacionales.
- Asistente de codigo en el portatil: autocompletado y explicacion de fragmentos en un editor local, aprovechando el modo thinking para tareas de logica y el modo non-thinking para respuestas rapidas.
- Traduccion y reescritura multilingue en local: procesar textos en varios idiomas sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Clasificacion y extraccion de informacion: usar el modelo como motor de etiquetado o extraccion estructurada en pipelines por lotes sobre hardware Apple, donde el throughput no es critico.
- Chatbot de soporte en prototipos: validar flujos de atencion al cliente multi-turno con contexto de hasta 32.768 tokens antes de migrar a una variante de mayor precision.
- Evaluacion de tecnicas de cuantizacion: servir como referencia practica para medir el impacto de 3 bits frente a 4, 6 y 8 bits en tareas concretas, usando las metricas KL y top-1 publicadas.
- Educacion e investigacion: experimentos de bajo coste con modelos de razonamiento en equipos de estudiante, aceptando la perdida de fidelidad frente al BF16.

## Benchmarks y rendimiento

Metricas de fidelidad publicadas por el autor frente a la referencia PyTorch BF16 (evaluacion en fp16) sobre WikiText-2 (80x512), chat de texto plano (39x512) y prosa reservada (40x512). La comprobacion de respuestas usa decodificacion greedy en `mlx-lm` (BF16 = 6/7).

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta) | 0,749 | 0,379982 | 74,52% | 0,350496 | 76,42% | 0,388331 | 72,34% | 6/7 |
| MLX 4-bit | 0,990 | 0,095176 | 85,87% | 0,085936 | 87,73% | 0,095957 | 85,58% | 6/7 |
| MLX 6-bit | 1,504 | 0,005933 | 96,69% | 0,005041 | 96,99% | 0,006148 | 96,39% | 6/7 |
| MLX 8-bit | 1,828 | 0,003646 | 97,16% | 0,002889 | 97,57% | 0,003697 | 97,17% | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 0,75 GB de pesos; con overhead de ejecucion de MLX, el consumo real sera mayor (del orden de 1-2 GB adicionales segun contexto y batch), aunque no se publica una cifra oficial.
- Plataforma: exclusivamente Apple Silicon (MLX); no es ejecutable directamente en CUDA ni en CPU x86 sin conversion.
- GPU recomendadas: chip Apple M1/M2/M3/M4 (cualquier configuracion con al menos 8 GB de memoria unificada); cabe en Macs de gama de entrada.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate`); no compatible de forma nativa con vLLM, TGI o llama.cpp sin reconvertir pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparacion con las otras cuantizaciones MLX del mismo autor sobre el mismo modelo base:

| Modelo | Parametros | Contexto | Tamano | Top-1 (WikiText-2) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3-1.7B-MLX-3bit | 1,7B | 32.768 | 0,749 GB | 74,52% | Apache 2.0 | MLX safetensors |
| Qwen3-1.7B-MLX-4bit | 1,7B | 32.768 | 0,990 GB | 85,87% | Apache 2.0 | MLX safetensors |
| Qwen3-1.7B-MLX-6bit | 1,7B | 32.768 | 1,504 GB | 96,69% | Apache 2.0 | MLX safetensors |
| Qwen3-1.7B-MLX-8bit | 1,7B | 32.768 | 1,828 GB | 97,16% | Apache 2.0 | MLX safetensors |

No se dispone de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad significativa: la divergencia KL frente a BF16 es dos ordenes de magnitud mayor que en 6/8 bits, y la coincidencia top-1 cae al 72-76% segun el conjunto; no es adecuada para tareas que requieran alta precision.
- Riesgo de alucinacion y degradacion en tareas complejas: la cuantizacion agresiva a 3 bits puede producir respuestas menos fiables en razonamiento y codigo que el modelo base.
- Repeticiones sin fin: la model card del modelo base advierte de posibles repeticiones; recomienda ajustar los parametros de muestreo y fijar `presence_penalty` en 1,5.
- Dependencia de plataforma: solo ejecutable con MLX en Apple Silicon; no hay pesos GGUF ni CUDA en este repositorio.
- Idiomas: aunque el modelo base soporta 100+ idiomas, no se ha verificado el rendimiento multilingue tras la cuantizacion a 3 bits.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda validar el comportamiento del modelo cuantizado en el dominio de produccion antes de desplegarlo.
- El recuento de parametros no esta verificado por la plataforma de Hugging Face; las cifras de tamano provienen del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Chat de Qwen: https://chat.qwen.ai/
