# tekosML/Qwen4-35B-A3B-EXL3-16GB

## Resumen

Qwen4-35B-A3B-EXL3-16GB es una cuantizacion nativa en formato EXL3 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario tekosML. El objetivo es claro: hacer que un modelo de arquitectura MoE con 28.019.089.939 parametros reales (segun los safetensors del repo) quepa en GPUs de clase 16 GB, manteniendo una fidelidad alta respecto al BF16 original. Para ello se emplea el codebook `mul1` nativo de EXL3, compatible directamente con ExLlamaV3 sin sobrecarga de inferencia.

La cuantizacion es mixta y muy cuidada: ninguna de las 40 capas usa 2.0 bpw, el `down_proj` se mantiene a 3.0 bpw, atencion, expertos compartidos y `lm_head` a 6.0 bpw, embeddings a 8.0 bpw, y las hyper-connections y el codificador visual se conservan en FP16 sin perdida. Los pesos de texto en GPU suman 13,21 GiB (incluyendo la cabeza especulativa MTP) y 14,04 GiB si se anade el codificador visual.

La particularidad mas relevante es la tabla N-gram PLE en BF16 sin perdida, de 38,15 GiB, que se mantiene residente en RAM de CPU. Esto implica que el modelo no funciona solo con VRAM: necesita aproximadamente 40 GB de memoria de sistema adicionales. El resultado es un modelo MoE de gama alta ejecutable en hardware de consumo, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con hyper-connections y cabeza especulativa MTP |
| Parametros totales | 28.019.089.939 (segun safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mixta: 2.5-6.0 bpw en decoder (2.86 bpw efectivos), 8.0 bpw embeddings, 6.0 bpw lm_head, 3.0 bpw MTP, FP16 en hyper-connections y vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 nativo, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 40 capas, hyper-connections y una cabeza de decodificacion especulativa MTP (Multi-Token Prediction). Incluye tambien un codificador visual (`visual.*`), lo que indica capacidades multimodales en el modelo original. La cuantizacion preserva esta estructura: el decoder se comprime a una media efectiva de 2.86 bpw con una politica por componente (down_proj a 3.0 bpw, atencion y expertos compartidos a 6.0 bpw), mientras que hyper-connections y vision se mantienen en FP16 sin perdida.

El autor declara una calibracion multi-dominio equilibrada que cubre codigo, uso agentico de herramientas, matematicas, chat y prosa general. No se proporcionan datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable de esta publicacion es la preservacion de la tabla N-gram PLE en BF16 sin perdida, alojada en CPU, que actua como componente de decodificacion especulativa o de recuperacion de n-gramas y que se mantiene intacta respecto al modelo original.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento y matematicas, con calibracion especifica en el dominio de math.
- Generacion de codigo y codigo agentico, con calibracion dedicada en ambos dominios.
- Uso de herramientas (tool calling / function calling), calibrado explicitamente en el dominio de tools.
- Capacidades multimodales a traves del codificador visual conservado en FP16.
- Decodificacion especulativa mediante la cabeza MTP incluida en la cuantizacion.
- Recuperacion de n-gramas mediante la tabla PLE en BF16 residente en CPU.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con 13,21 GiB de pesos de texto en GPU cabe en una RTX 4090 o similar, permitiendo autocompletado y generacion de codigo sin depender de la nube, con la tabla N-gram en los 40 GB de RAM del sistema.
- Agente con tool calling en produccion: la calibracion especifica en el dominio de herramientas (97,82% de acuerdo top-1 con BF16) lo hace adecuado para pipelines donde el modelo debe emitir llamadas a funciones de forma fiable.
- Razonamiento matematico asistido: la baja divergencia en el dominio de math (KL de 0,02493 y 97,29% de acuerdo top-1) respalda su uso en resolucion de problemas paso a paso y verificacion de calculos.
- Procesamiento multimodal en local: el codificador visual en FP16 permite tareas de descripcion de imagenes o extraccion de informacion de documentos sin perder calidad respecto al modelo original.
- Despliegue en entornos con VRAM limitada: al necesitar solo 14,04 GiB de VRAM en total, es viable en GPUs de 16 GB para prototipado e investigacion que no pueden costear hardware de datacenter.
- Servicio de chat multi-turno: el dominio de chat mantiene un 93,64% de acuerdo top-1 con BF16, adecuado para atencion al cliente o asistentes conversacionales donde la coherencia a lo largo de turnos es critica.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de EXL3 mixto frente a BF16 en tareas agenticas y de codigo, gracias a las metricas de KL y acuerdo top-k publicadas.

## Benchmarks y rendimiento

El autor publica una evaluacion de fidelidad frente a los logits exactos en BF16 del modelo original, sobre el vocabulario completo de 248.077 tokens y 122.482 tokens retenidos en seis dominios disjuntos:

| Dominio | Tokens | PPL BF16 | PPL EXL3 | KL(BF16 \|\| Q) | Acuerdo top-1 | Acuerdo top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Tools | 3.077 | 1,838 | 1,863 | 0,06473 | 97,82% | 99,90% |
| Agentic Code | 17.672 | 2,318 | 2,352 | 0,10080 | 93,11% | 99,28% |
| Code | 29.102 | 2,377 | 2,372 | 0,02442 | 96,73% | 99,90% |
| Math | 25.078 | 1,950 | 1,955 | 0,02493 | 97,29% | 99,97% |
| Chat | 22.989 | 3,071 | 3,052 | 0,02859 | 93,64% | 99,93% |
| General Prose | 24.564 | 1,426 | 1,504 | 0,15071 | 93,56% | 99,44% |
| Media asistente (5 dominios) | 97.918 | — | — | 0,04058 | 95,53% | — |
| Global (6 dominios) | 122.482 | 2,140 | 2,166 | 0,06267 | 95,13% | 99,74% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,21 GiB para pesos de texto con MTP; 14,04 GiB anadiendo el codificador visual en FP16.
- RAM de sistema: aproximadamente 40 GB para la tabla N-gram PLE en BF16 (38,15 GiB) mas margen para el runtime.
- Espacio en disco: 52,19 GiB de repositorio (56,1 GB reportados por Hugging Face).
- GPUs recomendadas: cualquier GPU con 16 GB o mas de VRAM, como RTX 4080, RTX 4090, RTX 5080, A4000 Ada o superiores. En datacenter, A100 o H100 ofrecen margen amplio y mayor ancho de banda.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB, siempre que el sistema disponga de suficiente RAM para la tabla N-gram.
- Opciones de despliegue: ExLlamaV3 (unica libreria soportada, requiere una build con soporte para Qwen4). No es compatible con llama.cpp, Ollama, vLLM ni TGI al usar formato EXL3 nativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-16GB | 28.019.089.939 | no disponible | EXL3 (safetensors) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 28.019.089.939 | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | EXL3 | Apache 2.0 | no disponible |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de ExLlamaV3: no es compatible con llama.cpp, Ollama, vLLM ni TGI, lo que restringe las opciones de despliegue en produccion.
- Requiere aproximadamente 40 GB de RAM de sistema para la tabla N-gram PLE; sin ella el modelo no funciona segun lo descrito.
- La cuantizacion introduce divergencia respecto a BF16, especialmente en prosa general (KL de 0,15071 y acuerdo top-1 del 93,56%), el dominio con mayor perdida.
- El dominio de codigo agentico tambien muestra mayor divergencia (KL de 0,10080, acuerdo top-1 del 93,11%) en comparacion con math o code puro.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en dominios con mayor KL.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad, conviene evaluar su calidad antes de usarlo en produccion.
- La model card no documenta el numero de parametros activos ni la longitud de contexto, datos necesarios para dimensionar correctamente el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tekosML/Qwen4-35B-A3B-EXL3-16GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
