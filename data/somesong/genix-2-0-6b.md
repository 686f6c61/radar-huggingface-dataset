# SomeSong/Genix-2.0-6B

## Resumen

Genix-2.0-6B es un modelo de lenguaje de ~6.000 millones de parametros desarrollado por SomeSong, orientado a generacion de codigo, diseno frontend con Three.js/WebGL, generacion 3D (Blender) y agentes de terminal con tool calling. Se deriva de Qwen/Qwen2.5-Coder-7B-Instruct mediante una poda estructurada de anchura en las neuronas SwiGLU acopladas, conservando intactas las 28 capas de atencion, las embeddings y el tokenizador del modelo base. El resultado son 5.997.139.456 parametros reales en bfloat16 (11,99 GB repartidos en 12 shards safetensors) con arquitectura nativa Qwen2ForCausalLM, sin necesidad de codigo personalizado ni de trust_remote_code.

El modelo se posiciona como sucesor a escala 6B de la linea Genix-1.x y se presenta explicitamente como una respuesta a los puntos debiles documentados de GPT-6 Luna en tareas ejecutables de terminal y programacion, diseno 3D y frontend, abstenerse de forma calibrada y llamadas a herramientas estrictamente estructuradas. Es relevante ahora por su licencia Apache-2.0 permisiva, su compatibilidad nativa con Transformers y su ventana de contexto de 32.768 tokens, aunque conviene subrayar que es una inicializacion podada, no un entrenamiento desde cero ni un stub sintetico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM), 28 capas |
| Parametros totales | 5.997.139.456 (5,997B), 11,99 GB en bf16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bfloat16 (metadatos del repo; no se listan GGUF ni otras variantes publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (12 shards, 12,0 GB de repo) |

Otros datos de arquitectura declarados: hidden size 3.584; atencion con 28 cabezas de query y 4 de KV, dimension de cabeza 128, RoPE theta = 1.000.000; dimension intermedia de FFN reducida de 18.944 a 13.568 neuronas SwiGLU; vocabulario de 152.064 con lm_head no atado (untied).

## Arquitectura y entrenamiento

Genix-2.0-6B hereda la arquitectura Qwen2ForCausalLM del modelo base Qwen2.5-Coder-7B-Instruct. La modificacion clave es una poda de anchura estructurada y acoplada: en cada bloque SwiGLU se conservan las primeras 13.568 neuronas, tomando las filas [:13568] de gate_proj y up_proj y las columnas [:, :13568] de down_proj. Como gate, up y down comparten el mismo eje de indice de neurona, se mantiene la alineacion del gating de SwiGLU de forma exacta. Las 28 capas de atencion, todas las layer norms, las dos matrices de embeddings de 152.064 x 3.584 y el tokenizador se copian integros del base Apache-2.0.

No se trata de un entrenamiento desde cero: es una inicializacion preentrenada podada de forma estructurada. El autor describe como siguiente etapa un entrenamiento LoRA/QLoRA dirigido sobre datos especializados (scripts/train_targeted.py y scripts/prepare_data.py), alimentado por 1.904 ejemplos SFT de HTML completo procedentes de Genix-1.1-looped convertidos a pares prompt/completion en data/targeted.jsonl. No se han publicado en la informacion disponible datos de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF/DPO en esta version. Tampoco se declara el uso de decodificacion especulativa, atencion lineal ni otras innovaciones de inferencia.

## Capacidades

- Generacion de texto y codigo en general, con base en un modelo de codigo de Qwen2.5-Coder.
- Generacion de frontend interactivo: escenas Three.js y WebGL (el ejemplo de la model card pide un HTML completo con un superdeportivo amarillo y OrbitControls).
- Generacion y scripting 3D orientado a Blender.
- Agentes de terminal y tool calling estructurado (etiquetas declaradas en los tags del modelo).
- Razonamiento multi-paso para tareas ejecutables de codigo y linea de comandos.
- Abstenerse de forma calibrada (el autor lo declara como objetivo de diseno frente a GPT-6 Luna).
- Conversacional multirrol con contexto de 32.768 tokens.
- Capacidades multilingues: solo ingles declarado.
- No se declaran capacidades de vision, audio, thinking mode ni modo de razonamiento extendido.

## Casos de uso

- Atencion al cliente tecnica en ingles: conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para arrastrar logs de error extensos o historiales de incidencia largos.
- Generacion de codigo en produccion: modelo de codigo con tool calling y arquitectura nativa Transformers, integrable en pipelines de CI/CD o en idees para autocompletado y refactorizacion con Qwen2ForCausalLM.
- Generacion de escenas Three.js/WebGL: el caso de uso estrella en el README; se puede pedir un archivo HTML autocontenido con camara OrbitControls y bucle de camara, util para prototipado rapido de demos web.
- Scripting para Blender: generacion de scripts Python para Blender a partir de descripciones, para automatizar modelado o exportacion de assets en un pipeline 3D.
- Agentes de terminal: automatizacion de tareas de shell con llamadas a herramientas estructuradas, adecuada para entornos de desarrollo controlados donde se valida la salida antes de ejecutar.
- Evaluacion comparativa de modelos de codigo pequenos: modelo Apache-2.0 de 6B con contexto de 32K, util como referencia en benchmarks propios frente a Qwen o Llama de tamano similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor describe un BENCHMARK_PLAN.md con una comparativa determinista frente a lineas base publicadas de GPT-6 Luna, pero explicitamente indica que no reclama victoria hasta que ambos modelos se evaluen sobre prompts identicos y quede registrado. No hay cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM para inferencia: en bf16 los pesos ocupan 11,99 GB y se necesita aproximadamente 12 GB solo para el modelo; con KV cache de 2-4 GB adicionales para contextos de 2-4K segun el propio README. Con cuantizacion a 4 bits/QLoRA se reduce a ~4-5 GB (el autor indica que el QLoRA cabe en una T4 de 16 GB).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S, RTX 4090 24 GB y tarjetas con 24 GB o mas para bf16 con contexto moderado. Para inferencia cuantizada, RTX 3090/4090 o T4 16 GB.
- Consumo en GPU consumer: bastante para GPUs de 16 GB si se cuantiza; en bf16 necesita un minimo de 16 GB (12 GB de pesos mas KV cache), por lo que una RTX 4090 de 24 GB es la opcion comoda y una T4 16 GB es el minimo ajustado.
- Opciones de despliegue: Transformers nativo (sin trust_remote_code), vLLM y TGI para servir en bf16, llama.cpp/Ollama solo si se dispone de una variante cuantizada, que no se lista en los metadatos del repo. Para CPU se recomienda al menos 16 GB de RAM.
- Latencia y throughput: no disponiblés en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Genix-2.0-6B | 5,997B | 32.768 | Qwen2ForCausalLM, 28 capas, FFN podado | Apache-2.0 | No publicado |
| Qwen/Qwen2.5-Coder-7B-Instruct | ~7,6B (base declarada) | No disponible en esta ficha | Qwen2ForCausalLM | Apache-2.0 | Referencia Qwen; no se incluye en esta ficha |
| Modelos de codigo 6B-7B alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

Nota: el unico comparable con datos verificables en la informacion disponible es su propio modelo base, Qwen2.5-Coder-7B-Instruct, respecto al cual Genix-2.0-6B reduce la anchura intermedia de FFN de 18.944 a 13.568 neuronas (un ~28,4% menos en el bloque FFN) manteniendo intactas atencion, embeddings y tokenizador. No hay tablas de benchmark ni comparativas con otros modelos en la informacion suministrada.

## Limitaciones y advertencias

- El modelo es una inicializacion podada, no un fine-tune entrenado: la model card indica expresamente que el entrenamiento LoRA/QLoRA es la etapa siguiente, por lo que el rendimiento en las tareas especializadas declaradas (Three.js, Blender, agentes) no esta demostrado con metricas publicadas.
- Solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion de codigo: al ser una derivacion de un modelo de codigo de ~7B, esperable genera codigo plausible pero incorrecto, especialmente en APIs no verificadas (Three.js, Blender API).
- Sesgos: no se documenta ninguna evaluacion de sesgos en la informacion disponible.
- La promesa de responder a los debilidades de GPT-6 Luna no esta respaldada por una evaluacion publicada; el propio autor indica que no reclama victoria hasta completar el benchmark.
- Licencia Apache-2.0 permisiva: sin restriccion declarada de uso comercial, pero al derivar del base Qwen conviene revisar los terminos del modelo base.
- Tamanos: aunque el ID dice 6B, los parametros reales son 5,997B; la nomenclatura puede confundir al buscar modelos comparables de 7B.
- Datos de cuantizacion limitados: no se publican pesos GGUF ni cuantizaciones int4/int8 en el repo; quien quiera desplegar en consumer GPU o CPU debera cuantizar por su cuenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SomeSong/Genix-2.0-6B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Documentos citados en la model card (referenciados como rutas del repo): LUNA_WEAKNESS_DOSSIER.md, BENCHMARK_PLAN.md, provenance.json, model.safetensors.index.json, scripts/build_genix2_6b.py, scripts/train_targeted.py, scripts/prepare_data.py, data/targeted.jsonl
- No se han publicado papers, blogs, repositorios externos ni demos adicionales en la informacion disponible.
